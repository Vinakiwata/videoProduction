#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Con tàu nặng 200.000 tấn bằng thép, sao không chìm?' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920). Tàu vẽ chung chung, không tên, không logo.
Toạ độ khớp nhau giữa các hình chồng lớp (ghi ở storyboard): A-THAN-TAU ↔ A-NUOC-DAT ↔ A-LUC-DAY ↔ A-HAI-LUC; A-MAN-TAU ↔ A-MUC-NUOC.
Chạy: python3 projects/tau-thep-khong-chim/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
import math  # noqa: E402
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G, NV = "#FD8305", "#669F2D", "#0B3D91"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
svg, g = canh.svg, canh.g


def shadow(cx, cy, rx, ry, col=NV):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity="0.25"/>'


def qmark(cx, cy, s, col, sw=None):
    sw = sw or 9 * s
    return (f'<path d="M{cx - 14 * s:.1f} {cy - 18 * s:.1f} Q{cx - 14 * s:.1f} {cy - 36 * s:.1f} {cx:.1f} {cy - 36 * s:.1f} '
            f'Q{cx + 16 * s:.1f} {cy - 36 * s:.1f} {cx + 16 * s:.1f} {cy - 20 * s:.1f} Q{cx + 16 * s:.1f} {cy - 8 * s:.1f} {cx:.1f} {cy - 2 * s:.1f} L{cx:.1f} {cy + 8 * s:.1f}" '
            f'stroke="{col}" stroke-width="{sw:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy + 24 * s:.1f}" r="{sw * 0.62:.1f}" fill="{col}"/>')


def arrow_v(x, y_tail, y_tip, w, col, head=None):
    """Mũi tên thẳng đứng, đầu nhọn ở y_tip."""
    head = head or w * 2.4
    d = 1 if y_tip > y_tail else -1
    yb = y_tip - d * head
    return (f'<path d="M{x - w / 2:.1f} {y_tail:.1f} L{x + w / 2:.1f} {y_tail:.1f} L{x + w / 2:.1f} {yb:.1f} L{x + head * 0.75:.1f} {yb:.1f} '
            f'L{x:.1f} {y_tip:.1f} L{x - head * 0.75:.1f} {yb:.1f} L{x - w / 2:.1f} {yb:.1f}Z" fill="{col}" stroke-linejoin="round"/>')


def arrow_h(y, x_tail, x_tip, w, col):
    head = w * 2.2
    d = 1 if x_tip > x_tail else -1
    xb = x_tip - d * head
    return (f'<path d="M{x_tail:.1f} {y - w / 2:.1f} L{xb:.1f} {y - w / 2:.1f} L{xb:.1f} {y - head * 0.7:.1f} L{x_tip:.1f} {y:.1f} '
            f'L{xb:.1f} {y + head * 0.7:.1f} L{xb:.1f} {y + w / 2:.1f} L{x_tail:.1f} {y + w / 2:.1f}Z" fill="{col}"/>')


A = {}

# ---------- cốc nước + đinh ----------
A["A-COC-NUOC"] = svg("0 0 300 400", shadow(150, 384, 110, 10),
    g("water", '<path d="M44 130 Q97 118 150 130 T256 130 L242 360 Q150 372 58 360Z" fill="' + N + '" fill-opacity="0.75"/>'),
    g("glass", f'<path d="M30 30 L270 30 L246 370 Q150 386 54 370Z" fill="{W}" fill-opacity="0.18" stroke="{W}" stroke-width="10" stroke-linejoin="round"/>',
      f'<path d="M60 60 L52 300" stroke="{W}" stroke-width="10" stroke-opacity="0.6" stroke-linecap="round"/>'),
    g("bubbles", *[f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="4"/>' for x, y, r in ((120, 300, 7), (170, 250, 5), (138, 200, 9), (190, 170, 4))]))
A["A-DINH"] = svg("0 0 60 200",
    g("nail", f'<rect x="4" y="2" width="52" height="16" rx="6" fill="{W}" stroke="{NV}" stroke-width="4"/>',
      f'<path d="M22 18 L38 18 L38 160 L30 196 L22 160Z" fill="{W}" stroke="{NV}" stroke-width="4" stroke-linejoin="round"/>'))

# ---------- tàu hàng nhìn ngang (800×240, đường nước y 170) ----------
A["A-TAU-HANG"] = svg("0 0 800 240", shadow(400, 226, 330, 8),
    g("hull", canh.ship_side(50, 170, 700, NV, O, Y, W, NV)))

# ---------- lưới 500 máy bay (500×400: 20 × 25) ----------
def plane(x, y, s, col):
    return (f'<path d="M{x} {y - 6 * s} L{x + 1.4 * s} {y - 1 * s} L{x + 6 * s} {y + 1 * s} L{x + 6 * s} {y + 2.4 * s} L{x + 1.4 * s} {y + 1.6 * s} '
            f'L{x + 1 * s} {y + 4.4 * s} L{x + 2.6 * s} {y + 5.6 * s} L{x - 2.6 * s} {y + 5.6 * s} L{x - 1 * s} {y + 4.4 * s} L{x - 1.4 * s} {y + 1.6 * s} '
            f'L{x - 6 * s} {y + 2.4 * s} L{x - 6 * s} {y + 1 * s} L{x - 1.4 * s} {y - 1 * s}Z" fill="{col}"/>')


planes = "".join(plane(24 + c * 22.6, 22 + r * 14.8, 1.45, W) for c in range(20) for r in range(25))
A["A-LUOI-MAY-BAY"] = svg("0 0 500 400", f'<rect x="8" y="10" width="488" height="386" rx="26" fill="{NV}" fill-opacity="0.3"/>',
    g("plate", f'<rect x="2" y="2" width="488" height="386" rx="26" fill="{N}" stroke="{W}" stroke-width="5"/>'),
    g("planes", planes),
    g("shine", f'<path d="M60 388 L180 2 L240 2 L120 388Z" fill="{W}" fill-opacity="0.18"/>'))

# ---------- mặt cắt dọc thân tàu (800×300) ----------
SEC = "M40 120 L700 120 L770 104 L720 250 Q712 268 690 268 L80 268 Q52 268 46 246 L30 160Z"
BULK = [130, 220, 310, 400, 490, 580, 660]


def section(fill, fill_op, extra=""):
    return (f'<path d="{SEC}" fill="{fill}" fill-opacity="{fill_op}"/>' + extra +
            f'<path d="{SEC}" fill="none" stroke="{W}" stroke-width="8" stroke-linejoin="round"/>'
            f'<rect x="60" y="40" width="80" height="80" rx="8" fill="none" stroke="{W}" stroke-width="7"/>'
            f'<path d="M30 200 L780 200" stroke="{W}" stroke-width="3" stroke-dasharray="16 12" stroke-opacity="0.6"/>')


A["A-TAU-XUYEN"] = svg("0 0 800 300", f'<path d="{SEC}" fill="{NV}" fill-opacity="0.35" transform="translate(6 8)"/>',
    g("hull", section(NV, 1, f'<path d="{SEC}" fill="{N}" fill-opacity="0.25"/>')),
    g("q", qmark(400, 186, 1.8, Y, 16)))
walls = "".join(f'<path d="M{x} 124 L{x} 266" stroke="{W}" stroke-width="5"/>' for x in BULK)
sparks = "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{Y}"/>' for x, y in ((90, 170), (180, 220), (260, 160), (350, 230), (440, 170), (530, 220), (620, 165), (700, 190)))
A["A-TAU-KHOANG"] = svg("0 0 800 300", f'<path d="{SEC}" fill="{NV}" fill-opacity="0.35" transform="translate(6 8)"/>',
    g("hull", section(N, 0.45, walls)), g("air", sparks))
A["A-TAU-NGAP"] = svg("0 0 800 300", f'<path d="{SEC}" fill="{NV}" fill-opacity="0.35" transform="translate(6 8)"/>',
    g("hull", section(N, 0.45, walls)),
    g("water", f'<path d="M662 160 L752 150 L720 250 Q712 268 690 268 L662 268Z" fill="{NV}"/>',
      f'<path d="M662 160 Q690 150 708 158 T752 150" stroke="{W}" stroke-width="4" fill="none"/>',
      f'<path d="M742 236 l14 -6 l-4 14 z" fill="{Y}"/>'),
    g("bubbles", *[f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="3"/>' for x, y, r in ((690, 140, 6), (712, 112, 8), (696, 84, 5), (720, 60, 7))]))

# ---------- tàu khoá (400×400) ----------
A["A-TAU-KHOA"] = svg("0 0 400 400", shadow(200, 380, 150, 12),
    g("sea", f'<path d="M10 300 Q60 280 110 300 T210 300 T310 300 T410 300 L410 360 L10 360Z" fill="{N}"/>'),
    g("ship", f'<g transform="rotate(14 200 280)"><path d="M70 230 L300 230 L330 216 L290 300 L100 300Z" fill="{W}"/>'
      f'<rect x="100" y="180" width="60" height="50" rx="6" fill="{W}"/><rect x="180" y="200" width="40" height="30" fill="{W}"/><rect x="230" y="200" width="40" height="30" fill="{W}"/></g>'),
    g("lock", f'<path d="M262 120 L262 90 Q262 52 300 52 Q338 52 338 90 L338 120" stroke="{Y}" stroke-width="16" fill="none" stroke-linecap="round"/>'
      f'<rect x="240" y="116" width="120" height="96" rx="18" fill="{Y}"/><circle cx="300" cy="156" r="12" fill="{NV}"/><rect x="294" y="160" width="12" height="28" rx="4" fill="{NV}"/>'))

# ---------- mặt cắt ngang thân tàu (460×340, đường nước y 230) ----------
HX0, HX1, HDECK, HBOT = 30, 430, 120, 322
U = f"M{HX0} {HDECK} L{HX1} {HDECK} L{HX1 - 10} {HBOT - 40} Q{HX1 - 18} {HBOT} {HX1 - 60} {HBOT} L{HX0 + 60} {HBOT} Q{HX0 + 18} {HBOT} {HX0 + 10} {HBOT - 40}Z"
UI = f"M{HX0 + 18} {HDECK + 14} L{HX1 - 18} {HDECK + 14} L{HX1 - 27} {HBOT - 44} Q{HX1 - 34} {HBOT - 16} {HX1 - 66} {HBOT - 16} L{HX0 + 66} {HBOT - 16} Q{HX0 + 34} {HBOT - 16} {HX0 + 27} {HBOT - 44}Z"
boxes = "".join(f'<rect x="{x}" y="{HDECK - 26 * (r + 1)}" width="{110}" height="22" rx="3" fill="{O}" stroke="{NV}" stroke-width="3"/>'
                for x in (55, 175, 295) for r in range(3))
A["A-THAN-TAU"] = svg("0 0 460 340",
    g("hull", boxes, f'<path d="{U}" fill="{NV}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>', f'<path d="{UI}" fill="{N}" fill-opacity="0.55"/>',
      f'<path d="M{HX0 + 6} 230 L{HX1 - 6} 230" stroke="{W}" stroke-width="3" stroke-dasharray="12 10"/>'))


def hull_to_frame_x(vx):            # x trong A-THAN-TAU (ô 22..68 %) → % khung
    return 22 + 46 * vx / 460


nx0 = (hull_to_frame_x(HX0) - 6) / 78 * 780
nx1 = (hull_to_frame_x(HX1) - 6) / 78 * 780
A["A-NUOC-DAT"] = svg("0 0 780 200",
    g("bumps", f'<path d="M{nx0 - 120:.0f} 98 Q{nx0 - 50:.0f} 70 {nx0 - 6:.0f} 84 L{nx0 - 6:.0f} 98Z" fill="{N}"/>',
      f'<path d="M{nx1 + 120:.0f} 98 Q{nx1 + 50:.0f} 70 {nx1 + 6:.0f} 84 L{nx1 + 6:.0f} 98Z" fill="{N}"/>'),
    g("arrows", arrow_h(120, nx0 - 14, nx0 - 150, 16, W), arrow_h(160, nx0 - 14, nx0 - 120, 12, W),
      arrow_h(120, nx1 + 14, nx1 + 150, 16, W), arrow_h(160, nx1 + 14, nx1 + 120, 12, W)))
A["A-LUC-DAY"] = svg("0 0 460 300",
    g("arr", *[arrow_v(x, 290, 8 + (0 if x == 230 else 30), 26 if x == 230 else 18, Y) for x in (80, 155, 230, 305, 380)]))
A["A-HAI-LUC"] = svg("0 0 460 640",
    g("down", arrow_v(230, 0, 160, 34, O)),
    g("up", arrow_v(230, 640, 476, 34, Y)))

# ---------- cân (600×400) ----------
A["A-CAN"] = svg("0 0 600 400", shadow(300, 386, 160, 10),
    g("stand", f'<path d="M300 380 L300 90" stroke="{W}" stroke-width="16" stroke-linecap="round"/><path d="M220 386 L380 386" stroke="{W}" stroke-width="18" stroke-linecap="round"/>',
      f'<path d="M80 90 L520 90" stroke="{W}" stroke-width="14" stroke-linecap="round"/><circle cx="300" cy="90" r="18" fill="{Y}"/>'),
    g("pans", f'<path d="M110 90 L70 220 M110 90 L150 220 M490 90 L450 220 M490 90 L530 220" stroke="{W}" stroke-width="5"/>',
      f'<path d="M40 220 L180 220 Q170 250 110 250 Q50 250 40 220Z" fill="{W}"/><path d="M420 220 L560 220 Q550 250 490 250 Q430 250 420 220Z" fill="{W}"/>',
      f'<path d="M60 216 L160 216 L150 176 Q110 160 70 176Z" fill="{N}" stroke="{NV}" stroke-width="4"/>',
      arrow_v(490, 214, 128, 22, Y)))

# ---------- khối nước (500×400) / lưới bể bơi (520×600) / khối thép (300×300) ----------
A["A-KHOI-NUOC"] = svg("0 0 500 400", shadow(250, 388, 200, 10),
    g("box", f'<path d="M60 120 L320 120 L440 60 L440 280 L320 360 L60 360Z" fill="{NV}"/>',
      f'<path d="M60 120 L320 120 L320 360 L60 360Z" fill="{N}"/>', f'<path d="M60 120 L180 60 L440 60 L320 120Z" fill="{N}" fill-opacity="0.75"/>',
      f'<path d="M60 120 L180 60 L440 60 L440 280 L320 360 L60 360Z M320 120 L320 360 M60 120 L320 120 L440 60" fill="none" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>'),
    g("waves", *[f'<path d="M{x} {y} q14 -8 28 0 t28 0" stroke="{W}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((130, 92), (230, 80), (300, 104), (360, 74))]))
cells = []
for c in range(6):
    for r in range(13):
        x, y = 8 + c * 85.3, 6 + r * 45.6
        cells.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="78" height="40" rx="5" fill="{N}" stroke="{W}" stroke-width="3"/>')
        cells.append("".join(f'<path d="M{x + 8:.1f} {y + k * 10:.1f} L{x + 70:.1f} {y + k * 10:.1f}" stroke="{W}" stroke-width="1.6" stroke-opacity="0.7"/>' for k in (1, 2, 3)))
A["A-LUOI-BE-BOI"] = svg("0 0 520 600", g("pools", *cells),
    g("shine", *[f'<rect x="{8 + c * 85.3 + 10:.1f}" y="{6 + r * 45.6 + 6:.1f}" width="22" height="6" rx="3" fill="{W}" fill-opacity="0.6"/>' for c in range(6) for r in range(13) if (c + r) % 4 == 0]))
A["A-KHOI-THEP"] = svg("0 0 300 300",
    g("cube", f'<path d="M40 100 L150 50 L260 100 L150 150Z" fill="{W}"/>', f'<path d="M40 100 L150 150 L150 280 L40 230Z" fill="{N}"/>',
      f'<path d="M150 150 L260 100 L260 230 L150 280Z" fill="{NV}"/>',
      f'<path d="M40 100 L150 50 L260 100 L260 230 L150 280 L40 230Z M40 100 L150 150 L260 100 M150 150 L150 280" fill="none" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>'))

# ---------- mạn tàu + vạch tải trọng (600×600) / mực nước (600×271) ----------
rivets = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{N}"/>' for x in range(40, 600, 80) for y in (60, 560))
ladder = (f'<path d="M420 210 L420 470" stroke="{W}" stroke-width="10"/>'
          + "".join(f'<path d="M420 {y} L500 {y}" stroke="{W}" stroke-width="10"/>' for y in (230, 280, 330, 380, 430)))
A["A-MAN-TAU"] = svg("0 0 600 600",
    g("plate", f'<rect x="0" y="0" width="600" height="600" rx="20" fill="{NV}"/><rect x="0" y="0" width="600" height="26" fill="{W}"/>', rivets,
      f'<path d="M120 120 L340 120" stroke="{W}" stroke-width="10"/>'),
    g("mark", f'<circle cx="230" cy="330" r="80" fill="none" stroke="{W}" stroke-width="12"/><path d="M120 330 L340 330" stroke="{W}" stroke-width="12"/>', ladder))
A["A-MUC-NUOC"] = svg("0 0 600 271",
    g("water", f'<path d="M0 10 Q50 0 100 10 T200 10 T300 10 T400 10 T500 10 T600 10 L600 271 L0 271Z" fill="{N}" fill-opacity="0.92"/>'),
    g("surf", f'<path d="M0 10 Q50 0 100 10 T200 10 T300 10 T400 10 T500 10 T600 10" stroke="{W}" stroke-width="6" fill="none"/>',
      *[f'<path d="M{x} {y} q12 -6 24 0" stroke="{W}" stroke-width="3" fill="none" stroke-opacity="0.7"/>' for x, y in ((60, 80), (240, 120), (420, 70), (520, 160), (150, 190))]))

# ---------- tàu 16 khoang (800×340) ----------
LINER = "M40 150 L740 150 L780 130 L736 280 L90 280 Q50 280 40 240Z"
CW = 690 / 16


def liner(flooded, iceberg=False, tilt=0):
    cells_ = "".join(f'<rect x="{50 + k * CW:.1f}" y="168" width="{CW - 4:.1f}" height="100" rx="3" fill="{N if 15 - k < flooded else NV}" '
                     f'fill-opacity="{1 if 15 - k < flooded else 0.4}"/>' for k in range(16))
    walls_ = "".join(f'<path d="M{50 + k * CW - 2:.1f} 162 L{50 + k * CW - 2:.1f} 272" stroke="{W}" stroke-width="4"/>' for k in range(1, 16))
    stacks = "".join(f'<path d="M{x} 150 L{x + 6} 70 L{x + 46} 70 L{x + 52} 150Z" fill="{Y}"/><rect x="{x + 6}" y="70" width="40" height="14" fill="{NV}"/>' for x in (250, 340, 430, 520))
    deck = f'<rect x="120" y="120" width="540" height="30" rx="6" fill="{W}"/>'
    body = f'<g transform="rotate({tilt} 60 220)">{stacks}{deck}<path d="{LINER}" fill="{NV}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>{cells_}{walls_}</g>'
    wl = f'<path d="M0 240 L800 240" stroke="{W}" stroke-width="4" stroke-dasharray="18 12" stroke-opacity="0.8"/>'
    ice = f'<path d="M700 330 L730 230 L760 250 L790 200 L800 330Z" fill="{W}"/>' if iceberg else ""
    return body, wl, ice


b0, wl0, _ = liner(4)
A["A-16-KHOANG"] = svg("0 0 800 340", g("ship", b0), g("line", wl0))
b1, wl1, ice1 = liner(5, True, 7)
A["A-16-KHOANG-CHUI"] = svg("0 0 800 340", g("ship", b1), g("line", wl1), g("ice", ice1),
    g("water", *[f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="3"/>' for x, y, r in ((690, 238, 6), (712, 222, 8), (668, 214, 5), (700, 200, 4))]))

# ---------- chậu nước (600×400), viên giấy bạc, thuyền, đồng xu ----------
A["A-CHAU-NUOC"] = svg("0 0 600 400", shadow(300, 390, 250, 10),
    g("water", f'<path d="M56 120 Q130 110 200 120 T340 120 T480 120 T544 120 L520 360 L80 360Z" fill="{N}" fill-opacity="0.85"/>'),
    g("basin", f'<path d="M30 60 L570 60 L530 372 Q300 392 70 372Z" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="12" stroke-linejoin="round"/>',
      f'<path d="M20 60 L580 60" stroke="{W}" stroke-width="18" stroke-linecap="round"/>'),
    g("surf", *[f'<path d="M{x} {y} q14 -6 28 0" stroke="{W}" stroke-width="4" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>' for x, y in ((110, 150), (300, 170), (440, 146), (200, 220), (380, 250))]))
A["A-VIEN-GIAY-BAC"] = svg("0 0 100 100",
    g("ball", '<path d="M50 6 L72 12 L90 30 L94 54 L84 78 L62 94 L36 92 L14 78 L6 52 L12 28 L30 12Z" fill="' + W + '" stroke="' + NV + '" stroke-width="4" stroke-linejoin="round"/>',
      f'<path d="M30 30 L52 44 L70 28 M24 60 L48 52 L66 70 M52 44 L48 52 M70 28 L80 52 L66 70" stroke="{N}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'))
A["A-THUYEN-GIAY-BAC"] = svg("0 0 300 150",
    g("boat", f'<path d="M10 40 L290 40 L240 126 L60 126Z" fill="{W}" stroke="{NV}" stroke-width="5" stroke-linejoin="round"/>',
      f'<path d="M10 40 L60 126 M290 40 L240 126 M80 40 L100 126 M150 40 L150 126 M220 40 L200 126" stroke="{N}" stroke-width="4" fill="none"/>',
      f'<path d="M24 40 L276 40 L262 62 L38 62Z" fill="{N}" fill-opacity="0.5"/>'))
A["A-DONG-XU"] = svg("0 0 60 30", g("coin", f'<ellipse cx="30" cy="15" rx="27" ry="12" fill="{Y}" stroke="{D}" stroke-width="3"/>',
    f'<ellipse cx="30" cy="13" rx="17" ry="6" fill="none" stroke="{D}" stroke-width="2"/>'))

# ---------- bình luận, nút ----------
A["A-BINH-LUAN"] = svg("0 0 200 200", f'<path d="M30 40 L170 40 Q186 40 186 56 L186 126 Q186 142 170 142 L86 142 L56 172 L60 142 L30 142 Q14 142 14 126 L14 56 Q14 40 30 40Z" fill="{NV}" fill-opacity="0.3" transform="translate(4 6)"/>',
    g("bubble", f'<path d="M30 40 L170 40 Q186 40 186 56 L186 126 Q186 142 170 142 L86 142 L56 172 L60 142 L30 142 Q14 142 14 126 L14 56 Q14 40 30 40Z" fill="{W}"/>',
      *[f'<circle cx="{x}" cy="92" r="11" fill="{NV}"/>' for x in (64, 100, 136)]),
    g("heart", f'<path d="M168 30 C168 18 186 16 188 30 C190 16 208 18 206 32 C204 44 188 52 188 58 C188 52 170 44 168 30Z" fill="{O}" transform="translate(-24 -14)"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-COC-NUOC": ["water", "glass", "bubbles"], "A-DINH": ["nail"], "A-TAU-HANG": ["hull"],
    "A-LUOI-MAY-BAY": ["plate", "planes", "shine"], "A-TAU-XUYEN": ["hull", "q"], "A-TAU-KHOANG": ["hull", "air"],
    "A-TAU-NGAP": ["hull", "water", "bubbles"], "A-TAU-KHOA": ["sea", "ship", "lock"], "A-THAN-TAU": ["hull"],
    "A-NUOC-DAT": ["bumps", "arrows"], "A-LUC-DAY": ["arr"], "A-HAI-LUC": ["down", "up"], "A-CAN": ["stand", "pans"],
    "A-KHOI-NUOC": ["box", "waves"], "A-LUOI-BE-BOI": ["pools", "shine"], "A-KHOI-THEP": ["cube"],
    "A-MAN-TAU": ["plate", "mark"], "A-MUC-NUOC": ["water", "surf"], "A-16-KHOANG": ["ship", "line"],
    "A-16-KHOANG-CHUI": ["ship", "line", "ice", "water"], "A-CHAU-NUOC": ["water", "basin", "surf"],
    "A-VIEN-GIAY-BAC": ["ball"], "A-THUYEN-GIAY-BAC": ["boat"], "A-DONG-XU": ["coin"],
    "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
MOTION = {
    "A-COC-NUOC": [{"layer": "bubbles", "recipe": "bob", "amp": 10, "ax": 2, "period_s": 1.6}],
    "A-TAU-HANG": [{"layer": "hull", "recipe": "bob", "amp": 3, "ax": 0, "period_s": 2.6}],
    "A-LUOI-MAY-BAY": [{"layer": "shine", "recipe": "twinkle", "lo": 0.0, "hi": 1, "period_s": 2.0}],
    "A-TAU-XUYEN": [{"layer": "q", "recipe": "bob", "amp": 6, "ax": 6, "period_s": 1.6}],
    "A-TAU-KHOANG": [{"layer": "air", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 1.2}],
    "A-TAU-NGAP": [{"layer": "water", "recipe": "twinkle", "lo": 0.65, "hi": 1, "period_s": 1.4},
                   {"layer": "bubbles", "recipe": "bob", "amp": 10, "ax": 3, "period_s": 1.2}],
    "A-TAU-KHOA": [{"layer": "lock", "recipe": "bob", "amp": 4, "ax": 4, "period_s": 1.4},
                   {"layer": "ship", "recipe": "bob", "amp": 5, "ax": 0, "period_s": 2.2}],
    "A-THAN-TAU": [{"layer": "hull", "recipe": "bob", "amp": 3, "ax": 0, "period_s": 2.6}],
    "A-NUOC-DAT": [{"layer": "arrows", "recipe": "bob", "amp": 0.001, "ax": 10, "period_s": 1.2}],
    "A-LUC-DAY": [{"layer": "arr", "recipe": "twinkle", "lo": 0.55, "hi": 1, "period_s": 1.0}],
    "A-HAI-LUC": [{"layer": "down", "recipe": "twinkle", "lo": 0.6, "hi": 1, "period_s": 1.2},
                  {"layer": "up", "recipe": "twinkle", "lo": 0.6, "hi": 1, "period_s": 1.2}],
    "A-CAN": [{"layer": "pans", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 2.0}],
    "A-KHOI-NUOC": [{"layer": "waves", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 1.6}],
    "A-LUOI-BE-BOI": [{"layer": "shine", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 1.2}],
    "A-MUC-NUOC": [{"layer": "surf", "recipe": "bob", "amp": 2, "ax": 10, "period_s": 1.8}],
    "A-16-KHOANG-CHUI": [{"layer": "water", "recipe": "bob", "amp": 8, "ax": 2, "period_s": 1.2}],
    "A-CHAU-NUOC": [{"layer": "surf", "recipe": "bob", "amp": 2, "ax": 8, "period_s": 1.8}],
    "A-BINH-LUAN": [{"layer": "heart", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.0}],
}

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
    for k in list(A):                                   # cắt theo viewBox: lớp chuyển động không lộ ra ngoài ô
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
    missing = used - set(A) - {a["id"] for a in sb["assets"] if a["kind"] == "mascot"}
    print(f"Đã vẽ {len(A)} hình vào {out}" + (f" — THIẾU: {sorted(missing)}" if missing else ""))
