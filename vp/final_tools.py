"""Tool 10 — QC tổng: master = bản mix 09 chép nguyên byte; dựng hồ sơ QC đo được cho người chấm
(tờ khung mỗi 2 giây, tờ cỡ điện thoại 400 px, hoạt động hình theo thời gian, so phụ đề với kịch bản).
Thiết kế: docs/superpowers/specs/2026-11-29-tool-qc-tong-design.md"""
from __future__ import annotations

import hashlib
import json
import re
import shutil
import subprocess
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw, ImageFont

from vp import review
from vp.checks.files import load_yaml

DIR = "10_final"
QC = "qc"
STEP_S = 0.1
ACT_W = 160
DEAD_THRESHOLD = 0.002      # |Δ| trung bình / 255 giữa hai khung cách 0,1 giây; hiệu chỉnh trên dự án mẫu
CONTACT_EVERY_S = 2.0
MOBILE_W = 400
FONT = Path(__file__).resolve().parents[1] / "channels" / "khi-kham-pha" / "brand" / "fonts" / "BeVietnamPro-Medium.ttf"


class FinalError(RuntimeError):
    pass


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def video_duration(video: Path) -> tuple[float, float]:
    """(thời lượng LUỒNG HÌNH, fps). Thời lượng định dạng có thể dài hơn vì luồng tiếng — không dùng để lấy khung."""
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-count_packets",
                        "-show_entries", "stream=nb_read_packets,r_frame_rate", "-of", "json", str(video)], capture_output=True, text=True)
    if r.returncode != 0 or not json.loads(r.stdout or "{}").get("streams"):
        raise FinalError(f"Không đọc được luồng hình của {video.name}")
    st = json.loads(r.stdout)["streams"][0]
    num, den = st["r_frame_rate"].split("/")
    fps = float(num) / float(den)
    return int(st["nb_read_packets"]) / fps, fps


def _probe_size(video: Path) -> tuple[int, int, float]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height:format=duration",
                        "-of", "json", str(video)], capture_output=True, text=True)
    if r.returncode != 0:
        raise FinalError(f"Không đọc được {video.name}: {r.stderr.strip()[-300:]}")
    j = json.loads(r.stdout)
    if not j.get("streams"):
        raise FinalError(f"{video.name} không có luồng hình")
    return int(j["streams"][0]["width"]), int(j["streams"][0]["height"]), float(j["format"]["duration"])


def _frames(video: Path, vf: str, w: int, h: int, gray: bool) -> np.ndarray:
    pix = "gray" if gray else "rgb24"
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(video), "-vf", vf, "-f", "rawvideo", "-pix_fmt", pix, "-"],
                       capture_output=True)
    if r.returncode != 0:
        raise FinalError(f"Giải mã {video.name} lỗi: {r.stderr.decode(errors='replace')[-300:]}")
    ch = 1 if gray else 3
    n = len(r.stdout) // (w * h * ch)
    a = np.frombuffer(r.stdout[: n * w * h * ch], np.uint8)
    return a.reshape(n, h, w) if gray else a.reshape(n, h, w, 3)


def activity(video: Path, step_s: float = STEP_S, width: int = ACT_W) -> list[float]:
    """Mức thay đổi hình giữa các khung cách nhau step_s (|Δ| trung bình / 255, ảnh xám thu nhỏ)."""
    W, H, _ = _probe_size(video)
    h = max(2, round(width * H / W / 2) * 2)
    fr = _frames(video, f"fps={1 / step_s:g},scale={width}:{h}", width, h, gray=True).astype(np.int16)
    return [float(np.mean(np.abs(fr[i + 1] - fr[i]))) / 255 for i in range(len(fr) - 1)]


def dead_segments(scores: list[float], step_s: float, threshold: float, voice_starts_s: list[float]) -> list[tuple[float, float]]:
    """Đoạn không có thay đổi hình đáng kể; một câu lời mới bắt đầu (thông tin mới) cắt đoạn đó.
    Điểm thứ i đo giữa khung i·step và (i+1)·step, nên chuỗi tĩnh i..j−1 phủ [i·step, j·step]."""
    cuts = sorted(voice_starts_s)
    out, i, n = [], 0, len(scores)
    while i < n:
        if scores[i] >= threshold:
            i += 1
            continue
        j = i
        while j < n and scores[j] < threshold:
            j += 1
        a, b = i * step_s, j * step_s
        pts = [a] + [c for c in cuts if a < c < b] + [b]
        out += list(zip(pts, pts[1:]))
        i = j
    return out


def _srt(path: Path) -> list[tuple[float, float, str]]:
    def t(s):
        h, m, r = s.split(":"); sec, ms = r.split(",")
        return int(h) * 3600 + int(m) * 60 + int(sec) + int(ms) / 1000
    out = []
    for b in path.read_text(encoding="utf-8").strip().split("\n\n"):
        lines = b.strip().split("\n")
        if len(lines) >= 3 and "-->" in lines[1]:
            a, _, e = lines[1].split(" ")
            out.append((t(a), t(e), " ".join(lines[2:])))
    return out


def _norm(s: str) -> str:
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", str(s))).strip()


def script_diff(project: Path, srt_rel: str) -> list[dict]:
    """Chữ phụ đề ghép theo từng đoạn giọng (theo mốc timeline) so với 01_script/script.yaml."""
    from vp.checks.script import segments as script_segments
    script = {s["id"]: s for _, s in script_segments(load_yaml(project, "01_script/script.yaml") or {})}
    tl = load_yaml(project, "05_timeline/timeline.yaml") or {}
    fps = float(tl["fps"])
    cues = _srt(Path(project) / srt_rel)
    used, rows = set(), []
    for sg in tl.get("segments") or []:
        if sg.get("kind") != "voice":
            continue
        a, e = sg["start_frame"] / fps, sg["speech_end_frame"] / fps
        mine = [i for i, c in enumerate(cues) if a - 0.05 <= c[0] < e]
        used |= set(mine)
        want = _norm((script.get(sg["id"]) or {}).get("text", ""))
        got = _norm(" ".join(cues[i][2] for i in mine))
        status = "missing" if not mine else ("ok" if got == want else "changed")
        rows.append({"segment": sg["id"], "status": status, "script": want, "subtitles": got})
    for i, c in enumerate(cues):
        if i not in used:
            rows.append({"segment": f"@{c[0]:.2f}s", "status": "extra", "script": "", "subtitles": c[2]})
    return rows


def _font(px: int):
    try:
        return ImageFont.truetype(str(FONT), px)
    except OSError:
        return ImageFont.load_default()


def _sheet(images: list[Image.Image], labels: list[str], cols: int, path: Path) -> None:
    w, h = images[0].size
    lab = 28
    rows = (len(images) + cols - 1) // cols
    sheet = Image.new("RGB", (cols * w, rows * (h + lab)), "white")
    d = ImageDraw.Draw(sheet)
    f = _font(18)
    for i, (im, lb) in enumerate(zip(images, labels)):
        x, y = (i % cols) * w, (i // cols) * (h + lab)
        sheet.paste(im, (x, y + lab))
        d.text((x + 6, y + 4), lb, fill="black", font=f)
    sheet.save(path, optimize=True)


def _grab_fast(video: Path, times: list[float], width: int) -> list[Image.Image]:
    """Lấy khung gần nhất với từng mốc: giải mã một đoạn ngắn quanh mốc rồi chọn khung (không hụt ở khung cuối
    như khi chỉ dùng -ss)."""
    W, H, _ = _probe_size(video)
    h = round(width * H / W / 2) * 2
    _, fps = video_duration(video)
    out = []
    for t in times:
        start = max(0.0, t - 0.5)
        r = subprocess.run(["ffmpeg", "-v", "error", "-ss", f"{start:.3f}", "-i", str(video), "-t", "1.0",
                            "-vf", f"scale={width}:{h}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True)
        n = len(r.stdout) // (width * h * 3)
        if r.returncode != 0 or n == 0:
            raise FinalError(f"Không lấy được khung ở {t:.2f} giây")
        k = min(n - 1, max(0, round((t - start) * fps)))
        out.append(Image.fromarray(np.frombuffer(r.stdout[k * width * h * 3:(k + 1) * width * h * 3], np.uint8).reshape(h, width, 3)))
    return out


def _activity_png(scores, step_s, threshold, dead, voice_starts, path: Path) -> None:
    W, H, pad = 1200, 260, 40
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    f = _font(14)
    total = len(scores) * step_s or 1
    top = max(max(scores, default=0), threshold * 5, 1e-6)
    X = lambda t: pad + (W - 2 * pad) * t / total
    Y = lambda v: H - pad - (H - 2 * pad) * min(v, top) / top
    for a, b in dead:
        if b - a >= 4:
            d.rectangle([X(a), pad, X(b), H - pad], fill=(255, 225, 225) if b - a > 8 else (255, 245, 220))
    for t in voice_starts:
        d.line([X(t), pad, X(t), H - pad], fill=(120, 180, 255))
    d.line([pad, Y(threshold), W - pad, Y(threshold)], fill=(200, 0, 0))
    d.line([(X(i * step_s), Y(s)) for i, s in enumerate(scores)], fill=(20, 20, 20), width=1)
    for s in range(0, int(total) + 1, 5):
        d.text((X(s) - 6, H - pad + 6), f"{s}s", fill="black", font=f)
    d.text((pad, 8), "Thay đổi hình theo thời gian — đỏ: ngưỡng; xanh: lời mới bắt đầu; nền đỏ: đoạn tĩnh > 8 giây; nền vàng: 4–8 giây",
           fill="black", font=f)
    im.save(path, optimize=True)


def _loudness(video: Path) -> dict:
    from vp.checks.media import ffmpeg_filter_log
    log = ffmpeg_filter_log(video, ["-af", "ebur128=peak=true", "-vn"])
    s = log[log.rfind("Summary:"):]
    lufs = float(re.search(r"I:\s+(-?[\d.]+) LUFS", s).group(1))
    tp = float(re.search(r"True peak:\s+Peak:\s+(-?[\d.]+|-inf) dBFS", s).group(1))
    return {"lufs": lufs, "true_peak": tp}


def build(project: Path, check_gate: bool = True) -> Path:
    """Dựng 10_final/video.mp4 (+ subtitles.srt) và hồ sơ 10_final/qc/."""
    project = Path(project)
    if check_gate:
        g = review.gate(project, "mix")
        if not g.ok:
            raise FinalError(f"Cổng 'mix' chưa mở: {g.message}")
    src, srt = project / "09_mix" / "video.mp4", project / "09_mix" / "subtitles.srt"
    for f in (src, srt):
        if not f.is_file():
            raise FinalError(f"Thiếu {f.relative_to(project)}")
    out, qc = project / DIR, project / DIR / QC
    qc.mkdir(parents=True, exist_ok=True)
    (qc / "qc_manifest.json").unlink(missing_ok=True)          # dựng hỏng giữa chừng thì FIN-A10 trượt, không lọt bản cũ
    _probe_size(src)                                              # master hỏng → dừng trước khi chép
    shutil.copyfile(src, out / "video.mp4")
    shutil.copyfile(srt, out / "subtitles.srt")
    master = out / "video.mp4"

    tl = load_yaml(project, "05_timeline/timeline.yaml") or {}
    fps = float(tl["fps"])
    W, H, dur = _probe_size(master)
    vdur, vfps = video_duration(master)
    last_t = round(vdur - 1 / vfps, 3)                            # khung hình cuối thật (không dùng độ dài có tiếng)

    times = [round(float(t), 3) for t in np.arange(0, vdur, CONTACT_EVERY_S) if t < last_t - 0.25]
    times.append(last_t)                                          # luôn có khung cuối (nơi đặt nhãn AI)
    imgs = _grab_fast(master, times, 216)
    _sheet(imgs, [f"{t:.0f}s" if t != last_t else f"{t:.2f}s · cuối" for t in times], 7, qc / "contact.png")

    sb = load_yaml(project, "02_design/storyboard.yaml") or {}
    has_text = {s["id"] for s in sb.get("shots") or [] if any("text" in e for e in s.get("elements") or [])}
    shots = [s for s in tl.get("shots") or [] if s["id"] in has_text]
    mids = [min(((s["start_frame"] + s["end_frame"]) / 2) / fps, last_t) for s in shots] + [last_t]
    names = [s["id"] for s in shots] + ["khung cuối"]
    _sheet(_grab_fast(master, mids, MOBILE_W), [f"{n} · {t:.1f}s" for n, t in zip(names, mids)], min(4, len(mids)), qc / "mobile.png")

    scores = activity(master)
    voice_starts = [v["start_frame"] / fps for v in tl.get("voice") or []]
    dead = dead_segments(scores, STEP_S, DEAD_THRESHOLD, voice_starts)
    longest = max((b - a for a, b in dead), default=0.0)
    _activity_png(scores, STEP_S, DEAD_THRESHOLD, dead, voice_starts, qc / "activity.png")
    (qc / "activity.json").write_text(json.dumps({"step_s": STEP_S, "width": ACT_W, "threshold": DEAD_THRESHOLD,
                                                  "scores": [round(s, 5) for s in scores],
                                                  "dead_segments": [[round(a, 2), round(b, 2)] for a, b in dead],
                                                  "voice_starts_s": [round(v, 3) for v in voice_starts]}, indent=1), encoding="utf-8")

    diff = script_diff(project, f"{DIR}/subtitles.srt")
    ok = all(r["status"] == "ok" for r in diff)
    md = ["# So phụ đề master với kịch bản", "", f"Kết quả: **{'KHỚP' if ok else 'CÓ CHÊNH LỆCH'}** "
          f"({sum(r['status'] == 'ok' for r in diff)}/{len(diff)} mục khớp)", "", "| Đoạn | Kết quả | Kịch bản | Phụ đề |", "|---|---|---|---|"]
    lab = {"ok": "khớp", "changed": "KHÁC CHỮ", "missing": "THIẾU", "extra": "THỪA"}
    md += [f"| {r['segment']} | {lab[r['status']]} | {r['script']} | {r['subtitles']} |" for r in diff]
    (qc / "script_diff.md").write_text("\n".join(md) + "\n", encoding="utf-8")

    (qc / "qc_manifest.json").write_text(json.dumps({
        "master_sha256": sha256(master), "mix_sha256": sha256(src), "srt_sha256": sha256(out / "subtitles.srt"),
        "duration_s": round(dur, 3), "size": [W, H], "loudness": _loudness(master),
        "dead_threshold": DEAD_THRESHOLD, "longest_dead_s": round(longest, 2),
        "dead_segments_over_4s": [[round(a, 2), round(b, 2)] for a, b in dead if b - a >= 4],
        "script_diff_ok": ok, "script_diff": diff, "mobile_shots": names, "contact_every_s": CONTACT_EVERY_S,
        "contact_times_s": times, "video_duration_s": round(vdur, 3),
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    return master


def lint(project: Path, checklist_dir: Path | None = None):
    from vp.checklist import load_checklist
    from vp.checks import run_check
    cl = load_checklist("final", checklist_dir)
    return [(it, run_check(it["check"], Path(project), it.get("params"))) for it in cl["items"] if it["method"] == "auto"]
