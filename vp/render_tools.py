"""Tool 08 — Render khung hình: chụp trang trình chiếu (07) từng khung, đẩy thẳng PNG vào ffmpeg → video chưa có tiếng.
Thiết kế: docs/superpowers/specs/2026-11-28-tool-render-design.md"""
from __future__ import annotations

import hashlib
import json
import shutil
import subprocess
import tempfile
import time
from pathlib import Path

from vp import presentation_tools, review

DIR = "08_render"
JS = Path(__file__).resolve().parent / "js" / "render.mjs"
CRF = 18
PRESET = "veryfast"
GOP_S = 1  # keyframe mỗi 1 giây: chỗ cắt để render lại một phần (chép luồng phần đầu)
COLOR = ["-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", "-color_range", "tv"]


class RenderError(RuntimeError):
    pass


def _need(tools: dict[str, str]) -> None:
    miss = [label for name, label in tools.items() if not shutil.which(name)]
    if miss:
        raise RenderError("Thiếu công cụ để render: " + ", ".join(miss))


SNAP = "render_snapshot.json"
_GLOBAL_SKIP = {"shots", "assets", "input_hash", "total_frames"}


def _sha(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def snapshot(pres: Path, comp: dict) -> dict:
    """Dấu vân tay của bản trình chiếu theo từng khung hình: phần chung (canvas, font, mã player…) + mỗi khung hình
    (nội dung khung + mọi hình nó dùng, kể cả byte của file). Hai bản có cùng dấu ở một khung hình thì khung hình đó vẽ ra giống hệt."""
    g = hashlib.sha256(json.dumps({k: v for k, v in comp.items() if k not in _GLOBAL_SKIP}, sort_keys=True).encode())
    for f in sorted(pres.iterdir()):
        if f.is_file() and f.name not in ("presentation.json", "data.js"):
            g.update(f.name.encode()); g.update(_sha(f.read_bytes()).encode())
    def asset_fp(aid):
        a = comp["assets"].get(aid, {})
        f = pres / a["file"] if a.get("file") else None
        return [a, _sha(f.read_bytes()) if f and f.is_file() else None]
    shots = []
    for s in comp["shots"]:
        used = sorted({e["asset"] for e in s.get("elements", []) if e.get("asset")})
        h = _sha(json.dumps([s, [asset_fp(a) for a in used]], sort_keys=True, ensure_ascii=False).encode())
        shots.append({"start": s["start"], "end": s["end"], "trans": int((s.get("transition") or {}).get("frames", 0)), "hash": h})
    return {"globals": g.hexdigest(), "shots": shots}


def first_changed_frame(old: dict | None, new: dict) -> int | None:
    """Khung đầu tiên có thể vẽ khác giữa hai bản; None nếu giống hệt. Lùi thêm độ dài chuyển cảnh vào khung hình đổi
    (khung trước đó bị pha trong lượt chuyển) và 1 khung dự phòng."""
    if not old or old.get("globals") != new.get("globals"):
        return 0
    for a, b in zip(old["shots"], new["shots"]):
        if a != b:
            return max(0, min(a["start"], b["start"]) - max(a["trans"], b["trans"]) - 1)
    if len(old["shots"]) != len(new["shots"]):
        n = min(len(old["shots"]), len(new["shots"]))
        last = (new["shots"] if len(new["shots"]) > n else old["shots"])[n]
        return max(0, last["start"] - last["trans"] - 1)
    return None


def _keyframes(video: Path, fps: int) -> list[int]:
    r = subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-skip_frame", "nokey", "-show_entries", "frame=pts_time",
                        "-of", "csv=p=0", str(video)], capture_output=True, text=True, check=True)
    return sorted({round(float(x.strip(",")) * fps) for x in r.stdout.split() if x.strip(",").strip()})


def build(project: Path, check_gate: bool = True, step_timeout_s: float = 60, full: bool = False) -> Path:
    """Dựng 08_render/video_silent.mp4 (+ preview_voice.mp4, manifest.json) từ 07_presentation.
    Mặc định chỉ dựng lại từ keyframe đứng trước khung đổi đầu tiên (so dấu vân tay với lần render trước), giữ nguyên
    phần đầu video cũ bằng chép luồng; full=True dựng lại toàn bộ."""
    project = Path(project)
    if check_gate:
        g = review.gate(project, "presentation")
        if not g.ok:
            raise RenderError(f"Cổng 'presentation' chưa mở: {g.message}")
    _need({"google-chrome": "Chrome (google-chrome)", "node": "Node", "ffmpeg": "ffmpeg"})
    pres = project / presentation_tools.DIR
    comp = json.loads((pres / "presentation.json").read_text(encoding="utf-8"))
    cv, total = comp["canvas"], int(comp["total_frames"])
    out_dir = project / DIR
    out_dir.mkdir(parents=True, exist_ok=True)
    tmp_mp4 = out_dir / "video_silent.tmp.mp4"
    final = out_dir / "video_silent.mp4"
    t0 = time.time()
    snap = snapshot(pres, comp)
    start = 0
    old_snap = json.loads((out_dir / SNAP).read_text(encoding="utf-8")) if (out_dir / SNAP).is_file() else None
    if not full and final.is_file() and old_snap:
        n = first_changed_frame(old_snap, snap)
        n = total if n is None else min(n, total)
        start = max([k for k in _keyframes(final, cv["fps"]) if k <= n] or [0])
    with tempfile.TemporaryDirectory() as tmp:
        spec = Path(tmp) / "spec.json"
        spec.write_text(json.dumps({"url": (pres / "index.html").resolve().as_uri() + "?render=1", "width": cv["width"],
                                    "height": cv["height"], "total": total, "start": start, "chrome": shutil.which("google-chrome"),
                                    "step_timeout_ms": int(step_timeout_s * 1000)}), encoding="utf-8")
        log = Path(tmp) / "node.log"
        node = ff = None
        with open(log, "w", encoding="utf-8") as errf:
          try:
            node = subprocess.Popen(["node", str(JS), str(spec)], stdout=subprocess.PIPE, stderr=errf)
            ff = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "image2pipe", "-framerate", str(cv["fps"]), "-c:v", "png", "-i", "-",
                                   "-vf", "scale=out_color_matrix=bt709:out_range=tv:flags=accurate_rnd+full_chroma_int+full_chroma_inp,format=yuv420p",
                                   "-c:v", "libx264", "-crf", str(CRF), "-preset", PRESET, "-g", str(cv["fps"] * GOP_S), "-pix_fmt", "yuv420p", *COLOR,
                                   "-r", str(cv["fps"]), "-movflags", "+faststart", str(tmp_mp4)],
                                  stdin=node.stdout, stderr=subprocess.PIPE)
            node.stdout.close()
            # hạn giờ tổng (dự phòng): mỗi khung tối đa 2 lần hạn giờ một bước + 2 phút khởi động
            _, fferr = ff.communicate(timeout=120 + total * 2 * step_timeout_s)
            ncode = node.wait(timeout=30)
          except subprocess.TimeoutExpired:
            raise RenderError(f"Render quá thời gian — đã dừng Node/Chrome/ffmpeg ({total} khung).")
          finally:
            for pr in (node, ff):
                if pr and pr.poll() is None:
                    pr.kill()
            if (node and node.returncode) or (ff and ff.returncode) or node is None or ff is None or ff.returncode is None:
                tmp_mp4.unlink(missing_ok=True)
        nlog = log.read_text(encoding="utf-8")
    if ncode != 0 or ff.returncode != 0:
        tmp_mp4.unlink(missing_ok=True)
        lines = nlog.strip().splitlines()
        if ff.returncode != 0 and (ncode == 0 or "đầu ra bị đóng" in nlog):
            # ffmpeg hỏng trước, Node chỉ chết theo vì EPIPE → báo lỗi gốc của ffmpeg
            why = ["ffmpeg: " + fferr.decode(errors="replace").strip()[-800:]]
        else:                                       # Node/Chrome/trang hỏng trước (ffmpeg chỉ thấy đầu vào rỗng)
            key = [l for l in lines if l.startswith(("lỗi trang", "Error")) or "quá thời gian" in l or "mất kết nối" in l]
            why = key[-3:] or lines[-5:]
        raise RenderError("Render thất bại:\n" + "\n".join(why))
    if start > 0:
        _join_head(final, start, tmp_mp4, out_dir)
    tmp_mp4.replace(final)
    (out_dir / SNAP).write_text(json.dumps(snap, indent=1), encoding="utf-8")
    voice = pres / "audio" / "voice.wav"
    if voice.is_file():
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(final), "-i", str(voice), "-map", "0:v", "-map", "1:a",
                        "-c:v", "copy", "-c:a", "aac", "-b:a", "192k", "-shortest", "-movflags", "+faststart",
                        str(out_dir / "preview_voice.mp4")], check=True)
    thumb = _export_thumbnail(project, pres, cv, out_dir)
    (out_dir / "manifest.json").write_text(json.dumps({
        "build_hash": presentation_tools.build_hash(project), "frames": total, "fps": cv["fps"],
        "size": [cv["width"], cv["height"]], "crf": CRF, "preset": PRESET, "seconds": round(time.time() - t0, 1), "thumbnail": thumb,
        "reused_frames": start,
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    return final


def _join_head(old: Path, start: int, tail: Path, out_dir: Path) -> None:
    """Ghép start khung đầu của video cũ (chép luồng, cắt đúng keyframe — x264 GOP đóng) với phần đuôi vừa dựng → tail."""
    head = out_dir / "head.tmp.mp4"
    lst = out_dir / "concat.tmp.txt"
    joined = out_dir / "joined.tmp.mp4"
    try:
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", str(old), "-map", "0:v", "-frames:v", str(start), "-c", "copy", str(head)], check=True)
        lst.write_text(f"file '{head.resolve()}'\nfile '{tail.resolve()}'\n", encoding="utf-8")
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-f", "concat", "-safe", "0", "-i", str(lst), "-c", "copy", *COLOR,
                        "-movflags", "+faststart", str(joined)], check=True)
        joined.replace(tail)
    finally:
        for f in (head, lst, joined):
            f.unlink(missing_ok=True)


def _export_thumbnail(project: Path, pres: Path, cv: dict, out_dir: Path) -> str | None:
    """Khung đầu có `thumbnail: true` → xuất ảnh bìa PNG không nén (khung 0 chụp thẳng từ trang 07) cho Shorts/TikTok."""
    from vp.checks.files import load_yaml
    shots = load_yaml(project, "02_design/storyboard.yaml").get("shots") or []
    dst = out_dir / "thumbnail.png"
    if not (shots and shots[0].get("thumbnail")):
        dst.unlink(missing_ok=True)
        return None
    with tempfile.TemporaryDirectory() as tmp:
        cap = presentation_tools._run_capture(pres / "index.html", [0], Path(tmp) / "t", measure=False, canvas=cv)
        if cap["errors"]:
            raise RenderError("Lỗi trang khi chụp ảnh bìa: " + "; ".join(cap["errors"]))
        shutil.copyfile(cap["frames"][0]["file"], dst)
    return dst.name


def lint(project: Path, checklist_dir: Path | None = None):
    from vp.checklist import load_checklist
    from vp.checks import run_check
    cl = load_checklist("render", checklist_dir)
    return [(it, run_check(it["check"], Path(project), it.get("params"))) for it in cl["items"] if it["method"] == "auto"]
