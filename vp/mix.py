"""Tool 09 — Trộn bằng numpy: stem giọng + stem SFX đặt đúng mẫu theo khung của timeline, đo độ to K-weighted (BS.1770).
Thiết kế: docs/superpowers/specs/2026-11-28-tool-mix-design.md"""
from __future__ import annotations

import math
import re
import tempfile
from pathlib import Path

import numpy as np
from scipy.io import wavfile
from scipy.signal import lfilter

from vp import sfx
from vp.checks.media import ffmpeg_filter_log

SR = sfx.SR
SFX_BELOW_VOICE_LU = 8.0
DUCK_DB = 4.0
ACTIVE_DBFS = -45.0
FADE_IN_S, FADE_OUT_S = 0.010, 0.250

# BS.1770-4, hệ số K-weighting cho 48 kHz
_K1 = ([1.53512485958697, -2.69169618940638, 1.19839281085285], [1.0, -1.69065929318241, 0.73248077421585])
_K2 = ([1.0, -2.0, 1.0], [1.0, -1.99004745483398, 0.99007225036621])


class MixError(RuntimeError):
    pass


def n_samples(tl: dict) -> int:
    return int(round(int(tl["total_frames"]) / float(tl["fps"]) * SR))


def at_sample(frame: int, fps: float) -> int:
    return int(round(int(frame) / float(fps) * SR))


def read_mono(path: Path) -> np.ndarray:
    """WAV 48 kHz mono → float64 [-1, 1]. Sai tần số mẫu hay số kênh thì báo lỗi, không tự đổi."""
    try:
        sr, data = wavfile.read(str(path))
    except (OSError, ValueError) as e:
        raise MixError(f"Không đọc được {path.name}: {e}") from e
    if sr != SR or data.ndim != 1:
        raise MixError(f"{path.name}: cần WAV {SR} Hz mono, file là {sr} Hz, {1 if data.ndim == 1 else data.shape[1]} kênh")
    if data.dtype == np.int16:
        return data.astype(np.float64) / 32768
    if data.dtype == np.int32:
        return data.astype(np.float64) / 2147483648
    return data.astype(np.float64)


def voice_stem(project: Path, tl: dict) -> np.ndarray:
    """Giọng đặt đúng khung của timeline (cùng luật với 07_presentation/audio/voice.wav)."""
    n = n_samples(tl)
    out = np.zeros(n)
    for v in tl.get("voice") or []:
        x = read_mono(Path(project) / v["file"])
        s = at_sample(v["start_frame"], tl["fps"])
        if s < n:
            k = min(len(x), n - s)
            out[s:s + k] += x[:k]
    return out


def kweight(x: np.ndarray) -> np.ndarray:
    return lfilter(*_K2, lfilter(*_K1, x))


def _lufs(ms: float) -> float:
    return -0.691 + 10 * math.log10(ms) if ms > 0 else -120.0


def clip_lufs(x: np.ndarray) -> float:
    """Độ to (không gate) của một đoạn âm ngắn."""
    y = kweight(np.asarray(x, dtype=np.float64))
    return _lufs(float(np.mean(y ** 2))) if len(y) else -120.0


def integrated_lufs(x: np.ndarray) -> float:
    """Độ to tích phân có gate (ffmpeg ebur128) — cùng cách đo với cổng."""
    with tempfile.TemporaryDirectory() as d:
        p = Path(d) / "x.wav"
        wavfile.write(str(p), SR, np.asarray(x, dtype=np.float32))
        log = ffmpeg_filter_log(p, ["-af", "ebur128"])
    m = re.search(r"I:\s+(-?[\d.]+|-inf) LUFS", log[log.rfind("Summary:"):])
    return float(m.group(1)) if m and m.group(1) != "-inf" else -120.0


def max_short_term(x: np.ndarray, win_s: float = 0.4, hop_s: float = 0.1) -> float:
    y2 = kweight(np.asarray(x, dtype=np.float64)) ** 2
    w, h = int(win_s * SR), int(hop_s * SR)
    if len(y2) <= w:
        return _lufs(float(np.mean(y2))) if len(y2) else -120.0
    c = np.concatenate([[0.0], np.cumsum(y2)])
    starts = np.arange(0, len(y2) - w + 1, h)
    return _lufs(float(np.max((c[starts + w] - c[starts]) / w)))


def voice_active(voice: np.ndarray, start: int, length: int) -> bool:
    seg = voice[start:start + length]
    w = int(0.05 * SR)
    thr = 10 ** (ACTIVE_DBFS / 20)
    for i in range(0, max(1, len(seg) - w + 1), w // 2):
        part = seg[i:i + w]
        if len(part) and math.sqrt(float(np.mean(part ** 2))) > thr:
            return True
    return False


def voice_source(project: Path | None, tl: dict, seg_id: str | None) -> np.ndarray | None:
    """Giọng của một đoạn trong timeline — nguồn cho SFX dạng '<tên>: <mã đoạn>'."""
    if seg_id is None:
        return None
    if project is None:
        raise sfx.SfxError(f"Tiếng động cần giọng nguồn {seg_id} nhưng không có thư mục dự án")
    for v in tl.get("voice") or []:
        if v.get("segment") == seg_id:
            return read_mono(Path(project) / v["file"])
    raise sfx.SfxError(f"Không có đoạn giọng {seg_id} trong timeline để làm nguồn tiếng động")


def sfx_stem(tl: dict, lib: dict, voice: np.ndarray, voice_lufs: float,
             project: Path | None = None) -> tuple[np.ndarray, list[dict]]:
    """Đặt mọi SFX của timeline. Mức = giọng − 8 LU + gain của kho, hạ thêm 4 dB nếu đang có lời."""
    n = n_samples(tl)
    out = np.zeros(n)
    placed = []
    for item in tl.get("sfx") or []:
        if item.get("event") == "loop":
            raise MixError(f"Tiếng động '{item['name']}' ({item.get('shot')}) dùng sự kiện 'loop' — Tool mix chưa hỗ trợ SFX lặp")
        e = sfx.resolve(item["name"], lib)
        src_id = sfx.split_source(item["name"])[1]
        if e["recipe"] in sfx.SOURCE_RECIPES and src_id is None:
            raise sfx.SfxError(f"Tiếng động '{item['name']}' dùng công thức '{e['recipe']}': ghi tên dạng '<tên>: <mã đoạn giọng>'")
        x = sfx.synth(e, voice_source(project, tl, src_id) if e["recipe"] in sfx.SOURCE_RECIPES else None)
        s = at_sample(item["frame"], tl["fps"])
        k = max(0, min(len(x), n - s))
        ducked = voice_active(voice, s, k) if k else False
        target = voice_lufs - SFX_BELOW_VOICE_LU + e["gain_db"] - (DUCK_DB if ducked else 0.0)
        applied = target - clip_lufs(x)
        y = x * 10 ** (applied / 20)
        truncated = k < len(x)
        if truncated and k > 0:
            y = y[:k].copy()
            f = min(int(sfx.FADE_S * SR), k)
            y[-f:] *= np.linspace(1, 0, f)
        if k:
            out[s:s + k] += y[:k]
        placed.append({"name": item["name"], "recipe": e["recipe"], "shot": item.get("shot"), "event": item.get("event"),
                       "frame": int(item["frame"]), "sample": s, "target_lufs": round(target, 3),
                       "gain_db": round(applied, 3), "ducked": bool(ducked), "truncated": bool(truncated),
                       **({"source": src_id} if src_id else {})})
    return out, placed


def finish(x: np.ndarray) -> np.ndarray:
    """Fade vào 10 ms, fade ra 250 ms cho cả bài."""
    y = np.asarray(x, dtype=np.float64).copy()
    a, b = min(int(FADE_IN_S * SR), len(y)), min(int(FADE_OUT_S * SR), len(y))
    if a:
        y[:a] *= np.linspace(0, 1, a, endpoint=False)
    if b:
        y[-b:] *= np.linspace(1, 0, b)
    return y
