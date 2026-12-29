"""Tool Timeline tổng — khoá mọi mốc thời gian thành khung hình nguyên. Xem spec 2026-11-27-tool-timeline-design.md."""
import hashlib
import json
import re
from pathlib import Path

from vp import review
from vp.checks.files import load_yaml
from vp.checks.script import segments as script_segments
from vp.checks.script import syllables
from vp.project import dump_yaml

DIR = "05_timeline"
BREAK_BEFORE = {"và", "thường", "chỉ", "thì", "là", "như", "khi", "nếu", "để", "của", "cho", "bị", "sẽ", "rồi", "nhưng", "với",
                "mà", "vì", "nên", "đang", "vẫn", "đã", "các", "những", "một", "trong", "trên", "dưới", "còn", "khoảng", "ở", "cũng", "dọc"}
# Đơn vị đọc rời âm tiết: không bao giờ ngắt dòng giữa chúng ('ki / lô mét' đọc ra vô nghĩa)
NO_BREAK = {("ngay", "sau"), ("chưa", "từng"), ("con", "mắt"), ("kem", "chống"), ("nắng", "gắt"), ("chống", "nắng"), ("gây", "bệnh"), ("ít", "khi"), ("không", "bị"), ("vi", "khuẩn"), ("kháng", "sinh"), ("cực", "tím"), ("song", "song"), ("vân", "tay"), ("riêng", "biệt"), ("không", "hề"), ("nhiều", "nhất"), ("có", "lời"), ("đại", "dương"), ("thế", "giới"), ("động", "vật"), ("loài", "nào"), ("lặp", "lại"), ("toàn", "bộ"), ("hệt", "nhau"), ("giống", "hệt"), ("bảo", "vệ"), ("sửa", "chữa"), ("lão", "hoá"), ("con", "mồi"), ("kính", "bể"), ("bể", "cá"), ("vỏ", "ốc"), ("vỏ", "cua"), ("ki", "lô"), ("lô", "mét"), ("lô", "gam"), ("mét", "vuông"), ("phần", "trăm"), ("mét", "khối"),
            ("độ", "c"), ("giờ", "đồng"), ("so", "với"), ("không", "khí"), ("áp", "suất"), ("tốc", "độ"), ("máy", "bay"),
            ("sức", "nặng"), ("không", "phải"), ("lực", "nâng"), ("lực", "đẩy"), ("động", "cơ"),
            ("nước", "mỹ"), ("cái", "tên"), ("màu", "đen"), ("gắn", "với"), ("đô", "la"), ("cảnh", "sát"),
            ("mỗi", "khi"), ("giới", "ngày"), ("ngày", "và"), ("và", "đêm"), ("ở", "trên"),
            ("nghìn", "không"), ("không", "trăm"), ("hết", "hạn"), ("ranh", "giới"), ("quỹ", "đạo"),
            ("dữ", "liệu"), ("trung", "tâm"), ("tâm", "dữ"), ("việt", "nam"),
            ("con", "kiến"), ("sóng", "tắc"), ("thân", "mình"), ("ổ", "gà"),
            ("bên", "trong"), ("hai", "bên"), ("bao", "nhiêu"), ("ngược", "lên"),
            ("lớp", "nước"), ("cạnh", "hai"), ("gọi", "là"), ("nhiều", "khoang"), ("khoang", "kín"), ("kín", "nước"), ("phận", "của"),
            ("số", "phận"), ("nhiều", "lớp"), ("gần", "một"),
            ("khoảnh", "khắc"), ("bào", "thần"), ("thần", "kinh"), ("không", "tên"), ("nhiều", "chi"), ("chi", "tiết"), ("tế", "bào"),
            ("mặt", "trời"), ("năng", "lượng"), ("đúng", "bằng"), ("y", "như"),
            ("mỗi", "giây"), ("theo", "dõi"), ("uốn", "cong"), ("gần", "ba"), ("từ", "con"),
            ("phát", "thanh"), ("con", "đường"), ("ghi", "âm"), ("chấm", "điểm"),
            ("phẩy", "năm"), ("đường", "nét"), ("chín", "mặt"),
            ("hiệu", "ứng"), ("đứng", "yên"), ("có", "thể"), ("khoa", "học"), ("đeo", "kính"), ("giấu", "đi"), ("quan", "trọng"), ("ngọn", "núi"), ("ba", "lớp"), ("đối", "xứng"), ("quen", "thuộc"), ("kêu", "meo"), ("xem", "trước"), ("tính", "được"), ("người", "khác"), ("nhớ", "bài")}
NUM_WORDS = {"một", "hai", "ba", "bốn", "năm", "sáu", "bảy", "tám", "chín", "mười", "mươi", "trăm", "nghìn", "ngàn", "triệu", "tỷ", "tỉ", "mốt", "lăm", "tư", "linh", "lẻ"}
NO_BREAK |= {("âm", n) for n in NUM_WORDS} | {(n, "tháng") for n in NUM_WORDS}   # "âm / bốn mươi", "bảy / tháng" (ech-dong-bang)
UNIT_START = {"ki", "mét", "tấn", "giây", "phút", "giờ", "độ", "phần", "lần", "xen", "mi", "lít", "gam",
              "chiếc", "con", "xe", "cây", "người", "vệ", "sân", "em"}   # cả lượng từ: 'hai mươi hai / chiếc' khó đọc
# Đơn vị đo nhiều âm tiết: thà ngắt 'nghìn / mét khối' còn hơn 'mét / khối' (phạt nhẹ hơn NO_BREAK)
MEASURE_UNITS = {"ki", "mét", "lít", "xen", "mi"}


class TimelineError(RuntimeError):
    pass


# ---------- phụ đề ----------

PUNCT_END = (",", ".", "!", "?", ";", ":", "…")
# Từ không nên đứng cuối dòng: còn chờ phần sau mới đủ nghĩa
WEAK_END = {"như", "thứ", "gần", "hình", "một", "không", "tiếng", "của", "chỉ", "mà", "nhiều", "những", "các", "là", "và", "với", "để", "cho", "rất", "đều"}


def split_lines(text: str, max_chars: int = 42) -> list[str]:
    """Tách thành dòng ≤ max_chars: ưu tiên dấu câu, rồi trước từ nối, cuối cùng theo độ dài."""
    raw = [p.strip() for p in re.split(r"(?<=[,.!?;:…])\s+", text.strip()) if p.strip()]
    # Vế mở đầu ngắn ('Ở người,', 'Nhờ vậy,') đứng trước vế dài không vừa một dòng: gộp vào vế sau rồi
    # mới ngắt, kẻo vế mở chiếm cả dòng và vế dài bị cắt giữa cụm ('kéo theo nhiều / bệnh nặng khác').
    phrases = []
    for ph in raw:
        if len(phrases) == 1 and len(phrases[0]) == len(raw[0]) and len(phrases[-1]) <= 14 and not phrases[-1].endswith((".", "!", "?")) \
                and len(ph) > max_chars and len(phrases[-1]) + 1 + len(ph) <= 2 * max_chars:
            phrases[-1] = f"{phrases[-1]} {ph}"
        else:
            phrases.append(ph)
    out = []
    for ph in phrases:
        words = ph.split()
        while words:
            line = " ".join(words)
            if len(line) <= max_chars:
                out.append(line); break
            best, score = 1, 1e9
            two = len(line) <= 2 * max_chars       # vừa hai dòng: ưu tiên hai dòng cân nhau
            for i in range(1, len(words)):
                left = " ".join(words[:i])
                if len(left) > max_chars:
                    break
                rest = " ".join(words[i:])
                over = two and len(rest) > max_chars   # phải sang dòng thứ ba: chấp nhận nếu tránh được cắt giữa cụm
                base = (abs(len(left) - len(rest)) / 2 if not over else 40 + max_chars - len(left)) if two else (max_chars - len(left))
                sc = base + (0 if words[i].lower() in BREAK_BEFORE else 8)
                if left.endswith((",", ":", ";")):
                    sc -= 8
                if words[i - 1].lower() in WEAK_END:   # 'cử động như / một đốt', 'thứ / bảy'
                    sc += 25
                if len(" ".join(words[i:])) < 12:      # đuôi mồ côi ('li / ti,') — cắt giữa cụm, khó đọc
                    sc += 30
                if i == 1 and len(left) < 8:            # dòng chỉ một từ ngắn ('Cuối / những năm…')
                    sc += 150
                pair = (words[i - 1].lower().strip(",.!?;:…"), words[i].lower().strip(",.!?;:…"))
                if pair in NO_BREAK:
                    sc += 100
                elif pair[0] in NUM_WORDS and pair[1] in MEASURE_UNITS:
                    sc += 60
                elif pair[0] in NUM_WORDS | {"tháng", "năm"} and (pair[1] in UNIT_START or pair[1] in NUM_WORDS):
                    sc += 100
                if sc < score:
                    best, score = i, sc
            out.append(" ".join(words[:best]))
            words = words[best:]
    # gộp dòng ngắn liền kề nếu vừa
    merged = []
    for ln in out:
        if merged and len(merged[-1]) + 1 + len(ln) <= max_chars and not merged[-1].endswith((".", "!", "?")):
            merged[-1] = f"{merged[-1]} {ln}"
        else:
            merged.append(ln)
    return merged


def _srt_time(frame: int, fps: float) -> str:
    ms = int(round(frame / fps * 1000))
    h, ms = divmod(ms, 3_600_000)
    m, ms = divmod(ms, 60_000)
    s, ms = divmod(ms, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{ms:03d}"


def voice_pauses(wav: Path, start_frame: int, fps: float, min_gap_s: float = 0.05) -> list[int]:
    """Khung (tuyệt đối) ở giữa các khoảng lặng thật trong một đoạn giọng — để đặt ranh giới phụ đề."""
    import numpy as np
    from vp.mix import SR, read_mono
    x = read_mono(Path(wav))
    hop = SR // 100
    if len(x) < hop * 3:
        return []
    env = np.array([np.sqrt(np.mean(x[i:i + hop] ** 2)) for i in range(0, len(x) - hop + 1, hop)])
    db = 20 * np.log10(np.convolve(env, np.ones(5) / 5, "same") + 1e-9)
    quiet = db < np.percentile(db, 90) - 25
    out, i = [], 0
    while i < len(quiet):
        if quiet[i]:
            j = i
            while j < len(quiet) and quiet[j]:
                j += 1
            if (j - i) / 100 >= min_gap_s and i > 0 and j < len(quiet):      # bỏ lặng đầu/cuối đoạn
                out.append(start_frame + round((i + j) / 2 / 100 * fps))
            i = j
        else:
            i += 1
    return out


def _group_lines(lines: list[str], max_lines: int, too_short=None) -> list[list[str]]:
    """Gom dòng thành cụm ≤ max_lines; ranh giới cụm ưu tiên rơi sau dấu câu (chỗ ngắt hơi), rồi ít cụm nhất."""
    n = len(lines)
    best: list[tuple[int, list[int]] | None] = [None] * (n + 1)
    best[0] = (0, [])
    for i in range(n):
        if best[i] is None:
            continue
        for k in range(1, max_lines + 1):
            j = i + k
            if j > n:
                break
            cost = best[i][0] + 1 + (0 if j == n or lines[j - 1].rstrip().endswith(PUNCT_END) else 10)
            if too_short and too_short(lines[i:j]):      # cụm ngắn hơn tối thiểu sẽ bị kéo lấn sang lời sau
                cost += 20
            if best[j] is None or cost < best[j][0]:
                best[j] = (cost, best[i][1] + [j])
    cuts, prev, out = best[n][1], 0, []
    for c in cuts:
        out.append(lines[prev:c]); prev = c
    return out


def _subtitle_limit(segs: list[dict], i: int) -> int:
    """Khung muộn nhất phụ đề của đoạn i được kéo tới: hết đoạn đó, hoặc hết các đoạn im lặng ngay sau nó."""
    end = segs[i]["end_frame"]
    for s in segs[i + 1:]:
        if s["kind"] != "silent":
            break
        end = s["end_frame"]
    return end


def _subtitle_cues(seg: dict, fps: float, max_chars: int, max_lines: int, min_frames: int,
                   pauses: list[int] | None = None, snap_s: float = 0.4) -> list[dict]:
    lines = split_lines(seg["text"], max_chars)
    span = seg["speech_end_frame"] - seg["start_frame"]
    all_syl = max(1, syllables(" ".join(lines)))
    # ước theo âm tiết hụt với cụm ngắn có dấu phẩy (ngắt hơi kéo dài) → chỉ phạt khi dưới 75% tối thiểu
    groups = _group_lines(lines, max_lines, lambda g: span * syllables(" ".join(g)) / all_syl < 0.75 * min_frames)
    total_syl = max(1, sum(syllables(" ".join(g)) for g in groups))
    cues, f = [], seg["start_frame"]
    for i, g in enumerate(groups):
        n = round(span * syllables(" ".join(g)) / total_syl)
        end = seg["speech_end_frame"] if i == len(groups) - 1 else f + n
        if pauses and i < len(groups) - 1:
            # ranh giới ước theo âm tiết → kéo về khoảng lặng thật gần nhất (±snap_s). Cụm kết thúc bằng dấu câu
            # thì người đọc chắc chắn ngắt hơi ở đó → cho tìm xa hơn (±0,8 s): ước theo âm tiết hay lệch ở cụm có phẩy.
            win = max(snap_s, 0.8) if g[-1].rstrip().endswith(PUNCT_END) else snap_s
            near = [p for p in pauses if abs(p - end) <= win * fps and f < p < seg["speech_end_frame"]]
            if near:
                end = min(near, key=lambda p: abs(p - end))
        cues.append({"start": f, "end": end, "lines": g})
        f = end
    # cụm quá ngắn: gộp với cụm trước nếu còn chỗ dòng
    fixed = []
    for c in cues:
        if fixed and c["end"] - c["start"] < min_frames and len(fixed[-1]["lines"]) + len(c["lines"]) <= max_lines:
            fixed[-1]["end"] = c["end"]; fixed[-1]["lines"] += c["lines"]
        else:
            fixed.append(c)
    # vẫn ngắn: dời ranh giới — mượn từ cụm sau, rồi cụm trước; cụm cuối được kéo vào khoảng thở
    for i, c in enumerate(fixed):
        need = min_frames - (c["end"] - c["start"])
        if need <= 0:
            continue
        if i + 1 < len(fixed):
            nx = fixed[i + 1]
            give = min(need, max(0, (nx["end"] - nx["start"]) - min_frames))
            c["end"] += give; nx["start"] += give; need -= give
        if need > 0 and i > 0:
            pv = fixed[i - 1]
            give = min(need, max(0, (pv["end"] - pv["start"]) - min_frames))
            pv["end"] -= give; c["start"] -= give; need -= give
        if need > 0 and i == len(fixed) - 1:
            c["end"] = min(seg["end_frame"], c["end"] + need)
    return fixed


# ---------- dựng ----------

def input_hash(project: Path, params: dict) -> str:
    h = hashlib.sha256()
    for rel in ("01_script/script.yaml", "02_design/storyboard.yaml", "04_voice/voice_manifest.yaml", "00_brief/brief.yaml"):
        h.update(json.dumps(load_yaml(project, rel), sort_keys=True, ensure_ascii=False, default=str).encode())
    h.update(json.dumps(params, sort_keys=True).encode())
    return h.hexdigest()


def build(project: Path, breath: float = 0.60, breath_scene: float = 0.90, question_extra: float = 0.10,
          tail: float = 1.0, max_chars: int = 42,
          max_lines: int = 2, min_sub_s: float = 1.0, check_gate: bool = True) -> Path:
    project = Path(project)
    if check_gate:
        g = review.gate(project, "voice")
        if not g.ok:
            raise TimelineError(f"Cổng 'voice' chưa mở: {g.message}")
    brief = load_yaml(project, "00_brief/brief.yaml")
    script = load_yaml(project, "01_script/script.yaml")
    sb = load_yaml(project, "02_design/storyboard.yaml")
    man = load_yaml(project, "04_voice/voice_manifest.yaml")
    fps = float(brief["format"]["fps"])
    vdur = {m["id"]: m for m in man["segments"]}
    order = [s for _, s in script_segments(script)]

    segs, voice_track, f = [], [], 0
    for i, s in enumerate(order):
        if s.get("kind") == "voice":
            if s["id"] not in vdur:
                raise TimelineError(f"{s['id']} chưa có giọng trong voice_manifest.yaml")
            n = round(float(vdur[s["id"]]["duration_s"]) * fps)
            nxt = order[i + 1] if i + 1 < len(order) else None
            b = 0.0
            if nxt is not None and nxt.get("kind") == "voice":
                # ngắt đoạn: cùng cảnh = breath; sang cảnh mới = breath_scene; sau câu hỏi/cảm thán dài thêm
                same_scene = nxt["id"].split("-")[0] == s["id"].split("-")[0]
                b = (breath if same_scene else breath_scene)
                if s["text"].rstrip().endswith(("?", "!")):
                    b += question_extra
            elif nxt is None:
                b = tail      # đuôi: màn kết giữ thêm sau lời cuối, chữ cuối không bị fade/cắt
        else:
            n = round(float(s.get("est_duration_s") or 0) * fps)
            b = 0.0
        bf = round(b * fps)
        rec = {"id": s["id"], "kind": s.get("kind"), "text": s.get("text"), "start_frame": f, "speech_end_frame": f + n,
               "end_frame": f + n + bf, "breath_s": b}
        segs.append(rec)
        if s.get("kind") == "voice":
            voice_track.append({"segment": s["id"], "file": f"04_voice/{vdur[s['id']]['file']}",
                                "start_frame": f, "end_frame": f + n})
        f += n + bf
    total = f
    by_seg = {s["id"]: s for s in segs}

    shots, cues, sfx = [], [], []
    for sh in sb.get("shots") or []:
        sg = by_seg[sh["segment"]]
        a, b = sh["span"]
        cf = sg["speech_end_frame"] - sg["start_frame"]
        cs = sg["start_frame"] + round(a * cf)
        ce = sg["start_frame"] + round(b * cf)
        end = sg["end_frame"] if b >= 1 - 1e-9 else ce
        shots.append({"id": sh["id"], "segment": sh["segment"], "start_frame": cs, "end_frame": end,
                      "content_end_frame": ce, "transition_in": sh["transition_in"], "camera": sh["camera"]})
        n = ce - cs
        evf = {}
        for e in sh.get("elements") or []:
            for ev in ("enter", "exit"):
                m = e.get(ev)
                if m:
                    fr = cs + round(m["at"] * n)
                    evf[(e["id"], ev)] = fr
                    cues.append({"shot": sh["id"], "element": e["id"], "event": ev, "frame": fr, "anim": m["anim"],
                                 "dur_frames": round(float(m.get("dur_s", 0.3)) * fps), "ease": m.get("ease", "ease_out")})
            if e.get("loop"):
                fr = evf.get((e["id"], "enter"), cs)
                evf[(e["id"], "loop")] = fr
                cues.append({"shot": sh["id"], "element": e["id"], "event": "loop", "frame": fr,
                             "anim": e["loop"]["anim"], "period_frames": round(float(e["loop"].get("period_s", 1.5)) * fps)})
        for x in sh.get("sfx") or []:
            fr = evf.get((x["target"], x["event"]), cs if x["event"] != "exit" else end)
            sfx.append({"name": x["name"], "shot": sh["id"], "target": x["target"], "event": x["event"], "frame": fr})
    shots.sort(key=lambda s: s["start_frame"])
    cues.sort(key=lambda c: (c["frame"], c["shot"], c["element"]))
    sfx.sort(key=lambda x: x["frame"])

    out = project / DIR
    out.mkdir(parents=True, exist_ok=True)
    tl = {"fps": fps, "total_frames": total, "total_s": round(total / fps, 3),
          "params": {"breath_s": breath, "breath_scene_s": breath_scene, "question_extra_s": question_extra, "tail_s": tail},
          "segments": segs, "voice": voice_track, "shots": shots, "cues": cues, "sfx": sfx, "music": []}
    dump_yaml(out / "timeline.yaml", tl)

    srt, k = [], 1
    vfile = {v["segment"]: v["file"] for v in voice_track}
    for si, sg in enumerate(segs):
        if sg["kind"] != "voice":
            continue
        pz = voice_pauses(project / vfile[sg["id"]], sg["start_frame"], fps) if sg["id"] in vfile else None
        for c in _subtitle_cues({**sg, "end_frame": _subtitle_limit(segs, si)}, fps, max_chars, max_lines, round(min_sub_s * fps), pauses=pz):
            srt += [str(k), f"{_srt_time(c['start'], fps)} --> {_srt_time(c['end'], fps)}", *c["lines"], ""]
            k += 1
    (out / "subtitles.srt").write_text("\n".join(srt), encoding="utf-8")
    params = {"breath": breath, "breath_scene": breath_scene, "question_extra": question_extra, "tail": tail, "max_chars": max_chars, "max_lines": max_lines,
              "min_sub_s": min_sub_s}
    (out / "manifest.json").write_text(json.dumps({"hash": input_hash(project, params), "params": params},
                                                  ensure_ascii=False, indent=2), encoding="utf-8")
    return out / "timeline.yaml"
