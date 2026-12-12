#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Có con cá mập có thể đã sinh ra trước cả vua Quang Trung' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ca-map-greenland/06_animation/_src/ve_hinh.py [thư_mục_ra]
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



def vertebra(cx, cy, r, rings=True, col=W, ring=N):
    o = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'
    if rings:
        o += "".join(f'<circle cx="{cx}" cy="{cy}" r="{r * k / 8:.0f}" fill="none" stroke="{ring}" stroke-width="4"/>' for k in range(2, 8))
    return o


def stump(cx, cy, r):
    o = f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.8:.0f}" fill="{Y}"/>'
    o += "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="{r * k / 9:.0f}" ry="{r * 0.8 * k / 9:.0f}" fill="none" stroke="{D}" stroke-width="5"/>' for k in range(1, 9))
    return o + f'<ellipse cx="{cx}" cy="{cy}" rx="{r}" ry="{r * 0.8:.0f}" fill="none" stroke="{D}" stroke-width="10"/>'


A["A-VONG"] = svg(BV, g("stump", stump(300, 190, 150)), g("vert", vertebra(300, 500, 130)), g("count", "".join(f'<circle cx="{300 + 130 * k / 8:.0f}" cy="500" r="8" fill="{D}"/>' for k in range(2, 8))))
xm = f'<path d="M180 340 L420 580 M420 340 L180 580" stroke="{O}" stroke-width="26"{RC}/>'
A["A-DOT-MEM"] = svg(BV, g("vert", vertebra(300, 460, 170, rings=False) + f'<circle cx="300" cy="460" r="170" fill="none" stroke="{N}" stroke-width="8"/>'), g("x", xm))


def lens():
    """Mặt cắt con mắt: nhãn cầu trắng, thuỷ tinh thể như củ hành nhiều lớp, lõi vàng ở giữa."""
    o = f'<circle cx="300" cy="360" r="250" fill="{W}"/><circle cx="300" cy="360" r="250" fill="none" stroke="{N}" stroke-width="10"/>'
    o += f'<path d="M520 250 A120 140 0 0 1 520 470" fill="none" stroke="{N}" stroke-width="10"/>'
    return o


def lens_layers():
    return "".join(f'<ellipse cx="420" cy="360" rx="{20 + 10 * k}" ry="{34 + 16 * k}" fill="none" stroke="{N}" stroke-width="5"/>' for k in range(1, 8))


A["A-THUY-TINH"] = svg(BV, g("eye", lens()), g("layers", lens_layers()), g("core", '<ellipse cx="420" cy="360" rx="24" ry="40" fill="#FFC907"/>'),
                       g("ray", f'<path d="M40 360 L330 360" stroke="{Y}" stroke-width="8" stroke-dasharray="18 14"{RC}/>'))
# biểu đồ cacbon: phẳng rồi vọt lên sau 1955, giảm dần
pts = [(60, 520), (300, 520), (330, 516), (360, 360), (390, 210), (420, 230), (470, 300), (540, 380)]
line = "M" + " L".join(f"{x} {y}" for x, y in pts)
axes = f'<path d="M50 120 L50 560 L560 560" stroke="{W}" stroke-width="8" fill="none"{RC}/>'
A["A-DO-THI"] = svg(BV, g("axes", axes), g("line", f'<path d="{line}" stroke="{Y}" stroke-width="12" fill="none"{RC}/>'),
                    g("spike", f'<circle cx="390" cy="210" r="20" fill="{O}"/>'),
                    g("tick", f'<path d="M345 560 l0 -26" stroke="{W}" stroke-width="6"{RC}/>'))


def mini_shark(x, y, s, col):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 0 C-40 -18 30 -22 56 -8 C66 -2 66 6 56 10 C30 22 -40 18 -60 0Z" fill="{col}"/>'
            f'<path d="M-56 0 L-84 -20 L-78 0 L-84 16Z" fill="{col}"/></g>')


row = "".join(mini_shark(80 + i * 74, 300, 0.32 + i * 0.06, O if i < 3 else W) for i in range(7))
A["A-TINH-NGUOC"] = svg(BV, g("sharks", row), g("arrow", arrow(520, 480, 90, 480, Y, 14, 30)),
                        g("ticks", "".join(f'<circle cx="{80 + i * 74}" cy="480" r="10" fill="{Y}"/>' for i in range(7))))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-VONG": ["stump", "vert", "count"], "A-DOT-MEM": ["vert", "x"], "A-THUY-TINH": ["eye", "layers", "core", "ray"],
          "A-DO-THI": ["axes", "line", "spike", "tick"], "A-TINH-NGUOC": ["sharks", "arrow", "ticks"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-VONG": [TW("count", 0.1, 0.9), BOB("stump", 8, 0, 2.0)],
    "A-DOT-MEM": [{"layer": "x", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.8}, BOB("vert", 10, 0, 1.6)],
    "A-THUY-TINH": [{"layer": "core", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.9}, {"layer": "ray", "recipe": "dashflow", "speed": 80}, TW("layers", 0.3, 1.0), BOB("layers", 22, 0, 1.2), BOB("core", 22, 0, 1.2), BOB("eye", 10, 0, 2.0)],
    "A-DO-THI": [{"layer": "spike", "recipe": "pulse_opacity", "lo": 0.2, "hi": 1.0, "period_s": 0.8}, BOB("spike", 34, 0, 0.8), BOB("line", 16, 0, 1.4), TW("tick", 0.2, 0.6)],
    "A-TINH-NGUOC": [BOB("sharks", 10, 0, 1.4), TW("ticks", 0.2, 0.7)],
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
