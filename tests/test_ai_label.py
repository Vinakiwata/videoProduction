"""Nhãn nội dung AI bắt buộc ở màn kết (Luật Trí tuệ nhân tạo 134/2025/QH15) — DSN-A12."""
import pytest
import yaml

from vp.channel import load_channel
from vp.checklist import load_checklist
from vp.checks import run_check

LABEL = "Giọng đọc tạo bằng AI"
P = {"path": "02_design/storyboard.yaml", "brief": "00_brief/brief.yaml", "script": "01_script/script.yaml", "min_s": 2}


def _w(p, rel, data):
    f = p / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


@pytest.fixture
def lp(tmp_path):
    p = tmp_path / "pr"
    _w(p, "00_brief/brief.yaml", {"format": {"width": 1080, "height": 1920, "fps": 30}, "platforms": ["youtube_shorts"],
                                  "brand": {"ai_disclosure": {"text": LABEL, "font_px": 48, "where": "end_card"}}})
    _w(p, "01_script/script.yaml", {"scenes": [{"id": "S01", "segments": [
        {"id": "S01-01", "kind": "voice", "text": "a", "est_duration_s": 2.0},
        {"id": "S01-02", "kind": "voice", "text": "b", "est_duration_s": 4.0}]}]})
    _w(p, "02_design/storyboard.yaml", {"meta": {"canvas": {"width": 1080, "height": 1920, "fps": 30}}, "shots": [
        {"id": "S01-01-a", "segment": "S01-01", "span": [0, 1], "elements": []},
        {"id": "S01-02-a", "segment": "S01-02", "span": [0, 1], "elements": [
            {"id": "e5", "text": LABEL, "style": "label", "font_px": 48, "color": "#FFFFFF",
             "box": {"x": 7, "y": 70, "w": 76, "h": 4.5}, "enter": {"anim": "fade", "at": 0.1}}]}]})
    return p


def _edit(p, fn):
    f = p / "02_design" / "storyboard.yaml"
    sb = yaml.safe_load(f.read_text(encoding="utf-8"))
    fn(sb["shots"][-1]["elements"][0], sb)
    f.write_text(yaml.safe_dump(sb, allow_unicode=True), encoding="utf-8")


def test_ai_label_passes(lp):
    r = run_check("storyboard_ai_label", lp, P)
    assert r.status == "pass", r.evidence
    assert LABEL in r.evidence


@pytest.mark.parametrize("change,why", [
    (lambda e, sb: e.update(text="Giọng AI"), "chưa có"),
    (lambda e, sb: e.update(font_px=40), "48"),
    (lambda e, sb: e["box"].update(y=74), "vùng an toàn"),
    (lambda e, sb: e["enter"].update(at=0.6), "giây"),
    (lambda e, sb: sb["shots"].reverse(), "chưa có"),
])
def test_ai_label_rules(lp, change, why):
    _edit(lp, change)
    r = run_check("storyboard_ai_label", lp, P)
    assert r.status == "fail" and why in r.evidence, r.evidence


def test_ai_label_whitespace_tolerant(lp):
    _edit(lp, lambda e, sb: e.update(text="Giọng đọc  tạo\nbằng AI"))
    assert run_check("storyboard_ai_label", lp, P).status == "pass"


def test_ai_label_not_required(lp):
    _w(lp, "00_brief/brief.yaml", {"format": {"width": 1080, "height": 1920, "fps": 30}, "brand": {}})
    _edit(lp, lambda e, sb: e.update(text="khác"))
    r = run_check("storyboard_ai_label", lp, P)
    assert r.status == "pass" and "không khai báo" in r.evidence


def test_channel_has_no_ai_disclosure():
    """Chủ dự án quyết định 08/12/2026: kênh Khỉ Khám Phá không gắn nhãn 'Giọng đọc tạo bằng AI'."""
    ch = load_channel("khi-kham-pha")
    assert "ai_disclosure" not in ch["brand"]


def test_design_checklist_v7():
    cl = load_checklist("design")
    assert cl["version"] == 7
    it = [i for i in cl["items"] if i["id"] == "DSN-A12"][0]
    assert it["severity"] == "chan" and it["check"] == "storyboard_ai_label" and it["method"] == "auto"


@pytest.fixture
def bp(lp):
    """Nhãn kiểu 'sát mép dưới' (chủ dự án chọn 29/11/2026): nhỏ, không nổi bật, dưới vùng an toàn."""
    _w(lp, "00_brief/brief.yaml", {"format": {"width": 1080, "height": 1920, "fps": 30}, "platforms": ["youtube_shorts"],
                                   "brand": {"ai_disclosure": {"text": LABEL, "font_px": 30, "where": "bottom_edge"}}})
    _edit(lp, lambda e, sb: (e.update(font_px=30), e["box"].update(y=96, h=2.6)))
    return lp


def test_ai_label_bottom_edge_passes(bp):
    r = run_check("storyboard_ai_label", bp, P)
    assert r.status == "pass" and "mép dưới" in r.evidence, r.evidence


@pytest.mark.parametrize("change,why", [
    (lambda e, sb: e["box"].update(y=70), "mép dưới"),          # nằm giữa khung, không sát mép
    (lambda e, sb: e["box"].update(y=98.5), "ra ngoài khung"),  # tràn khỏi khung
    (lambda e, sb: e.update(font_px=24), "30"),
])
def test_ai_label_bottom_edge_rules(bp, change, why):
    _edit(bp, change)
    r = run_check("storyboard_ai_label", bp, P)
    assert r.status == "fail" and why in r.evidence, r.evidence


def test_bottom_edge_label_exempt_from_text_size_and_safe_area(bp):
    """Dòng nhãn AI sát mép dưới được miễn luật 48 px (DSN-A07) và vùng an toàn (DSN-A08) — chỉ riêng dòng đó."""
    t = {"path": "02_design/storyboard.yaml", "script": "01_script/script.yaml", "min_px": 48}
    r = run_check("storyboard_text", bp, t)
    assert "e5" not in r.evidence or r.status == "pass", r.evidence
    s = run_check("storyboard_safe_area", bp, {"path": "02_design/storyboard.yaml", "brief": "00_brief/brief.yaml",
                                               "strict_kinds": ["mascot", "ui"]})
    assert "e5" not in s.evidence, s.evidence
    _edit(bp, lambda e, sb: sb["shots"][-1]["elements"].append(
        {"id": "e6", "text": "Chữ khác", "style": "label", "font_px": 30, "color": "#FFFFFF",
         "box": {"x": 7, "y": 92, "w": 76, "h": 2.6}, "enter": {"anim": "fade", "at": 0.1}}))
    r = run_check("storyboard_text", bp, t)
    assert r.status == "fail" and "e6" in r.evidence                     # chữ khác vẫn phải ≥ 48 px


def test_channel_label_removed_by_owner():
    assert load_channel("khi-kham-pha")["brand"].get("ai_disclosure") is None


def test_presentation_marks_bottom_edge_label_safe_exempt():
    """Trình chiếu: dòng nhãn AI 'sát mép dưới' được miễn đo vùng an toàn (PRS-A06), chữ khác thì không."""
    from pathlib import Path
    from vp.presentation_tools import compile_presentation
    d = compile_presentation(Path(__file__).resolve().parents[1] / "projects" / "vi-sao-nuoc-bien-man")
    ex = [(s["id"], e["id"]) for s in d["shots"] for e in s["elements"] if e.get("safe_exempt")]
    assert ex == [("S05-02-a", "e5")]
