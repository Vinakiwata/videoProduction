#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Cá heo ngủ mà vẫn bơi' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ca-heo-ngu/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import math
import random
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G, NV = "#FD8305", "#669F2D", "#0B3D91"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
svg, g = canh.svg, canh.g
BV = "0 0 600 700"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
A = {}


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a = (x2 + head * math.cos(math.radians(ang + 150)), y2 + head * math.sin(math.radians(ang + 150)))
    b = (x2 + head * math.cos(math.radians(ang - 150)), y2 + head * math.sin(math.radians(ang - 150)))
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'











clock = (f'<circle cx="300" cy="260" r="170" fill="{W}"/>' + "".join(f'<circle cx="{300 + 140 * __import__("math").sin(k * 0.5236):.0f}" cy="{260 - 140 * __import__("math").cos(k * 0.5236):.0f}" r="10" fill="{N}"/>' for k in range(12))
         + f'<path d="M300 260 L300 150 M300 260 L370 300" stroke="{N}" stroke-width="14"{RC}/>')
arc8 = f'<path d="M300 90 A170 170 0 1 1 152 345 L300 260Z" fill="{Y}" fill-opacity="0.45"/>'
wave = f'<path d="M60 560 C100 500 140 620 180 560 C220 500 260 620 300 560 C340 500 380 620 420 560 C460 500 500 620 540 560" stroke="{O}" stroke-width="14" fill="none"{RC}/>'
A["A-DONG-HO-8"] = svg(BV, g("clock", clock), g("arc", arc8), g("wave", wave))


def nao(left_sleep=True):
    lc, rc = (N, Y) if left_sleep else (Y, N)
    L = f'<path d="M296 140 C220 120 120 170 100 260 C80 350 130 440 210 460 C250 470 280 460 296 450Z" fill="{lc}"/>'
    R = f'<path d="M304 140 C380 120 480 170 500 260 C520 350 470 440 390 460 C350 470 320 460 304 450Z" fill="{rc}"/>'
    slow = f'<path d="M120 560 C170 500 220 620 270 560" stroke="{lc}" stroke-width="14" fill="none"{RC}/>'
    fast = f'<path d="M330 560 l20 -30 l20 60 l20 -60 l20 60 l20 -60 l20 30" stroke="{rc}" stroke-width="10" fill="none"{RC}/>'
    return L, R, slow, fast


L, R, sl, fa = nao(True)
A["A-NAO-DOI"] = svg(BV, g("left", L), g("right", R), g("slow", sl), g("fast", fa))
L2, R2, sl2, fa2 = nao(False)
swap = f'<path d="M220 40 C260 0 340 0 380 40" stroke="{W}" stroke-width="12" fill="none"{RC}/><path d="M380 40 l-30 -6 l14 26Z" fill="{W}"/>'
A["A-DOI-CA"] = svg("0 -40 600 740", g("left", L2), g("right", R2), g("waves", sl2 + fa2), g("swap", swap))


A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-DONG-HO-8": ["clock", "arc", "wave"], "A-NAO-DOI": ["left", "right", "slow", "fast"], "A-DOI-CA": ["left", "right", "waves", "swap"],
          "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-DONG-HO-8": [BOB("wave", 10, 60, 0.9), TW("arc", 0.3, 1.0), BOB("clock", 8, 0, 1.4)],
    "A-NAO-DOI": [BOB("slow", 6, 30, 1.6), BOB("fast", 6, 30, 0.4), TW("right", 0.6, 0.5), BOB("left", 6, 0, 1.6)],
    "A-DOI-CA": [{"layer": "swap", "recipe": "pulse_opacity", "lo": 0.2, "hi": 1.0, "period_s": 0.7}, BOB("swap", 20, 0, 0.7), TW("left", 0.6, 0.5), BOB("waves", 6, 30, 0.8)],
}

A.update(canh.S)
LAYERS.update(canh.LAYERS)
MOTION.update(canh.MOTION)
if __name__ == "__main__":
    import re as _re
    import yaml
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    sbf = Path(__file__).resolve().parents[2] / "02_design" / "storyboard.yaml"
    used = {a["id"] for a in yaml.safe_load(sbf.read_text(encoding="utf-8"))["assets"]} if sbf.is_file() and out == OUT else set(A)
    for f in out.glob("*.svg"):
        if f.stem not in used:
            f.unlink()
    A = {k: v for k, v in A.items() if k in used}
    for k in list(A):
        v = A[k]
        m = _re.match(r'(<svg[^>]*viewBox="([\d.\- ]+)"[^>]*>\n)', v)
        x0, y0, w0, h0 = m.group(2).split()
        cid = "clip-" + k.lower()
        A[k] = (m.group(1) + f'<defs><clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w0}" height="{h0}"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">\n' + v[m.end():].replace("\n</svg>", "\n</g>\n</svg>"))
    for k, v in A.items():
        (out / f"{k}.svg").write_text(v, encoding="utf-8")
    man_f = out.parent / "assets.yaml"
    if man_f.is_file() and out == OUT:
        man = yaml.safe_load(man_f.read_text(encoding="utf-8"))
        for a in man["assets"]:
            if a["id"] in LAYERS:
                a["layers"] = LAYERS[a["id"]]
            if a["id"] in MOTION:
                a["motion"] = MOTION[a["id"]]
        man_f.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print(f"Đã vẽ {len(A)} hình vào {out}")
