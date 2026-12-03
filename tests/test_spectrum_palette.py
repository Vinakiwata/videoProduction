"""Bảng màu quang phổ (chủ dự án duyệt 29/11/2026): 7 màu cầu vồng chỉ cho hình minh hoạ ánh sáng (asset spectrum: true)."""
import pytest
import yaml

from vp.channel import load_channel
from vp.checklist import load_checklist
from vp.checks import run_check

SPEC = ["#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#3949AB", "#8E24AA"]
P = {"path": "02_design/storyboard.yaml", "brief": "00_brief/brief.yaml"}


def _w(p, rel, data):
    f = p / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(yaml.safe_dump(data, allow_unicode=True, sort_keys=False), encoding="utf-8")


@pytest.fixture
def sp(tmp_path):
    p = tmp_path / "pr"
    _w(p, "00_brief/brief.yaml", {"brand": {"colors": ["#0078E0", "#FFFFFF", "#0B3D91"], "scene_colors": ["#4A98D6"],
                                            "spectrum_colors": SPEC}})
    _w(p, "02_design/storyboard.yaml", {
        "palette": ["#0078E0", "#FFFFFF", "#0B3D91"], "scene_palette": ["#4A98D6"], "spectrum_palette": SPEC,
        "assets": [{"id": "A-LANG-KINH", "kind": "diagram", "spectrum": True, "description": "Lăng kính tách dải bảy màu",
                    "colors": ["#FFFFFF"] + SPEC}],
        "shots": [{"id": "S01-01-a", "background": "#0B3D91", "elements": []}]})
    return p


def _edit(p, fn):
    f = p / "02_design" / "storyboard.yaml"
    sb = yaml.safe_load(f.read_text(encoding="utf-8"))
    fn(sb)
    f.write_text(yaml.safe_dump(sb, allow_unicode=True, sort_keys=False), encoding="utf-8")


def test_spectrum_asset_may_use_spectrum_colors(sp):
    r = run_check("storyboard_palette", sp, P)
    assert r.status == "pass", r.evidence


def test_non_spectrum_asset_cannot(sp):
    _edit(sp, lambda sb: sb["assets"][0].pop("spectrum"))
    r = run_check("storyboard_palette", sp, P)
    assert r.status == "fail" and "#E53935" in r.evidence


def test_text_and_background_never_use_spectrum(sp):
    _edit(sp, lambda sb: sb["shots"][0].update(background="#8E24AA"))
    assert run_check("storyboard_palette", sp, P).status == "fail"


def test_spectrum_palette_must_come_from_brief(sp):
    _edit(sp, lambda sb: sb["spectrum_palette"].append("#FF00FF"))
    r = run_check("storyboard_palette", sp, P)
    assert r.status == "fail" and "#FF00FF" in r.evidence


def test_channel_and_checklist():
    assert load_channel("khi-kham-pha")["brand"]["spectrum_colors"] == SPEC
    it = [i for i in load_checklist("design")["items"] if i["id"] == "DSN-A06"][0]
    assert "quang phổ" in it["notes"] and "29/11/2026" in it["notes"]


# ---------- ANI-A03: hình SVG của asset quang phổ ----------
AP = {"path": "06_animation/assets.yaml", "storyboard": "02_design/storyboard.yaml", "brief": "00_brief/brief.yaml",
      "max_colors": 4, "max_scene_colors": 16}


def _svg(p, aid, colors):
    d = p / "06_animation" / "assets"
    d.mkdir(parents=True, exist_ok=True)
    body = "".join(f'<rect width="1" height="1" fill="{c}"/>' for c in colors)
    (d / f"{aid}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 10 10">{body}</svg>', encoding="utf-8")


@pytest.fixture
def ap(sp):
    _w(sp, "06_animation/assets.yaml", {"assets": [
        {"id": "A-LANG-KINH", "file": "assets/A-LANG-KINH.svg", "kind": "diagram"},
        {"id": "A-ICON", "file": "assets/A-ICON.svg", "kind": "icon"}]})
    _edit(sp, lambda sb: sb["assets"].append({"id": "A-ICON", "kind": "icon", "description": "icon"}))
    _svg(sp, "A-LANG-KINH", ["#FFFFFF"] + SPEC)
    _svg(sp, "A-ICON", ["#FFFFFF"])
    return sp


def test_svg_spectrum_asset_passes(ap):
    r = run_check("svg_palette", ap, AP)
    assert r.status == "pass", r.evidence


def test_svg_spectrum_only_for_spectrum_assets(ap):
    _svg(ap, "A-ICON", ["#FFFFFF", "#E53935"])
    r = run_check("svg_palette", ap, AP)
    assert r.status == "fail" and "A-ICON" in r.evidence and "#E53935" in r.evidence


def test_svg_spectrum_flag_read_from_storyboard_not_assets(ap):
    _edit(ap, lambda sb: sb["assets"][0].pop("spectrum"))
    r = run_check("svg_palette", ap, AP)
    assert r.status == "fail" and "A-LANG-KINH" in r.evidence


def test_svg_spectrum_asset_still_limits_brand_colors(ap):
    _w(ap, "00_brief/brief.yaml", {"brand": {"colors": ["#0078E0", "#FFFFFF", "#0B3D91", "#FFC907", "#5E270E"],
                                             "scene_colors": ["#4A98D6"], "spectrum_colors": SPEC}})
    _svg(ap, "A-LANG-KINH", ["#FFFFFF", "#0078E0", "#0B3D91", "#FFC907", "#5E270E"] + SPEC)
    r = run_check("svg_palette", ap, AP)
    assert r.status == "fail" and "5 màu" in r.evidence


def test_svg_spectrum_color_not_in_brand_fails(ap):
    _svg(ap, "A-LANG-KINH", ["#FFFFFF", "#123456"])
    r = run_check("svg_palette", ap, AP)
    assert r.status == "fail" and "#123456" in r.evidence
