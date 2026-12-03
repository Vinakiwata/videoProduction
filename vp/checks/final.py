"""Mục kiểm tự động của Tool 10 — QC tổng (checklist final v3)."""
from __future__ import annotations

import json
from pathlib import Path

from vp.checks import CheckResult, register

QC = "10_final/qc"
HINT = "chạy `python -m vp final build`"


def _json(project: Path, rel: str) -> dict | None:
    p = project / rel
    return json.loads(p.read_text(encoding="utf-8")) if p.is_file() else None


@register("final_master_is_mix")
def master_is_mix(project: Path, params: dict) -> CheckResult:
    """Bản đăng đúng là bản đã duyệt mix: master và phụ đề trùng byte với 09_mix."""
    from vp.final_tools import sha256
    bad = []
    for name in ("video.mp4", "subtitles.srt"):
        a, b = project / "10_final" / name, project / "09_mix" / name
        if not a.is_file() or not b.is_file():
            bad.append(f"thiếu {'10_final' if not a.is_file() else '09_mix'}/{name}")
        elif sha256(a) != sha256(b):
            bad.append(f"10_final/{name} khác 09_mix/{name}")
    if bad:
        return CheckResult("fail", "Master không trùng bản mix đã duyệt: " + "; ".join(bad) + f" — {HINT}.")
    return CheckResult("pass", "Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix).")


@register("final_script_match")
def script_match(project: Path, params: dict) -> CheckResult:
    from vp.final_tools import script_diff
    if not (project / "10_final" / "subtitles.srt").is_file():
        return CheckResult("fail", f"Chưa có 10_final/subtitles.srt — {HINT}.")
    rows = script_diff(project, "10_final/subtitles.srt")
    lab = {"changed": "khác chữ", "missing": "thiếu", "extra": "thừa"}
    bad = [f"{r['segment']} {lab[r['status']]}: phụ đề \"{r['subtitles']}\" / kịch bản \"{r['script']}\"" for r in rows if r["status"] != "ok"]
    if bad:
        return CheckResult("fail", "Phụ đề master lệch kịch bản đã duyệt:\n" + "\n".join(f"- {b}" for b in bad))
    return CheckResult("pass", f"Phụ đề master khớp nguyên văn kịch bản ở cả {len(rows)} đoạn giọng, không câu thiếu/thừa.")


@register("final_no_dead_segment")
def no_dead_segment(project: Path, params: dict) -> CheckResult:
    act = _json(project, f"{QC}/activity.json")
    if act is None:
        return CheckResult("fail", f"Chưa có {QC}/activity.json — {HINT}.")
    mx = float(params.get("max_s", 8))
    dead = [(a, b) for a, b in act.get("dead_segments") or []]
    long_ = [(a, b) for a, b in dead if b - a > mx]
    top = max((b - a for a, b in dead), default=0.0)
    if long_:
        return CheckResult("fail", f"Đoạn > {mx:g} giây không thay đổi hình và không có lời mới: " +
                           ", ".join(f"{a:.1f}–{b:.1f} giây ({b - a:.1f})" for a, b in long_) + " — thêm chuyển động hoặc tách khung.")
    return CheckResult("pass", f"Không đoạn nào > {mx:g} giây vừa tĩnh vừa không có lời mới (dài nhất {top:.1f} giây, "
                               f"ngưỡng thay đổi {act.get('threshold')}).")


@register("final_qc_current")
def qc_current(project: Path, params: dict) -> CheckResult:
    from vp.final_tools import sha256
    m = _json(project, f"{QC}/qc_manifest.json")
    if m is None:
        return CheckResult("fail", f"Chưa có hồ sơ QC ({QC}/qc_manifest.json) — {HINT}.")
    master = project / "10_final" / "video.mp4"
    if not master.is_file() or sha256(master) != m.get("master_sha256"):
        return CheckResult("fail", f"Hồ sơ QC dựng từ master cũ — {HINT} lại.")
    missing = [f for f in ("contact.png", "mobile.png", "activity.png", "activity.json", "script_diff.md") if not (project / QC / f).is_file()]
    if missing:
        return CheckResult("fail", f"Hồ sơ QC thiếu {', '.join(missing)} — {HINT} lại.")
    return CheckResult("pass", "Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại.")
