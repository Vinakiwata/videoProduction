"""Tool 09 — dựng 09_mix: loudnorm 2 lượt, ghép giữ nguyên hình, manifest."""
import json
import shutil
import subprocess

import pytest
import yaml

from vp import mix_tools as mt
from vp.checks import media
from test_mix import mproj, read_wav  # noqa: F401

NEED = pytest.mark.skipif(not shutil.which("ffmpeg"), reason="cần ffmpeg")
SRT = "1\n00:00:00,500 --> 00:00:02,000\nXin chào\n"


def streamhash(path, sel):
    r = subprocess.run(["ffmpeg", "-v", "error", "-i", str(path), "-map", f"0:{sel}", "-c", "copy", "-f", "streamhash", "-"],
                       capture_output=True, text=True, check=True)
    return r.stdout.strip()


def probe(path):
    r = subprocess.run(["ffprobe", "-v", "error", "-show_streams", "-of", "json", str(path)], capture_output=True, text=True, check=True)
    return {s["codec_type"]: s for s in json.loads(r.stdout)["streams"]}


@pytest.fixture
def bproj(mproj):
    p, tl, _ = mproj
    (p / "00_brief").mkdir(parents=True, exist_ok=True)
    (p / "00_brief" / "brief.yaml").write_text(yaml.safe_dump({"title": "T", "channel_ref": "kenh",
                                                                "format": {"width": 216, "height": 384, "fps": 30}}), encoding="utf-8")
    (p / "05_timeline").mkdir(parents=True, exist_ok=True)
    (p / "05_timeline" / "timeline.yaml").write_text(yaml.safe_dump(tl, allow_unicode=True), encoding="utf-8")
    (p / "05_timeline" / "subtitles.srt").write_text(SRT, encoding="utf-8")
    (p / "08_render").mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "lavfi", "-i", "testsrc=size=216x384:rate=30", "-frames:v", "120",
                    "-c:v", "libx264", "-pix_fmt", "yuv420p", str(p / "08_render" / "video_silent.mp4")], check=True)
    return p, p.parents[1] / "channels"


def _build(bproj):
    p, ch = bproj
    return mt.build(p, check_gate=False, channels_dir=ch)


@NEED
def test_build_outputs_and_copy_video(bproj):
    out = _build(bproj)
    p = bproj[0]
    d = p / "09_mix"
    assert out == d / "video.mp4"
    for f in ("subtitles.srt", "stems/voice.wav", "stems/sfx.wav", "manifest.json", "sfx_preview.wav"):
        assert (d / f).is_file(), f
    assert streamhash(out, "v") == streamhash(p / "08_render" / "video_silent.mp4", "v")
    s = probe(out)
    assert s["audio"]["codec_name"] == "aac" and s["audio"]["sample_rate"] == "48000" and s["audio"]["channels"] == 2
    assert abs(float(s["audio"]["duration"]) - float(s["video"]["duration"])) <= 0.034


@NEED
def test_loudness_target(bproj):
    _build(bproj)
    r = media.audio_loudness(bproj[0], {"path": "09_mix/video.mp4", "target_lufs": -14, "tolerance": 1.0, "max_true_peak": -1.0})
    assert r.status == "pass", r.evidence


@NEED
def test_manifest_records_loudness(bproj):
    _build(bproj)
    p = bproj[0]
    m = json.loads((p / "09_mix" / "manifest.json").read_text(encoding="utf-8"))
    assert m["loudnorm"]["normalization_type"] in ("linear", "dynamic")
    assert m["video_sha256"] == mt.sha256(p / "08_render" / "video_silent.mp4")
    assert m["timeline_sha256"] == mt.sha256(p / "05_timeline" / "timeline.yaml")
    assert [x["name"] for x in m["sfx"]] == ["pop", "click"]


@NEED
def test_build_without_sfx(bproj):
    p, _ = bproj
    tlp = p / "05_timeline" / "timeline.yaml"
    tl = yaml.safe_load(tlp.read_text(encoding="utf-8"))
    tl["sfx"] = []
    tlp.write_text(yaml.safe_dump(tl, allow_unicode=True), encoding="utf-8")
    _build(bproj)
    assert json.loads((p / "09_mix" / "manifest.json").read_text(encoding="utf-8"))["sfx"] == []


@NEED
def test_build_deterministic_and_no_tmp(bproj):
    p, _ = bproj
    a = streamhash(_build(bproj), "a")
    b = streamhash(_build(bproj), "a")
    assert a == b
    (p / "08_render" / "video_silent.mp4").write_bytes(b"")
    with pytest.raises(mt.MixError):
        _build(bproj)
    assert not [f for f in (p / "09_mix").rglob("*") if ".tmp" in f.name]


@NEED
def test_build_sfx_preview(bproj):
    p, ch = bproj
    d = mt.build_sfx(p, channels_dir=ch)
    wavs = sorted(f.name for f in (d / "sfx").glob("*.wav"))
    assert wavs == ["click.wav", "pop.wav"]
    total = sum(len(read_wav(d / "sfx" / w)) for w in wavs) / 48000
    assert len(read_wav(d / "sfx_preview.wav")) / 48000 == pytest.approx(total + 0.5 * 2, abs=0.01)


def test_gate_required(bproj):
    p, ch = bproj
    with pytest.raises(mt.MixError, match="render"):
        mt.build(p, check_gate=True, channels_dir=ch)
