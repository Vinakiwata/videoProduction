#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Thìa sắt và đũa gỗ lạnh như nhau' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/thia-lanh-hon/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

def tip_outline(x, y, w=170, h=330):
    """Đầu ngón tay nhìn nghiêng, chĩa xuống, đáy tròn tại (x, y)."""
    return (f'M{x - w / 2} {y - h} L{x - w / 2} {y - w / 2} A{w / 2} {w / 2} 0 0 0 {x + w / 2} {y - w / 2} L{x + w / 2} {y - h}')

def heat_dots(pts, r=12):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}"/>' for x, y in pts)

# ---------- da chỉ biết mình mất nhiệt ----------
A["A-DA-MAT"] = svg(BV,
    g("finger", f'<path d="{tip_outline(300, 430)}Z" fill="{W}" fill-opacity="0.18"/><path d="{tip_outline(300, 430)}" stroke="{W}" stroke-width="12" fill="none"{RC}/>'),
    g("dots", heat_dots(((250, 300), (330, 260), (290, 360), (350, 340), (240, 390)))),
    g("out", heat_dots(((300, 500), (260, 560), (340, 600)), 10) + f'<path d="M300 470 L300 650" stroke="{O}" stroke-width="10" stroke-dasharray="4 18"{RC}/>'))

# ---------- sắt: kéo hơi ấm thật nhanh ----------
A["A-SAT-DAN"] = svg(BV,
    g("bar", f'<rect x="40" y="470" width="520" height="90" rx="20" fill="{W}"/>'),
    g("finger", f'<path d="{tip_outline(300, 470)}Z" fill="{N}" fill-opacity="0.5"/><path d="{tip_outline(300, 470)}" stroke="{W}" stroke-width="12" fill="none"{RC}/>'),
    g("dots", heat_dots(((300, 515), (360, 515), (420, 515), (480, 515), (240, 515), (180, 515), (120, 515)))))

# ---------- gỗ: hơi ấm ở yên ----------
A["A-GO-DAN"] = svg(BV,
    g("bar", f'<rect x="40" y="470" width="520" height="90" rx="20" fill="{Y}"/>'),
    g("finger", f'<path d="{tip_outline(300, 470)}Z" fill="{O}" fill-opacity="0.35"/><path d="{tip_outline(300, 470)}" stroke="{W}" stroke-width="12" fill="none"{RC}/>'),
    g("dots", heat_dots(((260, 330), (330, 300), (300, 390), (350, 400), (250, 420)))))

# ---------- tập sau: tự cù lét ----------
A["A-LONG-VU"] = svg(BV,
    g("feather", f'<path d="M180 600 C220 420 330 220 470 120 C450 260 360 470 180 600Z" fill="{W}"/><path d="M180 600 L430 170" stroke="{N}" stroke-width="8"{RC}/>'
                 + "".join(f'<path d="M{200 + k * 24} {560 - k * 42} L{170 + k * 24} {520 - k * 42}" stroke="{N}" stroke-width="4"{RC}/>' for k in range(9))),
    g("q", f'<text x="470" y="520" font-family="{FONT}" font-size="200" font-weight="800" text-anchor="middle" fill="{Y}">?</text>'))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-DA-MAT": ["finger", "dots", "out"], "A-SAT-DAN": ["bar", "finger", "dots"], "A-GO-DAN": ["bar", "finger", "dots"],
          "A-LONG-VU": ["feather", "q"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-DA-MAT": [{"layer": "out", "recipe": "fall", "dx": 0, "dy": 700, "period_s": 3.0}, TW("dots", 0.5, 1.0)],
    "A-SAT-DAN": [{"layer": "dots", "recipe": "rise", "dx": 600, "dy": 0, "period_s": 1.0}],
    "A-GO-DAN": [BOB("dots", 4, 2, 2.4)],
    "A-LONG-VU": [{"layer": "feather", "recipe": "rotate", "center": [300, 380], "period_s": 0}, BOB("feather", 14, 10, 1.4), TW("q", 0.5, 1.0)],
    "A-BINH-LUAN": [TW("heart", 0.5, 1.0)],
}
MOTION["A-LONG-VU"] = [BOB("feather", 14, 10, 1.4), TW("q", 0.5, 1.0)]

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
