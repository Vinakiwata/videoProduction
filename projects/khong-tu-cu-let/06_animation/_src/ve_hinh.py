#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Bạn không thể tự cù lét chính mình' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/khong-tu-cu-let/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

# ---------- tiểu não đoán trước ----------
A["A-TIEU-NAO"] = svg(BV,
    g("brain", brain(290, 400, 1.35) + f'<ellipse cx="455" cy="520" rx="70" ry="48" fill="{Y}"/>'
               + f'<path d="M395 505 Q455 490 510 520 M405 535 Q455 520 500 545" stroke="{O}" stroke-width="7" fill="none"{RC}/>'),
    g("think", f'<circle cx="430" cy="160" r="70" fill="{W}"/><circle cx="380" cy="250" r="20" fill="{W}"/><circle cx="410" cy="290" r="12" fill="{W}"/>'
               + f'<text x="430" y="190" font-family="{FONT}" font-size="90" font-weight="800" text-anchor="middle" fill="{N}">?</text>'))

# ---------- tín hiệu bị làm nhẹ ----------
def wave(x0, x1, yc, amp, col, sw=12, n=6):
    pts = " ".join(f"{x0 + k * (x1 - x0) / (n * 8):.0f},{yc - amp * math.sin(k * math.pi / 4):.0f}" for k in range(n * 8 + 1))
    return f'<polyline points="{pts}" stroke="{col}" stroke-width="{sw}" fill="none"{RC}/>'
A["A-TIN-HIEU"] = svg(BV,
    g("big", wave(60, 540, 220, 110, O)),
    g("arrow", f'<path d="M300 360 L300 450" stroke="{W}" stroke-width="16"{RC}/><path d="M262 418 L300 460 L338 418" stroke="{W}" stroke-width="16" fill="none"{RC}/>'),
    g("small", wave(60, 540, 560, 22, Y)))

# ---------- rô bốt cù lòng bàn tay ----------
A["A-ROBOT"] = svg(BV,
    g("base", f'<rect x="60" y="560" width="200" height="70" rx="20" fill="{W}"/><rect x="340" y="560" width="200" height="70" rx="20" fill="{W}"/>'),
    g("arms", f'<path d="M160 560 L160 400 L300 300 L440 400 L440 470" stroke="{W}" stroke-width="30" fill="none"{RC}/>'
              f'<circle cx="160" cy="400" r="24" fill="{N}"/><circle cx="300" cy="300" r="24" fill="{N}"/><circle cx="440" cy="400" r="24" fill="{N}"/>'),
    g("foam", f'<rect x="405" y="470" width="70" height="50" rx="16" fill="{Y}"/>'),
    g("handle", f'<rect x="120" y="500" width="80" height="60" rx="18" fill="{O}"/>'))

# ---------- chậm 0,2 giây: nhột tăng ----------
A["A-DONG-HO"] = svg(BV,
    g("clock", f'<circle cx="170" cy="250" r="120" fill="{W}"/><circle cx="170" cy="250" r="96" fill="{NV}"/>'
               f'<path d="M170 250 L170 172" stroke="{Y}" stroke-width="14"{RC}/><path d="M170 250 A78 78 0 0 1 244 226 L170 250Z" fill="{Y}" fill-opacity="0.6"/>'
               f'<rect x="150" y="112" width="40" height="30" rx="8" fill="{W}"/>'),
    g("bars", "".join(f'<rect x="{330 + k * 62}" y="{600 - h}" width="44" height="{h}" rx="12" fill="{Y if k == 2 else W}"/>' for k, h in enumerate((90, 170, 260)))),
    g("axis", f'<path d="M310 600 L540 600" stroke="{W}" stroke-width="6"{RC}/>'))

# ---------- tập sau: bản đồ vị giác ----------
A["A-LUOI"] = svg(BV,
    g("tongue", f'<path d="M160 120 C160 60 440 60 440 120 L440 380 C440 560 160 560 160 380Z" fill="{O}"/><path d="M300 110 L300 420" stroke="{D}" stroke-width="8" stroke-opacity="0.4"{RC}/>'
                + f'<path d="M170 200 L430 200 M170 320 L430 320" stroke="{W}" stroke-width="8" stroke-dasharray="14 12"/>'),
    g("cross", f'<path d="M140 140 L460 500 M460 140 L140 500" stroke="{W}" stroke-width="26"{RC}/>'))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-TIEU-NAO": ["brain", "think"], "A-TIN-HIEU": ["big", "arrow", "small"], "A-ROBOT": ["base", "arms", "foam", "handle"],
          "A-DONG-HO": ["clock", "bars", "axis"], "A-LUOI": ["tongue", "cross"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-TIEU-NAO": [BOB("think", 10, 0, 1.6), TW("brain", 0.75, 1.6)],
    "A-TIN-HIEU": [BOB("big", 14, 0, 0.8), BOB("small", 4, 0, 0.8), TW("arrow", 0.4, 1.0)],
    "A-ROBOT": [BOB("foam", 10, 8, 0.5), BOB("handle", 10, 8, 0.5)],
    "A-DONG-HO": [BOB("bars", 8, 0, 1.2), TW("clock", 0.7, 1.0)],
    "A-LUOI": [BOB("tongue", 8, 0, 1.6), TW("cross", 0.5, 1.0)],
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
