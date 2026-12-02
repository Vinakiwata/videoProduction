"""Tool 09 — các mục kiểm tự động mới của checklist mix v3."""
import numpy as np
import pytest
import yaml
from scipy.io import wavfile

from vp.checklist import load_checklist
from vp.checks import run_check
from test_mix import mproj  # noqa: F401
from test_mix_build import NEED, bproj, _build  # noqa: F401


@pytest.fixture
def built(bproj):
    _build(bproj)
    return bproj[0]


@NEED
def test_sfx_placed(built):
    assert run_check("mix_sfx_placed", built, {}).status == "pass"
    tlp = built / "05_timeline" / "timeline.yaml"
    tl = yaml.safe_load(tlp.read_text(encoding="utf-8"))
    tl["sfx"].append({"name": "pop", "shot": "S01-01-a", "target": "e3", "event": "enter", "frame": 90})
    tlp.write_text(yaml.safe_dump(tl, allow_unicode=True), encoding="utf-8")
    r = run_check("mix_sfx_placed", built, {})
    assert r.status == "fail" and "pop" in r.evidence and "90" in r.evidence


@NEED
def test_sfx_placed_frame_moved(built):
    tlp = built / "05_timeline" / "timeline.yaml"
    tl = yaml.safe_load(tlp.read_text(encoding="utf-8"))
    tl["sfx"][1]["frame"] = 33
    tlp.write_text(yaml.safe_dump(tl, allow_unicode=True), encoding="utf-8")
    assert run_check("mix_sfx_placed", built, {}).status == "fail"


@NEED
def test_subtitles_match(built):
    assert run_check("mix_subtitles_match", built, {}).status == "pass"
    srt = built / "05_timeline" / "subtitles.srt"
    srt.write_text(srt.read_text(encoding="utf-8").replace("chào", "chao"), encoding="utf-8")
    assert run_check("mix_subtitles_match", built, {}).status == "fail"


@NEED
def test_from_current(built):
    assert run_check("mix_from_current", built, {}).status == "pass"
    v = built / "08_render" / "video_silent.mp4"
    v.write_bytes(v.read_bytes() + b"\0")
    r = run_check("mix_from_current", built, {})
    assert r.status == "fail" and "video_silent" in r.evidence


@NEED
def test_sfx_below_voice(built):
    r = run_check("mix_sfx_below_voice", built, {"margin_lu": 3})
    assert r.status == "pass", r.evidence
    p = built / "09_mix" / "stems" / "sfx.wav"
    sr, x = wavfile.read(str(p))
    wavfile.write(str(p), sr, (x * 10).astype(np.float32))
    assert run_check("mix_sfx_below_voice", built, {"margin_lu": 3}).status == "fail"


def test_sfx_checks_without_manifest(tmp_path):
    for c in ("mix_sfx_placed", "mix_from_current", "mix_sfx_below_voice"):
        assert run_check(c, tmp_path, {}).status == "fail"


def test_mix_checklist_v3_loads():
    cl = load_checklist("mix")
    assert cl["version"] == 3
    autos = [i["id"] for i in cl["items"] if i["method"] == "auto"]
    assert autos == [f"MIX-A0{i}" for i in range(1, 9)]
    assert "@channels/khi-kham-pha/sfx.yaml" in cl["artifacts"]
    assert "05_timeline/timeline.yaml" in cl["artifacts"] and "08_render/manifest.json" in cl["artifacts"]


@NEED
def test_sfx_placed_counts_duplicates(built):
    """Final review I1: cùng tên + cùng khung xuất hiện 2 lần trong timeline mà bản mix chỉ có 1 → phải trượt."""
    tlp = built / "05_timeline" / "timeline.yaml"
    tl = yaml.safe_load(tlp.read_text(encoding="utf-8"))
    tl["sfx"].append(dict(tl["sfx"][0]))
    tlp.write_text(yaml.safe_dump(tl, allow_unicode=True), encoding="utf-8")
    r = run_check("mix_sfx_placed", built, {})
    assert r.status == "fail" and "thiếu" in r.evidence


@NEED
def test_failed_rebuild_leaves_no_stale_pass(built, bproj):
    """Final review I2: dựng lại hỏng giữa chừng → không còn video/manifest cũ để các mục kiểm chấm đạt sai."""
    from vp import mix_tools as mt
    (built / "08_render" / "video_silent.mp4").write_bytes(b"")
    with pytest.raises(mt.MixError):
        _build(bproj)
    assert not (built / "09_mix" / "manifest.json").exists() and not (built / "09_mix" / "video.mp4").exists()
    for c in ("mix_sfx_placed", "mix_from_current", "mix_sfx_below_voice"):
        assert run_check(c, built, {}).status == "fail", c


@NEED
def test_from_current_tracks_voice_and_library(built, bproj):
    """Final review (nâng từ minor 3): đọc lại một câu cùng độ dài, hoặc sửa sfx.yaml → bản mix cũ phải trượt A07."""
    seg = built / "04_voice" / "segments" / "S01-01.wav"
    data = bytearray(seg.read_bytes())
    data[-2:] = b"\x01\x02"
    seg.write_bytes(bytes(data))
    r = run_check("mix_from_current", built, {})
    assert r.status == "fail" and "S01-01.wav" in r.evidence
    _build(bproj)
    lib = bproj[1] / "kenh" / "sfx.yaml"
    lib.write_text(lib.read_text(encoding="utf-8").replace("gain_db: 0", "gain_db: -1"), encoding="utf-8")
    r = run_check("mix_from_current", built, {})
    assert r.status == "fail" and "sfx.yaml" in r.evidence
