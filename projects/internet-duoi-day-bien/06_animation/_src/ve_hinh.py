#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Tin nhắn của bạn chạy qua đáy đại dương' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/internet-duoi-day-bien/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

# ---------- hai bờ biển nối bằng cáp ----------
def house(x, y, s, col):
    return f'<g transform="translate({x} {y}) scale({s})"><rect x="-26" y="-40" width="52" height="40" fill="{col}"/><path d="M-32 -40 L0 -66 L32 -40Z" fill="{O}"/><rect x="-8" y="-22" width="16" height="22" fill="{NV}"/></g>'
CAB = "M90 330 C150 600 450 600 510 330"
A["A-HAI-BO"] = svg(BV,
    g("sea", f'<path d="M0 300 Q75 285 150 300 T300 300 T450 300 T600 300 L600 700 L0 700Z" fill="{N}" fill-opacity="0.45"/>'
             f'<path d="M0 260 L120 260 Q150 262 160 320 L0 320Z" fill="{W}"/><path d="M600 260 L480 260 Q450 262 440 320 L600 320Z" fill="{W}"/>'
             + house(50, 260, 0.9, Y) + house(550, 260, 0.9, Y)),
    g("cable", f'<path d="{CAB}" stroke="{Y}" stroke-width="16" fill="none"{RC}/>', flow(CAB)),
    g("sat", f'<g opacity="0.45"><rect x="280" y="90" width="40" height="28" rx="4" fill="{W}"/><rect x="226" y="96" width="46" height="16" fill="{W}"/><rect x="328" y="96" width="46" height="16" fill="{W}"/></g>'),
    g("pulse", "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{W}"/>' for x, y in ((150, 500), (300, 545), (450, 500)))))

# ---------- mặt cắt sợi cáp ----------
A["A-MAT-CAT"] = svg(BV,
    g("rings", f'<circle cx="300" cy="380" r="250" fill="{D}"/><circle cx="300" cy="380" r="200" fill="{W}" fill-opacity="0.25"/>'
               + "".join(f'<circle cx="{300 + 175 * math.cos(a * math.pi / 9):.0f}" cy="{380 + 175 * math.sin(a * math.pi / 9):.0f}" r="18" fill="{W}" fill-opacity="0.55"/>' for a in range(18))
               + f'<circle cx="300" cy="380" r="130" fill="{N}"/><circle cx="300" cy="380" r="80" fill="{D}"/>'),
    g("fibers", "".join(f'<circle cx="{300 + 42 * math.cos(a * math.pi / 4):.0f}" cy="{380 + 42 * math.sin(a * math.pi / 4):.0f}" r="9" fill="{Y}"/>' for a in range(8)) + f'<circle cx="300" cy="380" r="9" fill="{Y}"/>'))

# ---------- 2023: năm tuyến cáp đều sự cố ----------
def xmark(x, y):
    return f'<path d="M{x - 26} {y - 26} L{x + 26} {y + 26} M{x + 26} {y - 26} L{x - 26} {y + 26}" stroke="{O}" stroke-width="16"{RC}/>'
A["A-NAM-CAP"] = svg(BV,
    g("cables", "".join(f'<path d="M40 {y} Q300 {y + 24} 560 {y}" stroke="{W}" stroke-width="18" fill="none"{RC}/>' for y in (150, 260, 370, 480, 590))),
    g("x", "".join(xmark(x, y + 12) for x, y in ((380, 150), (220, 260), (440, 370), (300, 480), (160, 590)))))

# ---------- tập sau: gấu nước ----------
A["A-GAU-NUOC"] = svg(BV,
    g("stars", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}"/>' for x, y, r in ((60, 90, 6), (520, 120, 8), (90, 560, 5), (540, 600, 6), (300, 60, 5), (470, 420, 4), (120, 330, 4)))),
    g("bear", f'<g transform="rotate(-8 300 360)"><ellipse cx="300" cy="360" rx="200" ry="120" fill="{Y}"/>'
              + "".join(f'<path d="M{x} 360 Q{x + 6} 300 {x} 250" stroke="{O}" stroke-opacity="0.5" stroke-width="10" fill="none"{RC}/>' for x in (210, 270, 330, 390))
              + "".join(f'<ellipse cx="{x}" cy="470" rx="26" ry="34" fill="{Y}"/><path d="M{x - 14} 500 l-6 12 M{x} 504 l0 12 M{x + 14} 500 l6 12" stroke="{O}" stroke-width="5"{RC}/>' for x in (170, 250, 350, 430))
              + f'<circle cx="110" cy="340" r="70" fill="{Y}"/><circle cx="90" cy="320" r="10" fill="{D}"/><circle cx="130" cy="322" r="10" fill="{D}"/><ellipse cx="108" cy="362" rx="16" ry="12" fill="{O}"/></g>'))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-HAI-BO": ["sea", "cable", "sat", "pulse"], "A-MAT-CAT": ["rings", "fibers"], "A-NAM-CAP": ["cables", "x"], "A-GAU-NUOC": ["stars", "bear"],
          "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-HAI-BO": [TW("pulse", 0.15, 0.6), BOB("sea", 6, 10, 2.0)],
    "A-MAT-CAT": [TW("fibers", 0.2, 0.7), BOB("rings", 8, 0, 1.6)],
    "A-NAM-CAP": [TW("x", 0.3, 0.8), BOB("cables", 10, 0, 1.4)],
    "A-GAU-NUOC": [BOB("bear", 22, 10, 1.8), TW("stars", 0.2, 0.9)],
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
