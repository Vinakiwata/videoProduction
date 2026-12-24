"""Tool 11 — mục kiểm tự động của checklist package v2."""
import pytest
import yaml
from PIL import Image

from vp import package_tools as pk
from vp.checklist import load_checklist
from vp.checks import run_check
from test_package import LABEL, NEED, URLS, _fill, _w, pproj  # noqa: F401


@pytest.fixture
def built(pproj):
    pk.init(pproj)
    _fill(pproj)
    pk.build(pproj, check_gate=False)
    return pproj


@NEED
def test_files(built):
    assert run_check("package_files", built, {}).status == "pass"
    (built / "11_package" / "reels.txt").unlink()
    r = run_check("package_files", built, {})
    assert r.status == "fail" and "reels.txt" in r.evidence


@NEED
def test_metadata(built):
    assert run_check("package_metadata", built, {}).status == "pass"
    f = built / "11_package" / "metadata.yaml"
    f.write_text(f.read_text(encoding="utf-8").replace("made_for_kids: false", "made_for_kids: maybe"), encoding="utf-8")
    r = run_check("package_metadata", built, {})
    assert r.status == "fail" and "made_for_kids" in r.evidence


@NEED
def test_text_limits(built):
    p = {"youtube_title": 70, "youtube_description": 5000, "tiktok": 2200, "reels": 2200}
    assert run_check("package_text_limits", built, p).status == "pass"
    (built / "11_package" / "tiktok.txt").write_text("x" * 2300, encoding="utf-8")
    r = run_check("package_text_limits", built, p)
    assert r.status == "fail" and "TikTok" in r.evidence
    (built / "11_package" / "tiktok.txt").write_text("ok", encoding="utf-8")
    t = built / "11_package" / "youtube.txt"
    t.write_text(t.read_text(encoding="utf-8").replace("TIÊU ĐỀ: ", "TIÊU ĐỀ: " + "dài " * 20, 1), encoding="utf-8")
    r = run_check("package_text_limits", built, p)
    assert r.status == "fail" and "tiêu đề" in r.evidence.lower()


@NEED
def test_ai_label(built):
    assert run_check("package_ai_label", built, {}).status == "pass"
    t = built / "11_package" / "reels.txt"
    t.write_text(t.read_text(encoding="utf-8").replace(LABEL, ""), encoding="utf-8")
    r = run_check("package_ai_label", built, {})
    assert r.status == "fail" and "reels" in r.evidence


@NEED
def test_ai_label_switch_off_flag(built):
    f = built / "11_package" / "metadata.yaml"
    f.write_text(f.read_text(encoding="utf-8").replace("ai_disclosure: true", "ai_disclosure: false"), encoding="utf-8")
    r = run_check("package_ai_label", built, {})
    assert r.status == "fail" and "ai_disclosure" in r.evidence


def test_ai_label_not_required(pproj):
    _w(pproj, "00_brief/brief.yaml", {"title": "T", "audience": "a", "brand": {}})
    r = run_check("package_ai_label", pproj, {})
    assert r.status == "pass" and "không cần" in r.evidence


@NEED
def test_thumbnail(built):
    p = {"max_bytes": 2000000, "min_psnr": 35}
    r = run_check("package_thumbnail", built, p)
    assert r.status == "pass", r.evidence
    Image.new("RGB", (216, 384), "red").save(built / "11_package" / "thumbnail.jpg", "JPEG")
    r = run_check("package_thumbnail", built, p)
    assert r.status == "fail" and "khung 0" in r.evidence
    Image.new("RGB", (384, 216), "red").save(built / "11_package" / "thumbnail.jpg", "JPEG")
    assert "384×216" in run_check("package_thumbnail", built, p).evidence


@NEED
def test_sources(built):
    assert run_check("package_sources", built, {}).status == "pass"
    n = built / "11_package" / "nguon_tham_khao.txt"
    n.write_text(n.read_text(encoding="utf-8").replace(URLS[1], ""), encoding="utf-8")
    r = run_check("package_sources", built, {})
    assert r.status == "fail" and "SRC2" in r.evidence


@NEED
def test_sources_no_links_in_description(built):
    t = built / "11_package" / "youtube.txt"
    t.write_text(t.read_text(encoding="utf-8") + "\nhttps://example.com\n", encoding="utf-8")
    r = run_check("package_sources", built, {})
    assert r.status == "fail" and "link" in r.evidence


@NEED
def test_package_current(built):
    assert run_check("package_current", built, {}).status == "pass"
    m = built / "10_final" / "video.mp4"
    m.write_bytes(m.read_bytes() + b"\0")
    r = run_check("package_current", built, {})
    assert r.status == "fail" and "package build" in r.evidence


def test_checks_without_package(tmp_path):
    for c in ("package_files", "package_metadata", "package_text_limits", "package_thumbnail", "package_sources", "package_current"):
        assert run_check(c, tmp_path, {}).status == "fail", c


def test_package_checklist_v2():
    cl = load_checklist("package")
    assert cl["version"] == 2
    autos = [i["id"] for i in cl["items"] if i["method"] == "auto"]
    assert autos == [f"PKG-A0{i}" for i in range(1, 8)]
    ids = [i["id"] for i in cl["items"]]
    assert "PKG-C06" not in ids and {"PKG-C01", "PKG-C02", "PKG-C03", "PKG-C04", "PKG-C05", "PKG-C07"} <= set(ids)
    assert set(cl["artifacts"]) == {"11_package", "10_final/video.mp4", "01_script/script.yaml", "00_brief/brief.yaml"}
    assert "chapters" not in [i for i in cl["items"] if i["id"] == "PKG-C03"][0]["title"].lower()


# ---- Sửa theo review cuối nhánh Tool 11 (29/11/2026) ----
from test_package import _fill as _fill2  # noqa: E402


def _meta_edit(p, fn):
    f = p / "11_package" / "metadata.yaml"
    m = yaml.safe_load(f.read_text(encoding="utf-8"))
    fn(m)
    f.write_text(yaml.safe_dump(m, allow_unicode=True, sort_keys=False), encoding="utf-8")


@NEED
def test_upload_md_follows_metadata(pproj):
    """I1: UPLOAD.md theo đúng metadata (dành cho trẻ em, khai báo AI), không ghi cứng."""
    pk.init(pproj)
    _fill2(pproj)
    _meta_edit(pproj, lambda m: m.update(made_for_kids=True, made_for_kids_reason="Kênh thiếu nhi"))
    pk.build(pproj, check_gate=False)
    up = (pproj / "11_package" / "UPLOAD.md").read_text(encoding="utf-8")
    assert "Có, nội dung này dành cho trẻ em" in up and "Không, nội dung này không dành cho trẻ em" not in up


def test_title_newline_rejected(pproj):
    """I2: tiêu đề YouTube có xuống dòng → metadata sai (không lọt đếm ký tự)."""
    pk.init(pproj)
    _fill2(pproj)
    _meta_edit(pproj, lambda m: m["youtube"].update(title="Dòng một ngắn\n" + "x" * 120))
    with pytest.raises(pk.PackageError, match="youtube.title"):
        pk.build(pproj, check_gate=False)
    r = run_check("package_metadata", pproj, {})
    assert r.status == "fail" and "youtube.title" in r.evidence


@pytest.mark.parametrize("bad", [
    lambda m: m.update(youtube="abc"),
    lambda m: m["youtube"].update(title=2025),
    lambda m: m["tiktok"].update(hashtags="#khoahoc"),
])
def test_bad_metadata_shape_gives_package_error(pproj, bad):
    """I3: metadata sai kiểu → PackageError tiếng Việt, không traceback."""
    pk.init(pproj)
    _fill2(pproj)
    _meta_edit(pproj, bad)
    with pytest.raises(pk.PackageError):
        pk.build(pproj, check_gate=False)
    assert run_check("package_metadata", pproj, {}).status == "fail"


def test_invalid_yaml_gives_package_error(pproj):
    pk.init(pproj)
    (pproj / "11_package" / "metadata.yaml").write_text("youtube: [chưa đóng\n", encoding="utf-8")
    with pytest.raises(pk.PackageError, match="metadata.yaml"):
        pk.build(pproj, check_gate=False)


def test_ai_line_follows_voice_engine(pproj):
    """I4: dòng nhãn AI lấy tên công cụ từ voice_manifest; giọng người thu → không ghi nhãn TTS sai sự thật."""
    _w(pproj, "04_voice/voice_manifest.yaml", {"engine": "vieneu-v3turbo (Mac, theo câu)"})
    assert pk.ai_line(pproj) == f"{LABEL} (VieNeu-TTS)."
    _w(pproj, "04_voice/voice_manifest.yaml", {"engine": "recording"})
    assert pk.ai_line(pproj) is None


def test_reels_hashtag_cap(pproj):
    """I6: Instagram giới hạn 5 hashtag mỗi Reels (12/2025) — đếm cả hashtag trong chú thích."""
    pk.init(pproj)
    _fill2(pproj)
    _meta_edit(pproj, lambda m: m["reels"].update(caption="Hay lắm #a #b", hashtags=["#c", "#d", "#e", "#f"]))
    r = run_check("package_metadata", pproj, {})
    assert r.status == "fail" and "Reels" in r.evidence and "6" in r.evidence
