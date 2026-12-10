"""Sinh vân tay giống thật: vân móc (loop) = đường đồng mức khoảng cách tới một tia; vân xoáy (whorl) = xoắn ốc r − s·θ/2π."""
import math, numpy as np
from skimage import measure
_n = [0]

def fprint(cx, cy, rx, ry, kind="loop", rot=0, col="#5E5E66", sw=1.6, ridges=11, seed=1, op=0.9):
    N = 220
    u = np.linspace(-1.15, 1.15, N); U, V = np.meshgrid(u, u)
    rng = np.random.default_rng(seed)
    # nhiễu uốn nhẹ cho tự nhiên
    U2 = U + 0.03 * np.sin(5 * V + rng.uniform(0, 6)) ; V2 = V + 0.03 * np.sin(4 * U + rng.uniform(0, 6))
    sp = 2.0 / ridges
    if kind == "whorl":
        R = np.hypot(U2 * 1.1, (V2 + 0.05) * 1.25 + 0.12 * U2 ** 2)
        F = R / sp
    else:
        a = math.radians(-60 if kind == "loop" else -120)   # tia đi xuống chéo
        ox, oy = 0.0, -0.15
        dx, dy = math.cos(a), math.sin(a)
        px, py = U2 - ox, V2 - oy
        t = np.clip(px * dx + py * dy, 0, None)
        D = np.hypot(px - t * dx, py - t * dy)
        # xa lõi: uốn dần thành vân cung chạy ngang
        F = D / sp + 0.0 * V2
    lv = np.arange(math.floor(F.min()) + 0.5, F.max(), 1.0)
    cr = math.cos(math.radians(rot)); sr = math.sin(math.radians(rot))
    paths = []
    for L in lv:
        for c in measure.find_contours(F, L):
            if len(c) < 6: continue
            c = c[:: 2]
            pts = []
            for (i, j) in c:
                x = u[0] + (u[-1] - u[0]) * j / (N - 1); y = u[0] + (u[-1] - u[0]) * i / (N - 1)
                X, Y = x * rx, -y * ry
                pts.append((cx + X * cr - Y * sr, cy + X * sr + Y * cr))
            paths.append("M" + " L".join(f"{p[0]:.1f} {p[1]:.1f}" for p in pts))
    _n[0] += 1; cid = f"fp{_n[0]}"
    clip = f'<clipPath id="{cid}"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" transform="rotate({rot} {cx} {cy})"/></clipPath>'
    d = " ".join(paths)
    return f'<defs>{clip}</defs><g clip-path="url(#{cid})"><path d="{d}" stroke="{col}" stroke-opacity="{op}" stroke-width="{sw}" fill="none" stroke-linecap="round" stroke-linejoin="round"/></g>'
