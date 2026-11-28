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
    t = built / "11_package" / "youtube.txt"
    t.write_text(t.read_text(encoding="utf-8").replace(URLS[1], ""), encoding="utf-8")
    r = run_check("package_sources", built, {})
    assert r.status == "fail" and "SRC2" in r.evidence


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
