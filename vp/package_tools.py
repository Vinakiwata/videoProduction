"""Tool 11 — Đóng gói xuất bản: gom video, phụ đề, ảnh bìa dọc, chữ đăng cho YouTube Shorts / TikTok / Reels
và hướng dẫn tải lên. Chữ đăng do người viết trong metadata.yaml; tool nối nhãn AI, nguồn, ghi công và kiểm giới hạn.
Thiết kế: docs/superpowers/specs/2026-11-29-tool-dong-goi-design.md"""
from __future__ import annotations

import hashlib
import io
import re
import json
import shutil
from pathlib import Path

import yaml
from PIL import Image

from vp import review
from vp.checks.files import load_yaml

DIR = "11_package"
MAX_THUMB = 2_000_000
CREDITS = "Font Be Vietnam Pro (SIL Open Font License). Tiếng động và hình minh hoạ tự tạo."
PLATFORMS = ("youtube", "tiktok", "reels")
# Bộ hashtag cố định của kênh (góp ý tối ưu 23/12/2026): người viết thêm 1 hashtag ngách của video.
TAGS = ("#khoahoc", "#suthatthuvi")
TAGS_YT = ("#shorts",) + TAGS
REQUIRED = {"youtube": ("title", "description"), "tiktok": ("caption",), "reels": ("caption",)}


class PackageError(RuntimeError):
    pass


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for b in iter(lambda: f.read(1 << 20), b""):
            h.update(b)
    return h.hexdigest()


def _brief(project: Path) -> dict:
    return load_yaml(project, "00_brief/brief.yaml") or {}


def init(project: Path) -> Path:
    """Tạo 11_package/metadata.yaml nháp (điền sẵn từ brief; chỗ cần viết là TODO). Không ghi đè bản đã có."""
    project = Path(project)
    f = project / DIR / "metadata.yaml"
    if f.is_file():
        return f
    b = _brief(project)
    aud = b.get("audience") or ""
    meta = {
        "language": "vi",
        "made_for_kids": False,
        "made_for_kids_reason": f"Khán giả theo brief: {aud} — không nhắm trẻ dưới 13 tuổi.",
        "ai_disclosure": bool((b.get("brand") or {}).get("ai_disclosure")),
        "paid_promotion": bool(b.get("is_advertising", False)),
        "youtube": {"title": "TODO", "description": "TODO", "hashtags": list(TAGS_YT), "category": "Science & Technology"},
        "tiktok": {"caption": "TODO", "hashtags": list(TAGS)},
        "reels": {"caption": "TODO", "hashtags": list(TAGS)},
    }
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("# Chữ đăng cho từng nền tảng — viết thay các TODO. Tool tự nối nhãn AI, nguồn, ghi công khi `package build`.\n"
                 + yaml.safe_dump(meta, allow_unicode=True, sort_keys=False), encoding="utf-8")
    return f


def load_meta(project: Path) -> dict:
    f = Path(project) / DIR / "metadata.yaml"
    try:
        m = yaml.safe_load(f.read_text(encoding="utf-8"))
    except yaml.YAMLError as e:
        raise PackageError(f"metadata.yaml không đọc được (YAML sai): {str(e).splitlines()[0]}") from e
    if not isinstance(m, dict):
        raise PackageError("metadata.yaml phải là một bảng khoá: giá trị")
    return m


def validate_meta(meta: dict) -> list[str]:
    """Lỗi khung metadata (kiểu dữ liệu, xuống dòng trong tiêu đề, hashtag, giới hạn 5 hashtag của Reels)."""
    bad = [f"{k} phải là true/false" for k in ("made_for_kids", "ai_disclosure", "paid_promotion") if not isinstance(meta.get(k), bool)]
    if isinstance(meta.get("made_for_kids"), bool) and not str(meta.get("made_for_kids_reason") or "").strip():
        bad.append("thiếu made_for_kids_reason")
    for k in PLATFORMS:
        d = meta.get(k)
        if not isinstance(d, dict):
            bad.append(f"{k} phải là bảng khoá (title/description/caption, hashtags)")
            continue
        for f in REQUIRED[k]:
            if not isinstance(d.get(f), str):
                bad.append(f"{k}.{f} phải là chữ")
        tags = d.get("hashtags", [])
        if not isinstance(tags, list):
            bad.append(f"{k}.hashtags phải là danh sách")
        elif any(not re.fullmatch(r"#[^\s#,;]+", str(t)) for t in tags):
            bad.append(f"{k}.hashtags phải dạng #tu_khoa (một dấu #, không dấu cách/phẩy)")
    yt = meta.get("youtube")
    if isinstance(yt, dict) and isinstance(yt.get("title"), str) and "\n" in yt["title"].strip():
        bad.append("youtube.title phải nằm trên một dòng")
    rl = meta.get("reels")
    if isinstance(rl, dict) and isinstance(rl.get("hashtags", []), list):
        n = len(rl.get("hashtags") or []) + len(re.findall(r"#\w", str(rl.get("caption") or "")))
        if n > 5:
            bad.append(f"Reels có {n} hashtag > 5 (Instagram giới hạn 5 hashtag mỗi Reels từ 12/2025)")
    return bad


def todo_keys(meta: dict) -> list[str]:
    out = []
    for k in PLATFORMS:
        for f in REQUIRED[k]:
            d = meta.get(k) if isinstance(meta.get(k), dict) else {}
            v = d.get(f)
            if not v or "TODO" in str(v).upper():
                out.append(f"{k}.{f}")
    return out


def ai_line(project: Path) -> str | None:
    """Dòng nhãn AI cho chữ đăng. Tên công cụ lấy từ 04_voice/voice_manifest.yaml; giọng người thu (recording)
    thì không có giọng AI → không ghi nhãn giọng AI (tránh ghi sai sự thật)."""
    from vp.checks.design import ai_disclosure
    ai, _ = ai_disclosure(_brief(project))
    if not ai:
        return None
    engine = str((load_yaml(project, "04_voice/voice_manifest.yaml") or {}).get("engine") or "").lower()
    if engine.startswith("recording"):
        return None
    tool = " (VieNeu-TTS)" if "vieneu" in engine else ""
    return f"{ai['text']}{tool}."


def texts(project: Path, meta: dict) -> dict[str, str]:
    """Chữ dán thẳng khi tải lên: phần người viết + nhãn AI + tên nguồn (không link) + hashtag.
    Góp ý tối ưu 23/12/2026: mô tả Shorts ngắn, không chèn link ra ngoài nền tảng; link đầy đủ và ghi công
    nằm ở nguon_tham_khao.txt (không đăng, để đối chiếu khi cần)."""
    script = load_yaml(project, "01_script/script.yaml") or {}
    src = script.get("sources") or []
    ai = ai_line(project)
    yt, tk, rl = meta["youtube"], meta["tiktok"], meta["reels"]
    tags = lambda d: " ".join(d.get("hashtags") or [])
    orgs = list(dict.fromkeys(s["title"].split(" - ")[0].strip().rstrip(".") for s in src))      # mỗi tổ chức một lần

    yt_body = [yt["description"].strip()]
    if ai:
        yt_body += ["", ai]
    if orgs:
        yt_body += ["", "Nguồn tham khảo: " + ", ".join(orgs) + "."]
    if tags(yt):
        yt_body += ["", tags(yt)]
    out = {"youtube": f"TIÊU ĐỀ: {yt['title'].strip()}\n\nMÔ TẢ:\n" + "\n".join(yt_body).strip() + "\n"}
    pin = str(yt.get("pinned_comment") or "").strip()
    if pin:
        out["youtube"] += f"\nBÌNH LUẬN GHIM (đăng xong, tự bình luận câu này rồi ghim lên đầu):\n{pin}\n"

    short_src = "Nguồn: " + ", ".join(orgs) + "." if orgs else ""
    for k, d in (("tiktok", tk), ("reels", rl)):
        body = [d["caption"].strip(), ""]
        if ai:
            body.append(ai)
        if short_src:
            body.append(short_src)
        if tags(d):
            body += ["", tags(d)]
        out[k] = "\n".join(body).strip() + "\n"
    out["nguon_tham_khao"] = ("Nguồn tham khảo đầy đủ (không đăng; để đối chiếu hoặc trả lời bình luận):\n"
                              + "\n".join(f"- {s['title']}: {s['url']}" for s in src) + f"\n\n{CREDITS}\n")
    return out


def export_thumbnail(src: Path, dst: Path) -> Path:
    """Ảnh bìa dọc JPEG < 2 MB: chất lượng 95 rồi giảm dần."""
    with Image.open(src) as im:
        rgb = im.convert("RGB")
        for q in (95, 92, 88, 84, 80, 75, 70, 60, 50):
            buf = io.BytesIO()
            rgb.save(buf, "JPEG", quality=q, optimize=True, progressive=True)
            if buf.tell() < MAX_THUMB:
                dst.write_bytes(buf.getvalue())
                return dst
    raise PackageError(f"Không nén được ảnh bìa dưới 2 MB ({src.name})")


UPLOAD = """# Hướng dẫn tải lên — {title}

Gói này dựng từ master đã qua QC tổng. Chữ dán thẳng nằm trong youtube.txt, tiktok.txt, reels.txt.
nguon_tham_khao.txt có link nguồn đầy đủ: không đăng, dùng để đối chiếu hoặc trả lời khi có người hỏi nguồn.

## YouTube Shorts (YouTube Studio trên máy tính)
1. Tải video.mp4 lên (dọc 9:16, {dur} giây → tự nhận là Shorts).
2. Tiêu đề và mô tả: dán từ youtube.txt (dòng TIÊU ĐỀ và phần MÔ TẢ).
3. Thumbnail: tải thumbnail.jpg (cần tài khoản đã xác minh; nếu chưa có quyền, chọn khung đầu video — đã là ảnh bìa).
4. Đối tượng: "{kids_choice}" — {kids}
5. Chi tiết khác → Thuộc tính → "AI use"/"Nội dung thay đổi hoặc tổng hợp": {ai_choice}.
6. Quảng cáo trả phí: {paid}.
7. Phụ đề: Phụ đề → Thêm ngôn ngữ {lang} → Tải tệp lên → subtitles.vi.srt (có thời gian).{extra_subs}
8. Danh mục: {cat}. Ngôn ngữ video: {lang}.
9. Đăng xong: nếu youtube.txt có mục BÌNH LUẬN GHIM, tự bình luận câu đó dưới video rồi bấm ⋮ → Ghim.

## TikTok
1. Tải video.mp4 lên, dán chú thích từ tiktok.txt.
2. Ảnh bìa: chọn khung đầu video (ảnh bìa có sẵn trong 1 giây đầu).
3. Cài đặt khác → "Nội dung do AI tạo" (AI-generated content): {ai_toggle}.
4. Phụ đề: bật phụ đề tự động hoặc chỉnh lại theo subtitles.vi.srt.

## Instagram Reels
1. Tải video.mp4 lên, dán chú thích từ reels.txt.
2. Ảnh bìa: chọn khung đầu video hoặc tải thumbnail.jpg.
3. Cài đặt nâng cao → nhãn AI ("AI info"): {ai_toggle}.
4. Phụ đề: bật phụ đề tự động.

## Trước khi bấm Đăng
- Xem lại video trên điện thoại một lần.
{ai_final}
"""


LANG_NAMES = {"en": "Tiếng Anh", "vi": "Tiếng Việt", "zh": "Tiếng Trung", "ja": "Tiếng Nhật", "ko": "Tiếng Hàn",
              "fr": "Tiếng Pháp", "es": "Tiếng Tây Ban Nha"}


def _srt_cues(text: str) -> list[tuple[str, str]]:
    """(dòng thời gian, chữ) của từng cue trong một file .srt."""
    out = []
    for block in text.replace("\r\n", "\n").strip().split("\n\n"):
        lines = block.strip().split("\n")
        if len(lines) >= 2 and "-->" in lines[1]:
            out.append((lines[1].strip(), "\n".join(lines[2:]).strip()))
    return out


def translations(project: Path) -> list[str]:
    """Phụ đề dịch đặt tay ở 11_package/subtitles.<lang>.srt (lang ≠ vi): phải trùng từng mốc thời gian với bản
    tiếng Việt của master, không cue nào trống. Trả về danh sách mã ngôn ngữ (sắp xếp)."""
    out = Path(project) / DIR
    vi = _srt_cues((Path(project) / "10_final" / "subtitles.srt").read_text(encoding="utf-8"))
    langs = []
    for f in sorted(out.glob("subtitles.*.srt")):
        lang = f.name[len("subtitles."):-len(".srt")]
        if lang == "vi":
            continue
        cues = _srt_cues(f.read_text(encoding="utf-8"))
        if len(cues) != len(vi):
            raise PackageError(f"{f.name} có {len(cues)} cue, bản tiếng Việt có {len(vi)} cue — dịch đủ từng cue.")
        bad = [i + 1 for i, ((t, x), (tv, _)) in enumerate(zip(cues, vi)) if t != tv or not x]
        if bad:
            raise PackageError(f"{f.name}: cue {', '.join(map(str, bad[:5]))} lệch mốc thời gian hoặc trống so với bản tiếng Việt.")
        langs.append(lang)
    return langs


def build(project: Path, check_gate: bool = True) -> Path:
    project = Path(project)
    if check_gate:
        g = review.gate(project, "final")
        if not g.ok:
            raise PackageError(f"Cổng 'final' chưa mở: {g.message}")
    out = project / DIR
    meta_f = out / "metadata.yaml"
    if not meta_f.is_file():
        raise PackageError("Chưa có 11_package/metadata.yaml — chạy `python -m vp package init` rồi viết chữ đăng.")
    meta = load_meta(project)
    bad = validate_meta(meta)
    if bad:
        raise PackageError("metadata.yaml chưa đúng: " + "; ".join(bad))
    todo = todo_keys(meta)
    if todo:
        raise PackageError("metadata.yaml còn chỗ chưa viết: " + ", ".join(todo))
    master, srt, thumb = project / "10_final" / "video.mp4", project / "10_final" / "subtitles.srt", project / "08_render" / "thumbnail.png"
    for f in (master, srt, thumb):
        if not f.is_file():
            raise PackageError(f"Thiếu {f.relative_to(project)}")
    (out / "package_manifest.json").unlink(missing_ok=True)       # dựng hỏng giữa chừng → PKG-A07 trượt
    shutil.copyfile(master, out / "video.mp4")
    shutil.copyfile(srt, out / "subtitles.vi.srt")
    langs = translations(project)
    export_thumbnail(thumb, out / "thumbnail.jpg")
    t = texts(project, meta)
    for k, v in t.items():
        (out / f"{k}.txt").write_text(v, encoding="utf-8")
    from vp.final_tools import video_duration
    dur, _ = video_duration(out / "video.mp4")
    ai = ai_line(project)
    on = bool(meta.get("ai_disclosure"))
    law = " (giọng đọc do AI tạo — Luật Trí tuệ nhân tạo 134/2025/QH15)" if ai else ""
    (out / "UPLOAD.md").write_text(UPLOAD.format(
        title=meta["youtube"]["title"].strip(), dur=f"{dur:.1f}".replace(".", ","),
        kids_choice="Có, nội dung này dành cho trẻ em" if meta["made_for_kids"] else "Không, nội dung này không dành cho trẻ em",
        kids=meta.get("made_for_kids_reason", ""),
        paid="Có — đánh dấu 'Có quảng cáo trả phí'" if meta.get("paid_promotion") else "Không",
        ai_choice=("chọn **Có**" + law) if on else "chọn Không",
        ai_toggle=("**bật**" + law) if on else "để tắt",
        ai_final=(f'- Kiểm tra nhãn AI đã bật trên cả 3 nền tảng và dòng "{ai}" có trong phần chữ.' if on and ai
                  else "- Kiểm tra lựa chọn nhãn AI đúng như trên."),
        cat={"Education": "Giáo dục", "Science & Technology": "Khoa học và công nghệ (Science & Technology)"}.get(meta["youtube"].get("category"), meta["youtube"].get("category") or "Giáo dục"),
        lang=LANG_NAMES.get(meta.get("language") or "vi", meta.get("language")),
        extra_subs="".join(f"\n   Thêm ngôn ngữ {LANG_NAMES.get(x, x)} → Tải tệp lên → subtitles.{x}.srt." for x in langs)),
        encoding="utf-8")
    files = ["video.mp4", "subtitles.vi.srt", "thumbnail.jpg", "youtube.txt", "tiktok.txt", "reels.txt", "nguon_tham_khao.txt", "UPLOAD.md", "metadata.yaml"]
    files += [f"subtitles.{x}.srt" for x in langs]
    (out / "package_manifest.json").write_text(json.dumps({
        "master_sha256": sha256(master), "srt_sha256": sha256(srt), "thumbnail_src_sha256": sha256(thumb),
        "translations": langs, "files": {f: sha256(out / f) for f in files},
    }, ensure_ascii=False, indent=1), encoding="utf-8")
    return out


def lint(project: Path, checklist_dir: Path | None = None):
    from vp.checklist import load_checklist
    from vp.checks import run_check
    cl = load_checklist("package", checklist_dir)
    return [(it, run_check(it["check"], Path(project), it.get("params"))) for it in cl["items"] if it["method"] == "auto"]
