"""Tool 09 — công thức SFX tự tổng hợp + kho tên của kênh."""
import unicodedata
from pathlib import Path

import numpy as np
import pytest
import yaml

from vp import sfx

ROOT = Path(__file__).resolve().parents[1]
DUR = {"pop": (0.05, 0.15), "click": (0.005, 0.03), "whoosh": (0.3, 0.6), "crackle": (0.5, 1.2), "bubble": (1.0, 2.0)}


def _entry(recipe, seed=1, **params):
    return {"name": recipe, "recipe": recipe, "params": params, "gain_db": 0, "seed": seed}


def test_recipes_deterministic():
    for r in DUR:
        assert np.array_equal(sfx.synth(_entry(r, 7)), sfx.synth(_entry(r, 7)))
    for r in ("crackle", "bubble"):
        a, b = sfx.synth(_entry(r, 7)), sfx.synth(_entry(r, 8))
        assert len(a) != len(b) or not np.array_equal(a, b)


def test_durations_and_edges():
    for r, (lo, hi) in DUR.items():
        x = sfx.synth(_entry(r))
        assert lo <= len(x) / sfx.SR <= hi, r
        assert abs(x[0]) < 1e-3 and abs(x[-1]) < 1e-3, r
        assert np.max(np.abs(x)) == pytest.approx(0.5), r
        assert not np.isnan(x).any()


def _centroid(x):
    s = np.abs(np.fft.rfft(x, 8192))
    f = np.fft.rfftfreq(8192, 1 / sfx.SR)
    return float((s * f).sum() / s.sum())


def _rms(x):
    return float(np.sqrt(np.mean(x ** 2)))


def test_recipes_sound_different():
    pop, click = sfx.synth(_entry("pop")), sfx.synth(_entry("click"))
    assert _centroid(click) > _centroid(pop)
    w = sfx.synth(_entry("whoosh"))
    n = len(w)
    assert _rms(w[int(0.3 * n):int(0.7 * n)]) > _rms(w[:int(0.1 * n)])
    b = sfx.synth(_entry("bubble"))
    hop = sfx.SR // 100
    env = np.array([_rms(b[i:i + hop]) for i in range(0, len(b) - hop, hop)])
    peaks = [i for i in range(1, len(env) - 1) if env[i] > env[i - 1] and env[i] >= env[i + 1] and env[i] > 0.2 * env.max()]
    sep = [peaks[0]] if peaks else []
    for p in peaks[1:]:
        if p - sep[-1] >= 5:
            sep.append(p)
    assert len(sep) >= 3


@pytest.fixture
def chdir(tmp_path):
    d = tmp_path / "channels" / "kenh"
    d.mkdir(parents=True)
    (d / "sfx.yaml").write_text(yaml.safe_dump({"version": 1, "sounds": [
        {"name": "pop", "recipe": "pop", "gain_db": 0, "seed": 1},
        {"name": "pop nhẹ", "recipe": "pop", "gain_db": -4, "seed": 2}]}, allow_unicode=True), encoding="utf-8")
    return tmp_path / "channels"


def test_library_resolve_normalizes(chdir):
    lib = sfx.load_library("kenh", chdir)
    e = sfx.resolve("  Pop  NHẸ ", lib)
    assert e["recipe"] == "pop" and e["gain_db"] == -4
    assert sfx.resolve(unicodedata.normalize("NFD", "pop nhẹ"), lib)["gain_db"] == -4


def test_unknown_name_error(chdir):
    lib = sfx.load_library("kenh", chdir)
    with pytest.raises(sfx.SfxError, match="sấm sét"):
        sfx.resolve("sấm sét", lib)


def test_unknown_recipe_in_library(chdir):
    (chdir / "kenh" / "sfx.yaml").write_text("version: 1\nsounds:\n  - {name: x, recipe: sam, gain_db: 0, seed: 1}\n", encoding="utf-8")
    with pytest.raises(sfx.SfxError, match="sam"):
        sfx.load_library("kenh", chdir)


def test_channel_library_covers_sample_project():
    tl = yaml.safe_load((ROOT / "projects/vi-sao-nuoc-bien-man/05_timeline/timeline.yaml").read_text(encoding="utf-8"))
    lib = sfx.load_library("khi-kham-pha")
    assert tl["sfx"]
    for s in tl["sfx"]:
        sfx.synth(sfx.resolve(s["name"], lib))


def _syllables(dur=1.2, rate=4.0):
    t = np.arange(int(dur * sfx.SR)) / sfx.SR
    env = np.clip(np.sin(np.pi * rate * t), 0, None) ** 2
    carrier = np.sin(2 * np.pi * 180 * t) + 0.5 * np.sin(2 * np.pi * 900 * t) + 0.3 * np.sin(2 * np.pi * 2500 * t)
    return 0.4 * env * carrier, env


def test_split_source_name():
    assert sfx.split_source("giọng nhiễu: S03-04") == ("giọng nhiễu", "S03-04")
    assert sfx.split_source("pop") == ("pop", None)


def test_vocoded_needs_source():
    with pytest.raises(sfx.SfxError):
        sfx.synth(_entry("vocoded", bands=3))


def test_vocoded_keeps_rhythm_drops_pitch():
    src, env = _syllables()
    x = sfx.synth(_entry("vocoded", 5, bands=3), source=src)
    assert len(x) == len(src)
    assert np.max(np.abs(x)) == pytest.approx(0.5)
    w = sfx.SR // 50                                             # đường bao 20 ms
    e_out = np.sqrt(np.convolve(x ** 2, np.ones(w) / w, "same"))
    assert np.corrcoef(e_out, env)[0, 1] > 0.8                    # còn nhịp âm tiết
    spec = np.abs(np.fft.rfft(x))
    f = np.fft.rfftfreq(len(x), 1 / sfx.SR)
    peak = spec[(f > 170) & (f < 190)].max()
    around = spec[(f > 300) & (f < 700)].mean()
    assert peak < 20 * around                                     # không còn vạch cao độ 180 Hz
    assert np.array_equal(x, sfx.synth(_entry("vocoded", 5, bands=3), source=src))
    assert not np.array_equal(x, sfx.synth(_entry("vocoded", 6, bands=3), source=src))
