#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Củ sắn bạn luộc có chứa chất sinh ra xyanua' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/san-xyanua/06_animation/_src/ve_hinh.py [thư_mục_ra]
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
g = canh.g


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"
BV = "0 0 600 700"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
A = {}


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a = (x2 + head * math.cos(math.radians(ang + 150)), y2 + head * math.sin(math.radians(ang + 150)))
    b = (x2 + head * math.cos(math.radians(ang - 150)), y2 + head * math.sin(math.radians(ang - 150)))
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'



def keo(x, y, s=1.0, rot=0, col=Y):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M0 0 L90 -18 L95 -5 Z" fill="{W}"/><path d="M0 0 L90 18 L95 5 Z" fill="{W}"/>'
            f'<circle cx="-28" cy="-20" r="18" fill="none" stroke="{col}" stroke-width="10"/><circle cx="-28" cy="20" r="18" fill="none" stroke="{col}" stroke-width="10"/></g>')


def stomach(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -180 C-40 -120 -140 -100 -140 20 C-140 140 0 170 80 120 C140 80 140 0 100 -20 C60 -40 20 -20 0 -60 C-10 -90 0 -150 0 -180Z" fill="{O}"/>'
            f'<path d="M100 -20 C130 -10 170 20 180 60" stroke="{O}" stroke-width="40" fill="none"{RC}/></g>')


q = lambda x, y: f'<path d="M{x} {y} C{x} {y - 50} {x + 70} {y - 50} {x + 70} {y} C{x + 70} {y + 36} {x + 36} {y + 40} {x + 36} {y + 80}" stroke="{Y}" stroke-width="20" fill="none"{RC}/><circle cx="{x + 36}" cy="{y + 120}" r="12" fill="{Y}"/>'
A["A-DA-DAY-HOI"] = svg(BV, g("stomach", stomach(260, 380, 1.3)), g("q", q(430, 140)))
beads = "".join(f'<circle cx="{70 + i * 52}" cy="260" r="22" fill="{W}"/>' for i in range(10)) + f'<path d="M70 260 L540 260" stroke="{W}" stroke-width="6"/>'
pieces = "".join(f'<g transform="translate({90 + i * 110} 470) rotate({(i * 37) % 60 - 30})"><circle cx="0" cy="0" r="22" fill="{W}"/><circle cx="46" cy="0" r="22" fill="{W}"/><path d="M0 0 L46 0" stroke="{W}" stroke-width="6"/></g>' for i in range(4))
A["A-KEO-CAT"] = svg(BV, g("chain", beads), g("pieces", pieces), g("scis", keo(300, 330, 1.3, -90)))
tongue = f'<path d="M40 640 L40 420 C40 380 560 380 560 420 L560 640Z" fill="{O}"/>'
mucus = f'<path d="M40 420 C40 380 560 380 560 420 L560 450 C560 410 40 410 40 450Z" fill="{W}"/>'
A["A-LOP-NHAY"] = svg(BV, g("tongue", tongue), g("mucus", mucus), g("scis", keo(300, 260, 1.4, 90)))
chunk = f'<path d="M80 600 L520 600 L420 200 L180 200Z" fill="{Y}" fill-opacity="0.85"/>'
needles = "".join(f'<path d="M{x} {y} l{40 if i % 2 else -40} -50" stroke="{W}" stroke-width="7"{RC}/>' for i, (x, y) in enumerate(((220, 330), (300, 280), (380, 340), (260, 450), (350, 470), (420, 520), (190, 540))))
A["A-KIM"] = svg(BV, g("chunk", chunk), g("needles", needles))
leaf = f'<path d="M40 560 C200 420 420 420 560 300" stroke="{G}" stroke-width="40" fill="none"{RC}/>'
worm = "".join(f'<circle cx="{150 + i * 34}" cy="{470 - i * 6}" r="26" fill="{W}"/>' for i in range(5)) + f'<circle cx="320" cy="430" r="8" fill="{G}"/>'
A["A-SAU"] = svg(BV, g("leaf", leaf), g("worm", worm), g("scis", keo(430, 300, 1.2, 160)), g("x", f'<path d="M140 220 L220 300 M220 220 L140 300" stroke="{O}" stroke-width="18"{RC}/>'))
A["A-DA-DAY-KEO"] = svg(BV, g("stomach", stomach(260, 380, 1.3)), g("scis", keo(220, 380, 1.0, 20, W)), g("q", q(440, 120)))
wall = f'<rect x="40" y="420" width="520" height="220" fill="{O}"/>'
cells = "".join(f'<rect x="{50 + i * 64}" y="430" width="54" height="60" rx="14" fill="{O}" stroke="{W}" stroke-width="5"/>' for i in range(8))
shield = f'<rect x="40" y="360" width="520" height="60" rx="20" fill="{W}"/>'
A["A-KHIEN-NHAY"] = svg(BV, g("wall", wall), g("cells", cells), g("shield", shield), g("scis", keo(300, 200, 1.2, 90, Y)))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-DA-DAY-HOI": ["stomach", "q"], "A-KEO-CAT": ["chain", "pieces", "scis"], "A-LOP-NHAY": ["tongue", "mucus", "scis"],
          "A-KIM": ["chunk", "needles"], "A-SAU": ["leaf", "worm", "scis", "x"], "A-DA-DAY-KEO": ["stomach", "scis", "q"],
          "A-KHIEN-NHAY": ["wall", "cells", "shield", "scis"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
PO = lambda layer, lo, p: {"layer": layer, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-DA-DAY-HOI": [BOB("q", 24, 0, 0.9), BOB("stomach", 8, 0, 1.4)],
    "A-KEO-CAT": [BOB("scis", 40, 60, 0.7), BOB("pieces", 20, 0, 0.9), TW("chain", 0.5, 1.0)],
    "A-LOP-NHAY": [PO("mucus", 0.2, 0.9), BOB("scis", 30, 40, 0.7), BOB("tongue", 6, 0, 1.4)],
    "A-KIM": [TW("needles", 0.3, 0.6), BOB("needles", 14, 0, 0.8), BOB("chunk", 6, 0, 1.4)],
    "A-SAU": [BOB("worm", 24, 0, 0.9), BOB("scis", 30, 30, 0.7), PO("x", 0.3, 0.8)],
    "A-DA-DAY-KEO": [BOB("scis", 30, 40, 0.7), BOB("q", 24, 0, 0.9), BOB("stomach", 6, 0, 1.4)],
    "A-KHIEN-NHAY": [BOB("scis", 40, 0, 0.6), BOB("cells", 16, 0, 1.0), PO("shield", 0.5, 0.9)],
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
