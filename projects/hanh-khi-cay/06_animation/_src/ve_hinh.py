#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Củ hành bắn sương làm bạn khóc' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/hanh-khi-cay/06_animation/_src/ve_hinh.py [thư_mục_ra]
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










cell = f'<rect x="80" y="140" width="440" height="420" rx="60" fill="{W}"/>'
wall = f'<path d="M300 150 L300 550" stroke="{D}" stroke-width="14"{RC}/>'
two = "".join(f'<circle cx="{300 - a}" cy="{b}" r="20" fill="{D}"/><circle cx="{300 + a}" cy="{b}" r="20" fill="{O}"/>' for a, b in ((70, 220), (130, 300), (90, 400), (150, 480)))
third = "".join(f'<circle cx="{x}" cy="{y}" r="24" fill="{Y}" stroke="{D}" stroke-width="6"/>' for x, y in ((230, 500), (370, 200)))
A["A-BA-CHAT"] = svg(BV, g("cell", cell), g("wall", wall), g("dots", two), g("third", third))
wall2 = f'<path d="M300 150 L286 250 L314 350 L288 450 L300 550" stroke="{D}" stroke-width="14" fill="none" stroke-dasharray="40 30"{RC}/>'
mix = "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="{c}"/>' for x, y, c in ((230, 300, D), (270, 330, O), (330, 300, Y), (360, 380, D), (240, 420, O), (310, 440, Y), (380, 480, O)))
gas = "".join(f'<path d="M{220 + 80 * k} 120 C{200 + 80 * k} 80 {240 + 80 * k} 40 {220 + 80 * k} 0" stroke="{Y}" stroke-width="16" fill="none"{RC}/>' for k in range(3))
A["A-KHI-CAY"] = svg("0 -80 600 700", g("cell", cell), g("wall", wall2), g("dots", mix), g("gas", gas))
eye = (f'<path d="M60 340 C160 200 440 200 540 340 C440 480 160 480 60 340Z" fill="{W}"/>'
       f'<circle cx="300" cy="340" r="90" fill="{N}"/><circle cx="300" cy="340" r="40" fill="{D}"/><circle cx="330" cy="310" r="14" fill="{W}"/>')
nerve = f'<path d="M120 300 C100 220 140 140 230 120" stroke="{Y}" stroke-width="12" fill="none" stroke-dasharray="22 16"{RC}/>'
gland = f'<ellipse cx="470" cy="210" rx="60" ry="34" fill="{N}" fill-opacity="0.6"/>'
tears = "".join(f'<path transform="translate({x} {y})" d="M0 -30 C-10 -10 -16 0 -16 10 C-16 22 16 22 16 10 C16 0 10 -10 0 -30Z" fill="{N}"/>' for x, y in ((520, 330), (540, 420), (510, 500)))
A["A-MAT"] = svg(BV, g("eye", eye), g("nerve", nerve), g("gland", gland), g("tears", tears))
wash = "".join(f'<path d="M{60} {280 + 60 * k} q60 -30 120 0 t120 0 t120 0 t120 0" stroke="{N}" stroke-width="16" fill="none"{RC}/>' for k in range(3))
bits = "".join(f'<circle cx="{x}" cy="{y}" r="18" fill="{Y}"/>' for x, y in ((200, 300), (330, 360), (450, 410)))
A["A-NUOC-MAT"] = svg(BV, g("eye", f'<path d="M60 340 C160 200 440 200 540 340 C440 480 160 480 60 340Z" fill="{W}" fill-opacity="0.35"/>'), g("bits", bits), g("wash", wash))


A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-BA-CHAT": ["cell", "wall", "dots", "third"], "A-KHI-CAY": ["cell", "wall", "dots", "gas"], "A-MAT": ["eye", "nerve", "gland", "tears"],
          "A-NUOC-MAT": ["eye", "bits", "wash"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-BA-CHAT": [BOB("third", 24, 0, 0.7), TW("third", 0.2, 0.6), BOB("dots", 10, 0, 1.1)],
    "A-KHI-CAY": [BOB("dots", 20, 24, 0.6), BOB("gas", 40, 0, 0.6), TW("gas", 0.2, 0.5)],
    "A-MAT": [{"layer": "nerve", "recipe": "dashflow", "speed": 90}, TW("nerve", 0.2, 0.6), BOB("tears", 80, 0, 0.7), BOB("eye", 16, 10, 1.0), BOB("gland", 14, 0, 0.8)],
    "A-NUOC-MAT": [BOB("wash", 10, 60, 0.7), BOB("bits", 20, 60, 0.7), TW("bits", 0.2, 0.6)],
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
