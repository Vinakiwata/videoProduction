#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Có con vật đổ mồ hôi màu đỏ như máu' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ha-ma-mo-hoi-do/06_animation/_src/ve_hinh.py [thư_mục_ra]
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
svg, g, flow = canh.svg, canh.g, canh.flow
BV = "0 0 600 700"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
A = {}


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a = (x2 + head * math.cos(math.radians(ang + 150)), y2 + head * math.sin(math.radians(ang + 150)))
    b = (x2 + head * math.cos(math.radians(ang - 150)), y2 + head * math.sin(math.radians(ang - 150)))
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'


def brain(cx, cy, s, fill=W, fold=N):
    """Bộ não nhìn nghiêng (cùng hình của kênh, chép từ dap-xe-che-do-hoc)."""
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-150 60 Q-190 -20 -130 -70 Q-110 -140 -30 -130 Q30 -170 80 -120 Q160 -110 150 -30 Q180 40 110 80 Q60 130 -20 110 Q-100 130 -150 60Z" fill="{fill}"/>'
            f'<path d="M-100 -30 Q-60 -50 -30 -20 Q0 10 40 -20 M-110 40 Q-60 20 -20 50 Q30 80 80 40 M-10 -110 Q-20 -70 10 -60 M90 -80 Q70 -40 110 -20" stroke="{fold}" stroke-width="10" fill="none"{RC}/></g>')


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')



def drop(cx, cy, r, fill, stroke=None):
    st = f' stroke="{stroke}" stroke-width="6"' if stroke else ""
    return (f'<path d="M{cx} {cy - 2.2 * r} C{cx + 0.3 * r} {cy - 1.2 * r} {cx + r} {cy - 0.6 * r} {cx + r} {cy} '
            f'A{r} {r} 0 0 1 {cx - r} {cy} C{cx - r} {cy - 0.6 * r} {cx - 0.3 * r} {cy - 1.2 * r} {cx} {cy - 2.2 * r}Z" fill="{fill}"{st}/>')


def clock(cx, cy, r, col, hand_deg):
    a = math.radians(hand_deg - 90)
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{col}" stroke-width="8"/>'
            f'<path d="M{cx} {cy} L{cx} {cy - r * 0.7}" stroke="{col}" stroke-width="8"{RC}/>'
            f'<path d="M{cx} {cy} L{cx + r * 0.6 * math.cos(a):.0f} {cy + r * 0.6 * math.sin(a):.0f}" stroke="{col}" stroke-width="8"{RC}/>')


A["A-GIOT"] = svg(BV,
    g("d1", drop(110, 420, 70, W, None).replace(f'fill="{W}"', f'fill="{W}" fill-opacity="0.35"') + drop(110, 420, 70, "none", W)),
    g("d2", drop(300, 420, 70, O)),
    g("d3", drop(490, 420, 70, D)),
    g("arrows", arrow(180, 390, 225, 390, W, 10, 20) + arrow(370, 390, 415, 390, W, 10, 20)),
    g("clock", clock(300, 600, 54, Y, 120)))
skin = f'<rect x="40" y="520" width="520" height="140" rx="12" fill="{W}" fill-opacity="0.4"/>'
layer = f'<rect x="40" y="470" width="520" height="54" rx="20" fill="{O}"/>'
rays = "".join(f'<path d="M{x} 60 L{x + 40} 440" stroke="{Y}" stroke-width="10" stroke-dasharray="20 16"{RC}/><path d="M{x + 30} 430 l10 30 M{x + 50} 430 l-10 30" stroke="{Y}" stroke-width="8"{RC}/>' for x in (100, 260, 420))
A["A-UV"] = svg(BV, g("skin", skin), g("layer", layer), g("rays", rays))
dish = f'<circle cx="300" cy="360" r="250" fill="{W}" fill-opacity="0.9"/><circle cx="300" cy="360" r="250" fill="none" stroke="{N}" stroke-width="10"/>'
import random as _r
rr = _r.Random(3)
bac = ""
for _ in range(160):
    a = rr.uniform(0, 2 * math.pi); d = rr.uniform(0, 230)
    x, y = 300 + d * math.cos(a), 360 + d * math.sin(a)
    if math.hypot(x - 300, y - 360) < 120: continue
    bac += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="9" ry="5" transform="rotate({rr.uniform(0,180):.0f} {x:.0f} {y:.0f})" fill="{N}"/>'
A["A-DIA"] = svg(BV, g("dish", dish), g("bac", bac), g("red", f'<circle cx="300" cy="360" r="46" fill="{O}"/><circle cx="300" cy="360" r="118" fill="none" stroke="{O}" stroke-width="4" stroke-dasharray="8 10"/>'))
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-GIOT": ["d1", "d2", "d3", "arrows", "clock"], "A-UV": ["skin", "layer", "rays"], "A-DIA": ["dish", "bac", "red"],
          "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-GIOT": [{"layer": "clock", "recipe": "rotate", "center": [300, 600], "period_s": 3.0}, TW("arrows", 0.2, 0.8), BOB("d1", 26, 0, 1.2), BOB("d2", 26, 0, 1.4), BOB("d3", 26, 0, 1.6)],
    "A-UV": [{"layer": "rays", "recipe": "fall", "dx": 0, "dy": 36, "period_s": 0.8}, TW("layer", 0.75, 1.2)],
    "A-DIA": [{"layer": "bac", "recipe": "rotate", "center": [300, 360], "period_s": 8}, TW("bac", 0.5, 1.4), {"layer": "red", "recipe": "pulse_opacity", "lo": 0.5, "hi": 1.0, "period_s": 1.2}, BOB("red", 12, 0, 1.2)],
    "A-BINH-LUAN": [TW("heart", 0.5, 1.0)],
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
