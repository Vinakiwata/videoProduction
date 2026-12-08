#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Buổi sáng bạn cao hơn buổi tối' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/sang-cao-hon/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

def stack(x, y0, n, disc_h, w=150, vh=56):
    """Cột đốt sống (trắng) xen đĩa đệm (vàng), từ y0 đi xuống."""
    out, y = "", y0
    for k in range(n):
        out += f'<rect x="{x - w / 2}" y="{y:.1f}" width="{w}" height="{vh}" rx="16" fill="{W}"/>'
        y += vh
        if k < n - 1:
            out += f'<rect x="{x - w * 0.42:.1f}" y="{y + 2:.1f}" width="{w * 0.84:.1f}" height="{disc_h - 4:.1f}" rx="{(disc_h - 4) / 2:.1f}" fill="{Y}"/>'
            y += disc_h
    return out, y

# ---------- đĩa bị ép ----------
_s, _ = stack(300, 200, 3, 22, 220, 90)
A["A-DIA-EP"] = svg(BV,
    g("spine", _s),
    g("press", f'<path d="M300 40 L300 160" stroke="{O}" stroke-width="22"{RC}/><path d="M256 120 L300 170 L344 120" stroke="{O}" stroke-width="22" fill="none"{RC}/>'),
    g("drops", "".join(drop(x, y, 16, N) for x, y in ((150, 310), (100, 330), (450, 320), (500, 345), (140, 440), (460, 450)))))

# ---------- cộng lại cả cột sống: sáng vs tối ----------
_a, ya = stack(180, 120, 8, 22, 130, 46)
_b, yb = stack(420, 120 + 8 * 7, 8, 14, 130, 46)
A["A-COT-SONG"] = svg(BV,
    g("morning", _a),
    g("evening", _b),
    g("marks", f'<path d="M80 120 L520 120" stroke="{Y}" stroke-width="8" stroke-dasharray="18 12"{RC}/>'
               f'<path d="M340 {120 + 56} L520 {120 + 56}" stroke="{W}" stroke-width="8"{RC}/>'
               f'<path d="M500 126 L500 170" stroke="{O}" stroke-width="10"{RC}/><path d="M488 154 L500 172 L512 154" stroke="{O}" stroke-width="8" fill="none"{RC}/>'))

# ---------- ngủ: đĩa phồng lại ----------
_s2, _ = stack(300, 160, 3, 46, 220, 90)
A["A-DIA-PHONG"] = svg(BV,
    g("spine", _s2),
    g("drops", "".join(drop(x, y, 16, N) for x, y in ((120, 330), (480, 330), (120, 470), (480, 470)))),
    g("arrows", "".join(f'<path d="M{x0} {y} L{x1} {y}" stroke="{N}" stroke-width="10"{RC}/>' for x0, x1, y in ((150, 190, 330), (450, 410, 330), (150, 190, 470), (450, 410, 470)))))

# ---------- giờ đầu hụt hơn một nửa ----------
A["A-GIO-DAU"] = svg(BV,
    g("axis", f'<path d="M80 600 L540 600" stroke="{W}" stroke-width="8"{RC}/>'),
    g("bars", f'<rect x="120" y="{600 - 54 * 7.6:.0f}" width="150" height="{54 * 7.6:.0f}" rx="18" fill="{Y}"/>'
              f'<rect x="340" y="{600 - 46 * 7.6:.0f}" width="150" height="{46 * 7.6:.0f}" rx="18" fill="{W}" fill-opacity="0.85"/>'),
    g("sun", f'<circle cx="195" cy="120" r="30" fill="{Y}"/>' + "".join(f'<path d="M{195 + 40 * math.cos(math.radians(a)):.0f} {120 + 40 * math.sin(math.radians(a)):.0f} L{195 + 52 * math.cos(math.radians(a)):.0f} {120 + 52 * math.sin(math.radians(a)):.0f}" stroke="{Y}" stroke-width="6"{RC}/>' for a in range(0, 360, 45))))

# ---------- tập sau: thìa sắt và đũa gỗ ----------
A["A-THIA-DUA"] = svg(BV,
    g("spoon", f'<ellipse cx="200" cy="230" rx="62" ry="86" fill="{W}"/><rect x="188" y="300" width="24" height="300" rx="12" fill="{W}"/>'),
    g("sticks", f'<path d="M360 140 L400 600" stroke="{Y}" stroke-width="22"{RC}/><path d="M430 140 L440 600" stroke="{Y}" stroke-width="22"{RC}/>'),
    g("q", f'<text x="300" y="680" font-family="{FONT}" font-size="0" fill="{W}"></text>'))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-DIA-EP": ["spine", "press", "drops"], "A-COT-SONG": ["morning", "evening", "marks"], "A-DIA-PHONG": ["spine", "drops", "arrows"],
          "A-GIO-DAU": ["axis", "bars", "sun"], "A-THIA-DUA": ["spoon", "sticks", "q"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-DIA-EP": [BOB("press", 14, 0, 1.2), BOB("drops", 10, 14, 1.6)],
    "A-COT-SONG": [TW("marks", 0.5, 1.2)],
    "A-DIA-PHONG": [BOB("drops", 8, 10, 1.6), TW("arrows", 0.4, 1.0)],
    "A-GIO-DAU": [BOB("bars", 6, 0, 1.6), TW("sun", 0.6, 1.4)],
    "A-THIA-DUA": [BOB("spoon", 8, 0, 1.8), BOB("sticks", 6, 0, 2.2)],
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
