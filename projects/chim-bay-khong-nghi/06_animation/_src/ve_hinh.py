#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Có con chim bay 13.560 km không hề đáp xuống' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/chim-bay-khong-nghi/06_animation/_src/ve_hinh.py [thư_mục_ra]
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




def bird_outline(fill=W):
    return (f'<path d="M80 360 C110 250 330 230 430 280 C480 300 490 360 440 390 C360 440 160 450 80 360Z" fill="{fill}"/>'
            f'<circle cx="470" cy="260" r="46" fill="{fill}"/><path d="M510 250 L590 236 L512 274Z" fill="{fill}"/>')


fat = '<clipPath id="bc"><path d="M80 360 C110 250 330 230 430 280 C480 300 490 360 440 390 C360 440 160 450 80 360Z"/></clipPath>'
A["A-MO"] = svg(BV, fat, g("body", bird_outline()), g("fat", f'<g clip-path="url(#bc)"><rect x="60" y="318" width="460" height="160" fill="{Y}"/></g>'),
                g("line", f'<path d="M60 318 L520 318" stroke="{O}" stroke-width="8" stroke-dasharray="20 14"{RC}/>'))


def organs(s):
    return (f'<g transform="translate(300 320) scale({s})"><ellipse cx="-80" cy="0" rx="60" ry="44" fill="{D}"/>'
            f'<ellipse cx="30" cy="-10" rx="50" ry="40" fill="{O}"/><path d="M-40 50 C0 90 60 40 100 80 C130 110 60 130 20 110" stroke="{D}" stroke-width="22" fill="none"{RC}/></g>')


A["A-NOI-TANG"] = svg(BV, g("before", f'<g opacity="0.35">{organs(2.0)}</g>'), g("after", organs(0.95)),
                      g("arrows", "".join(arrow(x1, y1, x2, y2, W, 8, 20) for x1, y1, x2, y2 in ((20, 330, 140, 330), (580, 330, 460, 330), (300, 40, 300, 170), (300, 660, 300, 520)))))
pac = (f'<path d="M80 120 C60 300 120 500 160 620" stroke="{G}" stroke-width="10" fill="none"{RC}/>'
       f'<path d="M560 520 C520 560 500 620 520 660" stroke="{G}" stroke-width="10" fill="none"{RC}/>')
route = f'<path d="M110 130 C260 260 380 440 520 600" stroke="{W}" stroke-width="8" stroke-dasharray="18 14" fill="none"{RC}/>'
fuel = (f'<rect x="60" y="20" width="480" height="44" rx="14" fill="{W}" fill-opacity="0.25"/>'
        f'<rect x="64" y="24" width="300" height="36" rx="12" fill="{Y}"/>')
A["A-BAN-DO"] = svg(BV, g("land", pac), g("route", route), g("fuel", fuel), g("dot", f'<circle cx="330" cy="370" r="16" fill="{O}"/>'))
scale = (f'<path d="M300 140 L300 520" stroke="{W}" stroke-width="12"{RC}/><path d="M120 200 L480 200" stroke="{W}" stroke-width="12"{RC}/>'
         f'<path d="M200 560 L400 560" stroke="{W}" stroke-width="16"{RC}/>')
pans = (f'<path d="M120 200 L80 330 L160 330Z M480 200 L440 300 L520 300Z" fill="none" stroke="{W}" stroke-width="5"/>'
        f'<path d="M60 330 Q120 380 180 330Z" fill="{Y}"/><path d="M420 300 Q480 340 540 300Z" fill="{Y}"/>')
A["A-CAN"] = svg(BV, g("scale", scale), g("pans", pans), g("big", f'<circle cx="120" cy="300" r="34" fill="{O}"/>'), g("small", f'<circle cx="480" cy="282" r="20" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-MO": ["body", "fat", "line"], "A-NOI-TANG": ["before", "after", "arrows"], "A-BAN-DO": ["land", "route", "fuel", "dot"],
          "A-CAN": ["scale", "pans", "big", "small"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-MO": [BOB("fat", 18, 0, 1.2), {"layer": "line", "recipe": "dashflow", "speed": 60}, BOB("body", 8, 0, 2.0)],
    "A-NOI-TANG": [BOB("after", 20, 0, 1.0), TW("arrows", 0.2, 0.7), TW("before", 0.2, 1.4, 0.6)],
    "A-BAN-DO": [{"layer": "route", "recipe": "dashflow", "speed": 80}, BOB("dot", 24, 24, 1.6), TW("fuel", 0.4, 0.8)],
    "A-CAN": [BOB("pans", 16, 0, 1.4), BOB("big", 16, 0, 1.4), BOB("small", 16, 0, 1.4), TW("small", 0.4, 0.8)],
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
