#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Bản đồ vị giác học ở trường là sai' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ban-do-vi-giac/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


def env(t):
    """Đường bao nhịp 5 âm tiết của 'Hôm nay trời đẹp quá' (0 ≤ t ≤ 1)."""
    return sum(max(0.0, math.sin(math.pi * (t * 5 - k))) ** 1.5 * a for k, a in enumerate((0.8, 0.95, 0.7, 1.0, 0.85)) if 0 <= t * 5 - k <= 1)


def wave_clean(x0, x1, yc, h, col, sw=5):
    pts = []
    for i in range(361):
        t = i / 360
        pts.append(f"{x0 + (x1 - x0) * t:.1f} {yc - h * env(t) * math.sin(2 * math.pi * 46 * t):.1f}")
    return f'<path d="M{" L".join(pts)}" stroke="{col}" stroke-width="{sw}" fill="none"{RC}/>'


def wave_noise(x0, x1, yc, h, col, seed=3, n=120):
    r = random.Random(seed)
    bars = ""
    for i in range(n):
        t = (i + 0.5) / n
        a = h * env(t) * (0.55 + 0.45 * r.random()) + 3
        x = x0 + (x1 - x0) * t
        bars += f'<path d="M{x:.1f} {yc - a:.1f} L{x:.1f} {yc + a:.1f}" stroke="{col}" stroke-width="{(x1 - x0) / n * 0.6:.1f}"{RC}/>'
    return bars



def drop(x, y, r, col):
    return f'<path d="M{x} {y - r * 1.6:.1f} C{x + r * 0.9:.1f} {y - r * 0.4:.1f} {x + r:.1f} {y + r * 0.2:.1f} {x} {y + r:.1f} C{x - r:.1f} {y + r * 0.2:.1f} {x - r * 0.9:.1f} {y - r * 0.4:.1f} {x} {y - r * 1.6:.1f}Z" fill="{col}"/>'

# ---------- khắp lưỡi đủ 5 vị ----------
def tongue(cx, top, w, h, col=O):
    return f'<path d="{canh.tongue_shape(cx, top, w, h)}" fill="{col}"/>'
import random as _r
_rr = _r.Random(7)
_dots = []
while len(_dots) < 46:
    x, y = _rr.uniform(150, 450), _rr.uniform(130, 600)
    if y < 560 - abs(x - 300) * 0.4 and all((x - a) ** 2 + (y - b) ** 2 > 900 for a, b in _dots):
        _dots.append((x, y))
A["A-LUOI-5VI"] = svg(BV,
    g("tongue", tongue(300, 100, 340, 560) + f'<path d="M300 140 L300 520" stroke="{D}" stroke-opacity="0.35" stroke-width="8"{RC}/>'),
    g("dots", "".join(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="11" fill="{Y if k % 2 else W}"/>' for k, (x, y) in enumerate(_dots))))

# ---------- một nụ vị giác: năm loại tế bào ----------
def petal(a, col, op=1.0):
    return f'<path d="M300 560 C230 470 236 300 300 210 C364 300 370 470 300 560Z" fill="{col}" fill-opacity="{op}" transform="rotate({a} 300 560)"/>'
A["A-NU-VI"] = svg(BV,
    g("bud", f'<path d="M300 600 C120 560 120 250 300 150 C480 250 480 560 300 600Z" fill="{W}" fill-opacity="0.25"/>'
             + petal(-34, Y) + petal(-17, O) + petal(0, W) + petal(17, N) + petal(34, N, 0.55)),
    g("pore", f'<path d="M260 160 Q300 120 340 160" stroke="{W}" stroke-width="12" fill="none"{RC}/>'))

# ---------- biểu đồ 1901: bốn đường gần như phẳng ----------
def line(yc, amp, col, ph):
    pts = " ".join(f"{90 + k * 9:.0f},{yc - amp * math.sin(k / 6 + ph):.0f}" for k in range(51))
    return f'<polyline points="{pts}" stroke="{col}" stroke-width="12" fill="none"{RC}/>'
A["A-BIEU-DO"] = svg(BV,
    g("axis", f'<path d="M80 120 L80 600 L540 600" stroke="{W}" stroke-width="8" fill="none"{RC}/>'),
    g("lines", line(230, 10, Y, 0) + line(330, 8, O, 1.5) + line(430, 10, G, 3) + line(520, 7, W, 4.5)))

# ---------- 1942: biểu đồ vẽ lại thành bản đồ vùng trong sách ----------
A["A-SACH-1942"] = svg(BV,
    g("book", f'<path d="M300 170 Q180 130 40 160 L40 620 Q180 590 300 630 Q420 590 560 620 L560 160 Q420 130 300 170Z" fill="{W}"/>'
              f'<path d="M300 170 L300 630" stroke="{N}" stroke-opacity="0.3" stroke-width="6"/>'
              + "".join(f'<path d="M340 {y} L520 {y - 6}" stroke="{N}" stroke-opacity="0.3" stroke-width="8"{RC}/>' for y in range(250, 560, 50))),
    g("map", f'<g transform="translate(-130 0)">' + f'<path d="{canh.tongue_shape(300, 220, 200, 340)}" fill="{O}"/>'
             f'<rect x="200" y="220" width="200" height="90" fill="{N}"/><rect x="200" y="476" width="200" height="90" fill="{Y}"/>'
             f'<path d="M200 310 L400 310 M200 476 L400 476" stroke="{N}" stroke-width="5" stroke-dasharray="12 10"/></g>'))

# ---------- tập sau: cáp đáy biển ----------
A["A-CAP-BIEN"] = svg(BV,
    g("sea", f'<path d="M0 120 Q75 95 150 120 T300 120 T450 120 T600 120 L600 700 L0 700Z" fill="{N}" fill-opacity="0.45"/>'
             f'<path d="M0 560 Q150 520 300 560 T600 550 L600 700 L0 700Z" fill="{D}"/>'),
    g("cable", f'<path d="M-10 540 Q150 500 300 545 T610 535" stroke="{Y}" stroke-width="14" fill="none"{RC}/>',
      flow("M-10 540 Q150 500 300 545 T610 535")),
    g("pulse", "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{W}"/>' for x, y in ((90, 520), (300, 545), (500, 540)))))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-LUOI-5VI": ["tongue", "dots"], "A-NU-VI": ["bud", "pore"], "A-BIEU-DO": ["axis", "lines"], "A-SACH-1942": ["book", "map"],
          "A-CAP-BIEN": ["sea", "cable", "pulse"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-LUOI-5VI": [TW("dots", 0.35, 0.9), BOB("tongue", 6, 0, 2.0)],
    "A-NU-VI": [BOB("bud", 10, 0, 1.4), TW("pore", 0.4, 0.8)],
    "A-BIEU-DO": [BOB("lines", 12, 0, 1.0)],
    "A-SACH-1942": [BOB("map", 26, 0, 1.0), TW("book", 0.75, 1.4)],
    "A-CAP-BIEN": [TW("pulse", 0.2, 0.6), BOB("sea", 6, 10, 2.0)],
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
