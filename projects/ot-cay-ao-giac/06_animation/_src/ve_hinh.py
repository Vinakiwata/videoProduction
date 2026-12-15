#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Ớt không hề nóng' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ot-cay-ao-giac/06_animation/_src/ve_hinh.py [thư_mục_ra]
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








def nao(x, y, s=1.0, col=W):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<path d="M-150 20 C-170 -60 -110 -130 -40 -130 C0 -160 80 -150 110 -110 C170 -100 180 -20 150 30 C160 80 100 120 40 100 C0 130 -80 120 -100 80 C-150 80 -170 50 -150 20Z" fill="{col}" fill-opacity="0.9"/>'
    o += f'<path d="M-90 -60 C-60 -40 -60 0 -90 20 M-20 -110 C0 -70 -30 -30 0 10 C30 40 10 80 40 100 M60 -100 C40 -60 90 -40 70 0 C60 30 110 40 120 70" stroke="{NV}" stroke-width="8" fill="none"{RC} stroke-opacity="0.5"/>'
    return o + "</g>"


def congtac(x, y, on=False):
    c = Y if on else W
    return (f'<g transform="translate({x} {y})"><rect x="-26" y="-40" width="52" height="80" rx="16" fill="{NV}" stroke="{c}" stroke-width="6"/>'
            f'<rect x="-14" y="{-30 if on else 0}" width="28" height="30" rx="10" fill="{c}"/></g>')


tongue = (f'<path d="M110 190 C110 130 490 130 490 190 L478 420 C466 560 370 640 300 640 C230 640 134 560 122 420Z" fill="{O}" fill-opacity="0.9"/>'
          f'<path d="M300 170 L300 560" stroke="{D}" stroke-width="8" stroke-opacity="0.35"{RC}/>' + "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{D}" fill-opacity="0.25"/>' for x, y in ((170, 250), (240, 300), (360, 290), (430, 250), (190, 470), (410, 470), (260, 560), (340, 560))))
A["A-LUOI"] = svg(BV, g("tongue", tongue), g("switches", congtac(210, 400) + congtac(390, 400) + congtac(300, 500)),
                  g("on", congtac(210, 400, True)), g("cup", f'<path d="M150 60 L170 180 L250 180 L270 60Z" fill="{W}"/><path d="M270 80 C300 80 300 140 262 150" stroke="{W}" stroke-width="10" fill="none"/>'),
                  g("steam", f'<path d="M190 40 C180 20 200 0 190 -20 M230 40 C220 20 240 0 230 -20" stroke="{W}" stroke-width="8" fill="none"{RC} stroke-opacity="0.7"/>'))
keyp = f'<circle cx="140" cy="560" r="44" fill="{O}"/><circle cx="140" cy="560" r="16" fill="{NV}"/><rect x="180" y="548" width="110" height="24" rx="8" fill="{O}"/><rect x="250" y="568" width="16" height="26" fill="{O}"/><rect x="274" y="568" width="16" height="20" fill="{O}"/>'
A["A-CHIA-KHOA"] = svg(BV, g("brain", nao(300, 190, 0.85)), g("flame", f'<path d="M300 150 C270 120 280 80 300 40 C310 80 330 90 340 70 C360 110 340 150 300 150Z" fill="{O}"/><path d="M300 140 C288 124 292 100 300 86 C306 104 316 106 318 98 C326 116 318 136 300 140Z" fill="{Y}"/>'),
                       g("signal", f'<path d="M330 560 L330 330" stroke="{Y}" stroke-width="10" stroke-dasharray="20 18"{RC}/>'), g("switch", congtac(330, 580, True)), g("key", keyp))
globe = f'<circle cx="300" cy="350" r="230" fill="{N}"/>' + "".join(f'<path d="{d}" fill="{G}"/>' for d in ("M160 230 C220 190 280 220 260 290 C240 340 180 330 150 290Z", "M330 200 C400 180 460 230 430 290 C400 330 350 300 330 250Z", "M220 380 C280 370 300 430 270 500 C240 540 200 480 210 420Z", "M380 380 C440 370 470 420 440 470 C410 500 370 460 380 410Z"))
dots = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{O}"/>' for x, y in ((200, 260), (250, 300), (380, 240), (420, 270), (250, 450), (420, 430), (360, 320), (180, 300)))
A["A-QUA-DIA-CAU"] = svg(BV, g("globe", globe), g("dots", dots))
drops = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{O}"/>' for x, y in ((220, 420), (320, 450), (400, 410)))
water = "".join(f'<path d="M{x} {y} q40 -24 80 0 t80 0 t80 0" stroke="{N}" stroke-width="14" fill="none"{RC}/>' for x, y in ((60, 300), (100, 350)))
A["A-DAU-NUOC"] = svg(BV, g("tongue", tongue), g("drops", drops), g("water", water))


A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))
LAYERS = {"A-LUOI": ["tongue", "switches", "on", "cup", "steam"], "A-CHIA-KHOA": ["brain", "flame", "signal", "switch", "key"],
          "A-QUA-DIA-CAU": ["globe", "dots"], "A-DAU-NUOC": ["tongue", "drops", "water"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-LUOI": [{"layer": "on", "recipe": "pulse_opacity", "lo": 0.0, "hi": 1.0, "period_s": 1.0}, BOB("cup", 14, 10, 1.0), BOB("steam", 12, 0, 0.8)],
    "A-CHIA-KHOA": [BOB("key", 0, 30, 1.0), {"layer": "signal", "recipe": "dashflow", "speed": 80}, TW("flame", 0.4, 0.5), BOB("brain", 8, 0, 1.4)],
    "A-QUA-DIA-CAU": [TW("dots", 0.3, 0.7), {"layer": "globe", "recipe": "rotate", "center": [300, 350], "period_s": 12}],
    "A-DAU-NUOC": [BOB("water", 0, 40, 0.9), BOB("drops", 6, 0, 1.2)],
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
