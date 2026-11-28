"""Mục kiểm tự động của Tool 09 — mix (checklist mix v3)."""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path

import yaml

from vp.checks import CheckResult, register

MAN = "09_mix/manifest.json"


def _manifest(project: Path) -> dict | None:
    p = project / MAN
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


def _no_manifest() -> CheckResult:
    return CheckResult("fail", f"Chưa có {MAN} — chạy `python -m vp mix build`.")


@register("mix_sfx_placed")
def sfx_placed(project: Path, params: dict) -> CheckResult:
    """Mọi SFX của timeline có trong bản mix đúng khung (lệch mẫu ≤ 1 khung), không thiếu, không thừa."""
    m = _manifest(project)
    if m is None:
        return _no_manifest()
    tl = yaml.safe_load((project / "05_timeline" / "timeline.yaml").read_text(encoding="utf-8")) or {}
    fps, sr = float(tl["fps"]), int(m.get("audio", {}).get("sample_rate", 48000))
    want = [(s["name"], int(s["frame"])) for s in tl.get("sfx") or []]
    have = [(s["name"], int(s["frame"])) for s in m.get("sfx") or []]
    missing = list((Counter(want) - Counter(have)).elements())     # đếm cả trùng lặp
    extra = list((Counter(have) - Counter(want)).elements())
    off = [s for s in m.get("sfx") or [] if abs(s["sample"] - s["frame"] / fps * sr) > sr / fps]
    if missing or extra or off:
        why = []
        if missing:
            why.append("thiếu " + ", ".join(f"'{n}' khung {f}" for n, f in missing))
        if extra:
            why.append("thừa " + ", ".join(f"'{n}' khung {f}" for n, f in extra))
        if off:
            why.append("lệch quá 1 khung: " + ", ".join(f"'{s['name']}'" for s in off))
        return CheckResult("fail", "SFX trong bản mix không khớp timeline: " + "; ".join(why) + ". Dựng lại mix.")
    return CheckResult("pass", f"{len(want)} SFX đặt đúng khung của timeline: " +
                       (", ".join(f"{n} @{f}" for n, f in want) or "không có SFX") + ".")


@register("mix_subtitles_match")
def subtitles_match(project: Path, params: dict) -> CheckResult:
    a, b = project / "09_mix" / "subtitles.srt", project / "05_timeline" / "subtitles.srt"
    if not a.is_file() or not b.is_file():
        return CheckResult("fail", "Thiếu " + ("09_mix/subtitles.srt" if not a.is_file() else "05_timeline/subtitles.srt"))
    if a.read_bytes() != b.read_bytes():
        return CheckResult("fail", "09_mix/subtitles.srt khác 05_timeline/subtitles.srt — dựng lại mix.")
    n = a.read_text(encoding="utf-8").count("-->")
    return CheckResult("pass", f"Phụ đề 09 trùng 05 ({n} dòng).")


@register("mix_from_current")
def from_current(project: Path, params: dict) -> CheckResult:
    from vp.mix_tools import resolve_ref, sha256
    m = _manifest(project)
    if m is None:
        return _no_manifest()
    bad = [rel for rel, key in (("08_render/video_silent.mp4", "video_sha256"), ("05_timeline/timeline.yaml", "timeline_sha256"))
           if not (project / rel).is_file() or sha256(project / rel) != m.get(key)]
    for rel, h in (m.get("inputs") or {}).items():            # từng file giọng + kho sfx.yaml thật sự đã dùng
        f = resolve_ref(project, rel)
        if not f.is_file() or sha256(f) != h:
            bad.append(f"{f.parent.name}/sfx.yaml" if f.name == "sfx.yaml" else rel)
    if not m.get("inputs"):
        bad.append("(manifest cũ chưa ghi hash file giọng/kho SFX)")
    if bad:
        return CheckResult("fail", "Bản mix dựng từ bản cũ của: " + ", ".join(bad) + ". Dựng lại mix.")
    return CheckResult("pass", "Bản mix dựng từ đúng video_silent.mp4 và timeline hiện tại.")


@register("mix_sfx_below_voice")
def sfx_below_voice(project: Path, params: dict) -> CheckResult:
    from vp import mix
    m = _manifest(project)
    if m is None:
        return _no_manifest()
    if not m.get("sfx"):
        return CheckResult("pass", "0 SFX — không có gì to hơn giọng.")
    margin = float(params.get("margin_lu", 3))
    voice = mix.read_mono(project / "09_mix" / "stems" / "voice.wav")
    fx = mix.read_mono(project / "09_mix" / "stems" / "sfx.wav")
    lv, ls = mix.integrated_lufs(voice), mix.max_short_term(fx)
    msg = f"SFX to nhất (cửa sổ 0,4 giây) {ls:.1f} LUFS, giọng {lv:.1f} LUFS — cần ≤ giọng − {margin:g} LU ({lv - margin:.1f})."
    return CheckResult("pass" if ls <= lv - margin else "fail", msg)
