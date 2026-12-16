#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Hồng hạc nuôi con bằng sữa đỏ' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/hong-hac/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


def carrot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-170 60 C-110 -60 80 -80 150 -40 C110 20 -60 90 -170 60Z" fill="{O}"/>'
            f'<path d="M150 -40 C180 -80 200 -90 230 -110 M150 -40 C190 -50 210 -40 240 -40 M150 -40 C170 -70 160 -100 170 -130" stroke="{G}" stroke-width="16" fill="none"{RC}/></g>')


A["A-SAC-TO"] = svg(BV, g("carrot", carrot(280, 470, 1.2)), g("dots", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}"/>' for x, y, r in ((200, 300, 18), (290, 240, 14), (370, 300, 16), (250, 170, 12), (420, 200, 12)))))
alg = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{G}"/>' for x, y in ((230, 110), (290, 90), (350, 115), (300, 140)))
shrimp = f'<path d="M240 350 C260 290 340 280 370 330 C350 320 330 330 330 350" stroke="{O}" stroke-width="30" fill="none"{RC}/><path d="M370 330 L400 300 M372 334 L410 330" stroke="{O}" stroke-width="8"{RC}/>'
feather = (f'<path d="M300 650 C210 600 220 510 300 470 C380 510 390 600 300 650Z" fill="{W}"/><path d="M300 650 C210 600 220 510 300 470 C380 510 390 600 300 650Z" fill="{O}" fill-opacity="0.55"/>'
           f'<path d="M300 680 L300 480" stroke="{W}" stroke-width="8"{RC}/>')
arrs = arrow(300, 175, 300, 265, W) + arrow(300, 385, 300, 455, W)
A["A-CHUOI"] = svg(BV, g("chain", alg, shrimp, feather), g("arrows", arrs), g("dot", f'<circle cx="345" cy="180" r="14" fill="{Y}"/><circle cx="345" cy="420" r="14" fill="{Y}"/>'))
chick_b = f'<circle cx="150" cy="260" r="80" fill="{W}"/><path d="M220 240 L330 255 L220 275Z" fill="{D}"/><circle cx="170" cy="235" r="10" fill="{D}"/>'
adult_b = (f'<circle cx="150" cy="520" r="80" fill="{W}"/><path d="M215 480 C330 470 380 540 360 620 C340 580 290 560 230 560Z" fill="{W}"/>'
           f'<path d="M340 560 C370 580 372 610 360 625 C348 610 336 595 330 580Z" fill="{D}"/><circle cx="170" cy="495" r="10" fill="{D}"/>')
comb = "".join(f'<path d="M{x} 520 L{x - 6} 560" stroke="{Y}" stroke-width="6"{RC}/>' for x in range(250, 330, 14))
xm = f'<path d="M420 200 L500 280 M500 200 L420 280" stroke="{O}" stroke-width="18"{RC}/>'
A["A-HAI-MO"] = svg(BV, g("chick", chick_b), g("adult", adult_b), g("comb", comb), g("x", xm))


def bird(x, y, s, col, op):
    if col == O:
        return bird(x, y, s, W, 1.0) + bird(x, y, s, "#FD8305x", op)
    col = col.rstrip("x")
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="45" fill="{col}" fill-opacity="{op}"/>'
            f'<path d="M50 -20 C90 -60 40 -110 70 -150" stroke="{col}" stroke-opacity="{op}" stroke-width="18" fill="none"{RC}/><circle cx="72" cy="-158" r="18" fill="{col}" fill-opacity="{op}"/></g>')


A["A-THOI-GIAN"] = svg(BV, g("line", f'<path d="M60 560 L560 560" stroke="{W}" stroke-width="10"{RC}/>'),
                      g("birds", bird(130, 450, 0.7, W, 0.9), bird(300, 440, 0.85, O, 0.35), bird(470, 420, 1.0, O, 0.85)),
                      g("ticks", "".join(f'<circle cx="{x}" cy="560" r="16" fill="{Y}"/>' for x in (130, 300, 470))))
A["A-TUYEN-DAU"] = svg(BV, g("bird", bird(320, 420, 2.2, W, 1.0)), g("gland", f'<circle cx="190" cy="420" r="40" fill="{Y}"/>'),
                       g("drop", f'<path d="M190 480 C170 520 170 545 190 552 C210 545 210 520 190 480Z" fill="{O}"/>'))
bars = "".join(f'<rect x="{80 + i * 110}" y="{560 - (i + 1) * 100}" width="80" height="{(i + 1) * 100}" rx="14" fill="{W}"/><rect x="{80 + i * 110}" y="{560 - (i + 1) * 100}" width="80" height="{(i + 1) * 100}" rx="14" fill="{O}" fill-opacity="{0.25 + i * 0.25}"/>' for i in range(4))
sun = f'<circle cx="500" cy="110" r="50" fill="{Y}"/>' + "".join(f'<path d="M{500 + 75 * math.cos(a):.0f} {110 + 75 * math.sin(a):.0f} L{500 + 100 * math.cos(a):.0f} {110 + 100 * math.sin(a):.0f}" stroke="{Y}" stroke-width="10"{RC}/>' for a in [k * math.pi / 4 for k in range(8)])
A["A-THUOC-DO"] = svg(BV, g("bars", bars, f'<path d="M50 580 L560 580" stroke="{W}" stroke-width="10"{RC}/>'), g("sun", sun),
                      g("fade", f'<rect x="410" y="160" width="80" height="400" rx="14" fill="{W}" fill-opacity="0.5"/>'))


def palm(x, y, s, fill, op=1.0):
    f = f'fill="{fill}" fill-opacity="{op}"'
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-110" y="-40" width="220" height="230" rx="80" {f}/>'
            + "".join(f'<rect x="{a}" y="{b}" width="48" height="170" rx="24" {f}/>' for a, b in ((-110, -190), (-55, -215), (0, -210), (55, -180)))
            + f'<rect x="90" y="0" width="48" height="140" rx="24" {f} transform="rotate(-35 114 70)"/></g>')


A["A-BAN-TAY"] = svg(BV, g("hand", palm(290, 400, 1.2, W)), g("tint", palm(290, 400, 1.2, O, 0.7)))
eye = f'<path d="M60 260 C160 130 360 130 460 260 C360 390 160 390 60 260Z" fill="{W}"/><circle cx="260" cy="260" r="80" fill="{D}"/><circle cx="290" cy="230" r="20" fill="{W}"/>'
A["A-MAT-TRANG"] = svg(BV, g("eye", eye), g("palm", palm(160, 560, 0.55, O)),
                       g("check", f'<path d="M370 540 L430 600 L540 470" stroke="{G}" stroke-width="26" fill="none"{RC}/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-SAC-TO": ["carrot", "dots"], "A-CHUOI": ["chain", "arrows", "dot"], "A-HAI-MO": ["chick", "adult", "x", "comb"],
          "A-THOI-GIAN": ["line", "birds", "ticks"], "A-TUYEN-DAU": ["bird", "gland", "drop"], "A-THUOC-DO": ["bars", "sun", "fade"],
          "A-BAN-TAY": ["hand", "tint"], "A-MAT-TRANG": ["eye", "palm", "check"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
PO = lambda layer, lo, p: {"layer": layer, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-SAC-TO": [BOB("dots", 30, 0, 0.9), TW("dots", 0.3, 0.7), BOB("carrot", 8, 0, 1.4)],
    "A-CHUOI": [BOB("dot", 120, 0, 1.6), TW("arrows", 0.3, 0.8), BOB("chain", 6, 0, 1.4)],
    "A-HAI-MO": [PO("x", 0.2, 0.8), BOB("comb", 10, 0, 0.9), BOB("chick", 8, 0, 1.2)],
    "A-THOI-GIAN": [TW("ticks", 0.3, 0.8), BOB("birds", 10, 0, 1.2)],
    "A-TUYEN-DAU": [PO("gland", 0.2, 0.7), BOB("drop", 30, 0, 0.9), BOB("bird", 6, 0, 1.4)],
    "A-THUOC-DO": [BOB("sun", 16, 0, 1.0), PO("fade", 0.2, 0.9), BOB("bars", 8, 0, 1.2)],
    "A-BAN-TAY": [PO("tint", 0.1, 1.2), BOB("hand", 8, 0, 1.4)],
    "A-MAT-TRANG": [PO("check", 0.3, 0.8), BOB("eye", 6, 0, 1.4), BOB("palm", 8, 0, 1.1)],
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
