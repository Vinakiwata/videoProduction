#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Bướu lạc đà không chứa một giọt nước nào' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/buou-lac-da/06_animation/_src/ve_hinh.py [thư_mục_ra]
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





RED = "#E63946"


def cell_round(x, y, r, col=O):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle cx="{x}" cy="{y}" r="{r * 0.45:.0f}" fill="{W}" fill-opacity="0.3"/>'


def cell_oval(x, y, rx, ry, col=O, rot=0):
    return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse rx="{rx}" ry="{ry}" fill="{col}"/><ellipse rx="{rx * 0.5:.0f}" ry="{ry * 0.35:.0f}" fill="{W}" fill-opacity="0.3"/></g>'


stom = (f'<ellipse cx="200" cy="330" rx="120" ry="100" fill="{O}"/><ellipse cx="370" cy="300" rx="80" ry="70" fill="{O}" fill-opacity="0.8"/>'
        f'<ellipse cx="420" cy="430" rx="70" ry="56" fill="{O}" fill-opacity="0.6"/>')
xm = f'<path d="M120 160 L480 540 M480 160 L120 540" stroke="{W}" stroke-width="22"{RC}/>'
A["A-DA-DAY"] = svg(BV, g("stom", stom), g("x", xm))
hump = (f'<path d="M80 520 C90 300 200 160 300 160 C400 160 510 300 520 520Z" fill="{W}"/>'
        f'<path d="M120 500 C130 320 220 210 300 210 C380 210 470 320 480 500Z" fill="{Y}"/>')
A["A-BUOU-MO"] = svg(BV, g("hump", hump), g("blobs", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}" fill-opacity="0.45"/>' for x, y, r in ((220, 380, 30), (340, 330, 24), (300, 450, 36), (400, 420, 22)))))
A["A-HC-HAI"] = svg(BV, g("round", cell_round(170, 350, 110)), g("oval", cell_oval(440, 350, 130, 66)))
tube = f'<path d="M0 240 L600 240 M0 460 L600 460" stroke="{W}" stroke-width="12"/>'
stuck = "".join(cell_round(60 + 70 * k, 350 + (k % 2) * 20 - 10, 44) for k in range(4))
flow = "".join(cell_oval(380 + 90 * k, 350, 50, 24) for k in range(3))
A["A-HC-ONG"] = svg(BV, g("tube", tube), g("stuck", stuck), g("flow", flow))
A["A-HC-PHONG"] = svg(BV, g("small", f'<g opacity="0.4">{cell_oval(300, 350, 110, 56)}</g>'), g("big", cell_oval(300, 350, 230, 116)),
                      g("arrows", "".join(arrow(x1, y1, x2, y2, W, 8, 20) for x1, y1, x2, y2 in ((300, 280, 300, 200), (300, 420, 300, 500), (180, 350, 90, 350), (420, 350, 510, 350)))))
burst = (cell_round(300, 300, 150) + f'<path d="M300 150 L280 230 L320 280 L290 360 L310 450" stroke="{NV}" stroke-width="14" fill="none"{RC}/>')
frag = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}"/>' for x, y, r in ((110, 160, 22), (500, 170, 18), (90, 460, 16), (520, 470, 24)))
A["A-HC-VO"] = svg("0 0 600 600", g("cell", burst), g("frag", frag))
mini_hump = f'<path d="M140 420 C150 260 230 180 300 180 C370 180 450 260 460 420Z" fill="{Y}"/>'
gauge = f'<rect x="490" y="200" width="60" height="320" rx="14" fill="none" stroke="{W}" stroke-width="8"/><rect x="500" y="470" width="40" height="40" rx="8" fill="{N}"/>'
A["A-MO-NUOC"] = svg(BV, g("hump", mini_hump), g("drop", f'<path transform="translate(300 520)" d="M0 -30 C10 -12 20 0 20 12 C20 24 10 30 0 30 C-10 30 -20 24 -20 12 C-20 0 -10 -12 0 -30Z" fill="{N}"/>'), g("gauge", gauge))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-DA-DAY": ["stom", "x"], "A-BUOU-MO": ["hump", "blobs"], "A-HC-HAI": ["round", "oval"], "A-HC-ONG": ["tube", "stuck", "flow"],
          "A-HC-PHONG": ["small", "big", "arrows"], "A-MO-NUOC": ["hump", "drop", "gauge"], "A-HC-VO": ["cell", "frag"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-DA-DAY": [BOB("stom", 12, 0, 1.4), {"layer": "x", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.8}],
    "A-BUOU-MO": [BOB("blobs", 16, 10, 1.2), BOB("hump", 8, 0, 2.0)],
    "A-HC-HAI": [BOB("round", 20, 0, 1.2), BOB("oval", 20, 0, 1.2)],
    "A-HC-ONG": [BOB("stuck", 4, 4, 0.5), {"layer": "flow", "recipe": "rise", "dx": 180, "dy": 0, "period_s": 1.0}],
    "A-HC-PHONG": [{"layer": "big", "recipe": "pulse_opacity", "lo": 0.5, "hi": 1.0, "period_s": 0.9}, TW("arrows", 0.2, 0.6), BOB("big", 14, 0, 1.2)],
    "A-HC-VO": [{"layer": "cell", "recipe": "pulse_opacity", "lo": 0.5, "hi": 1.0, "period_s": 0.5}, BOB("frag", 24, 24, 0.8)],
    "A-MO-NUOC": [BOB("drop", 30, 0, 1.0), TW("gauge", 0.4, 0.8), BOB("hump", 6, 0, 2.0)],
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
