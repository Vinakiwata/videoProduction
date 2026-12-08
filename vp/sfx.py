"""Tool 09 — Tiếng động (SFX) tự tổng hợp bằng code: âm gốc, tất định, không lo bản quyền.
Kho tên của kênh: channels/<kênh>/sfx.yaml ánh xạ tên trong storyboard → công thức + tham số + mức âm.
Thiết kế: docs/superpowers/specs/2026-11-28-tool-mix-design.md"""
from __future__ import annotations

import re
import unicodedata
from pathlib import Path
from typing import Callable

import numpy as np
import yaml
from scipy.signal import butter, iirpeak, lfilter

from vp.channel import CHANNELS_DIR

SR = 48000
FADE_S = 0.005
PEAK = 0.5


class SfxError(ValueError):
    pass


def _t(dur: float) -> np.ndarray:
    return np.arange(int(round(dur * SR))) / SR


def _pop(p: dict, seed: int) -> np.ndarray:
    """Bóp bong bóng: sine trượt cao độ xuống, tắt nhanh."""
    dur, f0 = float(p.get("dur", 0.09)), float(p.get("f0", 520))
    t = _t(dur)
    f = f0 * (0.5 ** (t / dur))                      # trượt xuống một quãng tám
    ph = 2 * np.pi * np.cumsum(f) / SR
    env = (1 - np.exp(-t / 0.002)) * np.exp(-t / float(p.get("decay", 0.022)))
    return np.sin(ph) * env


def _click(p: dict, seed: int) -> np.ndarray:
    """Tick ngắn, cao (nút bấm)."""
    dur, f = float(p.get("dur", 0.022)), float(p.get("freq", 2600))
    t = _t(dur)
    t0 = 0.006
    env = np.exp(-np.abs(t - t0) / 0.0018)
    noise = np.random.default_rng(seed).standard_normal(len(t))
    b, a = butter(2, 3000 / (SR / 2), "high")
    return np.sin(2 * np.pi * f * t) * env + 0.3 * lfilter(b, a, noise) * env


def _whoosh(p: dict, seed: int) -> np.ndarray:
    """Vụt qua: nhiễu lọc dải quét tần số, phồng ở giữa rồi tắt."""
    dur = float(p.get("dur", 0.45))
    f_lo, f_hi = float(p.get("f_lo", 400)), float(p.get("f_hi", 2400))
    n = int(round(dur * SR))
    noise = np.random.default_rng(seed).standard_normal(n)
    out = np.zeros(n)
    blk, zi = 256, np.zeros(2)
    for i in range(0, n, blk):
        u = (i + blk / 2) / n
        fc = f_lo * (f_hi / f_lo) ** np.sin(np.pi * u)       # lên rồi xuống
        b, a = iirpeak(fc / (SR / 2), Q=2.5)
        out[i:i + blk], zi = lfilter(b, a, noise[i:i + blk], zi=zi)
    t = np.arange(n) / n
    return out * np.sin(np.pi * t) ** 2


def _crackle(p: dict, seed: int) -> np.ndarray:
    """Lách tách: chuỗi xung nhỏ thưa, ngẫu nhiên (hạt muối bong ra)."""
    dur, count = float(p.get("dur", 0.8)), int(p.get("count", 22))
    rng = np.random.default_rng(seed)
    n = int(round(dur * SR))
    out = np.zeros(n)
    b, a = butter(2, 1800 / (SR / 2), "high")
    for _ in range(count):
        L = int(rng.uniform(0.0015, 0.004) * SR)
        start = int(rng.uniform(0.01, dur - 0.01) * SR - L)
        start = max(0, start)
        burst = lfilter(b, a, rng.standard_normal(L)) * np.exp(-np.arange(L) / (0.25 * L))
        out[start:start + L] += burst[: n - start] * rng.uniform(0.3, 1.0)
    return out


def _bubble(p: dict, seed: int) -> np.ndarray:
    """Róc rách: các bọt nước — sine cao độ đi lên, cách nhau ngẫu nhiên."""
    dur = float(p.get("dur", 1.5))
    rng = np.random.default_rng(seed)
    n = int(round(dur * SR))
    out = np.zeros(n)
    t0 = 0.03
    while t0 < dur - 0.1:
        L = rng.uniform(0.04, 0.08)
        t = _t(L)
        f = rng.uniform(350, 900) * (1.7 ** (t / L))
        ph = 2 * np.pi * np.cumsum(f) / SR
        env = (1 - np.exp(-t / 0.003)) * np.exp(-t / (0.35 * L))
        s = int(t0 * SR)
        seg = np.sin(ph) * env * rng.uniform(0.5, 1.0)
        out[s:s + len(seg)] += seg[: n - s]
        t0 += rng.uniform(0.12, 0.26)
    return out


def _vocoded(p: dict, seed: int, source: np.ndarray | None = None) -> np.ndarray:
    """Giọng nhiễu (noise vocoder): giữ đường bao từng dải của giọng nguồn, thay âm bằng ồn cùng dải.
    Còn nhịp và độ to, mất cao độ và phần lớn âm sắc — nghe lần đầu khó hiểu, biết chữ rồi thì 'nghe ra'."""
    if source is None or len(source) == 0:
        raise SfxError("Công thức 'vocoded' cần giọng nguồn: ghi tên dạng '<tên>: <mã đoạn giọng>'")
    x = np.asarray(source, dtype=np.float64)
    bands = int(p.get("bands", 3))
    edges = np.geomspace(float(p.get("lo_hz", 100)), float(p.get("hi_hz", 6000)), bands + 1)
    be, ae = butter(2, float(p.get("env_hz", 30)) / (SR / 2))
    noise = np.random.default_rng(seed).standard_normal(len(x))
    out = np.zeros(len(x))
    for lo, hi in zip(edges[:-1], edges[1:]):
        b, a = butter(3, [lo / (SR / 2), hi / (SR / 2)], btype="band")
        env = np.clip(lfilter(be, ae, np.abs(lfilter(b, a, x))), 0, None)
        out += env * lfilter(b, a, noise)
    return out


RECIPES: dict[str, Callable[..., np.ndarray]] = {
    "pop": _pop, "click": _click, "whoosh": _whoosh, "crackle": _crackle, "bubble": _bubble, "vocoded": _vocoded}
SOURCE_RECIPES = {"vocoded"}


def split_source(name: str) -> tuple[str, str | None]:
    """'giọng nhiễu: S03-04' → ('giọng nhiễu', 'S03-04'); tên thường → (tên, None)."""
    m = re.match(r"^(.*?):\s*(S\d{2,3}-\d{2})\s*$", str(name))
    return (m.group(1).strip(), m.group(2)) if m else (str(name), None)


def fade_edges(x: np.ndarray, fade_s: float = FADE_S) -> np.ndarray:
    k = min(int(round(fade_s * SR)), len(x) // 2)
    if k > 0:
        ramp = 0.5 - 0.5 * np.cos(np.linspace(0, np.pi, k))
        x = x.copy()
        x[:k] *= ramp
        x[-k:] *= ramp[::-1]
    return x


def norm_name(s: str) -> str:
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", str(s))).strip().casefold()


def load_library(channel: str, channels_dir: Path | None = None) -> dict[str, dict]:
    path = Path(channels_dir or CHANNELS_DIR) / channel / "sfx.yaml"
    if not path.is_file():
        raise SfxError(f"Kênh '{channel}' chưa có kho tiếng động {path}")
    data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
    lib = {}
    for s in data.get("sounds") or []:
        if s.get("recipe") not in RECIPES:
            raise SfxError(f"sfx.yaml: '{s.get('name')}' dùng công thức lạ '{s.get('recipe')}' "
                           f"(có: {', '.join(RECIPES)})")
        lib[norm_name(s["name"])] = {"name": s["name"], "recipe": s["recipe"], "params": s.get("params") or {},
                                     "gain_db": float(s.get("gain_db", 0)), "seed": int(s.get("seed", 0))}
    return lib


def resolve(name: str, lib: dict) -> dict:
    e = lib.get(norm_name(split_source(name)[0]))
    if e is None:
        raise SfxError(f"Chưa có tiếng động '{name}' trong kho sfx.yaml của kênh")
    return e


def synth(entry: dict, source: np.ndarray | None = None) -> np.ndarray:
    """Âm của một mục kho: float64 mono 48 kHz, đỉnh 0,5, fade 5 ms hai đầu. `source`: giọng nguồn cho 'vocoded'."""
    args = (entry.get("params") or {}, int(entry.get("seed", 0)))
    x = RECIPES[entry["recipe"]](*args, source) if entry["recipe"] in SOURCE_RECIPES else RECIPES[entry["recipe"]](*args)
    x = fade_edges(np.asarray(x, dtype=np.float64))
    m = np.max(np.abs(x))
    return x * (PEAK / m) if m > 0 else x
