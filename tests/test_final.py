"""Tool 10 — QC tổng: master chép từ 09 + hồ sơ QC."""
import json
import shutil
import subprocess

import pytest
import yaml
from PIL import Image

from vp import final_tools as ft

NEED = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="cần ffmpeg")
SRT = ("1\n00:00:00,500 --> 00:00:02,000\nXin chào các bạn.\n\n"
       "2\n00:00:05,000 --> 00:00:07,000\nHôm nay ta học muối.\n")


def _w(p, rel, data):
    f = p / rel
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(data if isinstance(data, str) else yaml.safe_dump(data, allow_unicode=True), encoding="utf-8")


@pytest.fixture
def fproj(tmp_path):
    p = tmp_path / "projects" / "f"
    _w(p, "01_script/script.yaml", {"scenes": [{"id": "S01", "segments": [
        {"id": "S01-01", "kind": "voice", "text": "Xin chào các bạn."},
        {"id": "S01-02", "kind": "voice", "text": "Hôm nay ta học muối."}]}]})
    _w(p, "05_timeline/timeline.yaml", {
        "fps": 30, "total_frames": 360, "total_s": 12.0,
        "segments": [{"id": "S01-01", "kind": "voice", "text": "Xin chào các bạn.", "start_frame": 15, "speech_end_frame": 60, "end_frame": 150},
                     {"id": "S01-02", "kind": "voice", "text": "Hôm nay ta học muối.", "start_frame": 150, "speech_end_frame": 210, "end_frame": 360}],
        "voice": [{"segment": "S01-01", "start_frame": 15, "end_frame": 60}, {"segment": "S01-02", "start_frame": 150, "end_frame": 210}],
        "shots": [{"id": "S01-01-a", "segment": "S01-01", "start_frame": 0, "end_frame": 150},
                  {"id": "S01-02-a", "segment": "S01-02", "start_frame": 150, "end_frame": 360}]})
    _w(p, "02_design/storyboard.yaml", {"shots": [
        {"id": "S01-01-a", "elements": [{"id": "e1", "text": "Chào"}]},
        {"id": "S01-02-a", "elements": [{"id": "e1", "asset": "A-X"}]}]})
    d = p / "09_mix"
    d.mkdir(parents=True)
    # 3 giây hình chuyển động + 9 giây màu đứng yên, có tiếng
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=216x384:rate=30:duration=3",
                    "-f", "lavfi", "-i", "color=c=0x0078E0:size=216x384:rate=30:duration=9",
                    "-f", "lavfi", "-i", "sine=frequency=440:duration=12",
                    "-filter_complex", "[0:v][1:v]concat=n=2:v=1:a=0,format=yuv420p[v]", "-map", "[v]", "-map", "2:a",
                    "-c:v", "libx264", "-c:a", "aac", str(d / "video.mp4")], check=True)
    _w(p, "09_mix/subtitles.srt", SRT)
    _w(p, "09_mix/manifest.json", "{}")
    return p


@NEED
def test_activity_detects_static(fproj):
    s = ft.activity(fproj / "09_mix" / "video.mp4", step_s=0.1)
    assert 115 <= len(s) <= 121
    assert min(s[:25]) > ft.DEAD_THRESHOLD and max(s[35:]) < ft.DEAD_THRESHOLD / 2


def test_dead_segment_broken_by_voice():
    scores = [0.05] * 30 + [0.0] * 90                       # 3 giây động + 9 giây tĩnh (bước 0,1 giây)
    segs = ft.dead_segments(scores, 0.1, 0.002, voice_starts_s=[])
    assert len(segs) == 1 and segs[0][1] - segs[0][0] == pytest.approx(9.0, abs=0.11)
    segs = ft.dead_segments(scores, 0.1, 0.002, voice_starts_s=[7.0])
    assert max(b - a for a, b in segs) == pytest.approx(5.0, abs=0.11)


def test_script_diff_reports_segment(fproj):
    assert all(r["status"] == "ok" for r in ft.script_diff(fproj, "09_mix/subtitles.srt"))
    _w(fproj, "09_mix/subtitles.srt", SRT.replace("học muối", "học đường"))
    r = {x["segment"]: x for x in ft.script_diff(fproj, "09_mix/subtitles.srt")}
    assert r["S01-02"]["status"] == "changed" and r["S01-01"]["status"] == "ok"
    _w(fproj, "09_mix/subtitles.srt", SRT.split("\n\n")[0] + "\n")
    r = {x["segment"]: x for x in ft.script_diff(fproj, "09_mix/subtitles.srt")}
    assert r["S01-02"]["status"] == "missing"
    _w(fproj, "09_mix/subtitles.srt", SRT + "\n3\n00:00:11,000 --> 00:00:11,900\nThừa ra.\n")
    assert any(x["status"] == "extra" for x in ft.script_diff(fproj, "09_mix/subtitles.srt"))


@NEED
def test_build_outputs(fproj):
    out = ft.build(fproj, check_gate=False)
    d = fproj / "10_final"
    assert out == d / "video.mp4"
    assert (d / "video.mp4").read_bytes() == (fproj / "09_mix" / "video.mp4").read_bytes()
    assert (d / "subtitles.srt").read_bytes() == (fproj / "09_mix" / "subtitles.srt").read_bytes()
    for f in ("contact.png", "mobile.png", "activity.png", "activity.json", "script_diff.md", "qc_manifest.json"):
        assert (d / "qc" / f).is_file(), f
    with Image.open(d / "qc" / "mobile.png") as im:
        assert im.width >= 400
    m = json.loads((d / "qc" / "qc_manifest.json").read_text(encoding="utf-8"))
    assert m["master_sha256"] == ft.sha256(d / "video.mp4") and m["script_diff_ok"] is True
    assert m["longest_dead_s"] == pytest.approx(7.0, abs=0.3)    # tĩnh 3–12 giây, lời S01-02 bắt đầu ở 5,0 giây cắt thành 2 + 7 giây
    assert m["mobile_shots"] == ["S01-01-a", "khung cuối"]
    assert "loudness" in m and -30 < m["loudness"]["lufs"] < 0


@NEED
def test_failed_build_clears_manifest(fproj):
    ft.build(fproj, check_gate=False)
    (fproj / "09_mix" / "video.mp4").write_bytes(b"")
    with pytest.raises(ft.FinalError):
        ft.build(fproj, check_gate=False)
    assert not (fproj / "10_final" / "qc" / "qc_manifest.json").exists()


def test_gate_required(fproj):
    with pytest.raises(ft.FinalError, match="mix"):
        ft.build(fproj, check_gate=True)
