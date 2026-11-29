#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Máy bay nặng 400 tấn sao bay được?' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920). Máy bay luôn quay mũi sang phải, không logo hãng.
Mặt cắt cánh, dòng khí, hạt áp suất dùng chung viewBox 800×400 và chung hàm airfoil() để chồng khít.
Chạy: python3 projects/may-bay-400-tan/06_animation/_src/ve_hinh.py
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
import math  # noqa: E402
from pathlib import Path  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, NAVY = "#FD8305", "#0B3D91"
OUT = Path(__file__).resolve().parents[1] / "assets"
SHADOW = f'fill="{D}" fill-opacity="0.25"'
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def line(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def arrow_v(cx, y_tail, y_head, w, head_w, head_h, fill, stroke=W, sw=6):
    """Mũi tên dọc (lên nếu y_head < y_tail): thân chữ nhật + đầu tam giác, viền trắng bo tròn."""
    s = -1 if y_head < y_tail else 1
    yb = y_head - s * head_h
    pts = [(cx - w / 2, y_tail), (cx - w / 2, yb), (cx - head_w / 2, yb), (cx, y_head), (cx + head_w / 2, yb), (cx + w / 2, yb), (cx + w / 2, y_tail)]
    return f'<path d="{poly(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


def arrow_h(cy, x_tail, x_head, h, head_h, head_w, fill, stroke=W, sw=6):
    s = 1 if x_head > x_tail else -1
    xb = x_head - s * head_w
    pts = [(x_tail, cy - h / 2), (xb, cy - h / 2), (xb, cy - head_h / 2), (x_head, cy), (xb, cy + head_h / 2), (xb, cy + h / 2), (x_tail, cy + h / 2)]
    return f'<path d="{poly(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


def arrow_line(x1, y1, x2, y2, color, w, op=1.0):
    a = math.atan2(y2 - y1, x2 - x1)
    hl = w * 2.6
    bx, by = x2 - math.cos(a) * hl, y2 - math.sin(a) * hl
    px, py = -math.sin(a) * hl * 0.6, math.cos(a) * hl * 0.6
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2:.1f} {y2:.1f} L{bx + px:.1f} {by + py:.1f} L{bx - px:.1f} {by - py:.1f}Z" fill="{color}" fill-opacity="{op}" '
            f'stroke="{color}" stroke-opacity="{op}" stroke-width="{w * 0.5:.1f}" stroke-linejoin="round"/>')


# ---------- máy bay nhìn ngang (mũi sang phải), toạ độ gốc 760×300 ----------
def plane_side(gear=True, s=1.0, ox=0.0, oy=0.0, shadow=True, mono=False):
    """mono=True: máy bay một màu trắng, chi tiết nâu gỗ mờ (cho sơ đồ cần để dành màu cho mũi tên)."""
    N_, NAVY_ = (D, D) if mono else (N, NAVY)
    T = lambda x, y: (ox + x * s, oy + y * s)
    P = lambda pts: poly([T(x, y) for x, y in pts])
    out = []
    if shadow and gear:
        cx, cy = T(400, 286)
        out.append(f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{300 * s:.1f}" ry="{9 * s:.1f}" {SHADOW}/>')
    # đuôi đứng xanh
    out.append(f'<path d="{P([(70, 128), (40, 30), (78, 26), (180, 126)])}" fill="{N_}" stroke="{N_}" stroke-width="{6 * s:.1f}" stroke-linejoin="round"/>')
    # đuôi ngang (nhìn nghiêng là một vệt)
    out.append(f'<path d="{P([(60, 150), (150, 146), (165, 156), (70, 160)])}" fill="{NAVY_}"/>')
    # thân
    x0, y0 = T(60, 118)
    x1, y1 = T(690, 178)
    body = (f'M{T(60, 150)[0]:.1f} {T(60, 150)[1]:.1f} C{T(60, 128)[0]:.1f} {T(60, 128)[1]:.1f} {T(90, 118)[0]:.1f} {T(90, 118)[1]:.1f} {T(130, 118)[0]:.1f} {T(130, 118)[1]:.1f} '
            f'L{T(640, 118)[0]:.1f} {T(640, 118)[1]:.1f} C{T(705, 118)[0]:.1f} {T(705, 118)[1]:.1f} {T(735, 140)[0]:.1f} {T(735, 152)[1]:.1f} {T(735, 158)[0]:.1f} {T(735, 158)[1]:.1f} '
            f'C{T(735, 170)[0]:.1f} {T(735, 170)[1]:.1f} {T(712, 178)[0]:.1f} {T(712, 178)[1]:.1f} {T(660, 178)[0]:.1f} {T(660, 178)[1]:.1f} '
            f'L{T(150, 178)[0]:.1f} {T(150, 178)[1]:.1f} C{T(100, 178)[0]:.1f} {T(100, 178)[1]:.1f} {T(60, 168)[0]:.1f} {T(60, 168)[1]:.1f} {T(60, 150)[0]:.1f} {T(60, 150)[1]:.1f}Z')
    out.append(f'<path d="{body}" fill="{W}" stroke="{NAVY_}" stroke-opacity="0.35" stroke-width="{3 * s:.1f}"/>')
    # dải xanh dọc thân + cửa sổ
    out.append(f'<path d="{P([(150, 160), (690, 160), (700, 166), (150, 166)])}" fill="{N_}"/>')
    for i in range(22):
        wx, wy = T(170 + i * 21, 134)
        out.append(f'<rect x="{wx:.1f}" y="{wy:.1f}" width="{9 * s:.1f}" height="{12 * s:.1f}" rx="{4 * s:.1f}" fill="{N_}"/>')
    # buồng lái
    out.append(f'<path d="{P([(682, 130), (712, 132), (724, 144), (690, 144)])}" fill="{NAVY_}"/>')
    # cánh nhìn nghiêng (xuôi về sau) + 2 động cơ
    out.append(f'<path d="{P([(300, 172), (470, 172), (380, 204), (260, 206)])}" fill="{W}" stroke="{NAVY_}" stroke-opacity="0.45" stroke-width="{3 * s:.1f}" stroke-linejoin="round"/>')
    for ex in (330, 432):
        a, b = T(ex, 196)
        out.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{70 * s:.1f}" height="{30 * s:.1f}" rx="{14 * s:.1f}" fill="{W}" stroke="{NAVY_}" stroke-opacity="0.5" stroke-width="{3 * s:.1f}"/>')
        a2, b2 = T(ex + 58, 198)
        out.append(f'<rect x="{a2:.1f}" y="{b2:.1f}" width="{12 * s:.1f}" height="{26 * s:.1f}" rx="{6 * s:.1f}" fill="{NAVY_}"/>')
    if gear:
        for gx, gy in ((640, 182), (370, 182), (420, 182)):
            a, b = T(gx, gy)
            out.append(f'<rect x="{a - 3 * s:.1f}" y="{b:.1f}" width="{6 * s:.1f}" height="{70 * s:.1f}" fill="{NAVY_}"/>')
            c, d = T(gx, gy + 76)
            out.append(f'<circle cx="{c:.1f}" cy="{d:.1f}" r="{12 * s:.1f}" fill="{NAVY_}"/>')
    return "".join(out)


A = {}
A["A-MAY-BAY"] = svg("0 0 760 300", g("plane", plane_side()))
# ngóc mũi 12°, quay quanh bánh sau (370, 270); vệt gió trắng phía sau
A["A-MAY-BAY-NGOC"] = svg("0 0 760 424",
    g("wind", *[f'<path d="M{x0} {y0} L{x0 + L} {y0 - L * 0.21:.0f}" stroke="{W}" stroke-opacity="0.6" stroke-width="5" stroke-linecap="round"/>'
               for x0, y0, L in ((10, 330, 120), (40, 380, 90), (0, 270, 80))]),
    g("plane", f'<g transform="translate(20 70) rotate(-12 370 270)">' + plane_side(shadow=False) + "</g>"))


# ---------- mặt cắt cánh (NACA 4412), viewBox 800×400 ----------
LE = (130.0, 190.0)
CHORD, AOA = 560.0, math.radians(6)


def _naca(x, m=0.05, p=0.4, t=0.15):
    yt = 5 * t * (0.2969 * math.sqrt(x) - 0.1260 * x - 0.3516 * x ** 2 + 0.2843 * x ** 3 - 0.1036 * x ** 4)
    if x < p:
        yc, dy = m / p ** 2 * (2 * p * x - x * x), 2 * m / p ** 2 * (p - x)
    else:
        yc, dy = m / (1 - p) ** 2 * ((1 - 2 * p) + 2 * p * x - x * x), 2 * m / (1 - p) ** 2 * (p - x)
    th = math.atan(dy)
    return (x - yt * math.sin(th), yc + yt * math.cos(th)), (x + yt * math.sin(th), yc - yt * math.cos(th))


def _place(xc, yc):
    """Toạ độ cánh (dây cung 0..1, y lên trên) → viewBox, xoay góc tấn 6° quanh mép trước."""
    X, Yv = xc * CHORD, -yc * CHORD
    return (LE[0] + X * math.cos(AOA) - Yv * math.sin(AOA), LE[1] + X * math.sin(AOA) + Yv * math.cos(AOA))


_xs = [0.5 * (1 - math.cos(math.pi * i / 60)) for i in range(61)]
UPPER = [_place(*_naca(x)[0]) for x in _xs]
LOWER = [_place(*_naca(x)[1]) for x in _xs]
TE = _place(1.0, 0.0)


def _surface(pts, x):
    for (x0, y0), (x1, y1) in zip(pts, pts[1:]):
        if x0 <= x <= x1 or x1 <= x <= x0:
            t = 0 if x1 == x0 else (x - x0) / (x1 - x0)
            return y0 + (y1 - y0) * t
    return pts[-1][1]


def airfoil_path():
    return poly(UPPER + LOWER[::-1][1:])


def _smooth(t):
    t = max(0.0, min(1.0, t))
    return t * t * (3 - 2 * t)


def streamline(gap, upper=True, x_end=800, n=120):
    """Đường dòng cách mặt cánh `gap` px: thẳng ở xa phía trước, ôm theo mặt cánh, rồi chúc xuống sau mép sau."""
    surf = UPPER if upper else LOWER
    sgn = -1 if upper else 1
    y_le = LE[1] + sgn * gap
    y_far = y_le + 18            # dòng tới hơi thấp hơn, dâng lên khi gần mép trước (upwash)
    pts = []
    for i in range(n + 1):
        x = x_end * i / n
        if x <= LE[0]:
            y = y_far + (y_le - y_far) * _smooth(x / LE[0])
        elif x <= TE[0]:
            k = gap * (1 + 0.35 * (x - LE[0]) / (TE[0] - LE[0]))   # dòng xa cánh tản rộng dần
            y = _surface(surf, x) + sgn * k
        else:
            y_te = _surface(surf, TE[0]) + sgn * gap * 1.35
            d = x - TE[0]
            y = y_te + 0.30 * d - 0.0001 * d * d   # bị bẻ xuống sau mép sau
        pts.append((x, y))
    return pts


A["A-MAT-CAT-CANH"] = svg("0 0 800 400",
    g("wind", *[arrow_line(8, y, 96, y, W, 6, op=0.75) for y in (120, 200, 280)]),
    g("chord", f'<line x1="{LE[0] - 30:.0f}" y1="{LE[1] - 30 * math.tan(AOA):.0f}" x2="{TE[0] + 40:.0f}" y2="{TE[1] + 40 * math.tan(AOA):.0f}" '
               f'stroke="{W}" stroke-opacity="0.45" stroke-width="4" stroke-dasharray="14 14" stroke-linecap="round"/>'),
    g("wing", f'<path d="{airfoil_path()}" {SHADOW} transform="translate(6 10)"/>',
      f'<path d="{airfoil_path()}" fill="{W}" stroke="{Y}" stroke-width="9" stroke-linejoin="round"/>'))

_lines = [streamline(gp, up) for up in (True, False) for gp in (22, 62, 110)]
A["A-DONG-KHI"] = svg("0 0 800 400",
    g("lines", *[f'<path d="{line(p)}" stroke="{W}" stroke-opacity="0.6" stroke-width="5" fill="none" stroke-linecap="round"/>' for p in _lines],
      *[arrow_line(p[-8][0], p[-8][1], p[-1][0], p[-1][1], W, 6, op=0.8) for p in _lines]),
    g("crest", *[f'<path data-flow="1" d="{line(p)}" fill="none" stroke="none"/>' for p in _lines]))

_top = [streamline(gp, True) for gp in (26, 70)]
_bot = [streamline(gp, False) for gp in (26, 70)]
A["A-AP-SUAT"] = svg("0 0 800 400",
    g("guides", *[f'<path d="{line(p)}" stroke="{W}" stroke-opacity="0.22" stroke-width="3" fill="none" stroke-linecap="round"/>' for p in _top + _bot]),
    g("top", *[f'<path data-flow="1" d="{line(p)}" fill="none" stroke="none"/>' for p in _top]),
    g("bottom", *[f'<path data-flow="1" d="{line(p)}" fill="none" stroke="none"/>' for p in _bot]))

# ---------- mũi tên lực ----------
A["A-KHI-XUONG"] = svg("0 0 168 180", g("arrow", arrow_v(84, 10, 170, 46, 120, 62, N)))
# ô 173×538 px → viewBox 160×498; đáy mũi tên chạm mặt trên cánh
A["A-LUC-NANG"] = svg("0 0 160 498", g("arrow", arrow_v(80, 492, 8, 50, 136, 84, Y)))
A["A-MUI-TEN-EP"] = svg("0 0 870 112", g("arrows", *[arrow_v(60 + i * 125, 104, 10, 18, 48, 32, Y, sw=4) for i in range(7)]))
A["A-LUC-DAY"] = svg("0 0 320 240", g("arrow", arrow_h(120, 14, 306, 62, 168, 92, O)))


# ---------- so sánh tốc độ (viewBox 300×800) ----------
def mini_plane(cx, cy, s, streaks=False):
    out = [f'<g transform="translate({cx - 380 * s:.1f} {cy - 150 * s:.1f})">' + plane_side(gear=False, s=s, shadow=False, mono=True) + "</g>"]
    if streaks:
        out.append("".join(f'<line x1="{6 + k * 8}" y1="{cy - 22 + k * 16}" x2="{40 + k * 4}" y2="{cy - 22 + k * 16}" '
                           f'stroke="{W}" stroke-opacity="0.75" stroke-width="5" stroke-linecap="round"/>' for k in range(3)))
    return "".join(out)


A["A-NANG-1X"] = svg("0 0 300 800", g("plane", mini_plane(150, 730, 0.4)), g("arrow", arrow_v(150, 690, 570, 56, 128, 66, Y)))
A["A-NANG-4X"] = svg("0 0 300 800", g("plane", mini_plane(150, 730, 0.4, streaks=True)),
    g("arrow", arrow_v(150, 690, 210, 56, 128, 66, Y),
      *[f'<line x1="118" y1="{690 - 120 * k}" x2="182" y2="{690 - 120 * k}" stroke="{N}" stroke-width="6" stroke-linecap="round"/>' for k in (1, 2, 3)]))

# ---------- đồng hồ tốc độ (300×300) ----------
_ticks = []
for i in range(11):
    a = math.radians(150 + i * 24)
    r0, r1 = (96 if i % 5 else 86), 112
    col = O if i >= 8 else W
    _ticks.append(f'<line x1="{150 + math.cos(a) * r0:.1f}" y1="{165 + math.sin(a) * r0:.1f}" x2="{150 + math.cos(a) * r1:.1f}" '
                  f'y2="{165 + math.sin(a) * r1:.1f}" stroke="{col}" stroke-width="{9 if i % 5 == 0 else 6}" stroke-linecap="round"/>')
_na = math.radians(150 + 9.2 * 24)
A["A-DONG-HO"] = svg("0 0 300 300",
    g("dial", f'<circle cx="150" cy="165" r="132" fill="{NAVY}" stroke="{W}" stroke-width="8"/>',
      f'<path d="M{150 + math.cos(math.radians(342)) * 122:.1f} {165 + math.sin(math.radians(342)) * 122:.1f} A122 122 0 0 1 '
      f'{150 + math.cos(math.radians(390)) * 122:.1f} {165 + math.sin(math.radians(390)) * 122:.1f}" stroke="{O}" stroke-width="10" fill="none" stroke-linecap="round"/>',
      *_ticks),
    g("needle", f'<line x1="150" y1="165" x2="{150 + math.cos(_na) * 98:.1f}" y2="{165 + math.sin(_na) * 98:.1f}" stroke="{Y}" stroke-width="12" stroke-linecap="round"/>',
      f'<circle cx="150" cy="165" r="16" fill="{Y}"/>'))

# ---------- máy bay nhìn từ trên (754×600, mũi lên trên) ----------
_cx = 377
_wingL = [(_cx - 24, 230), (40, 372), (40, 396), (_cx - 24, 330)]
_wingR = [(2 * _cx - x, y) for x, y in _wingL]
A["A-MAY-BAY-TREN"] = svg("0 0 754 600",
    g("shadow", f'<ellipse cx="{_cx + 10}" cy="320" rx="330" ry="40" {SHADOW}/>'),
    g("wings", *[f'<path d="{poly(w)}" fill="{Y}" stroke="{W}" stroke-width="7" stroke-linejoin="round"/>' for w in (_wingL, _wingR)]),
    g("tail", *[f'<path d="{poly(w)}" fill="{W}" stroke="{W}" stroke-width="5" stroke-linejoin="round"/>' for w in (
        [(_cx - 18, 500), (_cx - 120, 560), (_cx - 120, 574), (_cx - 18, 548)], [(_cx + 18, 500), (_cx + 120, 560), (_cx + 120, 574), (_cx + 18, 548)])]),
    g("body", f'<path d="M{_cx} 22 C{_cx + 30} 22 {_cx + 30} 70 {_cx + 30} 110 L{_cx + 26} 540 C{_cx + 22} 580 {_cx - 22} 580 {_cx - 26} 540 '
              f'L{_cx - 30} 110 C{_cx - 30} 70 {_cx - 30} 22 {_cx} 22Z" fill="{W}"/>',
      f'<path d="M{_cx - 14} 60 L{_cx + 14} 60 L{_cx + 10} 76 L{_cx - 10} 76Z" fill="{N}"/>'),
    g("engines", *[f'<rect x="{x - 13}" y="{y}" width="26" height="54" rx="12" fill="{W}" stroke="{N}" stroke-width="5"/>' for x, y in (
        (_cx - 120, 268), (_cx - 220, 318), (_cx + 120, 268), (_cx + 220, 318))]),
    g("marker", f'<rect x="{_cx + 150}" y="316" width="34" height="34" rx="4" fill="none" stroke="{W}" stroke-width="5"/>'))

# ---------- ô một mét vuông + quả tạ (300×240) ----------
A["A-O-TA"] = svg("0 0 300 240",
    g("tile", f'<rect x="60" y="12" width="180" height="180" rx="16" fill="{Y}" fill-opacity="0.25" stroke="{Y}" stroke-width="10"/>'),
    g("weight", f'<ellipse cx="150" cy="222" rx="80" ry="10" {SHADOW}/>',
      f'<path d="M122 92 C122 62 178 62 178 92" stroke="{D}" stroke-width="14" fill="none" stroke-linecap="round"/>',
      f'<path d="M100 96 L200 96 L222 210 L78 210Z" fill="{D}" stroke="{D}" stroke-width="10" stroke-linejoin="round"/>',
      f'<rect x="112" y="128" width="76" height="8" rx="4" fill="{W}" fill-opacity="0.35"/>'))

# ---------- động cơ dưới cánh (608×400) ----------
A["A-DONG-CO"] = svg("0 0 608 400",
    g("wing", f'<path d="M120 40 L600 70 L600 120 L130 96Z" fill="{W}" stroke="{NAVY}" stroke-opacity="0.4" stroke-width="4" stroke-linejoin="round"/>'),
    g("exhaust", *[f'<path data-flow="1" d="M300 {y} L0 {y + dy}" fill="none" stroke="none"/>' for y, dy in ((220, 0), (250, 10), (280, 20), (205, -12))]),
    g("trails", *[f'<path d="M300 {y} L20 {y + dy}" stroke="{W}" stroke-opacity="0.35" stroke-width="6" stroke-dasharray="40 26" stroke-linecap="round"/>'
                  for y, dy in ((220, 0), (250, 10), (280, 20))]),
    g("nacelle", f'<path d="M360 100 L420 100 L420 160 L380 160Z" fill="{W}" stroke="{NAVY}" stroke-opacity="0.4" stroke-width="4"/>',
      f'<ellipse cx="450" cy="352" rx="150" ry="14" {SHADOW}/>',
      f'<path d="M300 200 C300 172 330 150 380 150 L560 150 C590 150 600 180 600 245 C600 310 590 340 560 340 L380 340 C330 340 300 318 300 290Z" fill="{W}" stroke="{NAVY}" stroke-opacity="0.45" stroke-width="5"/>',
      f'<ellipse cx="580" cy="245" rx="26" ry="88" fill="{NAVY}"/>',
      *[f'<path d="M580 245 L{580 + 18 * math.cos(math.radians(a)):.1f} {245 + 80 * math.sin(math.radians(a)):.1f}" stroke="{N}" stroke-width="7" stroke-linecap="round"/>'
        for a in range(0, 360, 30)],
      f'<circle cx="580" cy="245" r="10" fill="{W}"/>'))

# ---------- bốn lực (600×500) ----------
A["A-BON-LUC"] = svg("0 0 600 500",
    g("plane", f'<g transform="translate(110 186) scale(0.5)">' + plane_side(gear=False, shadow=False, mono=True) + "</g>"),
    g("lift", arrow_v(300, 250, 10, 34, 96, 56, Y)),
    g("weight", arrow_v(300, 270, 470, 34, 96, 56, D)),
    g("thrust", arrow_h(262, 470, 594, 30, 86, 50, O)),
    g("drag", arrow_h(262, 140, 14, 16, 54, 40, W, stroke=W, sw=3)))

# ---------- nút đăng ký (520×180) ----------
A["A-NUT-DANG-KY"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" {SHADOW}/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">ĐĂNG KÝ</text>'))

LAYERS = {
    "A-MAY-BAY": ["plane"], "A-MAY-BAY-NGOC": ["wind", "plane"], "A-MAT-CAT-CANH": ["wind", "chord", "wing"],
    "A-DONG-KHI": ["lines", "crest"], "A-AP-SUAT": ["guides", "top", "bottom"], "A-KHI-XUONG": ["arrow"], "A-LUC-NANG": ["arrow"],
    "A-MUI-TEN-EP": ["arrows"], "A-LUC-DAY": ["arrow"], "A-NANG-1X": ["plane", "arrow"], "A-NANG-4X": ["plane", "arrow"],
    "A-DONG-HO": ["dial", "needle"], "A-MAY-BAY-TREN": ["wings", "tail", "body", "engines", "marker"], "A-O-TA": ["tile", "weight"],
    "A-DONG-CO": ["wing", "exhaust", "trails", "nacelle"], "A-BON-LUC": ["plane", "lift", "weight", "thrust", "drag"],
    "A-NUT-DANG-KY": ["button", "label"],
}
MOTION = {
    # mũi tên gió tới đẩy nhẹ qua lại theo chiều gió — khung S02-01 không đứng hình khi chưa có dòng khí
    "A-MAT-CAT-CANH": [{"layer": "wind", "recipe": "bob", "amp": 0, "ax": 12, "period_s": 1.0}],
    # khí chảy quanh cánh: chấm sáng chạy dọc đường dòng
    "A-DONG-KHI": [{"layer": "crest", "recipe": "along", "path": "flow", "spacing": 150, "period_s": 1.2, "r": 7, "fade": 0.4, "opacity": 0.95}],
    # khí trên cánh chạy nhanh (chu kỳ ngắn), dưới cánh chậm (chu kỳ dài) — cùng khoảng cách hạt
    "A-AP-SUAT": [{"layer": "top", "recipe": "along", "path": "flow", "spacing": 110, "period_s": 0.55, "r": 7, "fade": 0.4, "opacity": 0.95},
                  {"layer": "bottom", "recipe": "along", "path": "flow", "spacing": 110, "period_s": 1.6, "r": 7, "fade": 0.4, "opacity": 0.75}],
    # khí phụt ra sau động cơ
    "A-DONG-CO": [{"layer": "exhaust", "recipe": "along", "path": "flow", "spacing": 70, "period_s": 0.5, "r": 8, "fade": 0.5, "opacity": 0.9},
                  {"layer": "trails", "recipe": "dashflow", "speed": 260}],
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
