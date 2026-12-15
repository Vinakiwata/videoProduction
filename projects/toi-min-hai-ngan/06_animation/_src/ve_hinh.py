#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Tép tỏi nguyên không có mùi' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/toi-min-hai-ngan/06_animation/_src/ve_hinh.py [thư_mục_ra]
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









def mat_cat(mix=False):
    shell = f'<path d="M160 600 C110 480 160 220 300 160 C440 220 490 480 440 600Z" fill="{W}"/>'
    pts = ((80, -320), (110, -240), (60, -170), (120, -110), (70, -60))
    if not mix:
        wall = f'<path d="M300 166 L300 600" stroke="{N}" stroke-width="14"{RC}/>'
        dots = "".join(f'<circle cx="{300 - a}" cy="{600 + b}" r="20" fill="{D}"/><circle cx="{300 + a}" cy="{600 + b}" r="20" fill="{O}"/>' for a, b in pts)
        return shell, wall, dots
    wall = f'<path d="M300 166 L286 260 L314 340 L288 430 L312 520 L300 600" stroke="{N}" stroke-width="14" fill="none" stroke-dasharray="46 34"{RC}/>'
    mixp = ((230, 300, D), (270, 320, O), (340, 280, D), (360, 360, O), (220, 420, O), (300, 420, D), (380, 450, D), (250, 520, D), (340, 530, O), (300, 250, O))
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="20" fill="{c}"/>' for x, y, c in mixp)
    return shell, wall, dots


s1, w1, d1 = mat_cat()
A["A-HAI-NGAN"] = svg(BV, g("shell", s1), g("wall", w1), g("dots", d1))
s2, w2, d2 = mat_cat(True)
waves = "".join(f'<path d="M{300 - r} 150 A{r} {r} 0 0 1 {300 + r} 150" stroke="{O}" stroke-width="12" fill="none"{RC} stroke-opacity="{0.9 - 0.2 * k}"/>' for k, r in enumerate((90, 140, 190)))
A["A-VO-VACH"] = svg(BV, g("shell", s2), g("wall", w2), g("dots", d2), g("waves", waves))

body = (f'<circle cx="300" cy="110" r="70" fill="{W}"/><path d="M190 640 C170 420 200 220 300 200 C400 220 430 420 410 640Z" fill="{W}"/>')
stom = f'<ellipse cx="320" cy="460" rx="60" ry="44" fill="{D}" fill-opacity="0.35"/>'
vessel = f'<path d="M320 450 C260 400 250 320 270 250" stroke="{N}" stroke-width="12" fill="none" stroke-dasharray="22 16"{RC}/>'
A["A-CO-THE"] = svg(BV, g("body", body), g("stomach", stom), g("vessel", vessel), g("dot", f'<circle cx="300" cy="380" r="22" fill="{O}"/><circle cx="268" cy="300" r="16" fill="{O}"/>'))
lungs = (f'<path d="M280 180 C200 170 140 260 140 400 C140 500 200 540 270 510 C290 460 290 260 280 180Z" fill="{O}" fill-opacity="0.85"/>'
         f'<path d="M320 180 C400 170 460 260 460 400 C460 500 400 540 330 510 C310 460 310 260 320 180Z" fill="{O}" fill-opacity="0.85"/>'
         f'<path d="M300 60 L300 200 M300 200 L260 260 M300 200 L340 260" stroke="{W}" stroke-width="18" fill="none"{RC}/>')
breath = "".join(f'<path d="M{260 + 40 * k} 40 C{250 + 40 * k} 0 {280 + 40 * k} -20 {270 + 40 * k} -60" stroke="{Y}" stroke-width="12" fill="none"{RC}/>' for k in range(3))
A["A-PHOI"] = svg("0 -100 600 700", g("lungs", lungs), g("dots", "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{Y}"/>' for x, y in ((210, 380), (390, 400), (230, 460), (370, 300)))), g("breath", breath))


A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-HAI-NGAN": ["shell", "wall", "dots"], "A-VO-VACH": ["shell", "wall", "dots", "waves"], "A-CO-THE": ["body", "stomach", "vessel", "dot"],
          "A-PHOI": ["lungs", "dots", "breath"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-HAI-NGAN": [BOB("dots", 14, 0, 0.9), {"layer": "wall", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.9}, BOB("shell", 6, 0, 1.4)],
    "A-VO-VACH": [BOB("dots", 20, 24, 0.6), BOB("waves", 30, 0, 0.6), TW("waves", 0.2, 0.5)],
    "A-CO-THE": [BOB("dot", 40, 10, 1.0), {"layer": "vessel", "recipe": "dashflow", "speed": 80}, BOB("body", 6, 0, 1.6)],
    "A-PHOI": [BOB("lungs", 14, 0, 1.2), BOB("breath", 30, 0, 0.8), TW("dots", 0.2, 0.6)],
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
