"""Mục kiểm tự động của Tool 11 — đóng gói xuất bản (checklist package v2)."""
from __future__ import annotations

import json
import re
from pathlib import Path

import numpy as np
import yaml
from PIL import Image

from vp.checks import CheckResult, register
from vp.checks.files import load_yaml

D = "11_package"
HINT = "chạy `python -m vp package build`"
FILES = ["metadata.yaml", "video.mp4", "subtitles.vi.srt", "thumbnail.jpg", "youtube.txt", "tiktok.txt", "reels.txt", "nguon_tham_khao.txt", "UPLOAD.md"]
NAMES = {"youtube": "YouTube", "tiktok": "TikTok", "reels": "Reels"}


def _meta(project: Path) -> dict | None:
    f = project / D / "metadata.yaml"
    return yaml.safe_load(f.read_text(encoding="utf-8")) if f.is_file() else None


def _yt(project: Path) -> tuple[str, str]:
    t = (project / D / "youtube.txt").read_text(encoding="utf-8")
    first, _, rest = t.partition("\n")
    title = first.removeprefix("TIÊU ĐỀ:").strip()
    desc = rest.split("MÔ TẢ:", 1)[1].strip() if "MÔ TẢ:" in rest else rest.strip()
    return title, desc


@register("package_files")
def files(project: Path, params: dict) -> CheckResult:
    miss = [f for f in FILES if not (project / D / f).is_file()]
    if miss:
        return CheckResult("fail", f"Gói thiếu: {', '.join(miss)} — {HINT}.")
    return CheckResult("pass", f"Gói đủ {len(FILES)} file: " + ", ".join(FILES) + ".")


@register("package_metadata")
def metadata(project: Path, params: dict) -> CheckResult:
    from vp.package_tools import PackageError, load_meta, todo_keys, validate_meta
    if not (project / D / "metadata.yaml").is_file():
        return CheckResult("fail", "Chưa có 11_package/metadata.yaml — chạy `python -m vp package init`.")
    try:
        m = load_meta(project)
    except PackageError as e:
        return CheckResult("fail", str(e))
    bad = validate_meta(m) + [f"{k} còn TODO/trống" for k in todo_keys(m)]
    if bad:
        return CheckResult("fail", "metadata.yaml chưa đúng: " + "; ".join(bad) + ".")
    return CheckResult("pass", f"metadata.yaml đủ khoá: dành cho trẻ em = {m['made_for_kids']}, khai báo AI = {m['ai_disclosure']}, "
                               f"quảng cáo = {m['paid_promotion']}; không còn TODO; hashtag Reels ≤ 5.")


@register("package_text_limits")
def text_limits(project: Path, params: dict) -> CheckResult:
    if not all((project / D / f"{k}.txt").is_file() for k in NAMES):
        return CheckResult("fail", f"Thiếu file chữ đăng — {HINT}.")
    title, desc = _yt(project)
    lim = {"youtube_title": int(params.get("youtube_title", 70)), "youtube_description": int(params.get("youtube_description", 5000)),
           "tiktok": int(params.get("tiktok", 2200)), "reels": int(params.get("reels", 2200))}
    got = {"youtube_title": len(title), "youtube_description": len(desc),
           "tiktok": len((project / D / "tiktok.txt").read_text(encoding="utf-8").strip()),
           "reels": len((project / D / "reels.txt").read_text(encoding="utf-8").strip())}
    label = {"youtube_title": "Tiêu đề YouTube", "youtube_description": "Mô tả YouTube", "tiktok": "Chú thích TikTok", "reels": "Chú thích Reels"}
    bad = [f"{label[k]} {got[k]} ký tự > {lim[k]}" for k in lim if got[k] > lim[k]]
    msg = ", ".join(f"{label[k]} {got[k]}/{lim[k]}" for k in lim)
    return CheckResult("fail" if bad else "pass", ("Vượt giới hạn: " + "; ".join(bad) + ". " if bad else "") + msg + " ký tự.")


@register("package_ai_label")
def ai_label(project: Path, params: dict) -> CheckResult:
    from vp.checks.design import ai_disclosure, norm_text
    ai, err = ai_disclosure(load_yaml(project, "00_brief/brief.yaml") or {})
    if err:
        return CheckResult("fail", err)
    if not ai:
        return CheckResult("pass", "Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng.")
    m = _meta(project)
    if m is None:
        return CheckResult("fail", "Chưa có 11_package/metadata.yaml.")
    want = norm_text(ai["text"])
    bad = [] if m.get("ai_disclosure") is True else ["metadata.yaml: ai_disclosure phải là true (bật khai báo AI khi tải lên)"]
    for k in NAMES:
        f = project / D / f"{k}.txt"
        if not f.is_file() or want not in norm_text(f.read_text(encoding="utf-8")):
            bad.append(f"{k}.txt thiếu dòng \"{want}\"")
    if bad:
        return CheckResult("fail", "Nhãn AI trong gói chưa đủ: " + "; ".join(bad) + ".")
    return CheckResult("pass", f"Cả 3 file chữ đăng có dòng \"{want}\"; metadata ai_disclosure: true (bật nhãn AI khi tải lên).")


@register("package_thumbnail")
def thumbnail(project: Path, params: dict) -> CheckResult:
    from vp import platforms as pf
    from vp.checks.render import psnr_luma
    t, master = project / D / "thumbnail.jpg", project / "10_final" / "video.mp4"
    if not t.is_file():
        return CheckResult("fail", f"Chưa có 11_package/thumbnail.jpg — {HINT}.")
    brief = load_yaml(project, "00_brief/brief.yaml") or {}
    cv = pf.canvas(brief) if brief.get("platforms") else {"width": (brief.get("format") or {}).get("width"),
                                                            "height": (brief.get("format") or {}).get("height")}
    with Image.open(t) as im:
        fmt, (w, h) = im.format, im.size
        rgb = np.asarray(im.convert("RGB"), dtype=np.float64)
    bad = []
    if fmt != "JPEG":
        bad.append(f"định dạng {fmt}, cần JPEG")
    if (w, h) != (cv["width"], cv["height"]):
        bad.append(f"cỡ {w}×{h}, cần {cv['width']}×{cv['height']} (dọc theo brief)")
    size = t.stat().st_size
    if size >= int(params.get("max_bytes", 2_000_000)):
        bad.append(f"{size / 1e6:.2f} MB ≥ 2 MB")
    if not bad and master.is_file():
        from vp.checks.render import _decode_frame
        ps = psnr_luma(rgb, _decode_frame(master, 0, w, h).astype(np.float64))
        if ps < float(params.get("min_psnr", 35)):
            bad.append(f"không giống khung 0 của master (PSNR độ sáng {ps:.1f} dB < {params.get('min_psnr', 35)})")
    if bad:
        return CheckResult("fail", "Ảnh bìa chưa đạt: " + "; ".join(bad) + ".")
    return CheckResult("pass", f"Ảnh bìa JPEG {w}×{h}, {size / 1e6:.2f} MB < 2 MB, giống khung 0 của master.")


@register("package_sources")
def sources(project: Path, params: dict) -> CheckResult:
    """Mô tả YouTube nêu tên nguồn, không chèn link (góp ý tối ưu 23/12/2026); nguon_tham_khao.txt đủ link."""
    f, n = project / D / "youtube.txt", project / D / "nguon_tham_khao.txt"
    if not f.is_file() or not n.is_file():
        return CheckResult("fail", f"Chưa có 11_package/youtube.txt hoặc nguon_tham_khao.txt — {HINT}.")
    src = (load_yaml(project, "01_script/script.yaml") or {}).get("sources") or []
    t, full = f.read_text(encoding="utf-8"), n.read_text(encoding="utf-8")
    if re.search(r"https?://|www\.", t):
        return CheckResult("fail", "youtube.txt còn link ra ngoài; mô tả Shorts chỉ ghi tên nguồn (link để ở nguon_tham_khao.txt).")
    miss = [s["id"] for s in src if s.get("url") and s["url"] not in full]
    if miss:
        return CheckResult("fail", "nguon_tham_khao.txt thiếu link nguồn: " + ", ".join(miss) + ".")
    orgs = list(dict.fromkeys(s["title"].split(" - ")[0].strip().rstrip(".") for s in src))
    lack = [o for o in orgs if o not in t]
    if lack:
        return CheckResult("fail", "youtube.txt thiếu tên nguồn: " + ", ".join(lack) + ".")
    return CheckResult("pass", f"youtube.txt nêu tên {len(orgs)} nguồn, không link; nguon_tham_khao.txt đủ {len(src)} link.")


@register("package_current")
def current(project: Path, params: dict) -> CheckResult:
    from vp.package_tools import sha256
    f = project / D / "package_manifest.json"
    if not f.is_file():
        return CheckResult("fail", f"Chưa có 11_package/package_manifest.json — {HINT}.")
    m = json.loads(f.read_text(encoding="utf-8"))
    bad = []
    for rel, key in (("10_final/video.mp4", "master_sha256"), ("10_final/subtitles.srt", "srt_sha256")):
        if not (project / rel).is_file() or sha256(project / rel) != m.get(key):
            bad.append(f"{rel} đã đổi")
    for name, h in (m.get("files") or {}).items():
        if not (project / D / name).is_file() or sha256(project / D / name) != h:
            bad.append(f"11_package/{name} khác lúc dựng")
    if bad:
        return CheckResult("fail", "Gói không khớp bản hiện tại: " + "; ".join(bad) + f" — {HINT} lại.")
    return CheckResult("pass", "Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng.")
