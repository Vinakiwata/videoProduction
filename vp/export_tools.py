"""Thư mục sản phẩm `san_pham/` (chủ dự án chọn 29/11/2026): mỗi video đã qua cổng package được xuất thành
một file zip gói đăng + ảnh bìa + info.json; `san_pham/README.md` là mục lục mọi sản phẩm, mới nhất lên đầu."""
from __future__ import annotations

import json
import re
import shutil
import zipfile
from datetime import datetime, timedelta, timezone
from pathlib import Path

import yaml

from vp import review, stages
from vp.checks.files import load_yaml

ROOT = review.REPO_ROOT / "san_pham"
FILES = ["UPLOAD.md", "video.mp4", "thumbnail.jpg", "subtitles.vi.srt", "youtube.txt", "tiktok.txt", "reels.txt", "metadata.yaml"]
ZIP_TIME = (2026, 1, 1, 0, 0, 0)          # thời điểm cố định trong zip → cùng nội dung ra cùng byte
VN = timezone(timedelta(hours=7))


class ExportError(RuntimeError):
    pass


def _qc_score(project: Path) -> int | None:
    """Điểm bảng điểm FIN-C06 của lần duyệt QC tổng ĐẠT gần nhất."""
    for d in sorted((project / "reviews" / "final").glob("2*/"), reverse=True):
        try:
            if json.loads((d / "review.json").read_text(encoding="utf-8")).get("decision") != "DAT":
                continue
            j = yaml.safe_load((d / "judgments.yaml").read_text(encoding="utf-8")) or {}
        except (OSError, ValueError, yaml.YAMLError):
            continue
        m = re.search(r"(\d{1,3})/100", str((j.get("FIN-C06") or {}).get("evidence", "")))
        return int(m.group(1)) if m else None
    return None


def export(project: Path, check_gate: bool = True, out_root: Path | None = None) -> Path:
    from vp.checks import run_check
    from vp.final_tools import video_duration
    from vp.package_tools import sha256
    project = Path(project)
    if check_gate:
        g = review.gate(project, "package")
        if not g.ok:
            raise ExportError(f"Cổng 'package' chưa mở: {g.message}")
    pkg = project / "11_package"
    miss = [f for f in FILES if not (pkg / f).is_file()]
    if miss:
        raise ExportError("Gói thiếu " + ", ".join(miss) + " — chạy `python -m vp package build`.")
    cur = run_check("package_current", project, {})
    if cur.status != "pass":
        raise ExportError(f"Gói không khớp bản hiện tại — chạy `python -m vp package build` rồi duyệt lại: {cur.evidence}")

    langs = json.loads((pkg / "package_manifest.json").read_text(encoding="utf-8")).get("translations") or []
    files = FILES + [f"subtitles.{x}.srt" for x in langs]
    name = project.name
    root = Path(out_root or ROOT)
    d = root / name
    d.mkdir(parents=True, exist_ok=True)
    z = d / f"{name}_goi_dang.zip"
    tmp = d / f"{name}_goi_dang.tmp.zip"
    try:
        with zipfile.ZipFile(tmp, "w", zipfile.ZIP_DEFLATED) as zf:
            for f in files:
                zi = zipfile.ZipInfo(f"{name}/{f}", date_time=ZIP_TIME)
                zi.compress_type = zipfile.ZIP_STORED if f.endswith((".mp4", ".jpg")) else zipfile.ZIP_DEFLATED
                zi.external_attr = 0o644 << 16
                zf.writestr(zi, (pkg / f).read_bytes())
        with zipfile.ZipFile(tmp) as zf:
            if zf.testzip() is not None:
                raise ExportError("File zip vừa tạo bị hỏng")
        tmp.replace(z)
    finally:
        tmp.unlink(missing_ok=True)
    shutil.copyfile(pkg / "thumbnail.jpg", d / "thumbnail.jpg")

    zsha = sha256(z)
    old = {}
    if (d / "info.json").is_file():
        old = json.loads((d / "info.json").read_text(encoding="utf-8"))
    brief = load_yaml(project, "00_brief/brief.yaml") or {}
    dur, _ = video_duration(pkg / "video.mp4")
    ids = [s.code for s in stages.STAGES]
    info = {
        "project": name, "title": brief.get("title") or name, "duration_s": round(dur, 2),
        # chỉ đổi ngày xuất khi nội dung zip đổi
        "exported_at": old["exported_at"] if old.get("zip_sha256") == zsha else datetime.now(VN).isoformat(timespec="seconds"),
        "zip": z.name, "zip_bytes": z.stat().st_size, "zip_sha256": zsha,
        "master_sha256": sha256(pkg / "video.mp4"), "qc_score": _qc_score(project),
        "gates_open": sum(1 for s in ids if review.gate(project, s).ok), "gates_total": len(ids),
        "platforms": brief.get("platforms") or [],
    }
    (d / "info.json").write_text(json.dumps(info, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    write_index(root)
    return d


def write_index(root: Path | None = None) -> Path:
    root = Path(root or ROOT)
    items = []
    for f in sorted(root.glob("*/info.json")):
        try:
            items.append(json.loads(f.read_text(encoding="utf-8")))
        except (OSError, ValueError):
            continue
    items.sort(key=lambda i: i.get("exported_at", ""), reverse=True)
    lines = ["# Sản phẩm", "",
             "Mỗi video đã qua cổng `package` được xuất bằng `python -m vp xuat projects/<dự án>`.",
             "Giải nén file zip rồi mở `UPLOAD.md` để tải lên YouTube Shorts / TikTok / Reels.", "",
             f"Tổng cộng: **{len(items)}** video.", "",
             "| Ảnh bìa | Video | Thời lượng | Điểm QC | Cổng | Ngày xuất | Gói đăng |",
             "|---|---|---|---|---|---|---|"]
    for i in items:
        p = i["project"]
        qc = f"{i['qc_score']}/100" if i.get("qc_score") is not None else "—"
        mb = f"{i.get('zip_bytes', 0) / 1e6:.1f} MB".replace(".", ",")
        dur = f"{i['duration_s']:.1f}".replace(".", ",")
        lines.append(f"| <img src=\"{p}/thumbnail.jpg\" width=\"60\"> | **{i['title']}** (`{p}`) | {dur} giây | {qc} | "
                     f"{i.get('gates_open')}/{i.get('gates_total')} | {i.get('exported_at', '')[:10]} | [{i['zip']}]({p}/{i['zip']}) ({mb}) |")
    out = root / "README.md"
    root.mkdir(parents=True, exist_ok=True)
    out.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return out
