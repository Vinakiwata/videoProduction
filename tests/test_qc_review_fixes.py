"""Sửa theo review cuối nhánh Tool 10 (29/11/2026): mỗi test tái hiện đúng một phát hiện."""
import json
import subprocess
import unicodedata

import pytest
import yaml

from vp import final_tools as ft
from vp.checklist import load_checklist
from vp.checks import run_check
from test_ai_label import LABEL, P as AP, _edit, _w as _wl, lp  # noqa: F401
from test_final import NEED, SRT, _w, fproj  # noqa: F401


@NEED
def test_build_when_audio_longer_than_video(fproj):
    """I1: độ dài định dạng (tiếng dài hơn hình 25 ms) vượt bội số 2 giây → không được sập khi lấy khung."""
    d = fproj / "09_mix"
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=216x384:rate=30:duration=4",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=4.025", "-map", "0:v", "-map", "1:a",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", "-c:a", "aac", str(d / "video.mp4")], check=True)
    ft.build(fproj, check_gate=False)
    m = json.loads((fproj / "10_final" / "qc" / "qc_manifest.json").read_text(encoding="utf-8"))
    assert m["contact_times_s"][-1] == pytest.approx(4.0 - 1 / 30, abs=0.01)     # luôn có khung cuối


def test_ai_label_respects_exit(lp):
    """I2: nhãn rời màn hình sớm (exit at 0.15) → chỉ hiện ~0,2 giây → trượt."""
    _edit(lp, lambda e, sb: e.update(exit={"anim": "fade", "at": 0.15}))
    r = run_check("storyboard_ai_label", lp, AP)
    assert r.status == "fail" and "giây" in r.evidence


def test_ai_label_brief_cannot_switch_off_channel_label(lp, tmp_path, monkeypatch):
    """I4: kênh khai báo nhãn AI mà brief thiếu khoá → không được coi là 'kênh không khai báo'.
    (Khỉ Khám Phá đã bỏ nhãn theo quyết định chủ dự án 08/12/2026 → dùng hồ sơ kênh giả lập có nhãn.)"""
    import vp.channel
    monkeypatch.setattr(vp.channel, "load_channel",
                        lambda ref, validate=True: {"brand": {"ai_disclosure": {"text": "Giọng đọc tạo bằng AI", "font_px": 30, "where": "bottom_edge"}}})
    _wl(lp, "00_brief/brief.yaml", {"format": {"width": 1080, "height": 1920, "fps": 30}, "platforms": ["youtube_shorts"],
                                    "brand": {}, "channel_ref": "khi-kham-pha"})
    _edit(lp, lambda e, sb: e.update(text="khác"))
    r = run_check("storyboard_ai_label", lp, AP)
    assert r.status == "fail" and "khi-kham-pha" in r.evidence


def test_ai_label_nfd_text_ok(lp):
    """Minor 3: chữ nhãn lưu dạng NFD (trình soạn thảo macOS) vẫn khớp."""
    _edit(lp, lambda e, sb: e.update(text=unicodedata.normalize("NFD", LABEL)))
    assert run_check("storyboard_ai_label", lp, AP).status == "pass"


def test_script_diff_nfd_ok(fproj):
    """Minor 3: phụ đề NFD không bị báo 'khác chữ'."""
    _w(fproj, "09_mix/subtitles.srt", unicodedata.normalize("NFD", SRT))
    assert all(r["status"] == "ok" for r in ft.script_diff(fproj, "09_mix/subtitles.srt"))


@pytest.fixture
def tlp(lp):
    tl = {"fps": 30, "total_frames": 180,
          "shots": [{"id": "S01-01-a", "start_frame": 0, "end_frame": 60}, {"id": "S01-02-a", "start_frame": 60, "end_frame": 180}],
          "cues": [{"shot": "S01-02-a", "element": "e5", "event": "enter", "frame": 72}]}
    _wl(lp, "05_timeline/timeline.yaml", tl)
    return lp


TP = {"path": "05_timeline/timeline.yaml", "storyboard": "02_design/storyboard.yaml", "brief": "00_brief/brief.yaml", "min_s": 2}


def test_timeline_ai_label_real_frames(tlp):
    """I3: kiểm lại nhãn AI bằng mốc thật của timeline (spec: 'TML kiểm lại bằng mốc thật')."""
    r = run_check("timeline_ai_label", tlp, TP)
    assert r.status == "pass" and "3.6" in r.evidence             # khung 72 → 180 = 3,6 giây
    f = tlp / "05_timeline" / "timeline.yaml"
    tl = yaml.safe_load(f.read_text(encoding="utf-8"))
    tl["cues"][0]["frame"] = 130                                    # còn 50 khung = 1,67 giây
    f.write_text(yaml.safe_dump(tl), encoding="utf-8")
    r = run_check("timeline_ai_label", tlp, TP)
    assert r.status == "fail" and "1.7" in r.evidence


def test_timeline_checklist_v3():
    cl = load_checklist("timeline")
    assert cl["version"] == 3 and "00_brief/brief.yaml" in cl["artifacts"]
    it = [i for i in cl["items"] if i.get("check") == "timeline_ai_label"][0]
    assert it["severity"] == "chan" and it["method"] == "auto"


@NEED
def test_mobile_sheet_includes_last_frame(fproj):
    """Minor 4: hồ sơ luôn có khung cuối (nơi đặt nhãn AI) ở tờ điện thoại."""
    ft.build(fproj, check_gate=False)
    m = json.loads((fproj / "10_final" / "qc" / "qc_manifest.json").read_text(encoding="utf-8"))
    assert m["mobile_shots"][-1] == "khung cuối"
