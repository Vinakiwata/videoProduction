#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Tôm tít đấm vỡ được cả kính bể cá' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/tom-tit-cu-dam/06_animation/_src/ve_hinh.py [thư_mục_ra]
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

# ---------- tay đấm (sơ đồ, 4 màu: O càng, Y vệt, W, D) ----------
def club(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M120 0 L0 0" stroke="{O}" stroke-width="34"{RC}/>'
            f'<ellipse cx="-14" cy="0" rx="44" ry="34" fill="{O}"/><ellipse cx="-24" cy="-10" rx="14" ry="9" fill="{W}" fill-opacity="0.6"/></g>')

# ---------- cú đấm chưa tới 0,003 giây ----------
A["A-TOC-DO"] = svg(BV,
    g("arc", f'<path d="M470 560 A260 260 0 0 1 210 300" stroke="{Y}" stroke-width="14" stroke-dasharray="40 26" fill="none"{RC}/>'
             + "".join(f'<path d="M{x} {y} l60 -10" stroke="{W}" stroke-width="10" stroke-opacity="0.6"{RC}/>' for x, y in ((250, 250), (240, 300), (260, 350)))),
    g("club", club(170, 300, 1.2, -20)),
    g("watch", f'<circle cx="440" cy="190" r="80" fill="{W}"/><rect x="426" y="90" width="28" height="22" rx="6" fill="{W}"/><path d="M440 190 L440 130" stroke="{D}" stroke-width="10"{RC}/><path d="M440 190 L480 210" stroke="{O}" stroke-width="10"{RC}/>'))

# ---------- lò xo hình yên ngựa ----------
def saddle(cx, cy, w, bend):
    return (f'<path d="M{cx - w} {cy} Q{cx} {cy - bend} {cx + w} {cy} Q{cx} {cy + bend * 0.5} {cx - w} {cy}Z" fill="{Y}"/>'
            f'<path d="M{cx - w} {cy} Q{cx} {cy - bend} {cx + w} {cy}" stroke="{O}" stroke-width="8" fill="none"{RC}/>')
A["A-LO-XO"] = svg(BV,
    g("press", saddle(160, 300, 110, 30) + f'<path d="M160 180 L160 250" stroke="{W}" stroke-width="12"{RC}/><path d="M138 232 L160 262 L182 232" stroke="{W}" stroke-width="12" fill="none"{RC}/>'),
    g("release", saddle(440, 330, 110, 120) + "".join(f'<path d="M{440 + dx} 230 l{dx // 2} -50" stroke="{W}" stroke-width="10"{RC}/>' for dx in (-60, 0, 60))),
    g("club", club(300, 560, 1.1, 0)))

# ---------- xé nước thành bong bóng ----------
A["A-BONG-BONG"] = svg(BV,
    g("club", club(380, 380, 1.3, 0)),
    g("bubble", f'<circle cx="230" cy="380" r="90" fill="{W}" fill-opacity="0.25"/><circle cx="230" cy="380" r="90" fill="none" stroke="{W}" stroke-width="8"/>'
                + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="5"/>' for x, y, r in ((130, 300, 22), (120, 460, 16), (170, 250, 12)))),
    g("shell", f'<path d="M20 300 Q-10 380 20 460 L60 460 Q40 380 60 300Z" fill="{O}" fill-opacity="0.6"/>'))

# ---------- bong bóng vỡ: cú thứ hai, loé sáng ----------
def star(x, y, r):
    pts = " ".join(f"{x + (r if k % 2 == 0 else r * 0.4) * math.cos(k * math.pi / 6):.0f},{y + (r if k % 2 == 0 else r * 0.4) * math.sin(k * math.pi / 6):.0f}" for k in range(12))
    return f'<polygon points="{pts}" fill="{Y}"/>'
A["A-BONG-VO"] = svg(BV,
    g("shell", f'<path d="M60 220 Q0 380 60 540 L150 540 Q110 380 150 220Z" fill="{O}"/>'
               + "".join(f'<path d="M{x} {y} l30 -16" stroke="{W}" stroke-width="7"{RC}/>' for x, y in ((90, 320), (80, 400), (95, 470)))),
    g("flash", star(250, 380, 120) + f'<circle cx="250" cy="380" r="40" fill="{W}"/>'),
    g("wave", "".join(f'<path d="M{250 + r} {380 - r * 0.9:.0f} A{r} {r} 0 0 1 {250 + r} {380 + r * 0.9:.0f}" stroke="{W}" stroke-width="8" fill="none" stroke-opacity="0.7"{RC}/>' for r in (160, 210))))

# ---------- tập sau: sứa ----------
A["A-SUA"] = svg(BV,
    g("bell", f'<path d="M150 330 Q150 140 300 140 Q450 140 450 330 Q300 300 150 330Z" fill="{W}" fill-opacity="0.85"/><path d="M240 270 Q300 300 360 270" stroke="{O}" stroke-width="10" fill="none"{RC}/>'
              f'<circle cx="250" cy="230" r="14" fill="{D}"/><circle cx="350" cy="230" r="14" fill="{D}"/>'),
    g("tent", "".join(f'<path d="M{x} 320 Q{x - 20} 420 {x} 500 Q{x + 20} 580 {x} 640" stroke="{Y}" stroke-width="9" fill="none"{RC}/>' for x in (190, 245, 300, 355, 410))))


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-TOC-DO": ["arc", "club", "watch"], "A-LO-XO": ["press", "release", "club"], "A-BONG-BONG": ["club", "bubble", "shell"],
          "A-BONG-VO": ["shell", "flash", "wave"], "A-SUA": ["bell", "tent"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-TOC-DO": [BOB("club", 30, 30, 0.5), TW("arc", 0.3, 0.5)],
    "A-LO-XO": [TW("press", 0.4, 0.8), TW("release", 0.4, 0.8), BOB("club", 30, 40, 0.6)],
    "A-BONG-BONG": [BOB("club", 24, 30, 0.6), TW("bubble", 0.4, 0.7)],
    "A-BONG-VO": [TW("flash", 0.1, 0.4), TW("wave", 0.2, 0.6)],
    "A-SUA": [BOB("bell", 20, 0, 1.6), BOB("tent", 12, 6, 1.6)],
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
