#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Một đám mây nặng bằng một trăm con voi' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/may-nang-tram-con-voi/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

# ---------- giọt mây nhỏ hơn sợi tóc (kính lúp) ----------
random.seed(5)
_dots = "".join(f'<circle cx="{280 + random.uniform(-150, 150):.0f}" cy="{330 + random.uniform(-150, 150):.0f}" r="5" fill="{W}"/>' for _ in range(70))
A["A-GIOT-TOC"] = svg(BV,
    g("lens", f'<circle cx="280" cy="330" r="200" fill="{N}" fill-opacity="0.35" stroke="{W}" stroke-width="18"/>'
              f'<path d="M420 475 L540 600" stroke="{Y}" stroke-width="36"{RC}/>'),
    g("hair", f'<path d="M60 520 C180 420 300 330 520 120" stroke="{Y}" stroke-width="44" fill="none"{RC}/>'),
    g("dots", f'<g clip-path="none">{_dots}</g>'))

# ---------- giọt rơi chậm 1 cm/giây ----------
_ticks = "".join(f'<path d="M150 {130 + k * 44} L{190 if k % 5 else 210} {130 + k * 44}" stroke="{W}" stroke-width="6"{RC}/>' for k in range(11))
A["A-GIOT-ROI"] = svg(BV,
    g("beam", f'<path d="M360 40 L560 40 L470 680 L300 680Z" fill="{Y}" fill-opacity="0.18"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{Y}"/>' for x, y in ((420, 160), (470, 300), (390, 420), (450, 560), (500, 220)))),
    g("ruler", f'<rect x="120" y="110" width="40" height="480" rx="10" fill="{W}" fill-opacity="0.2"/>{_ticks}'),
    g("drop", drop(250, 200, 34, W)))

# ---------- khí ấm đẩy lên ----------
def warm_arrow(x):
    return (f'<path d="M{x} 620 C{x - 24} 560 {x + 24} 500 {x} 440 C{x - 24} 380 {x + 24} 320 {x} 260" stroke="{O}" stroke-width="14" fill="none"{RC}/>'
            f'<path d="M{x - 26} 284 L{x} 248 L{x + 26} 284" stroke="{O}" stroke-width="14" fill="none"{RC}/>')
A["A-KHI-AM"] = svg(BV,
    g("ground", f'<rect x="30" y="630" width="540" height="60" rx="20" fill="{O}" fill-opacity="0.6"/>'),
    g("air", "".join(warm_arrow(x) for x in (130, 300, 470))),
    g("drops", "".join(drop(x, y, 16, W) for x, y in ((210, 170), (380, 140), (300, 110), (110, 120), (490, 160), (230, 80), (420, 70)))))

# ---------- 1 triệu giọt = 1 hạt mưa ----------
random.seed(8)
_small = "".join(f'<circle cx="{300 + 220 * math.cos(a):.0f}" cy="{240 + 150 * math.sin(a):.0f}" r="{random.choice((7, 9, 11))}" fill="{W}"/>'
                 for a in [k * 2 * math.pi / 28 for k in range(28)])
A["A-GIOT-MUA"] = svg(BV,
    g("small", _small + f'<path d="M300 240 m-150 0 a150 100 0 1 0 300 0 a150 100 0 1 0 -300 0" stroke="{W}" stroke-width="4" stroke-dasharray="6 14" fill="none"/>'),
    g("rain", drop(300, 450, 60, N) + f'<circle cx="282" cy="440" r="12" fill="{W}" fill-opacity="0.6"/>'))

# ---------- tập sau: thước đo chiều cao ----------
_t2 = "".join(f'<path d="M270 {100 + k * 40} L{300 if k % 5 else 320} {100 + k * 40}" stroke="{W}" stroke-width="6"{RC}/>' for k in range(14))
A["A-THUOC-DO"] = svg(BV,
    g("ruler", f'<rect x="250" y="80" width="90" height="580" rx="16" fill="{W}" fill-opacity="0.15"/>{_t2}'),
    g("marks", f'<path d="M180 220 L410 220" stroke="{Y}" stroke-width="12"{RC}/><path d="M180 262 L410 262" stroke="{W}" stroke-width="12" stroke-dasharray="20 14"{RC}/>'),
    g("icons", f'<circle cx="110" cy="220" r="44" fill="{Y}"/>' + "".join(f'<path d="M{110 + 58 * math.cos(math.radians(a)):.0f} {220 + 58 * math.sin(math.radians(a)):.0f} L{110 + 74 * math.cos(math.radians(a)):.0f} {220 + 74 * math.sin(math.radians(a)):.0f}" stroke="{Y}" stroke-width="8"{RC}/>' for a in range(0, 360, 45))
              + f'<path d="M500 230 A42 42 0 1 1 470 300 A34 34 0 1 0 500 230Z" fill="{W}"/>'))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-GIOT-TOC": ["lens", "hair", "dots"], "A-GIOT-ROI": ["beam", "ruler", "drop"], "A-KHI-AM": ["ground", "air", "drops"],
          "A-GIOT-MUA": ["small", "rain"], "A-THUOC-DO": ["ruler", "marks", "icons"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-GIOT-TOC": [BOB("dots", 6, 4, 2.0), BOB("lens", 6, 4, 2.6)],
    "A-GIOT-ROI": [{"layer": "drop", "recipe": "fall", "dx": 0, "dy": 700, "period_s": 12.0}, TW("beam", 0.6, 1.6)],
    "A-KHI-AM": [{"layer": "air", "recipe": "rise", "dx": 0, "dy": -700, "period_s": 3.0}, BOB("drops", 8, 3, 2.2)],
    "A-GIOT-MUA": [BOB("small", 6, 0, 1.6), {"layer": "rain", "recipe": "fall", "dx": 0, "dy": 700, "period_s": 2.4}],
    "A-THUOC-DO": [TW("marks", 0.5, 1.0)],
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
