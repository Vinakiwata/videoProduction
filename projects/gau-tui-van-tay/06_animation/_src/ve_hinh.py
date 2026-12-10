#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Gấu túi có vân tay giống hệt người' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/gau-tui-van-tay/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


from fp import fprint  # noqa: E402


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


def pad(cx, cy, rx, ry, kind, fill, ridge, seed, n=18, sw=2.6):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{fill}"/>' + fprint(cx, cy, rx, ry, kind, 0, ridge, sw, n, seed, 1.0)


def person_icon(x, y, s, col):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-60" r="28" fill="{col}"/><path d="M-40 30 L-40 -10 Q-40 -26 -24 -26 L24 -26 Q40 -26 40 -10 L40 30Z" fill="{col}"/></g>'


def koala_icon(x, y, s, col, nose):
    return (f'<g transform="translate({x} {y}) scale({s})"><circle cx="-36" cy="-30" r="22" fill="{col}"/><circle cx="36" cy="-30" r="22" fill="{col}"/>'
            f'<circle cx="0" cy="0" r="38" fill="{col}"/><ellipse cx="0" cy="6" rx="11" ry="15" fill="{nose}"/>'
            f'<circle cx="-16" cy="-8" r="4" fill="{nose}"/><circle cx="16" cy="-8" r="4" fill="{nose}"/></g>')


A["A-HAI-VAN"] = svg(BV,
    g("left", pad(160, 360, 120, 150, "loop", Y, NV, 101, 20)),
    g("right", pad(440, 360, 120, 150, "loop", W, NV, 102, 20)))
A["A-BA-VAN"] = svg(BV,
    g("loop", pad(300, 175, 105, 135, "loop", W, NV, 111, 18)),
    g("whorl", pad(300, 525, 105, 135, "whorl", Y, NV, 112, 18)))
A["A-CAY-TH"] = svg(BV,
    g("tree", f'<path d="M300 690 L300 470" stroke="{W}" stroke-width="22" stroke-linecap="round"/>'
               f'<path d="M300 480 C300 380 180 340 140 230 M300 480 C300 380 420 340 460 230" stroke="{W}" stroke-width="18" fill="none" stroke-linecap="round"/>'
               f'<circle cx="300" cy="480" r="20" fill="{Y}"/>'),
    g("tips", person_icon(140, 170, 1.05, Y) + koala_icon(460, 150, 1.25, W, NV)))
A["A-HOI-TU"] = svg(BV,
    g("sides", person_icon(90, 150, 0.9, Y) + koala_icon(510, 120, 1.05, W, NV)),
    g("arrows", arrow(120, 230, 240, 380, Y, 14, 28) + arrow(480, 220, 360, 380, W, 14, 28)),
    g("print", pad(300, 520, 110, 135, "loop", W, NV, 121, 18)))
_ridge = "M40 330 " + " ".join(f"Q{60 + 40 * k} {370 if k % 2 == 0 else 330} {80 + 40 * k} 350" for k in range(13))
A["A-MA-SAT"] = svg(BV,
    g("finger", f'<path d="M40 330 L40 120 Q40 40 140 40 L460 40 Q560 40 560 120 L560 350 L40 350Z" fill="{Y}"/>'
                + "".join(f'<path d="M{80 + 40 * k} 349 a20 22 0 0 0 40 0" fill="{Y}"/>' for k in range(12))),
    g("glass", f'<rect x="20" y="372" width="560" height="90" rx="10" fill="{N}"/><path d="M40 392 L560 392" stroke="{W}" stroke-width="6" stroke-opacity="0.7" stroke-linecap="round"/>'),
    g("contact", "".join(f'<circle cx="{100 + 40 * k}" cy="372" r="9" fill="{W}"/>' for k in range(12))))
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-HAI-VAN": ["left", "right"], "A-BA-VAN": ["loop", "whorl"], "A-CAY-TH": ["tree", "tips"], "A-HOI-TU": ["sides", "arrows", "print"],
          "A-MA-SAT": ["finger", "glass", "contact"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-HAI-VAN": [BOB("left", 24, 0, 1.6), BOB("right", 24, 0, 1.9)],
    "A-BA-VAN": [BOB("loop", 18, 10, 1.8), BOB("whorl", 18, -10, 2.0)],
    "A-CAY-TH": [BOB("tips", 22, 0, 1.6), {"layer": "tree", "recipe": "pulse_opacity", "lo": 0.7, "hi": 1.0, "period_s": 1.6}],
    "A-HOI-TU": [TW("arrows", 0.2, 0.7), BOB("print", 20, 0, 1.6), BOB("sides", 12, 0, 1.8)],
    "A-MA-SAT": [BOB("finger", 14, 30, 1.4), TW("contact", 0.1, 0.6)],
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
