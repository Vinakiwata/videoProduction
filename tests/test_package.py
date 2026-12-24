"""Tool 11 — đóng gói xuất bản: metadata, chữ đăng 3 nền tảng, ảnh bìa dọc, UPLOAD.md."""
import shutil
import subprocess

import numpy as np
import pytest
import yaml
from PIL import Image

from vp import package_tools as pk

NEED = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="cần ffmpeg")
LABEL = "Giọng đọc tạo bằng AI"
SRT = "1\n00:00:00,500 --> 00:00:02,000\nXin chào.\n"
URLS = ["https://www.usgs.gov/faqs/why-ocean-salty", "https://oceanservice.noaa.gov/facts/riversnotsalty.html"]


def _w(p, rel, data):
    f = p / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(data if isinstance(data, str) else yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


@pytest.fixture
def pproj(tmp_path):
    p = tmp_path / "projects" / "k"
    _w(p, "00_brief/brief.yaml", {"title": "Vì sao nước biển lại mặn?", "audience": "Học sinh trung học và người lớn tò mò",
                                  "is_advertising": False, "format": {"width": 216, "height": 384, "fps": 30},
                                  "brand": {"ai_disclosure": {"text": LABEL, "font_px": 30, "where": "bottom_edge"}}})
    _w(p, "01_script/script.yaml", {"sources": [{"id": "SRC1", "title": "USGS - Why is the ocean salty?", "url": URLS[0]},
                                                {"id": "SRC2", "title": "NOAA - Why is the ocean salty?", "url": URLS[1]}],
                                    "scenes": []})
    _w(p, "04_voice/voice_manifest.yaml", {"engine": "vieneu-v3turbo (Mac, theo câu)"})
    (p / "10_final").mkdir(parents=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=216x384:rate=30:duration=2",
                    "-f", "lavfi", "-i", "sine=duration=2", "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac",
                    str(p / "10_final" / "video.mp4")], check=True)
    _w(p, "10_final/subtitles.srt", SRT)
    (p / "08_render").mkdir(parents=True)
    from vp.checks.render import _decode_frame          # như dây chuyền thật: ảnh bìa = khung 0 (BT.709)
    Image.fromarray(_decode_frame(p / "10_final" / "video.mp4", 0, 216, 384)).save(p / "08_render" / "thumbnail.png")
    return p


def _fill(p):
    f = p / "11_package" / "metadata.yaml"
    m = yaml.safe_load(f.read_text(encoding="utf-8"))
    m["youtube"].update(title="Vì sao nước biển mặn mà sông thì ngọt? 🌊", description="Mưa, đá và hàng triệu năm.",
                        hashtags=["#shorts", "#khoahoc", "#biển"])
    m["tiktok"].update(caption="Sông ngọt mà biển lại mặn? Xem để biết!", hashtags=["#khoahoc", "#hoctiktok"])
    m["reels"].update(caption="Sông ngọt mà biển lại mặn?", hashtags=["#khoahoc"])
    f.write_text(yaml.safe_dump(m, allow_unicode=True, sort_keys=False), encoding="utf-8")


def test_init_draft_has_todo_and_defaults(pproj):
    f = pk.init(pproj)
    m = yaml.safe_load(f.read_text(encoding="utf-8"))
    assert m["made_for_kids"] is False and "Học sinh trung học" in m["made_for_kids_reason"]
    assert m["ai_disclosure"] is True and m["paid_promotion"] is False and m["language"] == "vi"
    assert m["youtube"]["title"] == "TODO" and m["youtube"]["category"] == "Science & Technology"
    f.write_text(f.read_text(encoding="utf-8").replace("TODO", "đã viết", 1), encoding="utf-8")
    pk.init(pproj)                                                      # không ghi đè bản đã sửa
    assert "đã viết" in f.read_text(encoding="utf-8")


def test_build_rejects_todo(pproj):
    pk.init(pproj)
    with pytest.raises(pk.PackageError, match="youtube.title"):
        pk.build(pproj, check_gate=False)


@NEED
def test_build_outputs(pproj):
    pk.init(pproj)
    _fill(pproj)
    out = pk.build(pproj, check_gate=False)
    d = pproj / "11_package"
    assert out == d
    for f in ("video.mp4", "subtitles.vi.srt", "thumbnail.jpg", "youtube.txt", "tiktok.txt", "reels.txt", "UPLOAD.md",
              "package_manifest.json", "metadata.yaml"):
        assert (d / f).is_file(), f
    assert (d / "video.mp4").read_bytes() == (pproj / "10_final" / "video.mp4").read_bytes()
    assert (d / "subtitles.vi.srt").read_bytes() == (pproj / "10_final" / "subtitles.srt").read_bytes()
    yt = (d / "youtube.txt").read_text(encoding="utf-8")
    assert yt.startswith("TIÊU ĐỀ: Vì sao nước biển mặn mà sông thì ngọt?")
    assert f"{LABEL} (VieNeu-TTS)." in yt and "http" not in yt and "Nguồn tham khảo: USGS, NOAA." in yt
    full = (d / "nguon_tham_khao.txt").read_text(encoding="utf-8")
    assert all(u in full for u in URLS) and "Be Vietnam Pro" in full
    assert yt.rstrip().endswith("#shorts #khoahoc #biển")
    for k in ("tiktok", "reels"):
        t = (d / f"{k}.txt").read_text(encoding="utf-8")
        assert LABEL in t and "USGS" in t
    with Image.open(d / "thumbnail.jpg") as im:
        assert im.format == "JPEG" and im.size == (216, 384)
    up = (d / "UPLOAD.md").read_text(encoding="utf-8")
    assert "YouTube" in up and "TikTok" in up and "Reels" in up and "AI" in up


@NEED
def test_thumbnail_under_2mb(pproj):
    big = np.random.default_rng(1).integers(0, 255, (1920, 1080, 3), dtype=np.uint8)
    Image.fromarray(big).save(pproj / "08_render" / "thumbnail.png")
    assert (pproj / "08_render" / "thumbnail.png").stat().st_size > 2_000_000
    p = pk.export_thumbnail(pproj / "08_render" / "thumbnail.png", pproj / "t.jpg")
    assert p.stat().st_size < 2_000_000


def test_gate_required(pproj):
    pk.init(pproj)
    _fill(pproj)
    with pytest.raises(pk.PackageError, match="final"):
        pk.build(pproj, check_gate=True)


def test_short_sources_deduplicated(pproj):
    """Hai nguồn cùng tổ chức chỉ ghi tên một lần trong chú thích TikTok/Reels."""
    _w(pproj, "01_script/script.yaml", {"sources": [{"id": "A", "title": "NOAA - x", "url": "u1"}, {"id": "B", "title": "USGS - y", "url": "u2"},
                                                    {"id": "C", "title": "NOAA - z", "url": "u3"}], "scenes": []})
    pk.init(pproj)
    _fill(pproj)
    import yaml as _y
    t = pk.texts(pproj, _y.safe_load((pproj / "11_package" / "metadata.yaml").read_text(encoding="utf-8")))
    assert "Nguồn: NOAA, USGS." in t["tiktok"]


def test_youtube_description_short_without_links(pproj):
    """Góp ý 23/12/2026: mô tả Shorts không chèn link ra ngoài; chỉ nêu tên nguồn. Link đầy đủ ở nguon_tham_khao.txt."""
    pk.init(pproj)
    _fill(pproj)
    m = yaml.safe_load((pproj / "11_package" / "metadata.yaml").read_text(encoding="utf-8"))
    t = pk.texts(pproj, m)
    assert "http" not in t["youtube"] and "Nguồn tham khảo: USGS, NOAA." in t["youtube"]
    assert "Font Be Vietnam Pro" not in t["youtube"]
    assert all(u in t["nguon_tham_khao"] for u in URLS) and "Font Be Vietnam Pro" in t["nguon_tham_khao"]


def test_pinned_comment(pproj):
    """Câu hỏi để ghim bình luận (tuỳ chọn) nằm cuối youtube.txt, tách khỏi phần mô tả."""
    pk.init(pproj)
    _fill(pproj)
    m = yaml.safe_load((pproj / "11_package" / "metadata.yaml").read_text(encoding="utf-8"))
    assert "BÌNH LUẬN GHIM" not in pk.texts(pproj, m)["youtube"]
    m["youtube"]["pinned_comment"] = "Nhà bạn chỗ nào Wi-Fi yếu nhất?"
    y = pk.texts(pproj, m)["youtube"]
    assert y.index("BÌNH LUẬN GHIM") > y.index("#shorts") and "Nhà bạn chỗ nào Wi-Fi yếu nhất?" in y


def test_init_default_hashtags(pproj):
    """Bộ hashtag cố định của kênh; người viết thêm 1 hashtag ngách."""
    m = yaml.safe_load(pk.init(pproj).read_text(encoding="utf-8"))
    assert m["youtube"]["hashtags"] == ["#shorts", "#khoahoc", "#suthatthuvi"]
    assert m["tiktok"]["hashtags"] == ["#khoahoc", "#suthatthuvi"] and m["reels"]["hashtags"] == ["#khoahoc", "#suthatthuvi"]


SRT_EN = "1\n00:00:00,500 --> 00:00:02,000\nHello.\n"


@NEED
def test_build_includes_translated_subtitles(pproj):
    """Phụ đề dịch đặt tay ở 11_package/subtitles.<lang>.srt: cùng mốc thời gian bản tiếng Việt → vào gói."""
    pk.init(pproj)
    _fill(pproj)
    _w(pproj, "11_package/subtitles.en.srt", SRT_EN)
    pk.build(pproj, check_gate=False)
    d = pproj / "11_package"
    import json as _j
    m = _j.loads((d / "package_manifest.json").read_text(encoding="utf-8"))
    assert "subtitles.en.srt" in m["files"] and m["translations"] == ["en"]
    assert (d / "subtitles.en.srt").read_text(encoding="utf-8") == SRT_EN
    up = (d / "UPLOAD.md").read_text(encoding="utf-8")
    assert "subtitles.en.srt" in up and "Tiếng Anh" in up


@NEED
def test_build_rejects_translation_timing_mismatch(pproj):
    pk.init(pproj)
    _fill(pproj)
    _w(pproj, "11_package/subtitles.en.srt", "1\n00:00:00,500 --> 00:00:02,100\nHello.\n")
    with pytest.raises(pk.PackageError, match="subtitles.en.srt"):
        pk.build(pproj, check_gate=False)


@NEED
def test_build_rejects_translation_missing_cue(pproj):
    _w(pproj, "10_final/subtitles.srt", SRT + "\n2\n00:00:02,000 --> 00:00:03,000\nTạm biệt.\n")
    pk.init(pproj)
    _fill(pproj)
    _w(pproj, "11_package/subtitles.en.srt", SRT_EN)
    with pytest.raises(pk.PackageError, match="2 cue"):
        pk.build(pproj, check_gate=False)
