#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Con vật này thải ra phân hình khối vuông' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/wombat-phan-vuong/06_animation/_src/ve_hinh.py [thư_mục_ra]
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







def box(x, y, a, col=O):
    return (f'<g transform="translate({x} {y})"><path d="M0 0 L{a} {-a * 0.5} L{a} {a * 0.6} L0 {a * 1.1}Z" fill="{col}"/>'
            f'<path d="M0 0 L{-a} {-a * 0.5} L{-a} {a * 0.6} L0 {a * 1.1}Z" fill="{D}"/><path d="M0 0 L{a} {-a * 0.5} L0 {-a} L{-a} {-a * 0.5}Z" fill="{Y}"/></g>')


tube = f'<rect x="60" y="250" width="240" height="160" rx="80" fill="{W}" fill-opacity="0.25" stroke="{W}" stroke-width="8"/>'
A["A-ONG-KHOI"] = svg(BV, g("tube", tube), g("box", box(450, 330, 90)), g("q", f'<path d="M270 520 C270 480 330 480 330 520 C330 550 300 552 300 580" stroke="{Y}" stroke-width="16" fill="none"{RC}/><circle cx="300" cy="620" r="10" fill="{Y}"/>'))
A["A-LO"] = svg(BV, g("hole", f'<circle cx="300" cy="340" r="150" fill="{W}" fill-opacity="0.2" stroke="{W}" stroke-width="10"/><rect x="215" y="255" width="170" height="170" fill="none" stroke="{Y}" stroke-width="10" stroke-dasharray="20 14"/>'),
                g("x", f'<path d="M120 160 L480 520 M480 160 L120 520" stroke="{O}" stroke-width="24"{RC}/>'))
gut = f'<path d="M40 340 C140 200 240 480 340 340 S520 260 560 340" stroke="{W}" stroke-width="80" fill="none" stroke-opacity="0.3"{RC}/>'
blobs = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{D}"/>' for x, y in ((90, 300), (170, 300), (250, 370)))
cubes2 = "".join(box(x, y, 20) for x, y in ((420, 320), (510, 330)))
A["A-RUOT"] = svg(BV, g("gut", gut), g("blobs", blobs), g("glow", f'<ellipse cx="470" cy="330" rx="110" ry="80" fill="{Y}" fill-opacity="0.3"/>'), g("cubes", cubes2))
wall = "".join(f'<rect x="{80 + 55 * k}" y="{180 if k % 2 else 190}" width="50" height="{300 if k % 2 else 280}" rx="10" fill="{D if k % 2 else W}" fill-opacity="{1 if k % 2 else 0.5}"/>' for k in range(8))
A["A-BONG"] = svg(BV, g("wall", wall), g("balloon", f'<ellipse cx="300" cy="330" rx="200" ry="90" fill="{O}" fill-opacity="0.85"/>'))


def ring(rot):
    o = f'<g transform="translate(300 340) rotate({rot})">'
    for k in range(8):
        col = D if k % 2 else W
        o += f'<path d="M0 0 L{200 * __import__("math").cos(k * 0.785):.0f} {200 * __import__("math").sin(k * 0.785):.0f} A200 200 0 0 1 {200 * __import__("math").cos((k + 1) * 0.785):.0f} {200 * __import__("math").sin((k + 1) * 0.785):.0f}Z" fill="{col}" fill-opacity="{1 if k % 2 else 0.4}"/>'
    return o + "</g>"


A["A-CAT-RUOT"] = svg(BV, g("ring", ring(22)), g("core", f'<rect x="230" y="270" width="140" height="140" rx="14" fill="{O}"/>'), g("round", f'<circle cx="300" cy="340" r="90" fill="{O}" fill-opacity="0.35"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-ONG-KHOI": ["tube", "box", "q"], "A-LO": ["hole", "x"], "A-RUOT": ["gut", "blobs", "glow", "cubes"], "A-BONG": ["wall", "balloon"],
          "A-CAT-RUOT": ["ring", "core", "round"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-ONG-KHOI": [BOB("q", 20, 0, 0.9), BOB("box", 14, 0, 1.2), BOB("tube", 10, 0, 1.6)],
    "A-LO": [{"layer": "x", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.8}, BOB("hole", 12, 0, 1.4)],
    "A-RUOT": [BOB("blobs", 0, 30, 1.2), BOB("cubes", 0, 20, 1.2), {"layer": "glow", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.9}],
    "A-BONG": [{"layer": "balloon", "recipe": "pulse_opacity", "lo": 0.5, "hi": 1.0, "period_s": 0.9}, BOB("balloon", 0, 20, 1.0), BOB("wall", 10, 0, 1.4)],
    "A-CAT-RUOT": [{"layer": "ring", "recipe": "rotate", "center": [300, 340], "period_s": 6}, {"layer": "round", "recipe": "pulse_opacity", "lo": 0.0, "hi": 1.0, "period_s": 1.2}, BOB("core", 10, 0, 1.2)],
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
