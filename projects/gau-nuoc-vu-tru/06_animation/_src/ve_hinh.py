#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Gấu nước sống sót được ngoài không gian' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/gau-nuoc-vu-tru/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

# ---------- gấu nước sơ đồ (4 màu: Y thân, O bóng, D mắt, W đốm sáng) ----------
def bear(x, y, s=1.0, awake=True, rot=0):
    if not awake:
        return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="52" fill="{O}"/>'
                + "".join(f'<path d="M{dx} -46 Q{dx + 6} 0 {dx} 46" stroke="{Y}" stroke-opacity="0.6" stroke-width="7" fill="none"{RC}/>' for dx in (-34, -8, 18, 42)) + '</g>')
    legs = "".join(f'<path d="M{lx - 18} 40 Q{lx - 22} 92 {lx} 96 Q{lx + 22} 92 {lx + 18} 40Z" fill="{O}"/>' for lx in (-85, -30, 25, 80))
    body = f'<ellipse cx="0" cy="0" rx="130" ry="70" fill="{Y}"/>' + "".join(f'<path d="M{dx} -62 Q{dx + 10} 0 {dx} 62" stroke="{O}" stroke-width="7" fill="none"{RC}/>' for dx in (-40, 10, 60))
    hd = (f'<circle cx="-128" cy="-6" r="56" fill="{Y}"/><ellipse cx="-148" cy="-18" rx="11" ry="14" fill="{D}"/><circle cx="-144" cy="-23" r="4" fill="{W}"/>'
          f'<ellipse cx="-108" cy="-18" rx="11" ry="14" fill="{D}"/><circle cx="-104" cy="-23" r="4" fill="{W}"/><ellipse cx="-128" cy="18" rx="12" ry="10" fill="{O}"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{legs}{body}{hd}</g>'

# ---------- bé hơn hạt cát ----------
A["A-HAT-CAT"] = svg(BV,
    g("sand", f'<path d="M330 170 Q520 150 560 330 Q590 520 420 590 Q300 630 250 480 Q210 340 260 230 Q290 180 330 170Z" fill="{O}"/>'
              f'<path d="M300 250 Q330 220 380 215" stroke="{W}" stroke-opacity="0.7" stroke-width="12" fill="none"{RC}/>'),
    g("bear", bear(150, 520, 0.6, rot=-6)),
    g("suit", f'<g transform="translate(130 210)"><circle cx="0" cy="-40" r="44" fill="{W}"/><rect x="-46" y="0" width="92" height="96" rx="24" fill="{W}"/><circle cx="0" cy="-40" r="28" fill="{D}"/>'
              f'<path d="M-70 -90 L70 110" stroke="{O}" stroke-width="16"{RC}/></g>'))

# ---------- 10 ngày chân không: khay viên khô, tia vũ trụ ----------
A["A-KHAY"] = svg(BV,
    g("tray", f'<rect x="80" y="460" width="440" height="120" rx="20" fill="{W}"/><rect x="100" y="470" width="400" height="70" rx="14" fill="{D}" fill-opacity="0.25"/>'
              + "".join(bear(x, 500, 0.32, awake=False, rot=r) for x, r in ((160, -10), (250, 8), (340, -4), (430, 12)))),
    g("rays", "".join(f'<path d="M{x} 60 L{x - 60} 400" stroke="{Y}" stroke-width="10" stroke-dasharray="30 22"{RC}/>' for x in (180, 300, 420, 540))))

# ---------- co thành viên ----------
A["A-CO-VIEN"] = svg(BV,
    g("awake", bear(170, 300, 0.75)),
    g("arrow", f'<path d="M300 400 Q330 470 380 500" stroke="{W}" stroke-width="12" fill="none"{RC}/><path d="M360 470 L386 504 L344 512Z" fill="{W}"/>'),
    g("tun", bear(430, 560, 0.85, awake=False, rot=-8)))

# ---------- tập sau: tôm tít ----------
A["A-TOM-TIT"] = svg(BV,
    g("speed", "".join(f'<path d="M40 {y} L230 {y}" stroke="{W}" stroke-width="10" stroke-opacity="0.6"{RC}/>' for y in (300, 360, 420))),
    g("shrimp", f'<g transform="translate(330 380)"><path d="M-40 0 Q60 -110 200 -40 Q250 0 200 60 Q80 110 -40 40Z" fill="{O}"/>'
                + "".join(f'<path d="M{x} -60 Q{x + 14} 0 {x} 70" stroke="{Y}" stroke-width="8" fill="none"{RC}/>' for x in (40, 90, 140))
                + f'<circle cx="-40" cy="-10" r="44" fill="{O}"/><circle cx="-60" cy="-60" r="16" fill="{Y}"/><circle cx="-24" cy="-64" r="16" fill="{Y}"/><circle cx="-60" cy="-60" r="7" fill="{D}"/><circle cx="-24" cy="-64" r="7" fill="{D}"/>'
                f'<path d="M-70 20 Q-150 40 -170 -10 Q-150 -40 -110 -20" stroke="{Y}" stroke-width="22" fill="none"{RC}/><circle cx="-176" cy="-14" r="24" fill="{Y}"/></g>'))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-HAT-CAT": ["sand", "bear", "suit"], "A-KHAY": ["tray", "rays"], "A-CO-VIEN": ["awake", "arrow", "tun"], "A-TOM-TIT": ["speed", "shrimp"],
          "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-HAT-CAT": [BOB("bear", 14, 10, 1.4), TW("suit", 0.5, 1.0)],
    "A-KHAY": [TW("rays", 0.2, 0.6), BOB("tray", 6, 0, 1.8)],
    "A-CO-VIEN": [BOB("awake", 12, 0, 1.2), TW("arrow", 0.3, 0.8), BOB("tun", 8, 0, 1.6)],
    "A-TOM-TIT": [BOB("shrimp", 26, 30, 0.8), TW("speed", 0.2, 0.5)],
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
