#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao kiến không bao giờ tắc đường, nhưng chúng ta thì có?' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920). Xe vẽ chung chung, không logo.
Dòng kiến là lớp trôi lặp (rise/fall): nội dung lặp đúng một chu kỳ quãng đường để trôi liền mạch.
Chạy: python3 projects/kien-khong-tac-duong/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
import math  # noqa: E402
from pathlib import Path  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G, NV = "#FD8305", "#669F2D", "#0B3D91"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def shadow(cx, cy, rx, ry, col):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity="0.25"/>'


def rnd(seed):
    while True:
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        yield seed / 0x7FFFFFFF


def qmark(cx, cy, s, col, sw=None):
    sw = sw or 9 * s
    return (f'<path d="M{cx - 14 * s:.1f} {cy - 18 * s:.1f} Q{cx - 14 * s:.1f} {cy - 36 * s:.1f} {cx:.1f} {cy - 36 * s:.1f} '
            f'Q{cx + 16 * s:.1f} {cy - 36 * s:.1f} {cx + 16 * s:.1f} {cy - 20 * s:.1f} Q{cx + 16 * s:.1f} {cy - 8 * s:.1f} {cx:.1f} {cy - 2 * s:.1f} L{cx:.1f} {cy + 8 * s:.1f}" '
            f'stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy + 24 * s:.1f}" r="{sw * 0.62:.1f}" fill="{col}"/>')




# ================= KIẾN (nhìn từ trên, đầu hướng lên khi ang = 0) =================
def ant(x, y, ang=0, s=1.0, col=D, prey=None):
    legs = "".join(f'<path d="M{sx * a0} {b0} L{sx * a1} {b1} L{sx * a2} {b2}" stroke="{col}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                   for sx in (1, -1) for a0, b0, a1, b1, a2, b2 in ((3, -6, 10, -12, 13, -18), (4, -3, 12, -3, 16, -6), (3, 0, 10, 6, 13, 14)))
    ants = (f'<path d="M2 -17 L6 -24 L9 -27 M-2 -17 L-6 -24 L-9 -27" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-14" r="5" fill="{col}"/><ellipse cx="0" cy="-4" rx="4" ry="5.5" fill="{col}"/><ellipse cx="0" cy="10" rx="6.5" ry="9" fill="{col}"/>')
    p = f'<circle cx="0" cy="-27" r="6" fill="{prey}"/>' if prey else ""
    return f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang}) scale({s})">{legs}{ants}{p}</g>'


def lane(y, x0, x1, step, ang, s, col=D, prey_every=0, prey=O, seed=1, jit=6):
    r = rnd(seed); out = []
    k = 0; x = x0
    while x < x1 - 1:
        out.append(ant(x + (next(r) - 0.5) * jit, y + (next(r) - 0.5) * jit, ang, s, col, prey if prey_every and k % prey_every == 0 else None))
        x += step; k += 1
    return "".join(out)


def vlane(x, y0, y1, step, ang, s, col=D, prey_every=0, prey=O, seed=1, jit=6):
    r = rnd(seed); out = []
    k = 0; y = y0
    while y < y1 - 1:
        out.append(ant(x + (next(r) - 0.5) * jit, y + (next(r) - 0.5) * jit, ang, s, col, prey if prey_every and k % prey_every == 0 else None))
        y += step; k += 1
    return "".join(out)


def clip(cid, shape, inner):
    return f'<defs><clipPath id="{cid}">{shape}</clipPath></defs><g clip-path="url(#{cid})">{inner}</g>'


A = {}

# ---------- dấu hỏi (200×320) ----------
A["A-DAU-HOI"] = svg("0 0 200 320", shadow(100, 304, 60, 10, NV),
    g("q", qmark(100, 170, 3.4, NV, 44), qmark(100, 170, 3.4, Y, 28)))

# ---------- đường kiến hai chiều (1080×806) ----------
A["A-DUONG-KIEN"] = svg("0 0 1080 806",
    g("trail", f'<path d="M0 320 C270 300 540 340 810 318 S1080 330 1080 330 L1080 486 C810 470 540 500 270 478 S0 480 0 480Z" fill="{W}" fill-opacity="0.32"/>',
      f'<path d="M0 403 C360 395 720 410 1080 403" stroke="{W}" stroke-opacity="0.35" stroke-width="3" stroke-dasharray="10 14" fill="none"/>'),
    g("lane_r", lane(362, 0, 1080, 108, 90, 2.6, D, 2, O, seed=3)),
    g("lane_l", lane(446, 54, 1134, 108, -90, 2.6, D, 0, O, seed=7)))

# ---------- thẻ bài (200×280) ----------
def card(fill, edge, *parts):
    return svg("0 0 200 280", f'<rect x="16" y="18" width="176" height="252" rx="20" fill="{NV}" fill-opacity="0.3"/>',
               g("card", f'<rect x="8" y="8" width="176" height="252" rx="20" fill="{fill}" stroke="{edge}" stroke-width="8"/>', *parts))


A["A-THE-UP"] = card(N, W, *[f'<circle cx="{x}" cy="{y}" r="4" fill="{W}" fill-opacity="0.3"/>' for x in range(36, 170, 24) for y in range(36, 240, 24)],
                     f'<rect x="40" y="70" width="112" height="128" rx="56" fill="{NV}" fill-opacity="0.55"/>', qmark(96, 132, 1.7, W, 14))
A["A-THE-BI-MAT"] = card(Y, W, qmark(96, 132, 1.9, NV, 15)).replace("</svg>",
    g("sparkle", *[f'<path d="M{x} {y - 14} L{x + 4} {y - 4} L{x + 14} {y} L{x + 4} {y + 4} L{x} {y + 14} L{x - 4} {y + 4} L{x - 14} {y} L{x - 4} {y - 4}Z" fill="{W}"/>'
                   for x, y in ((40, 44), (160, 70), (44, 220), (156, 230), (100, 36))]) + "\n</svg>")


def num(d, col=NV):
    return f'<text x="96" y="148" font-family="{FONT}" font-size="128" font-weight="800" text-anchor="middle" fill="{col}">{d}</text>'


A["A-THE-1"] = card(W, NV, num("1"), ant(96, 212, 90, 1.5, D))
A["A-THE-2"] = card(W, NV, num("2"), *[f'<path d="M{x} 186 L{x} 238" stroke="{D}" stroke-width="10" stroke-linecap="round"/>' for x in (64, 96, 128)])
A["A-THE-3"] = card(W, NV, num("3"), f'<path d="M76 184 L116 184 L96 212 L116 240 L76 240 L96 212Z" fill="none" stroke="{D}" stroke-width="7" stroke-linejoin="round"/>',
                    f'<path d="M86 232 L106 232 L96 220Z" fill="{D}"/>')
A["A-THE-4"] = card(Y, W, num("4"), f'<ellipse cx="96" cy="216" rx="46" ry="20" fill="{D}" fill-opacity="0.45"/>', ant(96, 214, 90, 1.5, D))

# ---------- đường đua tròn (600×600) ----------
def car_top(x, y, ang, s, body, roof=W, lights=None):
    lt = f'<rect x="-11" y="20" width="7" height="5" rx="2" fill="{lights}"/><rect x="4" y="20" width="7" height="5" rx="2" fill="{lights}"/>' if lights else ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s})"><rect x="-14" y="-24" width="28" height="48" rx="9" fill="{body}"/>'
            f'<rect x="-10" y="-12" width="20" height="20" rx="5" fill="{roof}" fill-opacity="0.9"/>{lt}</g>')


def ring_cars(angles, cols, lights_idx=(), green=None):
    out, lit = [], []
    for i, a in enumerate(angles):
        x, y = 300 + 230 * math.cos(math.radians(a)), 300 + 230 * math.sin(math.radians(a))
        col = G if green == i else cols[i % len(cols)]
        out.append(car_top(x, y, a + 180, 1.5, col))          # chạy ngược chiều kim đồng hồ: đầu xe theo tiếp tuyến
        if i in lights_idx:
            rx, ry = 300 + 230 * math.cos(math.radians(a + 6)), 300 + 230 * math.sin(math.radians(a + 6))
            lit.append(f'<circle cx="{rx:.1f}" cy="{ry:.1f}" r="13" fill="{O}" fill-opacity="0.85"/>')
    return "".join(out), "".join(lit)


TRACK_BG = (f'<circle cx="300" cy="300" r="230" fill="none" stroke="{W}" stroke-opacity="0.22" stroke-width="86"/>'
            f'<circle cx="300" cy="300" r="273" fill="none" stroke="{W}" stroke-width="5"/><circle cx="300" cy="300" r="187" fill="none" stroke="{W}" stroke-width="5"/>'
            f'<circle cx="300" cy="300" r="230" fill="none" stroke="{W}" stroke-opacity="0.5" stroke-width="3" stroke-dasharray="14 18"/>')
cars_even, _ = ring_cars([i * 360 / 22 for i in range(22)], [N, Y])
A["A-DUONG-DUA"] = svg("0 0 600 600", g("track", TRACK_BG), g("cars", cars_even))
jam = [i * 6.5 for i in range(12)] + [78 + i * 28 for i in range(10)]
cars_jam, lit_jam = ring_cars(jam, [N, Y], lights_idx=range(12))
A["A-DUONG-DUA-TAC"] = svg("0 0 600 600", g("track", TRACK_BG), g("cars", cars_jam), g("lights", lit_jam))
cars_g, _ = ring_cars([i * 360 / 22 for i in range(22)], [N, W], green=0)
A["A-DUONG-DUA-EM"] = svg("0 0 600 600", g("track", TRACK_BG),
    g("wave", f'<path d="M{300 + 230 * math.cos(math.radians(150)):.1f} {300 + 230 * math.sin(math.radians(150)):.1f} A230 230 0 0 1 {300 + 230 * math.cos(math.radians(230)):.1f} {300 + 230 * math.sin(math.radians(230)):.1f}" stroke="{O}" stroke-opacity="0.55" stroke-width="40" fill="none" stroke-linecap="round"/>'),
    g("cars", cars_g, f'<circle cx="530" cy="300" r="36" fill="none" stroke="{G}" stroke-width="8"/>'))

# ---------- biển 30 (200×200) ----------
A["A-BIEN-30"] = svg("0 0 200 200", f'<circle cx="104" cy="106" r="90" fill="{NV}" fill-opacity="0.3"/>',
    g("sign", f'<circle cx="100" cy="100" r="88" fill="{W}"/><circle cx="100" cy="100" r="78" fill="none" stroke="{O}" stroke-width="18"/>',
      f'<text x="100" y="122" font-family="{FONT}" font-size="78" font-weight="800" text-anchor="middle" fill="{NV}">30</text>',
      f'<text x="100" y="152" font-family="{FONT}" font-size="22" font-weight="800" text-anchor="middle" fill="{NV}">km/h</text>'))

# ---------- hàng xe dọc (300×1100), đèn phanh, sóng tắc ----------
CARS_Y = [130 + 210 * k for k in range(5)]
A["A-HANG-XE"] = svg("0 0 300 1100",
    g("road", f'<rect x="40" y="0" width="220" height="1100" fill="{NV}"/>',
      f'<path d="M48 0 L48 1100 M252 0 L252 1100" stroke="{W}" stroke-width="6"/>'),
    g("cars", *[f'<g transform="translate(150 {c})"><rect x="-46" y="-80" width="92" height="160" rx="26" fill="{N}"/>'
                f'<rect x="-34" y="-40" width="68" height="70" rx="14" fill="{W}" fill-opacity="0.92"/>'
                f'<rect x="-36" y="-76" width="20" height="10" rx="4" fill="{Y}"/><rect x="16" y="-76" width="20" height="10" rx="4" fill="{Y}"/></g>' for c in CARS_Y]))
A["A-DEN-PHANH"] = svg("0 0 200 200",
    g("halo", f'<circle cx="100" cy="100" r="92" fill="{O}" fill-opacity="0.45"/>'),
    g("core", f'<circle cx="100" cy="100" r="50" fill="{O}"/><circle cx="100" cy="100" r="22" fill="{Y}"/>'))
A["A-SONG-TAC"] = svg("0 0 300 1100",
    g("wave", *[f'<rect x="40" y="{y}" width="220" height="40" fill="{O}" fill-opacity="{op}"/>' for y, op in
                zip(range(0, 400, 40), (0.06, 0.12, 0.2, 0.3, 0.42, 0.5, 0.42, 0.3, 0.18, 0.08))]))

# ---------- bóng ma dễ thương (200×240) ----------
A["A-BONG-MA"] = svg("0 0 200 240", shadow(100, 228, 56, 9, NV),
    g("ghost", f'<path d="M40 200 L40 100 A60 60 0 0 1 160 100 L160 200 L140 184 L120 204 L100 184 L80 204 L60 184Z" fill="{W}"/>',
      f'<ellipse cx="78" cy="104" rx="11" ry="15" fill="{NV}"/><ellipse cx="122" cy="104" rx="11" ry="15" fill="{NV}"/>',
      f'<ellipse cx="64" cy="132" rx="11" ry="6" fill="{O}" fill-opacity="0.6"/><ellipse cx="136" cy="132" rx="11" ry="6" fill="{O}" fill-opacity="0.6"/>',
      f'<path d="M88 140 Q100 150 112 140" stroke="{NV}" stroke-width="5" fill="none" stroke-linecap="round"/>'))

# ---------- đồng hồ rơi tiền (300×400) ----------
def coin(x, y):
    return f'<circle cx="{x}" cy="{y}" r="20" fill="{Y}" stroke="{D}" stroke-width="4"/><circle cx="{x}" cy="{y}" r="10" fill="none" stroke="{D}" stroke-width="3"/>'


A["A-DONG-HO-TIEN"] = svg("0 0 300 400", shadow(150, 390, 110, 8, NV),
    g("clock", f'<circle cx="150" cy="140" r="118" fill="{W}"/><circle cx="150" cy="140" r="104" fill="none" stroke="{NV}" stroke-width="10"/>',
      *[f'<line x1="{150 + 86 * math.cos(a):.1f}" y1="{140 + 86 * math.sin(a):.1f}" x2="{150 + 96 * math.cos(a):.1f}" y2="{140 + 96 * math.sin(a):.1f}" stroke="{NV}" stroke-width="6" stroke-linecap="round"/>' for a in [i * math.pi / 6 for i in range(12)]]),
    g("hands", f'<path d="M150 140 L150 66" stroke="{NV}" stroke-width="10" stroke-linecap="round"/><path d="M150 140 L196 160" stroke="{NV}" stroke-width="8" stroke-linecap="round"/><circle cx="150" cy="140" r="10" fill="{NV}"/>'),
    clip("cc", '<rect x="0" y="262" width="300" height="138"/>', g("coins", *[coin(x, y) for x, y in ((90, 290), (190, 330), (130, 370), (220, 270), (70, 360))])))

# ---------- cây cầu kiến (600×900) ----------
A["A-CAU-KIEN"] = svg("0 0 600 900",
    g("nest", f'<ellipse cx="300" cy="140" rx="210" ry="110" fill="{D}" fill-opacity="0.75"/><ellipse cx="300" cy="150" rx="56" ry="30" fill="{D}"/>'),
    g("food", f'<path d="M200 790 C220 740 380 740 400 790 C420 840 180 840 200 790Z" fill="{Y}"/><circle cx="260" cy="784" r="10" fill="{W}" fill-opacity="0.6"/>'),
    g("bridge", f'<rect x="238" y="190" width="124" height="570" rx="10" fill="{W}" fill-opacity="0.85"/>',
      *[f'<line x1="238" y1="{y}" x2="362" y2="{y}" stroke="{D}" stroke-opacity="0.18" stroke-width="3"/>' for y in range(230, 760, 40)]),
    clip("cb", '<rect x="238" y="190" width="124" height="570"/>',
         g("down", vlane(272, 190, 760, 46, 180, 1.35, D, 0, Y, seed=5, jit=0)) + g("up", vlane(328, 213, 783, 46, 0, 1.35, D, 0, Y, seed=9, jit=0))),
    g("camera", f'<rect x="440" y="440" width="110" height="74" rx="12" fill="{N}"/><circle cx="495" cy="477" r="24" fill="{W}"/><circle cx="495" cy="477" r="12" fill="{N}"/>',
      f'<path d="M550 458 L586 440 L586 514 L550 496Z" fill="{N}"/><circle cx="460" cy="454" r="6" fill="{Y}"/>'))

# ---------- cột mật độ (600×600) ----------
def bar(x, frac, col):
    top = 520 - 440 * frac
    return (f'<rect x="{x}" y="80" width="130" height="440" rx="16" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="6"/>'
            f'<rect x="{x + 8}" y="{top:.0f}" width="114" height="{512 - top:.0f}" rx="10" fill="{col}"/>')


A["A-THANH-MAT-DO"] = svg("0 0 600 600",
    g("ticks", *[f'<line x1="80" y1="{520 - 88 * k}" x2="520" y2="{520 - 88 * k}" stroke="{W}" stroke-opacity="0.18" stroke-width="3" stroke-dasharray="8 10"/>' for k in range(1, 5)]),
    g("bars", bar(120, 0.4, O), bar(350, 0.8, G)),
    g("marks", f'<path d="M163 300 L207 300 L207 300" stroke="{W}" stroke-width="0"/><circle cx="185" cy="300" r="30" fill="{W}"/><rect x="167" y="292" width="36" height="16" rx="5" fill="{O}"/>',
      f'<path d="M415 150 L415 110 M395 128 L415 106 L435 128" stroke="{W}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<g transform="translate(185 560)"><rect x="-34" y="-18" width="68" height="30" rx="10" fill="{W}"/><circle cx="-18" cy="14" r="8" fill="{W}"/><circle cx="18" cy="14" r="8" fill="{W}"/></g>',
      ant(415, 560, 90, 1.5, W)))

# ---------- kiến nối đuôi (800×400) ----------
A["A-KIEN-NOI-DUOI"] = svg("0 0 800 400",
    g("trail", f'<rect x="0" y="200" width="800" height="100" rx="40" fill="{W}" fill-opacity="0.3"/>'),
    g("line", lane(250, 0, 800, 100, 90, 2.4, D, 3, O, seed=11, jit=2)),
    g("nopass", f'<path d="M240 160 C320 70 470 70 540 150" stroke="{O}" stroke-width="14" fill="none" stroke-linecap="round"/>',
      f'<path d="M512 150 L546 158 L540 122" stroke="{O}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="M352 60 L432 140 M432 60 L352 140" stroke="{W}" stroke-width="16" stroke-linecap="round"/>'))

# ---------- ba làn (600×800) ----------
A["A-BA-LAN"] = svg("0 0 600 800",
    g("trail", f'<rect x="110" y="0" width="380" height="800" rx="30" fill="{W}" fill-opacity="0.28"/>',
      *[f'<path d="M{x} 0 L{x} 800" stroke="{W}" stroke-opacity="0.45" stroke-width="3" stroke-dasharray="12 16"/>' for x in (236, 364)]),
    g("out", vlane(172, 0, 800, 100, 0, 2.3, D, 0, O, seed=13) + vlane(428, 50, 850, 100, 0, 2.3, D, 0, O, seed=17)),
    g("mid", vlane(300, 25, 825, 100, 180, 2.3, D, 1, O, seed=19)),
    g("arrows", *[f'<path d="M{x - 26} 60 L{x} 30 L{x + 26} 60" stroke="{Y}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x in (172, 428)],
      f'<path d="M274 30 L300 60 L326 30" stroke="{Y}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'))

# ---------- kiến chậm lại và chờ (800×500) ----------
A["A-KIEN-CHO"] = svg("0 0 800 500",
    g("trail", f'<rect x="0" y="190" width="800" height="140" rx="50" fill="{W}" fill-opacity="0.3"/>'),
    g("crowd", lane(232, -50, 850, 50, 90, 1.5, D, 0, O, seed=21, jit=0) + lane(292, -25, 875, 50, -90, 1.5, D, 0, O, seed=23, jit=0)),
    g("waiters", *[ant(x, 420, -30 + 30 * i, 1.6, D) for i, x in enumerate((240, 400, 560))]),
    g("dots", *[f'<rect x="{x - 40}" y="345" width="80" height="34" rx="17" fill="{W}"/>' + "".join(f'<circle cx="{x + dx}" cy="362" r="5" fill="{O}"/>' for dx in (-18, 0, 18))
                for x in (240, 400, 560)]))

# ---------- ổ gà và kiến lấp (800×600) ----------
HOLE = f'<ellipse cx="400" cy="300" rx="84" ry="46" fill="{D}" fill-opacity="0.35"/><ellipse cx="400" cy="300" rx="84" ry="46" fill="none" stroke="{D}" stroke-width="8"/>'
A["A-O-GA"] = svg("0 0 800 600",
    g("trail", f'<rect x="0" y="220" width="800" height="160" rx="50" fill="{W}" fill-opacity="0.3"/>'),
    g("hole", HOLE),
    g("queue", lane(300, 40, 300, 64, 90, 2.2, D, 2, O, seed=25, jit=4) + lane(300, 540, 800, 90, 90, 2.2, D, 2, O, seed=27, jit=4)))
A["A-KIEN-LAP"] = svg("0 0 800 600",
    g("plug", f'<ellipse cx="400" cy="300" rx="78" ry="40" fill="{D}" fill-opacity="0.6"/>', ant(400, 300, 90, 3.6, D)),
    g("over", lane(262, 0, 800, 100, 90, 2.0, D, 2, O, seed=29, jit=2)))
A["A-BA-O-GA"] = svg("0 0 800 400",
    g("trail", f'<rect x="0" y="130" width="800" height="160" rx="50" fill="{W}" fill-opacity="0.3"/>'),
    g("holes", *[f'<ellipse cx="{x}" cy="215" rx="{rx}" ry="{rx * 0.55:.0f}" fill="{D}" fill-opacity="0.3"/><ellipse cx="{x}" cy="215" rx="{rx}" ry="{rx * 0.55:.0f}" fill="none" stroke="{D}" stroke-width="6"/>'
                 for x, rx in ((170, 92), (440, 66), (650, 42))]),
    g("plugs", ant(170, 215, 90, 4.0, D), ant(440, 215, 90, 2.9, D), ant(650, 215, 90, 1.8, D)),
    g("over", lane(176, 0, 800, 100, 90, 1.3, D, 1, O, seed=31, jit=2)))

# ---------- biểu đồ 30 % (600×500) ----------
A["A-BIEU-DO-30"] = svg("0 0 600 500",
    g("base", f'<line x1="60" y1="450" x2="540" y2="450" stroke="{W}" stroke-width="8" stroke-linecap="round"/>'),
    g("bars", f'<rect x="110" y="90" width="150" height="360" rx="14" fill="{G}"/>', f'<rect x="340" y="198" width="150" height="252" rx="14" fill="{O}"/>'),
    g("icons", f'<circle cx="185" cy="58" r="26" fill="{Y}"/>', f'<circle cx="415" cy="166" r="20" fill="{Y}" fill-opacity="0.7"/>',
      f'<path d="M530 210 L530 300 M510 280 L530 304 L550 280" stroke="{W}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="M340 90 L490 90" stroke="{W}" stroke-width="5" stroke-dasharray="12 10"/>'))

# ---------- hai xe máy giữ khoảng cách (800×500) ----------
def moto(x, y):
    return (f'<g transform="translate({x} {y})"><ellipse cx="0" cy="0" rx="70" ry="22" fill="{N}"/><rect x="58" y="-8" width="26" height="16" rx="6" fill="{N}"/>'
            f'<ellipse cx="-74" cy="0" rx="14" ry="10" fill="{N}"/><circle cx="-6" cy="0" r="24" fill="{W}"/><circle cx="-6" cy="0" r="14" fill="{N}" fill-opacity="0.35"/>'
            f'<path d="M30 -30 L30 30" stroke="{W}" stroke-width="8" stroke-linecap="round"/></g>')


A["A-HAI-XE"] = svg("0 0 800 500",
    g("road", f'<rect x="0" y="170" width="800" height="200" rx="20" fill="{W}" fill-opacity="0.16"/>',
      f'<path d="M0 270 L800 270" stroke="{W}" stroke-opacity="0.4" stroke-width="4" stroke-dasharray="26 22"/>'),
    g("bikes", *[f'<g transform="translate({x} 270) scale(1.4) translate({-x} -270)">{moto(x, 270)}</g>' for x in (230, 590)]),
    g("ruler", f'<path d="M360 340 L456 340" stroke="{Y}" stroke-width="8" stroke-linecap="round"/>',
      f'<path d="M360 322 L360 358 M456 322 L456 358" stroke="{Y}" stroke-width="8" stroke-linecap="round"/>',
      *[f'<path d="M{x} 332 L{x} 348" stroke="{Y}" stroke-width="5"/>' for x in range(384, 456, 24)]),
    g("nobrake", f'<circle cx="690" cy="86" r="64" fill="{W}"/>',
      f'<path d="M650 104 L700 64 M670 116 L720 76" stroke="{N}" stroke-width="10" stroke-linecap="round"/>',
      f'<circle cx="690" cy="86" r="56" fill="none" stroke="{O}" stroke-width="12"/><path d="M650 46 L730 126" stroke="{O}" stroke-width="12" stroke-linecap="round"/>'))
def icon(sh, *parts):
    return svg("0 0 200 200", f'<circle cx="104" cy="106" r="90" fill="{sh}" fill-opacity="0.3"/>', g("disc", f'<circle cx="100" cy="100" r="90" fill="{W}"/>'), g("glyph", *parts))


A["A-BINH-LUAN"] = svg("0 0 200 200", f'<path d="M30 40 L170 40 Q186 40 186 56 L186 126 Q186 142 170 142 L86 142 L56 172 L60 142 L30 142 Q14 142 14 126 L14 56 Q14 40 30 40Z" fill="{NV}" fill-opacity="0.3" transform="translate(4 6)"/>',
    g("bubble", f'<path d="M30 40 L170 40 Q186 40 186 56 L186 126 Q186 142 170 142 L86 142 L56 172 L60 142 L30 142 Q14 142 14 126 L14 56 Q14 40 30 40Z" fill="{W}"/>',
      *[f'<circle cx="{x}" cy="92" r="11" fill="{NV}"/>' for x in (64, 100, 136)]),
    g("heart", f'<path d="M168 30 C168 18 186 16 188 30 C190 16 208 18 206 32 C204 44 188 52 188 58 C188 52 170 44 168 30Z" fill="{O}" transform="translate(-24 -14)"/>'))

A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))



# ---------- bản làm sâu: đồng hồ bấm giờ (200×200), kính lúp (400×500), đèn điều tiết lối vào cao tốc (600×600) ----------
A["A-DONG-HO-BAM"] = svg("0 0 200 200", f'<circle cx="104" cy="114" r="80" fill="{NV}" fill-opacity="0.3"/>',
    g("body", f'<rect x="88" y="10" width="24" height="22" rx="6" fill="{Y}"/><rect x="140" y="34" width="20" height="14" rx="5" fill="{Y}" transform="rotate(40 150 41)"/>',
      f'<circle cx="100" cy="112" r="78" fill="{W}"/><circle cx="100" cy="112" r="66" fill="none" stroke="{NV}" stroke-width="8"/>',
      *[f'<line x1="{100 + 52 * math.cos(a):.1f}" y1="{112 + 52 * math.sin(a):.1f}" x2="{100 + 60 * math.cos(a):.1f}" y2="{112 + 60 * math.sin(a):.1f}" stroke="{NV}" stroke-width="5" stroke-linecap="round"/>' for a in [i * math.pi / 6 for i in range(12)]]),
    g("hand", f'<path d="M100 112 L100 58" stroke="{NV}" stroke-width="8" stroke-linecap="round"/><circle cx="100" cy="112" r="9" fill="{NV}"/>'))
A["A-KINH-LUP"] = svg("0 0 400 500", shadow(200, 486, 120, 10, NV),
    g("lens", f'<path d="M262 300 L360 440" stroke="{D}" stroke-width="44" stroke-linecap="round"/>',
      f'<circle cx="180" cy="200" r="150" fill="{W}" fill-opacity="0.35"/><circle cx="180" cy="200" r="150" fill="none" stroke="{D}" stroke-width="26"/>',
      f'<path d="M110 120 A100 100 0 0 1 200 90" stroke="{W}" stroke-width="14" fill="none" stroke-linecap="round"/>',
      qmark(180, 200, 2.6, NV, 30), qmark(180, 200, 2.6, Y, 18)))
RAMP = "M40 600 C80 470 170 380 330 300"
hw_cars = "".join(car_top(430 + (14 if k % 2 else -14) * 0, 75 + 150 * k, 0, 1.7, N) for k in range(4))
q_cars = "".join(car_top(x, y, a, 1.6, W, N) for x, y, a in ((86, 520, 24), (138, 450, 40), (206, 392, 56)))
A["A-DEN-DIEU-TIET"] = svg("0 0 600 600",
    g("roads", f'<rect x="340" y="0" width="190" height="600" fill="{W}" fill-opacity="0.18"/>',
      f'<path d="M435 0 L435 600" stroke="{W}" stroke-opacity="0.5" stroke-width="4" stroke-dasharray="26 22"/>',
      f'<path d="{RAMP} L355 300" stroke="{W}" stroke-opacity="0.18" stroke-width="86" fill="none" stroke-linecap="round"/>'),
    g("hw", hw_cars),
    g("queue", q_cars),
    g("pole", f'<path d="M262 410 L262 300" stroke="{W}" stroke-width="10" stroke-linecap="round"/><rect x="236" y="214" width="52" height="96" rx="14" fill="{N}"/>',
      f'<circle cx="262" cy="240" r="16" fill="{O}" fill-opacity="0.35"/>'),
    g("light", f'<circle cx="262" cy="284" r="17" fill="{G}"/><circle cx="262" cy="284" r="28" fill="{G}" fill-opacity="0.35"/>'))

LAYERS = {
    "A-DAU-HOI": ["q"], "A-DUONG-KIEN": ["trail", "lane_r", "lane_l"],
    "A-THE-UP": ["card"], "A-THE-BI-MAT": ["card", "sparkle"], "A-THE-1": ["card"], "A-THE-2": ["card"], "A-THE-3": ["card"], "A-THE-4": ["card"],
    "A-DUONG-DUA": ["track", "cars"], "A-DUONG-DUA-TAC": ["track", "cars", "lights"], "A-DUONG-DUA-EM": ["track", "wave", "cars"],
    "A-BIEN-30": ["sign"], "A-HANG-XE": ["road", "cars"], "A-DEN-PHANH": ["halo", "core"], "A-SONG-TAC": ["wave"],
    "A-BONG-MA": ["ghost"], "A-DONG-HO-TIEN": ["clock", "hands", "coins"],
    "A-CAU-KIEN": ["nest", "food", "bridge", "down", "up", "camera"], "A-THANH-MAT-DO": ["ticks", "bars", "marks"],
    "A-KIEN-NOI-DUOI": ["trail", "line", "nopass"], "A-BA-LAN": ["trail", "out", "mid", "arrows"],
    "A-KIEN-CHO": ["trail", "crowd", "waiters", "dots"], "A-O-GA": ["trail", "hole", "queue"], "A-KIEN-LAP": ["plug", "over"],
    "A-BA-O-GA": ["trail", "holes", "plugs", "over"], "A-BIEU-DO-30": ["base", "bars", "icons"],
    "A-HAI-XE": ["road", "bikes", "ruler", "nobrake"], "A-DONG-HO-BAM": ["body", "hand"], "A-KINH-LUP": ["lens"], "A-DEN-DIEU-TIET": ["roads", "hw", "queue", "pole", "light"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
MOTION = {
    "A-DAU-HOI": [{"layer": "q", "recipe": "bob", "amp": 6, "ax": 5, "period_s": 1.4}],
    "A-DUONG-KIEN": [{"layer": "lane_r", "recipe": "rise", "dx": 1080, "dy": 0.001, "period_s": 9},
                     {"layer": "lane_l", "recipe": "rise", "dx": -1080, "dy": 0.001, "period_s": 9}],
    "A-THE-BI-MAT": [{"layer": "sparkle", "recipe": "twinkle", "lo": 0.15, "hi": 1, "period_s": 0.7}],
    "A-DUONG-DUA": [{"layer": "cars", "recipe": "rotate", "center": [300, 300], "period_s": 14}],
    "A-DUONG-DUA-TAC": [{"layer": "lights", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 0.6}],
    "A-DUONG-DUA-EM": [{"layer": "cars", "recipe": "rotate", "center": [300, 300], "period_s": 14},
                       {"layer": "wave", "recipe": "twinkle", "lo": 0.0, "hi": 0.8, "period_s": 2.4}],
    "A-DEN-PHANH": [{"layer": "halo", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 0.5}],
    "A-SONG-TAC": [{"layer": "wave", "recipe": "fall", "dx": 0, "dy": 1100, "period_s": 2.2}],
    "A-DONG-HO-TIEN": [{"layer": "coins", "recipe": "fall", "dx": 0, "dy": 140, "period_s": 1.2},
                       {"layer": "hands", "recipe": "rotate", "center": [150, 140], "period_s": 3}],
    "A-CAU-KIEN": [{"layer": "down", "recipe": "fall", "dx": 0, "dy": 46, "period_s": 0.6},
                   {"layer": "up", "recipe": "rise", "dx": 0, "dy": -46, "period_s": 0.6}],
    "A-KIEN-NOI-DUOI": [{"layer": "line", "recipe": "rise", "dx": 800, "dy": 0.001, "period_s": 7}],
    "A-BA-LAN": [{"layer": "out", "recipe": "rise", "dx": 0, "dy": -800, "period_s": 7},
                 {"layer": "mid", "recipe": "fall", "dx": 0, "dy": 800, "period_s": 7}],
    "A-KIEN-CHO": [{"layer": "crowd", "recipe": "rise", "dx": 100, "dy": 0.001, "period_s": 4},
                   {"layer": "dots", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.9}],
    "A-KIEN-LAP": [{"layer": "over", "recipe": "rise", "dx": 800, "dy": 0.001, "period_s": 6}],
    "A-BA-O-GA": [{"layer": "over", "recipe": "rise", "dx": 800, "dy": 0.001, "period_s": 7}],
    "A-HAI-XE": [{"layer": "ruler", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.0},
                 {"layer": "bikes", "recipe": "bob", "amp": 3, "ax": 6, "period_s": 1.6}],
    "A-DONG-HO-BAM": [{"layer": "hand", "recipe": "rotate", "center": [100, 112], "period_s": 1.2}],
    "A-KINH-LUP": [{"layer": "lens", "recipe": "bob", "amp": 18, "ax": 70, "period_s": 2.6}],
    "A-DEN-DIEU-TIET": [{"layer": "hw", "recipe": "rise", "dx": 0, "dy": -600, "period_s": 4},
                        {"layer": "light", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 1.4}],
    "A-BINH-LUAN": [{"layer": "heart", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.0}],
}

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

A.update(canh.S)
LAYERS.update(canh.LAYERS)
MOTION.update(canh.MOTION)

if __name__ == "__main__":
    import yaml
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    sb = yaml.safe_load((Path(__file__).resolve().parents[2] / "02_design" / "storyboard.yaml").read_text(encoding="utf-8"))
    used = {a["id"] for a in sb["assets"]}
    for f in out.glob("*.svg"):
        if f.stem not in used:
            f.unlink()                                   # hình của bản cũ không còn trong storyboard
    A = {k: v for k, v in A.items() if k in used}
    import re as _re
    for k in list(A):                                   # cắt theo viewBox: lớp trôi lặp (rise/fall) có bản sao nằm ngoài khung
        v = A[k]
        m = _re.match(r'(<svg[^>]*viewBox="([\d.\- ]+)"[^>]*>\n)', v)
        x0, y0, w0, h0 = m.group(2).split()
        cid = "clip-" + k.lower()
        A[k] = (m.group(1) + f'<defs><clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w0}" height="{h0}"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">\n' + v[m.end():].replace("\n</svg>", "\n</g>\n</svg>"))
    for k, v in A.items():
        (out / f"{k}.svg").write_text(v, encoding="utf-8")
    man_f = out.parent / "assets.yaml"
    if man_f.is_file():
        man = yaml.safe_load(man_f.read_text(encoding="utf-8"))
        for a in man["assets"]:
            if a["id"] in LAYERS:
                a["layers"] = LAYERS[a["id"]]
            if a["id"] in MOTION:
                a["motion"] = MOTION[a["id"]]
        man_f.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print(f"Đã vẽ {len(A)} hình vào {out}")
