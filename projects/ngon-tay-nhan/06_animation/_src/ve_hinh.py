#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Ngón tay nhăn khi ngâm nước' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ngon-tay-nhan/06_animation/_src/ve_hinh.py [thư_mục_ra]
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



# ---------- da phồng? sai (icon đặt trên cảnh) ----------
A["A-PHONG-SAI"] = svg("0 0 400 400",
    f'<circle cx="200" cy="200" r="190" fill="{NV}" fill-opacity="0.92"/>',
    g("puff", f'<path d="M150 330 L150 170 Q150 70 200 70 Q250 70 250 170 L250 330Z" fill="{W}"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{N}"/>' for x, y in ((200, 130), (180, 190), (220, 240)))),
    g("cross", f'<path d="M95 95 L305 305 M305 95 L95 305" stroke="{O}" stroke-width="34" stroke-linecap="round"/>'))

# ---------- mặt cắt đầu ngón tay (đường cong mềm, có móng) ----------
FO = lambda wr: canh._finger_outline(300, 760, 300, 80, 300 if not wr else 270, 0)
def soft_finger(x0, y0, x1, y1, w, wrinkled, bend=0, fill=W, line=N):
    d = canh._finger_outline(x0, y0, x1, y1, w, bend)
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    out = f'<path d="{d}" fill="{fill}"/>'
    if wrinkled:
        for k in range(4):
            s = L - w * 0.2 - k * w * 0.26; cx, cy = x0 + ux * s, y0 + uy * s; r = w * 0.32
            out += (f'<path d="M{cx - nx * r:.1f} {cy - ny * r:.1f} C{cx - nx * r * 0.4 + ux * w * 0.14:.1f} {cy - ny * r * 0.4 + uy * w * 0.14:.1f} '
                    f'{cx + nx * r * 0.4:.1f} {cy + ny * r * 0.4:.1f} {cx + nx * r:.1f} {cy + ny * r:.1f}" stroke="{line}" stroke-width="{w * 0.07:.1f}" fill="none"{RC}/>')
    return out
def tip(wr):
    w = 300 if not wr else 262
    outline = canh._finger_outline(300, 780, 300, 90 if not wr else 120, w, 0)
    if wr:
        outline = ("M169 780 C166 600 160 420 168 300 C172 230 186 190 206 176 C214 158 230 150 242 160 C252 140 272 134 284 148 "
                   "C296 128 318 128 328 146 C342 136 362 142 370 162 C386 158 402 168 404 184 C420 200 430 240 432 300 C440 420 434 600 431 780")
    bumps = ""
    vw = 26 if not wr else 11
    sp = 70 if not wr else 50
    top = 260 if not wr else 300
    vessel = (f'<path d="M{300 - sp} 760 C{300 - sp} 560 {300 - sp - 10} {top + 80} {300 - sp + 10} {top + 30} C{300 - sp / 2} {top - 20} {300 + sp / 2} {top - 20} {300 + sp - 10} {top + 30} '
              f'C{300 + sp + 10} {top + 80} {300 + sp} 560 {300 + sp} 760" stroke="{O}" stroke-width="{vw}" fill="none"{RC}/>')
    nail = f'<path d="M240 {200 if not wr else 225} C250 {150 if not wr else 180} 350 {150 if not wr else 180} 360 {200 if not wr else 225}" stroke="{W}" stroke-opacity="0.5" stroke-width="8" fill="none"{RC}/>'
    return outline, bumps + nail, vessel
NERVE = "M300 760 C300 600 296 480 288 400 C282 350 270 320 258 300"
for k, wr in (("A-MAT-CAT", False), ("A-MAT-CAT-XEP", True)):
    outline, extra, vessel = tip(wr)
    A[k] = svg(BV,
        g("finger", f'<path d="{outline}" fill="{W}" fill-opacity="0.16" stroke="{W}" stroke-width="12"{RC}/>{extra}'),
        g("vessels", vessel),
        f'<path d="{NERVE}" stroke="{Y}" stroke-width="10" fill="none"{RC}/>',
        g("signal", flow(NERVE)))

# ---------- phép thử: ngâm tay trong chậu, kính lúp ----------
A["A-NGAM-TAY"] = svg(BV,
    g("hand", soft_finger(250, 560, 238, 170, 56, True, -4) + soft_finger(305, 560, 305, 140, 60, True) + soft_finger(360, 560, 372, 165, 56, True, 4)),
    g("bowl", f'<path d="M80 420 C90 560 180 640 300 640 C420 640 510 560 520 420Z" fill="{N}" fill-opacity="0.9"/>'
              f'<path d="M60 420 C160 400 220 440 300 420 C380 400 440 440 540 420" stroke="{W}" stroke-width="12" fill="none"{RC}/>'),
    g("lens", f'<circle cx="440" cy="200" r="70" fill="{W}" fill-opacity="0.15" stroke="{Y}" stroke-width="14"/><path d="M490 250 L545 315" stroke="{Y}" stroke-width="22"{RC}/>'))

# ---------- nhặt bi ướt + gai lốp ----------
A["A-NHAT-BI"] = svg(BV,
    g("pinch", f'<path d="M-20 170 C60 150 120 190 130 260 C140 330 120 410 40 430 L-20 430Z" fill="{W}"/>' + soft_finger(110, 210, 262, 232, 56, True, -10) + soft_finger(110, 380, 262, 296, 56, True, 10)
               + f'<circle cx="300" cy="264" r="36" fill="{N}"/><circle cx="288" cy="250" r="10" fill="{W}" fill-opacity="0.7"/>'),
    g("tyre", f'<circle cx="420" cy="520" r="130" fill="{W}"/><circle cx="420" cy="520" r="62" fill="{NV}"/><circle cx="420" cy="520" r="30" fill="{Y}"/>'
              + "".join(f'<path d="M{420 + 100 * math.cos(math.radians(a)):.0f} {520 + 100 * math.sin(math.radians(a)):.0f} Q{420 + 118 * math.cos(math.radians(a + 2)):.0f} {520 + 118 * math.sin(math.radians(a + 2)):.0f} {420 + 128 * math.cos(math.radians(a + 10)):.0f} {520 + 128 * math.sin(math.radians(a + 10)):.0f}" stroke="{NV}" stroke-width="12" fill="none"{RC}/>' for a in range(0, 360, 20))),
    g("drops", "".join(f'<path d="M{x} {y} q-10 18 0 25 q10 -7 0 -25Z" fill="{N}"/>' for x, y in ((250, 560), (300, 600), (560, 420), (560, 600), (90, 600)))))

# ---------- hai nghiên cứu, kết quả khác nhau ----------
def board(x, y, ok):
    mark = (f'<path d="M{x + 40} {y + 150} L{x + 85} {y + 195} L{x + 160} {y + 105}" stroke="{G}" stroke-width="22" fill="none"{RC}/>' if ok
            else f'<path d="M{x + 45} {y + 135} L{x + 155} {y + 135} M{x + 45} {y + 175} L{x + 155} {y + 175}" stroke="{N}" stroke-width="20"{RC}/>')
    return (f'<rect x="{x}" y="{y}" width="200" height="270" rx="18" fill="{W}"/><rect x="{x + 60}" y="{y - 18}" width="80" height="36" rx="10" fill="{Y}"/>'
            + "".join(f'<path d="M{x + 30} {y + yy} L{x + 170} {y + yy}" stroke="{N}" stroke-opacity="0.35" stroke-width="8"{RC}/>' for yy in (230, 250)) + mark)
A["A-HAI-NGHIEN-CUU"] = svg(BV,
    g("b1", board(50, 220, True)), g("b2", board(350, 220, False)),
    g("q", f'<path d="M275 300 Q275 260 300 260 Q325 260 325 290 Q325 310 305 322 Q300 326 300 345" stroke="{Y}" stroke-width="16" fill="none"{RC}/><circle cx="300" cy="380" r="10" fill="{Y}"/>'))

# ---------- tập sau: đám mây nặng 100 con voi ----------
def elephant(x, y, s, c):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="22" ry="15" fill="{c}"/><circle cx="20" cy="-6" r="11" fill="{c}"/>'
            f'<path d="M28 -2 Q34 10 30 18" stroke="{c}" stroke-width="5" fill="none"{RC}/>'
            + "".join(f'<rect x="{dx}" y="8" width="6" height="12" rx="2" fill="{c}"/>' for dx in (-16, -6, 4, 12)) + "</g>")
A["A-MAY-VOI"] = svg(BV,
    g("cloud", f'<path d="M110 250 Q90 160 180 150 Q200 70 300 80 Q390 60 420 150 Q510 150 500 240 Q520 300 440 300 L160 300 Q80 300 110 250Z" fill="{W}"/>'),
    g("herd", "".join(elephant(85 + (k % 10) * 48, 370 + (k // 10) * 32, 0.6, N if k % 2 else Y) for k in range(100))))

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

LAYERS = {"A-PHONG-SAI": ["puff", "cross"], "A-MAT-CAT": ["finger", "vessels", "signal"], "A-MAT-CAT-XEP": ["finger", "vessels", "signal"],
          "A-NGAM-TAY": ["bowl", "hand", "lens"], "A-NHAT-BI": ["pinch", "tyre", "drops"], "A-HAI-NGHIEN-CUU": ["b1", "b2", "q"],
          "A-MAY-VOI": ["cloud", "herd"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
DOT = lambda layer, color=Y, r=12, sp=60, p=0.5: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
MOTION = {
    "A-PHONG-SAI": [BOB("puff", 12, 0, 1.0), TW("cross", 0.4, 0.6)],
    "A-MAT-CAT": [DOT("signal", Y, 14, 70, 0.5), TW("vessels", 0.55, 0.8), BOB("finger", 8, 0, 1.6)],
    "A-MAT-CAT-XEP": [DOT("signal", Y, 14, 70, 0.5), BOB("finger", 12, 0, 1.2)],
    "A-NGAM-TAY": [BOB("hand", 16, 0, 1.4), BOB("lens", 10, 12, 1.1)],
    "A-NHAT-BI": [BOB("pinch", 14, 6, 1.0), {"layer": "tyre", "recipe": "rotate", "center": [420, 520], "period_s": 2.0}, {"layer": "drops", "recipe": "fall", "dx": 0, "dy": 700, "period_s": 1.6}],
    "A-HAI-NGHIEN-CUU": [BOB("b1", 10, 0, 1.2), BOB("b2", 10, 0, 1.5), TW("q", 0.3, 0.7)],
    "A-MAY-VOI": [BOB("cloud", 14, 8, 2.4), BOB("herd", 6, 0, 0.6)],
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
