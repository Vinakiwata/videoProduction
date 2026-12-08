#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Não bạn sẽ nghe thấy một câu không hề có thật' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ao-giac-am-thanh/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


# ---------- loa bật tiếng (icon đặt trên cảnh) ----------
A["A-LOA"] = svg("0 0 400 400",
    f'<circle cx="200" cy="200" r="190" fill="{NV}" fill-opacity="0.9"/>',
    g("spk", f'<path d="M90 160 L140 160 L210 100 L210 300 L140 240 L90 240Z" fill="{Y}"{RC}/>'),
    g("arcs", "".join(f'<path d="M{240 + k * 30} {150 - k * 25} Q{285 + k * 40} 200 {240 + k * 30} {250 + k * 25}" stroke="{W}" stroke-width="16" fill="none"{RC}/>' for k in range(3))))

# ---------- cột sóng âm nhảy (đặt trên cảnh khi phát đoạn âm) ----------
def bars(xs, hs, col):
    return "".join(f'<rect x="{x - 14}" y="{150 - h / 2}" width="28" height="{h}" rx="14" fill="{col}"/>' for x, h in zip(xs, hs))


XS = [80 + k * 55 for k in range(9)]
A["A-SONG-NHAY"] = svg("0 0 600 300",
    f'<rect x="10" y="10" width="580" height="280" rx="40" fill="{NV}" fill-opacity="0.92"/>',
    g("b1", bars(XS[0::3], (90, 200, 120), Y)),
    g("b2", bars(XS[1::3], (160, 230, 80), W)),
    g("b3", bars(XS[2::3], (60, 180, 140), Y)))

# ---------- hai lượt nghe y nguyên ----------
ROW1, ROW2 = 220, 480
A["A-HAI-DAI"] = svg(BV,
    g("rows", wave_noise(60, 540, ROW1, 110, W) + wave_noise(60, 540, ROW2, 110, W)
              + f'<path d="M250 340 L350 340 M250 375 L350 375" stroke="{Y}" stroke-width="16"{RC}/>'),
    g("head", flow(f"M60 {ROW1} L540 {ROW1}") + flow(f"M60 {ROW2} L540 {ROW2}")))

# ---------- câu thật: dấu tích ----------
A["A-DAU-TICH"] = svg("0 0 400 400",
    g("tick", f'<circle cx="200" cy="200" r="170" fill="{W}"/><path d="M115 205 L180 270 L295 135" stroke="{G}" stroke-width="40" fill="none"{RC}/>'))

# ---------- xoá chi tiết: sóng rõ → chỉ còn nhịp ----------
A["A-LOC"] = svg(BV,
    g("clean", wave_clean(60, 540, 170, 120, W)),
    g("arrow", arrow(300, 320, 300, 400, Y, 16, 30)),
    g("noisy", wave_noise(60, 540, 540, 120, N, seed=5) + "".join(
        f'<path d="M{60 + 480 * t:.1f} {540 - 120 * env(t) - 8:.1f} L{60 + 480 * (t + 0.01):.1f} {540 - 120 * env(t + 0.01) - 8:.1f}" stroke="{Y}" stroke-width="8"{RC}/>'
        for t in [i / 100 for i in range(100)])))

# ---------- não đoán và lấp chỗ trống ----------
SLOTS = [(215, 330), (300, 300), (385, 330)]
A["A-NAO-LAP"] = svg(BV,
    g("brain", brain(300, 330, 1.55)
               + "".join(f'<rect x="{x - 34}" y="{y - 34}" width="68" height="68" rx="12" fill="{NV}" fill-opacity="0.35" stroke="{NV}" stroke-width="6" stroke-dasharray="12 9"/>' for x, y in SLOTS)),
    g("tiles", "".join(f'<rect x="{x - 30}" y="{y - 30 + 200}" width="60" height="60" rx="12" fill="{Y}"/>' for x, y in SLOTS)
               + "".join(arrow(x, y + 160, x, y + 60, Y, 10, 18) for x, y in SLOTS)))

# ---------- kết ----------
def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-LOA": ["spk", "arcs"], "A-SONG-NHAY": ["b1", "b2", "b3"], "A-HAI-DAI": ["rows", "head"], "A-DAU-TICH": ["tick"],
          "A-LOC": ["clean", "arrow", "noisy"], "A-NAO-LAP": ["brain", "tiles"], "A-BINH-LUAN": ["bubble", "heart"],
          "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
DOT = lambda layer, color=Y, r=12, sp=2000, p=1.2: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.1, "opacity": 1, "color": color}
MOTION = {
    "A-LOA": [BOB("spk", 0, 8, 0.5), TW("arcs", 0.2, 0.6)],
    "A-SONG-NHAY": [BOB("b1", 26, 0, 0.35), BOB("b2", 30, 0, 0.45), BOB("b3", 22, 0, 0.3)],
    "A-HAI-DAI": [BOB("rows", 10, 0, 1.6), DOT("head", Y, 16, 2000, 1.6)],
    "A-DAU-TICH": [BOB("tick", 12, 0, 1.0)],
    "A-LOC": [BOB("clean", 10, 0, 1.4), BOB("arrow", 14, 0, 0.7), BOB("noisy", 10, 0, 1.4)],
    "A-NAO-LAP": [BOB("brain", 10, 0, 1.6), BOB("tiles", 40, 0, 1.2)],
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
