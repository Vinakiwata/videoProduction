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
    # sọc trắng trên đuôi đứng, đèn đuôi, 3 cửa ra vào có viền, đường chia mũi
    out.append(f'<path d="{P([(58, 70), (66, 62), (128, 118), (112, 120)])}" fill="{W}" fill-opacity="0.85"/>')
    lx, ly = T(44, 36)
    out.append(f'<circle cx="{lx:.1f}" cy="{ly:.1f}" r="{5 * s:.1f}" fill="{W}"/>')
    for dx in (200, 420, 640):
        a, b = T(dx, 128)
        out.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{14 * s:.1f}" height="{34 * s:.1f}" rx="{4 * s:.1f}" fill="none" stroke="{NAVY_}" stroke-opacity="0.55" stroke-width="{2.5 * s:.1f}"/>')
    out.append(f'<path d="M{T(705, 120)[0]:.1f} {T(705, 120)[1]:.1f} L{T(700, 176)[0]:.1f} {T(700, 176)[1]:.1f}" stroke="{NAVY_}" stroke-opacity="0.3" stroke-width="{2 * s:.1f}"/>')
    # cánh nhìn nghiêng (xuôi về sau) + 2 động cơ
    out.append(f'<path d="{P([(300, 172), (470, 172), (380, 204), (260, 206)])}" fill="{W}" stroke="{NAVY_}" stroke-opacity="0.45" stroke-width="{3 * s:.1f}" stroke-linejoin="round"/>')
    for ex in (330, 432):
        a, b = T(ex, 196)
        out.append(f'<rect x="{a:.1f}" y="{b:.1f}" width="{70 * s:.1f}" height="{30 * s:.1f}" rx="{14 * s:.1f}" fill="{W}" stroke="{NAVY_}" stroke-opacity="0.5" stroke-width="{3 * s:.1f}"/>')
        a2, b2 = T(ex + 58, 198)
        out.append(f'<rect x="{a2:.1f}" y="{b2:.1f}" width="{12 * s:.1f}" height="{26 * s:.1f}" rx="{6 * s:.1f}" fill="{NAVY_}"/>')
        a3, b3 = T(ex + 64, 211)
        out.append(f'<circle cx="{a3:.1f}" cy="{b3:.1f}" r="{5 * s:.1f}" fill="{N_}"/>')
    # khớp cánh tà (gờ dưới cánh)
    for fx in (300, 350, 400):
        a, b = T(fx, 203)
        out.append(f'<path d="M{a:.1f} {b:.1f} l{22 * s:.1f} {6 * s:.1f} l{8 * s:.1f} {-6 * s:.1f}Z" fill="{NAVY_}" fill-opacity="0.45"/>')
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
A["A-LUC-DAY"] = svg("0 0 320 240", g("arrow", arrow_h(120, 14, 306, 62, 168, 92, O)))


# ---------- so sánh tốc độ (viewBox 300×800) ----------
def mini_plane(cx, cy, s, streaks=False):
    out = [f'<g transform="translate({cx - 380 * s:.1f} {cy - 150 * s:.1f})">' + plane_side(gear=False, s=s, shadow=False, mono=True) + "</g>"]
    if streaks:
        out.append("".join(f'<line x1="{6 + k * 8}" y1="{cy - 22 + k * 16}" x2="{40 + k * 4}" y2="{cy - 22 + k * 16}" '
                           f'stroke="{W}" stroke-opacity="0.75" stroke-width="5" stroke-linecap="round"/>' for k in range(3)))
    return "".join(out)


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
A["A-BON-LUC"] = svg("0 0 600 518",
    g("plane", f'<g transform="translate(64 168) scale(0.62)">' + plane_side(gear=False, shadow=False, mono=True) + "</g>"),
    g("lift", arrow_v(300, 238, 8, 40, 110, 62, Y)),
    g("weight", arrow_v(300, 300, 510, 40, 110, 62, D)),
    g("thrust", arrow_h(268, 520, 596, 30, 86, 46, O)),
    g("drag", arrow_h(268, 70, 6, 16, 54, 34, W, stroke=W, sw=3)))

# ---------- nút đăng ký (520×180) ----------
A["A-NUT-DANG-KY"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" {SHADOW}/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">ĐĂNG KÝ</text>'))

# =====================================================================
# Bản 110 giây (29/11/2026): hình cho các ví dụ đời thường và phép tính
# =====================================================================

# ---------- ô một mét vuông + quả tạ + mũi tên được đẩy lên (300×240) ----------
A["A-O-TA"] = svg("0 0 300 240",
    g("tile", f'<rect x="70" y="8" width="160" height="160" rx="14" fill="{Y}" fill-opacity="0.22" stroke="{Y}" stroke-width="9"/>'),
    g("weight", f'<path d="M128 72 C128 46 172 46 172 72" stroke="{D}" stroke-width="12" fill="none" stroke-linecap="round"/>',
      f'<path d="M110 76 L190 76 L208 156 L92 156Z" fill="{D}" stroke="{D}" stroke-width="8" stroke-linejoin="round"/>',
      f'<rect x="120" y="104" width="60" height="7" rx="3.5" fill="{W}" fill-opacity="0.35"/>'),
    g("push", arrow_v(150, 236, 178, 20, 54, 28, Y, sw=4)))

# ---------- máy bay đang bay (bánh thu) cho bài toán lực (760×338) ----------
A["A-MAY-BAY-GIUA"] = svg("0 0 760 338", g("plane", f'<g transform="translate(0 20)">' + plane_side(gear=False, shadow=False) + "</g>"))


def qmark(cx, cy, sz, color):
    """Dấu hỏi vẽ bằng nét (không dùng chữ)."""
    k = sz / 100
    d = (f"M{cx - 26 * k:.1f} {cy - 30 * k:.1f} C{cx - 26 * k:.1f} {cy - 62 * k:.1f} {cx + 30 * k:.1f} {cy - 64 * k:.1f} "
         f"{cx + 30 * k:.1f} {cy - 30 * k:.1f} C{cx + 30 * k:.1f} {cy - 6 * k:.1f} {cx:.1f} {cy - 6 * k:.1f} {cx:.1f} {cy + 18 * k:.1f}")
    return (f'<path d="{d}" stroke="{color}" stroke-width="{16 * k:.1f}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{cx:.1f}" cy="{cy + 46 * k:.1f}" r="{10 * k:.1f}" fill="{color}"/>')


A["A-NANG-HOI"] = svg("0 0 160 468", g("arrow", arrow_v(80, 462, 6, 70, 150, 90, Y)), g("mark", qmark(80, 270, 70, W)))
A["A-TRONG-LUONG"] = svg("0 0 160 468", g("arrow", arrow_v(80, 6, 462, 70, 150, 90, D)))


# ---------- ô tô có bàn tay chìa ra cửa sổ (800×450, mũi sang phải) ----------
def wheel(cx, cy, r):
    spokes = "".join(f'<line x1="{cx}" y1="{cy}" x2="{cx + math.cos(math.radians(a)) * r * 0.62:.1f}" y2="{cy + math.sin(math.radians(a)) * r * 0.62:.1f}" '
                     f'stroke="{W}" stroke-width="7" stroke-linecap="round"/>' for a in range(0, 360, 72))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{D}"/><circle cx="{cx}" cy="{cy}" r="{r * 0.62:.1f}" fill="{N}"/>'
            + spokes + f'<circle cx="{cx}" cy="{cy}" r="{r * 0.16:.1f}" fill="{W}"/>')


def hand(x, y, s=1.0, tilt=-15):
    """Cẳng tay áo vàng + bàn tay mở kiểu găng trắng viền nâu (nhìn chếch từ trên: thấy lòng bàn tay, 4 ngón khép, ngón cái),
    nghiêng lên `tilt` độ. Gốc toạ độ ở cổ tay."""
    fingers = "".join(f'<rect x="{78}" y="{-30 + 15 * i}" width="{70 - abs(i - 1.5) * 8:.0f}" height="13" rx="6.5" fill="{W}" stroke="{D}" stroke-width="3.5"/>' for i in range(4))
    return (f'<g transform="translate({x} {y}) rotate({tilt}) scale({s})">'
            f'<rect x="-130" y="-20" width="130" height="40" rx="16" fill="{Y}"/>'
            f'<rect x="-14" y="-24" width="22" height="48" rx="9" fill="{Y}" stroke="{D}" stroke-opacity="0.45" stroke-width="3"/>'
            + fingers +
            f'<path d="M4 -26 C30 -34 70 -34 88 -28 L88 30 C70 36 30 36 4 28Z" fill="{W}" stroke="{D}" stroke-width="4" stroke-linejoin="round"/>'
            f'<path d="M30 -30 C38 -52 62 -58 70 -44 C74 -36 66 -30 56 -28" fill="{W}" stroke="{D}" stroke-width="4" stroke-linejoin="round" stroke-linecap="round"/>'
            f'<path d="M40 8 C54 14 70 12 80 6" stroke="{D}" stroke-opacity="0.4" stroke-width="3" fill="none" stroke-linecap="round"/></g>')


A["A-O-TO"] = svg("0 0 800 450",
    g("shadow", f'<ellipse cx="400" cy="420" rx="330" ry="14" {SHADOW}/>'),
    g("body", f'<path d="M80 330 C76 290 96 268 140 262 L230 252 L300 186 C318 170 336 164 360 164 L520 164 C548 164 566 172 584 190 L650 252 '
              f'L700 262 C736 268 748 292 744 330 L740 366 C738 380 726 388 712 388 L110 388 C94 388 84 378 82 364Z" fill="{N}"/>',
      f'<path d="M318 194 C330 182 342 180 360 180 L436 180 L436 252 L262 252Z" fill="{W}" fill-opacity="0.75"/>',
      f'<path d="M452 180 L520 180 C540 180 552 186 566 200 L612 252 L452 252Z" fill="{W}" fill-opacity="0.75"/>',
      f'<line x1="444" y1="180" x2="444" y2="380" stroke="{D}" stroke-opacity="0.45" stroke-width="5"/>',
      f'<rect x="700" y="290" width="40" height="22" rx="8" fill="{Y}"/>',
      f'<rect x="84" y="292" width="30" height="20" rx="6" fill="{W}" fill-opacity="0.8"/>',
      f'<path d="M150 318 L700 318" stroke="{D}" stroke-opacity="0.3" stroke-width="4"/>'),
    g("wheel1", wheel(210, 384, 52)), g("wheel2", wheel(610, 384, 52)),
    g("arm", hand(600, 228, 1.0, -15)),
    g("wind", *[f'<path data-flow="1" d="M800 {y} L520 {y}" fill="none" stroke="none"/>' for y in (130, 170, 210)],
      *[f'<path d="M790 {y} L700 {y}" stroke="{W}" stroke-opacity="0.6" stroke-width="5" stroke-linecap="round"/>' for y in (130, 170, 210)]))

# ---------- cận cảnh bàn tay trong gió (800×547) ----------
_palm_c = (430, 190)
_hand_lines = []
for yy, bend in ((90, 0.0), (150, 0.25), (210, 0.55), (300, 0.0), (360, 0.0)):
    pts = []
    for i in range(41):
        x = 800 * i / 40
        if yy < 260:   # đường gió gặp lòng tay: trước tay thẳng, chạm lòng tay thì lệch xuống
            k = max(0.0, (x - 300) / 300)
            y = yy + (70 * bend + 40) * _smooth(k) if bend else yy + 30 * _smooth(max(0.0, (x - 360) / 300))
        else:
            y = yy + 30 * _smooth(max(0.0, (x - 360) / 300))
        pts.append((x, y))
    _hand_lines.append(pts)
A["A-BAN-TAY"] = svg("0 0 800 547",
    g("lines", *[f'<path d="{line(p)}" stroke="{W}" stroke-opacity="0.45" stroke-width="5" fill="none" stroke-linecap="round"/>' for p in _hand_lines]),
    g("hand", hand(300, 250, 2.3, -15)),
    g("wind", *[f'<path data-flow="1" d="{line(p)}" fill="none" stroke="none"/>' for p in _hand_lines]))
A["A-DAY-TAY"] = svg("0 0 160 446", g("arrow", arrow_v(80, 440, 8, 56, 140, 84, Y)))

# ---------- thuyền và mái chèo (800×406), mặt nước ở y 244 ----------
_wl = 244
A["A-THUYEN"] = svg("0 0 800 406",
    g("splash", *[f'<path d="M{x} {_wl + 6} q16 -22 32 0" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x in (40, 84, 128)],
      *[f'<ellipse cx="{x}" cy="{_wl + 22}" rx="{r}" ry="6" fill="{W}" fill-opacity="0.6"/>' for x, r in ((70, 40), (130, 26))]),
    g("hull", f'<path d="M170 {_wl - 70} L720 {_wl - 70} C740 {_wl - 70} 756 {_wl - 82} 770 {_wl - 104} C762 {_wl - 30} 730 {_wl + 26} 660 {_wl + 30} '
              f'L240 {_wl + 30} C200 {_wl + 30} 176 {_wl - 10} 170 {_wl - 70}Z" fill="{D}"/>',
      f'<path d="M186 {_wl - 52} L740 {_wl - 52}" stroke="{O}" stroke-width="10" stroke-linecap="round"/>',
      f'<path d="M300 {_wl - 70} L300 {_wl + 20} M460 {_wl - 70} L460 {_wl + 24} M620 {_wl - 70} L620 {_wl + 22}" stroke="{W}" stroke-opacity="0.25" stroke-width="5"/>',
      f'<rect x="170" y="{_wl - 6}" width="610" height="60" fill="{N}" fill-opacity="0.35"/>'),
    g("oar", f'<g transform="rotate(0 230 {_wl - 110})"><line x1="290" y1="{_wl - 170}" x2="96" y2="{_wl + 40}" stroke="{O}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M110 {_wl + 10} L64 {_wl + 70} L96 {_wl + 92} L136 {_wl + 34}Z" fill="{O}" stroke="{O}" stroke-width="8" stroke-linejoin="round"/></g>'))
A["A-NUOC-RA-SAU"] = svg("0 0 320 153", g("arrow", arrow_h(76, 310, 10, 48, 120, 76, N)))
A["A-THUYEN-TOI"] = svg("0 0 320 153", g("arrow", arrow_h(76, 10, 310, 48, 120, 76, Y)))

# ---------- cột áp suất 100% với lát 7% (300×800) ----------
_top, _bot = 40, 760
_h7 = (_bot - _top) * 0.07
A["A-THANH-AP-SUAT"] = svg("0 0 300 800",
    g("bar", f'<rect x="70" y="{_top}" width="130" height="{_bot - _top}" rx="20" fill="{N}"/>',
      *[f'<line x1="70" y1="{_top + (_bot - _top) * k / 10:.0f}" x2="104" y2="{_top + (_bot - _top) * k / 10:.0f}" stroke="{W}" stroke-opacity="0.6" stroke-width="5"/>' for k in range(1, 10)]),
    g("slice", f'<path d="M70 {_top + _h7:.0f} L200 {_top + _h7:.0f} L200 {_top + 20} Q200 {_top} 180 {_top} L90 {_top} Q70 {_top} 70 {_top + 20}Z" fill="{Y}"/>',
      f'<path d="M214 {_top} L236 {_top} L236 {_top + _h7:.0f} L214 {_top + _h7:.0f}" stroke="{W}" stroke-width="6" fill="none" stroke-linejoin="round"/>',
      f'<line x1="236" y1="{_top + _h7 / 2:.0f}" x2="262" y2="{_top + _h7 / 2:.0f}" stroke="{W}" stroke-width="6" stroke-linecap="round"/>'))

# ---------- cân bằng lực: nâng = sức nặng (540×640) ----------
A["A-CAN-BANG"] = svg("0 0 540 640",
    g("plane", f'<g transform="translate(14 236) scale(0.66)">' + plane_side(gear=False, shadow=False, mono=True) + "</g>"),
    g("lift", arrow_v(270, 300, 8, 54, 130, 76, Y)),
    g("weight", arrow_v(270, 360, 632, 54, 130, 76, D)),
    g("equal", f'<rect x="420" y="296" width="80" height="14" rx="7" fill="{W}"/><rect x="420" y="330" width="80" height="14" rx="7" fill="{W}"/>'))


# ---------- hai cách nhìn (400×281) và hợp nhất (600×568) ----------
def mini_wing(ox, oy, s):
    pts = [(ox + (x - LE[0]) * s, oy + (y - LE[1]) * s) for x, y in UPPER + LOWER[::-1][1:]]
    return f'<path d="{poly(pts)}" fill="{W}" stroke="{Y}" stroke-width="5" stroke-linejoin="round"/>'


def mini_stream(ox, oy, s, gap, up):
    p = [(ox + (x - LE[0]) * s, oy + (y - LE[1]) * s) for x, y in streamline(gap, up)]
    return f'<path d="{line(p)}" stroke="{N}" stroke-width="5" fill="none" stroke-linecap="round"/>'


_frame = f'<rect x="6" y="6" width="388" height="269" rx="24" fill="{NAVY}" stroke="{W}" stroke-width="6"/>'
A["A-PANEL-DONG"] = svg("0 0 400 281", g("frame", _frame),
    g("flow", *[mini_stream(8, 140, 0.45, gp, up) for up in (True, False) for gp in (30, 80)]), g("wing", mini_wing(70, 140, 0.45)))
A["A-PANEL-AP"] = svg("0 0 400 281", g("frame", _frame), g("wing", mini_wing(70, 140, 0.45)),
    g("signs", f'<rect x="170" y="70" width="60" height="14" rx="7" fill="{N}"/>',
      f'<rect x="170" y="206" width="60" height="14" rx="7" fill="{Y}"/><rect x="193" y="183" width="14" height="60" rx="7" fill="{Y}"/>'))
A["A-HOP-NHAT"] = svg("0 0 600 568",
    g("lines", f'<path d="M106 566 C106 440 300 460 300 330" stroke="{W}" stroke-width="8" fill="none" stroke-linecap="round"/>',
      f'<path d="M494 566 C494 440 300 460 300 330" stroke="{W}" stroke-width="8" fill="none" stroke-linecap="round"/>'),
    g("arrow", arrow_v(300, 340, 10, 60, 150, 90, Y)))


# ---------- so sánh 30 / 90 km/h (300×690): mũi tên 1 phần và 9 phần (mỗi phần 55) ----------
def mini_car(cx, cy, s, streaks=False):
    out = [f'<g transform="translate({cx - 400 * s:.1f} {cy - 280 * s:.1f}) scale({s})">',
           f'<path d="M80 330 C76 290 96 268 140 262 L230 252 L300 186 C318 170 336 164 360 164 L520 164 C548 164 566 172 584 190 L650 252 L700 262 C736 268 748 292 744 330 L740 366 C738 380 726 388 712 388 L110 388 C94 388 84 378 82 364Z" fill="{N}"/>',
           f'<path d="M318 194 C330 182 342 180 360 180 L436 180 L436 252 L262 252Z" fill="{W}" fill-opacity="0.75"/>',
           f'<path d="M452 180 L520 180 C540 180 552 186 566 200 L612 252 L452 252Z" fill="{W}" fill-opacity="0.75"/>',
           f'<circle cx="210" cy="384" r="48" fill="{W}"/><circle cx="610" cy="384" r="48" fill="{W}"/>', hand(600, 228, 1.0, -15), "</g>"]
    if streaks:
        out += [f'<line x1="{6 + k * 6}" y1="{cy - 30 + k * 18}" x2="{44 + k * 4}" y2="{cy - 30 + k * 18}" stroke="{W}" stroke-opacity="0.8" stroke-width="5" stroke-linecap="round"/>' for k in range(3)]
    return "".join(out)


_U = 55
A["A-NANG-30"] = svg("0 0 300 690", g("car", mini_car(150, 640, 0.36)), g("arrow", arrow_v(185, 585, 585 - _U, 44, 100, 40, Y, sw=4)))
A["A-NANG-90"] = svg("0 0 300 690", g("car", mini_car(150, 640, 0.36, streaks=True)),
    g("arrow", arrow_v(185, 585, 585 - 9 * _U, 44, 100, 40, Y, sw=4),
      *[f'<line x1="158" y1="{585 - _U * k}" x2="212" y2="{585 - _U * k}" stroke="{N}" stroke-width="5" stroke-linecap="round"/>' for k in range(1, 9)]))

# ---------- đồ thị lực nâng theo tốc độ (600×610) ----------
_ox, _oy, _sx, _sy = 80, 560, 150, 52      # gốc toạ độ; 1 đơn vị tốc độ = 150 px; 1 đơn vị lực nâng = 52 px
_curve = [(_ox + _sx * v, _oy - _sy * v * v) for v in [i / 40 * 3.2 for i in range(41)]]
A["A-DO-THI"] = svg("0 0 600 610",
    g("axes", arrow_line(_ox, _oy, 580, _oy, W, 7), arrow_line(_ox, _oy, _ox, 20, W, 7)),
    g("curve", f'<path d="{line(_curve)}" stroke="{Y}" stroke-width="12" fill="none" stroke-linecap="round"/>'),
    g("marks", *[f'<line x1="{_ox + _sx * v}" y1="{_oy}" x2="{_ox + _sx * v}" y2="{_oy - _sy * v * v}" stroke="{N}" stroke-width="5" stroke-dasharray="10 10"/>'
                 f'<line x1="{_ox}" y1="{_oy - _sy * v * v}" x2="{_ox + _sx * v}" y2="{_oy - _sy * v * v}" stroke="{N}" stroke-width="5" stroke-dasharray="10 10"/>'
                 f'<circle cx="{_ox + _sx * v}" cy="{_oy - _sy * v * v}" r="13" fill="{W}" stroke="{Y}" stroke-width="6"/>' for v in (1, 2, 3)]))

# ---------- cánh tà (180×200): bắt đầu ngay sau mép sau cánh (56, 54) ----------
_ang = math.radians(24)
_fx = [0.5 * (1 - math.cos(math.pi * i / 20)) for i in range(21)]
_fu = [(x, 0.10 * (1 - x) * (x ** 0.5) * 2.2) for x in _fx]
_fd = [(x, -0.03 * (1 - x) * (x ** 0.5) * 2.2) for x in _fx]
_place_f = lambda x, y: (60 + 120 * (x * math.cos(_ang) + y * math.sin(_ang)), 57 + 120 * (x * math.sin(_ang) - y * math.cos(_ang)))
_flap = [_place_f(x, y) for x, y in _fu] + [_place_f(x, y) for x, y in _fd[::-1][1:]]
A["A-CANH-TA"] = svg("0 0 180 200",
    g("flap", f'<path d="{poly(_flap)}" fill="{Y}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>',
      f'<path d="M44 44 Q56 58 66 56" stroke="{W}" stroke-opacity="0.6" stroke-width="5" fill="none" stroke-linecap="round"/>'))

# ---------- thanh so sánh lực đẩy và sức nặng (450×622) ----------
_b0, _H = 590, 550
A["A-THANH-LUC"] = svg("0 0 450 622",
    g("weight", f'<rect x="60" y="{_b0 - _H}" width="140" height="{_H}" rx="18" fill="{D}"/>'),
    g("thrust", f'<rect x="250" y="{_b0 - _H * 0.29:.0f}" width="140" height="{_H * 0.29:.0f}" rx="18" fill="{O}"/>'),
    g("third", f'<line x1="30" y1="{_b0 - _H / 3:.0f}" x2="420" y2="{_b0 - _H / 3:.0f}" stroke="{W}" stroke-width="6" stroke-dasharray="18 14" stroke-linecap="round"/>',
      f'<line x1="30" y1="{_b0}" x2="420" y2="{_b0}" stroke="{W}" stroke-width="8" stroke-linecap="round"/>'))

# ---------- khối hơn 300 ô tô con (760×402): 15 hàng × 20 cột ----------
_cars = []
for r in range(15):
    for c in range(20):
        x, y = 4 + c * 37.8, 4 + r * 26.6
        _cars.append(f'<rect x="{x:.1f}" y="{y + 7:.1f}" width="33" height="13" rx="5" fill="{N}"/>'
                     f'<path d="M{x + 8:.1f} {y + 8:.1f} L{x + 12:.1f} {y + 2:.1f} L{x + 23:.1f} {y + 2:.1f} L{x + 27:.1f} {y + 8:.1f}Z" fill="{W}" fill-opacity="0.85"/>'
                     f'<circle cx="{x + 8:.1f}" cy="{y + 21:.1f}" r="3.6" fill="{NAVY}"/><circle cx="{x + 25:.1f}" cy="{y + 21:.1f}" r="3.6" fill="{NAVY}"/>')
A["A-BAI-O-TO"] = svg("0 0 760 402", g("cars", f'<rect x="0" y="0" width="760" height="402" rx="22" fill="{NAVY}" fill-opacity="0.9"/>', *_cars))


# ---------- hiểu lầm "gặp nhau ở mép sau" và thực tế (chung viewBox 800×400 với cánh) ----------
def _offset(pts, gap, sgn):
    return [(x, y + sgn * gap) for x, y in pts]


_up_path = _offset(UPPER, 20, -1)
_lo_path = _offset(LOWER, 20, 1)
A["A-HIEU-LAM"] = svg("0 0 800 400",
    g("paths", f'<path d="{line(_up_path + [TE])}" stroke="{Y}" stroke-width="6" stroke-dasharray="14 12" fill="none" stroke-linecap="round"/>',
      f'<path d="{line(_lo_path + [TE])}" stroke="{W}" stroke-width="6" stroke-dasharray="14 12" fill="none" stroke-linecap="round"/>'),
    g("dots", f'<circle cx="{_up_path[0][0]:.0f}" cy="{_up_path[0][1] - 4:.0f}" r="16" fill="{Y}" stroke="{W}" stroke-width="4"/>',
      f'<circle cx="{_lo_path[0][0]:.0f}" cy="{_lo_path[0][1] + 4:.0f}" r="16" fill="{W}" stroke="{N}" stroke-width="4"/>'),
    g("mark", qmark(TE[0] + 46, TE[1] - 60, 70, W)))
A["A-SAI-X"] = svg("0 0 160 243", g("x", *[f'<line x1="{80 + dx}" y1="{136 + dy}" x2="{80 - dx}" y2="{136 - dy}" stroke="{W}" stroke-width="30" stroke-linecap="round"/>'
                                         f'<line x1="{80 + dx}" y1="{136 + dy}" x2="{80 - dx}" y2="{136 - dy}" stroke="{O}" stroke-width="18" stroke-linecap="round"/>'
                                         for dx, dy in ((52, 52), (52, -52))]))
_half = [p for p in _lo_path if p[0] <= LE[0] + 0.5 * (TE[0] - LE[0])]
A["A-THUC-TE"] = svg("0 0 800 400",
    g("trails", f'<path d="{line(_up_path + [TE])}" stroke="{Y}" stroke-width="10" stroke-opacity="0.8" fill="none" stroke-linecap="round"/>',
      f'<path d="{line(_half)}" stroke="{W}" stroke-width="10" stroke-opacity="0.8" fill="none" stroke-linecap="round"/>'),
    g("dots", f'<circle cx="{TE[0] + 6:.0f}" cy="{TE[1] - 10:.0f}" r="18" fill="{Y}" stroke="{W}" stroke-width="4"/>',
      f'<circle cx="{_half[-1][0]:.0f}" cy="{_half[-1][1]:.0f}" r="18" fill="{W}" stroke="{N}" stroke-width="4"/>'))

LAYERS = {
    "A-MAY-BAY": ["plane"], "A-MAY-BAY-NGOC": ["wind", "plane"], "A-MAT-CAT-CANH": ["wind", "chord", "wing"],
    "A-DONG-KHI": ["lines", "crest"], "A-AP-SUAT": ["guides", "top", "bottom"], "A-KHI-XUONG": ["arrow"], "A-LUC-NANG": ["arrow"],
    "A-LUC-DAY": ["arrow"], "A-BAI-O-TO": ["cars"], "A-HIEU-LAM": ["paths", "dots", "mark"], "A-SAI-X": ["x"], "A-THUC-TE": ["trails", "dots"], "A-MAY-BAY-GIUA": ["plane"], "A-NANG-HOI": ["arrow", "mark"],
    "A-TRONG-LUONG": ["arrow"], "A-O-TO": ["shadow", "body", "wheel1", "wheel2", "arm", "wind"], "A-BAN-TAY": ["lines", "hand", "wind"],
    "A-DAY-TAY": ["arrow"], "A-THUYEN": ["splash", "hull", "oar"], "A-NUOC-RA-SAU": ["arrow"], "A-THUYEN-TOI": ["arrow"],
    "A-THANH-AP-SUAT": ["bar", "slice"], "A-CAN-BANG": ["plane", "lift", "weight", "equal"], "A-PANEL-DONG": ["frame", "flow", "wing"],
    "A-PANEL-AP": ["frame", "wing", "signs"], "A-HOP-NHAT": ["lines", "arrow"], "A-NANG-30": ["car", "arrow"], "A-NANG-90": ["car", "arrow"],
    "A-DO-THI": ["axes", "curve", "marks"], "A-CANH-TA": ["flap"], "A-THANH-LUC": ["weight", "thrust", "third"],
    "A-DONG-HO": ["dial", "needle"], "A-MAY-BAY-TREN": ["wings", "tail", "body", "engines", "marker"], "A-O-TA": ["tile", "weight", "push"],
    "A-DONG-CO": ["wing", "exhaust", "trails", "nacelle"], "A-BON-LUC": ["plane", "lift", "weight", "thrust", "drag"],
    "A-NUT-DANG-KY": ["button", "label"],
}
MOTION = {
    # ô tô chạy: bánh quay, gió thổi ngược qua bàn tay
    "A-O-TO": [{"layer": "wheel1", "recipe": "rotate", "period_s": 0.5}, {"layer": "wheel2", "recipe": "rotate", "period_s": 0.5},
               {"layer": "wind", "recipe": "along", "path": "flow", "spacing": 90, "period_s": 0.4, "r": 6, "fade": 0.5, "opacity": 0.9}],
    # gió đập vào lòng bàn tay rồi lệch xuống
    "A-BAN-TAY": [{"layer": "wind", "recipe": "along", "path": "flow", "spacing": 130, "period_s": 0.9, "r": 8, "fade": 0.4, "opacity": 0.95}],
    # mái chèo gạt qua lại, bọt nước nhấp nháy
    "A-THUYEN": [{"layer": "oar", "recipe": "bob", "amp": 4, "ax": 18, "period_s": 1.4}, {"layer": "splash", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 0.7}],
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
    # hiểu lầm: hai luồng nét đứt trôi về mép sau; dấu hỏi nhấp nháy nhẹ
    "A-HIEU-LAM": [{"layer": "paths", "recipe": "dashflow", "speed": 60}, {"layer": "mark", "recipe": "twinkle", "lo": 0.55, "hi": 1, "period_s": 1.2}],
    # thực tế: hai chấm khí nhấp nháy để mắt dừng ở vị trí của chúng
    "A-THUC-TE": [{"layer": "dots", "recipe": "twinkle", "lo": 0.6, "hi": 1, "period_s": 0.9}],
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
