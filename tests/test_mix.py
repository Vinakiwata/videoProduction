"""Tool 09 — trộn stem giọng + stem SFX theo khung của timeline."""
import wave

import numpy as np
import pytest
import yaml

from vp import mix, sfx
from vp import presentation_tools as pt

SR = 48000


def write_wav(path, x, sr=SR, ch=1):
    path.parent.mkdir(parents=True, exist_ok=True)
    pcm = (np.clip(x, -1, 1) * 32767).astype("<i2")
    if ch == 2:
        pcm = np.repeat(pcm, 2)
    with wave.open(str(path), "wb") as w:
        w.setnchannels(ch); w.setsampwidth(2); w.setframerate(sr); w.writeframes(pcm.tobytes())


def read_wav(path):
    with wave.open(str(path), "rb") as w:
        return np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float64) / 32768


def speechlike(dur, sr=SR):
    t = np.arange(int(dur * sr)) / sr
    return 0.3 * np.sin(2 * np.pi * 220 * t) * (0.6 + 0.4 * np.sin(2 * np.pi * 3 * t))


@pytest.fixture
def mproj(tmp_path):
    p = tmp_path / "projects" / "m"
    write_wav(p / "04_voice" / "segments" / "S01-01.wav", speechlike(1.5))
    ch = tmp_path / "channels"
    (ch / "kenh").mkdir(parents=True)
    (ch / "kenh" / "sfx.yaml").write_text(yaml.safe_dump({"version": 1, "sounds": [
        {"name": "pop", "recipe": "pop", "gain_db": 0, "seed": 1},
        {"name": "click", "recipe": "click", "gain_db": -2, "seed": 3},
        {"name": "nước chảy róc rách", "recipe": "bubble", "gain_db": -2, "seed": 6}]}, allow_unicode=True), encoding="utf-8")
    tl = {"fps": 30, "total_frames": 120, "total_s": 4.0, "music": [],
          "voice": [{"segment": "S01-01", "file": "04_voice/segments/S01-01.wav", "start_frame": 15, "end_frame": 60}],
          "sfx": [{"name": "pop", "shot": "S01-01-a", "target": "e1", "event": "enter", "frame": 6},
                  {"name": "click", "shot": "S01-01-a", "target": "e2", "event": "enter", "frame": 30}]}
    return p, tl, sfx.load_library("kenh", ch)


def test_voice_stem_matches_presentation_track(mproj, tmp_path):
    p, tl, _ = mproj
    v = mix.voice_stem(p, tl)
    assert len(v) == mix.n_samples(tl) == 4 * SR
    out = tmp_path / "ref.wav"
    pt._voice_track(p, tl, out)
    ref = read_wav(out)
    assert len(ref) == len(v)
    assert np.max(np.abs(ref - v)) <= 1 / 32768 + 1e-9


def test_voice_wrong_rate_rejected(mproj):
    p, tl, _ = mproj
    write_wav(p / "04_voice" / "segments" / "S01-01.wav", speechlike(1.0, 44100), sr=44100)
    with pytest.raises(mix.MixError, match="S01-01.wav"):
        mix.voice_stem(p, tl)


def test_voice_stereo_rejected(mproj):
    p, tl, _ = mproj
    write_wav(p / "04_voice" / "segments" / "S01-01.wav", speechlike(1.0), ch=2)
    with pytest.raises(mix.MixError, match="S01-01.wav"):
        mix.voice_stem(p, tl)


def _stem(mproj):
    p, tl, lib = mproj
    v = mix.voice_stem(p, tl)
    lv = mix.integrated_lufs(v)
    s, pl = mix.sfx_stem(tl, lib, v, lv)
    return v, lv, s, pl, lib


def test_sfx_placed_at_exact_sample(mproj):
    _, _, s, pl, _ = _stem(mproj)
    assert len(s) == 4 * SR
    assert pl[0]["sample"] == round(6 / 30 * SR) and pl[0]["frame"] == 6
    assert int(np.flatnonzero(s)[0]) >= pl[0]["sample"] and int(np.flatnonzero(s)[0]) < pl[0]["sample"] + 10


def test_sfx_level_and_ducking(mproj):
    v, lv, s, pl, lib = _stem(mproj)
    assert [x["ducked"] for x in pl] == [False, True]
    for x in pl:
        e = sfx.resolve(x["name"], lib)
        want = lv - 8 + e["gain_db"] - (4 if x["ducked"] else 0)
        assert x["target_lufs"] == pytest.approx(want)
        n = len(sfx.synth(e))
        assert mix.clip_lufs(s[x["sample"]:x["sample"] + n]) == pytest.approx(want, abs=0.3)


def test_sfx_truncated_at_end(mproj):
    p, tl, lib = mproj
    tl["sfx"] = [{"name": "nước chảy róc rách", "shot": "S", "target": "e", "event": "enter", "frame": 115}]
    v = mix.voice_stem(p, tl)
    s, pl = mix.sfx_stem(tl, lib, v, mix.integrated_lufs(v))
    assert pl[0]["truncated"] is True and len(s) == mix.n_samples(tl)
    assert abs(s[-1]) < 1e-4 and np.max(np.abs(s[-SR // 10:])) > 0


def test_loop_event_rejected(mproj):
    p, tl, lib = mproj
    tl["sfx"][0]["event"] = "loop"
    v = mix.voice_stem(p, tl)
    with pytest.raises(mix.MixError, match="pop"):
        mix.sfx_stem(tl, lib, v, -20.0)


def test_unknown_sfx_raises(mproj):
    p, tl, lib = mproj
    tl["sfx"][0]["name"] = "sấm sét"
    with pytest.raises(sfx.SfxError, match="sấm sét"):
        mix.sfx_stem(tl, lib, mix.voice_stem(p, tl), -20.0)


def test_kweight_reference():
    t = np.arange(SR) / SR
    assert mix.clip_lufs(np.sin(2 * np.pi * 1000 * t)) == pytest.approx(-3.01, abs=0.1)
    assert mix.integrated_lufs(np.sin(2 * np.pi * 1000 * np.arange(3 * SR) / SR) * 0.5) == pytest.approx(-9.0, abs=0.3)


def test_max_short_term():
    x = np.zeros(2 * SR)
    t = np.arange(SR // 2) / SR
    x[SR:SR + SR // 2] = np.sin(2 * np.pi * 1000 * t)
    assert mix.max_short_term(x) == pytest.approx(-3.01, abs=0.2)


def test_finish_fades():
    y = mix.finish(np.ones(SR))
    assert y[0] == 0 and y[-1] < 0.01 and y[SR // 2] == 1


def test_sfx_from_voice_source(mproj):
    p, tl, _ = mproj
    ch = p.parents[1] / "channels"
    lib_f = ch / "kenh" / "sfx.yaml"
    d = yaml.safe_load(lib_f.read_text(encoding="utf-8"))
    d["sounds"].append({"name": "giọng nhiễu", "recipe": "vocoded", "gain_db": 4, "seed": 9, "params": {"bands": 3}})
    lib_f.write_text(yaml.safe_dump(d, allow_unicode=True), encoding="utf-8")
    lib = sfx.load_library("kenh", ch)
    tl = {**tl, "sfx": [{"name": "giọng nhiễu: S01-01", "shot": "S01-02-a", "target": "e1", "event": "enter", "frame": 75}]}
    v = mix.voice_stem(p, tl)
    s, pl = mix.sfx_stem(tl, lib, v, mix.integrated_lufs(v), project=p)
    k = int(1.5 * SR)
    assert np.count_nonzero(s[75 * SR // 30: 75 * SR // 30 + k]) > 0.9 * k
    assert pl[0]["recipe"] == "vocoded" and pl[0]["source"] == "S01-01"
    with pytest.raises(sfx.SfxError):
        mix.sfx_stem(tl, lib, v, -20.0)                          # không có dự án → không đọc được nguồn
