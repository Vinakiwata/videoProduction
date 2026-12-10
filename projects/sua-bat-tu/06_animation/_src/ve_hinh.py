#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Có loài sứa không bao giờ chết vì già' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/sua-bat-tu/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

# ---------- sứa, polyp, cục tròn (sơ đồ: W chuông, O dạ dày, Y nhấn, D nét) ----------
def sj(x, y, s=1.0, op=1.0):
    t = "".join(f'<path d="M{dx} 34 q6 40 0 80" stroke="{W}" stroke-opacity="{0.8 * op:.2f}" stroke-width="5" fill="none"{RC}/>' for dx in range(-70, 71, 20))
    return (f'<g transform="translate({x} {y}) scale({s})">{t}<path d="M-80 34 Q-86 -90 0 -96 Q86 -90 80 34 Q0 46 -80 34Z" fill="{W}" fill-opacity="{0.35 * op:.2f}"/>'
            f'<path d="M-80 34 Q-86 -90 0 -96 Q86 -90 80 34" stroke="{W}" stroke-opacity="{op:.2f}" stroke-width="6" fill="none"{RC}/>'
            + "".join(f'<circle cx="{dx}" cy="{dy - 20}" r="14" fill="{O}" fill-opacity="{op:.2f}"/>' for dx, dy in ((-12, -10), (12, -10), (-12, 12), (12, 12))) + '</g>')
def sp(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q-6 -50 0 -100" stroke="{Y}" stroke-width="12" fill="none"{RC}/><ellipse cx="0" cy="-112" rx="18" ry="22" fill="{O}"/>'
            + "".join(f'<path d="M0 -126 l{18 * math.cos(a):.0f} {-18 * abs(math.sin(a)) - 8:.0f}" stroke="{W}" stroke-width="5"{RC}/>' for a in [q * math.pi / 6 for q in range(7)]) + '</g>')
def sb(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="50" ry="36" fill="{W}" fill-opacity="0.35"/><ellipse cx="0" cy="0" rx="50" ry="36" fill="none" stroke="{W}" stroke-width="6"/><ellipse cx="0" cy="2" rx="24" ry="16" fill="{O}"/></g>'
def arr(x1, y1, x2, y2, col=W):
    a = math.atan2(y2 - y1, x2 - x1)
    hx, hy = x2 - 26 * math.cos(a), y2 - 26 * math.sin(a)
    return (f'<path d="M{x1} {y1} L{hx:.0f} {hy:.0f}" stroke="{col}" stroke-width="10"{RC}/>'
            f'<path d="M{x2} {y2} L{hx - 14 * math.sin(a):.0f} {hy + 14 * math.cos(a):.0f} L{hx + 14 * math.sin(a):.0f} {hy - 14 * math.cos(a):.0f}Z" fill="{col}"/>')

A["A-QUAY-NGUOC"] = svg(BV,
    g("stages", sj(120, 220, 0.9) + sb(300, 420, 1.0) + sp(480, 620, 1.1)),
    g("arrows", arr(180, 330, 250, 390, Y) + arr(350, 450, 440, 520, Y)))

A["A-VONG-DOI"] = svg(BV,
    g("stages", f'<circle cx="80" cy="160" r="30" fill="{W}"/><circle cx="80" cy="160" r="12" fill="{O}"/>'
                + f'<ellipse cx="230" cy="290" rx="44" ry="22" fill="{W}"/><path d="M190 290 q-30 10 -40 30" stroke="{W}" stroke-width="6" fill="none"{RC}/>'
                + sp(370, 520, 1.0) + sj(500, 610, 0.65)),
    g("arrows", arr(115, 190, 185, 255) + arr(270, 320, 340, 380) + arr(410, 470, 455, 520)))

A["A-SUA-CHET"] = svg(BV,
    g("fade", sj(300, 200, 1.0, 1.0) + sj(300, 400, 0.9, 0.45) + sj(300, 590, 0.8, 0.15)),
    g("arrow", arr(450, 160, 450, 620, W)))

A["A-VONG-MAI"] = svg(BV,
    g("ring", f'<circle cx="300" cy="390" r="200" fill="none" stroke="{Y}" stroke-width="12" stroke-dasharray="40 24"/>'
              + arr(470, 280, 480, 330, Y) + arr(130, 500, 120, 450, Y)),
    g("stages", sj(300, 210, 0.7) + sb(470, 470, 0.8) + sp(150, 560, 0.8)))

A["A-TE-BAO"] = svg(BV,
    g("cellsA", "".join(f'<circle cx="{150 + 46 * math.cos(q * math.pi / 5):.0f}" cy="{300 + 40 * math.sin(q * math.pi / 5):.0f}" r="20" fill="{O if q % 2 else W}"/>' for q in range(10))),
    g("arrow", arr(240, 300, 360, 300, Y)),
    g("cellsB", "".join(f'<circle cx="{450 + (14 if q % 2 else -14)}" cy="{170 + 34 * q}" r="18" fill="{O if q % 3 == 0 else W}"/>' for q in range(10))))

A["A-GEN"] = svg(BV,
    g("helix", "".join(f'<circle cx="{300 + 120 * math.sin(q / 3):.0f}" cy="{80 + q * 22}" r="10" fill="{Y}"/><circle cx="{300 - 120 * math.sin(q / 3):.0f}" cy="{80 + q * 22}" r="10" fill="{O}"/>'
                       f'<path d="M{300 + 120 * math.sin(q / 3):.0f} {80 + q * 22} L{300 - 120 * math.sin(q / 3):.0f} {80 + q * 22}" stroke="{W}" stroke-width="4" stroke-opacity="0.6"/>' for q in range(28))))

A["A-COT"] = svg(BV,
    g("bars", f'<rect x="100" y="420" width="140" height="200" rx="14" fill="{W}" fill-opacity="0.6"/><rect x="360" y="220" width="140" height="400" rx="14" fill="{Y}"/>'
              f'<path d="M60 624 L540 624" stroke="{W}" stroke-width="8"{RC}/>'),
    g("icons", sj(170, 340, 0.45, 0.6) + sj(430, 140, 0.45)))

A["A-GAU-TUI"] = svg(BV,
    g("branch", f'<path d="M40 640 Q300 560 560 600" stroke="{O}" stroke-width="22" fill="none"{RC}/>'
                + "".join(f'<ellipse cx="{x}" cy="{y}" rx="40" ry="16" fill="{Y}" transform="rotate({r} {x} {y})"/>' for x, y, r in ((100, 610, -20), (480, 580, 20), (520, 630, 40)))),
    g("koala", f'<ellipse cx="300" cy="420" rx="120" ry="150" fill="{W}" fill-opacity="0.85"/><circle cx="300" cy="240" r="100" fill="{W}"/>'
               f'<circle cx="200" cy="180" r="50" fill="{W}"/><circle cx="400" cy="180" r="50" fill="{W}"/><circle cx="200" cy="180" r="26" fill="{O}"/><circle cx="400" cy="180" r="26" fill="{O}"/>'
               f'<ellipse cx="300" cy="260" rx="28" ry="36" fill="{D}"/><circle cx="260" cy="220" r="10" fill="{D}"/><circle cx="340" cy="220" r="10" fill="{D}"/>'
               f'<circle cx="230" cy="560" r="34" fill="{W}"/><circle cx="370" cy="560" r="34" fill="{W}"/>'
               + "".join(f'<path d="M{cx - 18} {560 + dy} q18 -10 36 0" stroke="{O}" stroke-width="3" fill="none"/>' for cx in (230, 370) for dy in (-10, 0, 10))))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-QUAY-NGUOC": ["stages", "arrows"], "A-VONG-DOI": ["stages", "arrows"], "A-SUA-CHET": ["fade", "arrow"], "A-VONG-MAI": ["ring", "stages"],
          "A-TE-BAO": ["cellsA", "arrow", "cellsB"], "A-GEN": ["helix"], "A-COT": ["bars", "icons"], "A-GAU-TUI": ["branch", "koala"],
          "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-QUAY-NGUOC": [TW("arrows", 0.2, 0.7), BOB("stages", 10, 0, 1.8)],
    "A-VONG-DOI": [TW("arrows", 0.2, 0.7), BOB("stages", 8, 0, 1.8)],
    "A-SUA-CHET": [BOB("fade", 20, 0, 1.6), TW("arrow", 0.3, 0.9)],
    "A-VONG-MAI": [{"layer": "ring", "recipe": "rotate", "center": [300, 390], "period_s": 6}, BOB("stages", 10, 0, 1.6)],
    "A-TE-BAO": [TW("cellsA", 0.3, 0.8), TW("cellsB", 0.3, 0.8), TW("arrow", 0.2, 0.6)],
    "A-GEN": [BOB("helix", 20, 0, 1.6)],
    "A-COT": [BOB("icons", 30, 0, 1.4), {"layer": "bars", "recipe": "pulse_opacity", "lo": 0.7, "hi": 1.0, "period_s": 1.6}],
    "A-GAU-TUI": [BOB("koala", 12, 6, 1.8)],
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
