"""Tool 10 — mục kiểm tự động mới của checklist final v3."""
import json

import pytest

from vp import final_tools as ft
from vp.checklist import load_checklist
from vp.checks import run_check
from test_final import NEED, SRT, _w, fproj  # noqa: F401


@pytest.fixture
def built(fproj):
    ft.build(fproj, check_gate=False)
    return fproj


@NEED
def test_master_is_mix(built):
    assert run_check("final_master_is_mix", built, {}).status == "pass"
    _w(built, "09_mix/subtitles.srt", SRT.replace("muối", "muối nhé"))
    r = run_check("final_master_is_mix", built, {})
    assert r.status == "fail" and "subtitles" in r.evidence


@NEED
def test_script_match(built):
    assert run_check("final_script_match", built, {}).status == "pass"
    _w(built, "10_final/subtitles.srt", SRT.replace("học muối", "học đường"))
    r = run_check("final_script_match", built, {})
    assert r.status == "fail" and "S01-02" in r.evidence


@NEED
def test_no_dead_segment(built):
    r = run_check("final_no_dead_segment", built, {"max_s": 8})
    assert r.status == "pass", r.evidence                     # đoạn tĩnh dài nhất 7 giây
    r = run_check("final_no_dead_segment", built, {"max_s": 6})
    assert r.status == "fail" and "5.0" in r.evidence


@NEED
def test_qc_current(built):
    assert run_check("final_qc_current", built, {}).status == "pass"
    m = built / "10_final" / "video.mp4"
    m.write_bytes(m.read_bytes() + b"\0")
    r = run_check("final_qc_current", built, {})
    assert r.status == "fail" and "final build" in r.evidence


def test_checks_without_qc(tmp_path):
    for c in ("final_master_is_mix", "final_script_match", "final_no_dead_segment", "final_qc_current"):
        assert run_check(c, tmp_path, {}).status == "fail", c


def test_final_checklist_v3():
    cl = load_checklist("final")
    assert cl["version"] == 3
    autos = [i["id"] for i in cl["items"] if i["method"] == "auto"]
    assert autos == [f"FIN-A{n:02d}" for n in range(1, 11)]
    sev = {i["id"]: i["severity"] for i in cl["items"]}
    assert sev["FIN-A07"] == sev["FIN-A08"] == sev["FIN-A10"] == "chan" and sev["FIN-A09"] == "nghiem_trong"
    assert set(cl["artifacts"]) == {"10_final", "09_mix/manifest.json", "01_script/script.yaml"}
