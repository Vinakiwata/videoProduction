#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Lông gấu Bắc Cực không hề có màu trắng' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/gau-bac-cuc/06_animation/_src/ve_hinh.py [thư_mục_ra]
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






from gau import hair as _hair


def ray(x1, y1, x2, y2, col=Y, w=8):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{col}" stroke-width="{w}" stroke-dasharray="16 12"{RC}/>'


skin = f'<rect x="60" y="560" width="480" height="70" rx="12" fill="{D}"/>'
A["A-ONG-HUT"] = svg(BV, g("skin", skin), g("hair", _hair(300, 120, 440, 70)), g("ray", ray(300, 40, 300, 540)),
                     g("sun", f'<circle cx="300" cy="40" r="34" fill="{Y}"/>'))
A["A-ONG-SAI"] = svg(BV, g("skin", skin), g("hair", _hair(300, 120, 440, 70)), g("ray", ray(300, 40, 300, 170)),
                     g("x", f'<path d="M150 260 L450 520 M450 260 L150 520" stroke="{O}" stroke-width="24"{RC}/>'))
bub = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="6"/>' for x, y, r in ((300, 360, 60), (200, 300, 40), (400, 300, 44), (230, 460, 36), (380, 450, 42)))
rays = ray(300, 40, 300, 290) + "".join(ray(300, 360, 300 + dx, 360 + dy, Y, 6) for dx, dy in ((-260, -160), (260, -160), (-260, 200), (260, 200), (0, 300), (-280, 20), (280, 20)))
A["A-HAT"] = svg(BV, g("bub", bub), g("rays", rays))
A["A-LONG"] = svg(BV, g("hair", _hair(300, 60, 560, 140)), g("rays", "".join(ray(300, 330, 300 + dx, 330 + dy, Y, 6) for dx, dy in ((-260, -140), (260, -140), (-260, 160), (260, 160), (-280, 10), (280, 10)))))
A["A-LONG-TAO"] = svg(BV, g("hair", _hair(300, 60, 560, 140, algae=True, algae_col=G)), g("dots", "".join(f'<circle cx="{300 + dx}" cy="{y}" r="9" fill="{G}"/>' for dx, y in ((-16, 160), (14, 260), (-10, 380), (16, 480)))))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-ONG-HUT": ["skin", "hair", "ray", "sun"], "A-ONG-SAI": ["skin", "hair", "ray", "x"], "A-HAT": ["bub", "rays"],
          "A-LONG": ["hair", "rays"], "A-LONG-TAO": ["hair", "dots"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
DF = lambda layer, sp: {"layer": layer, "recipe": "dashflow", "speed": sp}
MOTION = {
    "A-ONG-HUT": [DF("ray", -80), TW("sun", 0.3, 0.8), BOB("hair", 20, 0, 1.2), BOB("sun", 20, 0, 1.0)],
    "A-ONG-SAI": [DF("ray", -80), {"layer": "x", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.8}, BOB("hair", 8, 0, 1.6)],
    "A-HAT": [DF("rays", -90), BOB("bub", 14, 8, 1.4)],
    "A-LONG": [DF("rays", -90), BOB("hair", 10, 0, 1.6)],
    "A-LONG-TAO": [BOB("dots", 60, 0, 1.0), TW("dots", 0.1, 0.6), BOB("hair", 30, 0, 1.4), {"layer": "hair", "recipe": "pulse_opacity", "lo": 0.6, "hi": 1.0, "period_s": 0.9}],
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
