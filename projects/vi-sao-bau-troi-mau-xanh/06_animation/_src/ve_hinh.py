#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao bầu trời màu xanh?' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/chữ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Hình minh hoạ ánh sáng (spectrum: true trong storyboard):
thêm 7 màu quang phổ (chủ dự án duyệt 29/11/2026). Cảnh (kind=scene): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920).
Chạy: python3 projects/vi-sao-bau-troi-mau-xanh/06_animation/_src/ve_hinh.py
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
import math  # noqa: E402
import random  # noqa: E402
from pathlib import Path  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"   # xanh dương, vàng, trắng, nâu gỗ
O, NAVY = "#FD8305", "#0B3D91"
RED, ORA, YEL, GRN, BLU, IND, VIO = "#E53935", "#FB8C00", "#FDD835", "#43A047", "#1E88E5", "#3949AB", "#8E24AA"
SPECTRUM = [RED, ORA, YEL, GRN, BLU, IND, VIO]
OUT = Path(__file__).resolve().parents[1] / "assets"
SHADOW = f'fill="{D}" fill-opacity="0.25"'
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def arrow(x1, y1, x2, y2, color, w, head=None, op=1.0):
    """Mũi tên nét tròn: thân + đầu tam giác bo góc tại (x2, y2)."""
    head = head or w * 2.6
    a = math.atan2(y2 - y1, x2 - x1)
    bx, by = x2 - math.cos(a) * head, y2 - math.sin(a) * head
    px, py = -math.sin(a) * head * 0.6, math.cos(a) * head * 0.6
    return (f'<line x1="{x1:.1f}" y1="{y1:.1f}" x2="{bx:.1f}" y2="{by:.1f}" stroke="{color}" stroke-opacity="{op}" '
            f'stroke-width="{w}" stroke-linecap="round"/>'
            f'<path d="M{x2:.1f} {y2:.1f} L{bx + px:.1f} {by + py:.1f} L{bx - px:.1f} {by - py:.1f}Z" fill="{color}" '
            f'fill-opacity="{op}" stroke="{color}" stroke-opacity="{op}" stroke-width="{w * 0.5:.1f}" stroke-linejoin="round"/>')


def sine(x0, x1, yc, amp, cycles, n=240):
    pts = []
    for i in range(n + 1):
        x = x0 + (x1 - x0) * i / n
        pts.append(f"{x:.1f} {yc - amp * math.sin(2 * math.pi * cycles * i / n):.1f}")
    return "M" + " L".join(pts)


def molecule(cx, cy, s, ang, op=1.0):
    """Phân tử khí hai nguyên tử (N2, O2): hai chấm tròn trắng dính nhau."""
    dx, dy = math.cos(ang) * 9 * s, math.sin(ang) * 9 * s
    return (f'<circle cx="{cx - dx:.1f}" cy="{cy - dy:.1f}" r="{10 * s:.1f}" fill="{W}" fill-opacity="{op}"/>'
            f'<circle cx="{cx + dx:.1f}" cy="{cy + dy:.1f}" r="{10 * s:.1f}" fill="{W}" fill-opacity="{op}"/>')


def sun(cx, cy, r, rays=10, ray_len=None, core=True):
    ray_len = ray_len or r * 0.45
    out = "".join(f'<line x1="{cx + math.cos(a) * (r + 14):.1f}" y1="{cy + math.sin(a) * (r + 14):.1f}" '
                  f'x2="{cx + math.cos(a) * (r + 14 + ray_len):.1f}" y2="{cy + math.sin(a) * (r + 14 + ray_len):.1f}" '
                  f'stroke="{Y}" stroke-width="{max(6, r * 0.16):.0f}" stroke-linecap="round"/>'
                  for a in (i * 2 * math.pi / rays for i in range(rays)))
    body = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{Y}"/>'
    if core:
        body += f'<circle cx="{cx}" cy="{cy}" r="{r * 0.66:.1f}" fill="{W}" fill-opacity="0.85"/>'
    return out, body


A = {}

# ---------- Mặt Trời, tia nắng, dấu hỏi ----------
_r, _b = sun(150, 150, 78, rays=10, ray_len=34)
A["A-MAT-TROI"] = svg("0 0 300 300", g("rays", _r), g("core", _b))

A["A-TIA-NANG"] = svg("0 0 300 300", g("beams", *[
    f'<path d="M{x0} {y0} L{x0 + 220} {y0 + 230}" stroke="{W}" stroke-opacity="{op}" stroke-width="{w}" stroke-linecap="round"/>'
    for x0, y0, op, w in ((20, 30, 0.85, 14), (70, 14, 0.65, 10), (8, 78, 0.5, 8))]))

# dấu hỏi vẽ bằng nét (không dùng chữ): móc + chấm, viền trắng mảnh bên dưới
_q = "M58 92 C58 46 132 40 134 88 C136 124 96 128 96 168 L96 190"
A["A-DAU-HOI"] = svg("0 0 189 300", g("mark",
    f'<path d="{_q}" stroke="{W}" stroke-width="44" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    f'<path d="{_q}" stroke="{Y}" stroke-width="32" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
    f'<circle cx="96" cy="246" r="24" fill="{W}"/>', f'<circle cx="96" cy="246" r="18" fill="{Y}"/>'))

# ---------- Lăng kính tách 7 màu (ô 756×1058 → viewBox 714×1000) ----------
_apex, _bl, _br = (330, 300), (130, 650), (530, 650)
_hit = (205, 520)          # tia trắng chạm cạnh trái
_ex0, _ex1 = (448, 470), (468, 520)     # đoạn ló trên cạnh phải (đỏ ở trên, tím ở dưới)
# 8 điểm biên của 7 dải: xoè rộng về mép phải rồi xuống đáy khung (đỏ trên cùng → tím dưới cùng)
_fan = [(714, 520), (714, 640), (714, 770), (714, 900), (660, 1000), (560, 1000), (450, 1000), (350, 1000)]


def _band(i):
    t0, t1 = i / 7, (i + 1) / 7
    e0 = (_ex0[0] + (_ex1[0] - _ex0[0]) * t0, _ex0[1] + (_ex1[1] - _ex0[1]) * t0)
    e1 = (_ex0[0] + (_ex1[0] - _ex0[0]) * t1, _ex0[1] + (_ex1[1] - _ex0[1]) * t1)
    f0, f1 = _fan[i], _fan[i + 1]
    corner = " L714 1000" if f0[0] == 714 and f1[1] == 1000 else ""
    return (f'<path d="M{e0[0]:.0f} {e0[1]:.0f} L{f0[0]} {f0[1]}{corner} L{f1[0]} {f1[1]} L{e1[0]:.0f} {e1[1]:.0f}Z" '
            f'fill="{SPECTRUM[i]}"/>')


A["A-LANG-KINH"] = svg("0 0 714 1000",
    g("beam", f'<path d="M20 40 L{_hit[0]} {_hit[1]}" stroke="{W}" stroke-width="24" stroke-linecap="round"/>',
      f'<path d="M{_hit[0]} {_hit[1]} L{(_ex0[0] + _ex1[0]) / 2:.0f} {(_ex0[1] + _ex1[1]) / 2:.0f}" stroke="{W}" stroke-opacity="0.55" '
      f'stroke-width="18" stroke-linecap="round"/>'),
    g("spectrum", *[_band(i) for i in range(7)]),
    g("prism", f'<ellipse cx="330" cy="682" rx="210" ry="16" {SHADOW}/>',
      f'<path d="M{_apex[0]} {_apex[1]} L{_bl[0]} {_bl[1]} L{_br[0]} {_br[1]}Z" fill="{W}" fill-opacity="0.18" '
      f'stroke="{W}" stroke-width="14" stroke-linejoin="round"/>',
      f'<path d="M{_apex[0] - 30} {_apex[1] + 90} L{_bl[0] + 60} {_bl[1] - 40}" stroke="{W}" stroke-opacity="0.55" stroke-width="8" stroke-linecap="round"/>'))

# ---------- Sóng: cùng ô 799×271 → viewBox 885×300, chạy hết chiều ngang ----------
_red = sine(30, 855, 165, 95, 2)
A["A-SONG-DO"] = svg("0 0 885 300",
    g("wave", f'<path d="{_red}" stroke="{RED}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
    g("marks",   # hai đỉnh sóng ở x = 30 + 825·(1/8) và 30 + 825·(5/8): vạch + đường nối = một bước sóng
      f'<line x1="133" y1="40" x2="133" y2="10" stroke="{W}" stroke-width="7" stroke-linecap="round"/>',
      f'<line x1="546" y1="40" x2="546" y2="10" stroke="{W}" stroke-width="7" stroke-linecap="round"/>',
      f'<line x1="133" y1="25" x2="546" y2="25" stroke="{W}" stroke-width="4" stroke-dasharray="2 14" stroke-linecap="round"/>'),
    g("crest", f'<path data-flow="1" d="{_red}" fill="none" stroke="none"/>'))

_blue = sine(30, 855, 95, 48, 7, 600)
_vio = sine(30, 855, 225, 40, 8, 600)
A["A-SONG-XANH"] = svg("0 0 885 300",
    g("waves", f'<path d="{_blue}" stroke="{BLU}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="{_vio}" stroke="{VIO}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'),
    g("crest", f'<path data-flow="1" d="{_blue}" fill="none" stroke="none"/>',
      f'<path data-flow="1" d="{_vio}" fill="none" stroke="none"/>'))

# ---------- Phân tử khí (ô 842×768 → viewBox 660×600) ----------
random.seed(21)
_mols = []
for row in range(6):
    for col in range(7):
        if len(_mols) >= 40:
            break
        x = 50 + col * 93 + random.uniform(-26, 26) + (row % 2) * 30
        y = 50 + row * 100 + random.uniform(-24, 24)
        if x > 625:
            x -= 60
        _mols.append(molecule(x, y, random.choice((0.8, 1.0, 1.15)), random.uniform(0, math.pi), random.choice((0.55, 0.8, 1.0))))
A["A-PHAN-TU"] = svg("0 0 660 600", g("molecules", *_mols))

# ---------- Tán xạ: 12 mũi tên đều quanh 360°, 8 xanh dài đậm, 4 đỏ/vàng ngắn mảnh (ô 691×691 → 600×600) ----------
_c = (300, 300)
_arr = []
for i in range(12):
    a = math.radians(15 + i * 30)
    if i % 3 == 1:   # 4 mũi đỏ/vàng (cách đều), ngắn & mảnh
        col, r1, r2, w = (RED if i in (1, 7) else YEL), 70, 165, 7
    else:            # 8 mũi xanh, dài & đậm
        col, r1, r2, w = BLU, 70, 280, 14
    _arr.append(arrow(_c[0] + math.cos(a) * r1, _c[1] + math.sin(a) * r1, _c[0] + math.cos(a) * r2, _c[1] + math.sin(a) * r2, col, w))
A["A-TAN-XA"] = svg("0 0 600 600",
    g("beam", f'<path d="M14 14 L{_c[0] - 52} {_c[1] - 52}" stroke="{W}" stroke-width="20" stroke-linecap="round"/>'),
    g("arrows", *_arr),
    g("molecule", f'<circle cx="{_c[0] + 6}" cy="{_c[1] + 8}" r="46" {SHADOW}/>', molecule(_c[0], _c[1], 3.2, 0.6)))

# ---------- Xanh toé / tia đỏ: cùng ô 799×806 → viewBox 600×605, tia vào cùng một điểm trên trái ----------
_in, _hub = (16, 16), (300, 300)
random.seed(5)
_splash = []
for i in range(22):
    a = math.radians(i * (360 / 22) + random.uniform(-6, 6))
    if 205 < math.degrees(a) % 360 < 245:      # không bắn ngược vào tia tới
        continue
    r1, r2 = random.uniform(40, 90), random.uniform(150, 270)
    _splash.append(arrow(_hub[0] + math.cos(a) * r1, _hub[1] + math.sin(a) * r1, _hub[0] + math.cos(a) * r2,
                         _hub[1] + math.sin(a) * r2, BLU, random.choice((7, 8, 9)), op=random.choice((0.75, 0.9, 1.0))))
A["A-XANH-TOE"] = svg("0 0 600 605",
    g("beam", f'<path d="M{_in[0]} {_in[1]} L{_hub[0] - 30} {_hub[1] - 30}" stroke="{BLU}" stroke-width="18" stroke-linecap="round"/>'),
    g("splash", *_splash))

A["A-TIA-DO"] = svg("0 0 600 605", g("beam", arrow(_in[0] + 4, _in[1] + 30, 584, 589, RED, 16, head=46)))

# ---------- Mũi tên xanh hội tụ về mắt (ô 778×614 → viewBox 760×600), điểm hội tụ giữa đáy ----------
_eye = (380, 590)
_srcs = [(30, 20), (150, 0), (280, 0), (410, 0), (540, 0), (680, 10), (750, 140), (750, 300), (750, 430), (10, 160), (10, 320), (10, 450)]
A["A-MUI-TEN-XANH"] = svg("0 0 760 600", g("arrows", *[
    arrow(x, y, x + (_eye[0] - x) * 0.82, y + (_eye[1] - y) * 0.82, BLU, 8) for x, y in _srcs]))

# ---------- Cột so sánh lượng ánh xanh / tím (ô 497×518 → viewBox 480×500) ----------
A["A-COT-SO-SANH"] = svg("0 0 480 500",
    g("bars", f'<rect x="82" y="58" width="130" height="400" rx="22" {SHADOW} transform="translate(8 6)"/>',
      f'<rect x="82" y="58" width="130" height="400" rx="22" fill="{BLU}"/>',
      f'<rect x="268" y="318" width="130" height="140" rx="22" {SHADOW} transform="translate(8 6)"/>',
      f'<rect x="268" y="318" width="130" height="140" rx="22" fill="{VIO}"/>'),
    g("base", f'<line x1="40" y1="462" x2="440" y2="462" stroke="{W}" stroke-width="10" stroke-linecap="round"/>'))

# ---------- Con mắt (ô 281×177 → viewBox 477×300) ----------
A["A-MAT"] = svg("0 0 477 300",
    g("rays", arrow(20, 30, 150, 112, N, 9), arrow(70, 6, 182, 92, N, 9)),
    g("eye", f'<path d="M100 175 Q260 40 420 175 Q260 310 100 175Z" fill="{W}"/>',
      f'<circle cx="262" cy="175" r="68" fill="{N}"/>', f'<circle cx="262" cy="175" r="32" fill="{NAVY}"/>',
      f'<circle cx="240" cy="152" r="13" fill="{W}"/>',
      f'<path d="M100 175 Q260 40 420 175" stroke="{NAVY}" stroke-width="10" fill="none" stroke-linecap="round"/>'))

# ---------- Khí quyển (ô 1080×1081 → viewBox 600×600). Người quan sát ở (300, 120) = 50 % ngang, 20 % cao ----------
_R, _cx, _cy = 210, 300, 330          # cả quả địa cầu nằm trọn trong ô; đỉnh cung (người quan sát) tại y = 120
_atm = 58                              # bề dày vành khí quyển (phóng đại để thấy được)
A["A-KHI-QUYEN"] = svg("0 0 600 600",
    g("atmosphere", f'<circle cx="{_cx}" cy="{_cy}" r="{_R + _atm}" fill="{W}" fill-opacity="0.2"/>',
      f'<circle cx="{_cx}" cy="{_cy}" r="{_R + _atm * 0.5:.0f}" fill="{W}" fill-opacity="0.14"/>'),
    g("earth", f'<circle cx="{_cx}" cy="{_cy}" r="{_R}" fill="{N}"/>',
      f'<clipPath id="land"><circle cx="{_cx}" cy="{_cy}" r="{_R}"/></clipPath>',
      '<g clip-path="url(#land)">'
      '<path d="M250 128 C290 118 340 124 366 140 C396 160 400 196 380 220 C360 246 330 240 316 270 C302 300 270 304 256 280 '
      'C242 256 258 230 238 210 C218 190 214 140 250 128Z" fill="#669F2D"/>'
      '<path d="M110 300 C140 280 180 296 186 336 C192 380 160 410 130 430 C100 400 90 340 110 300Z" fill="#669F2D"/>'
      '<path d="M410 330 C450 316 500 340 506 380 C512 430 470 460 440 440 C420 420 390 360 410 330Z" fill="#669F2D"/></g>',
      f'<circle cx="{_cx}" cy="{_cy}" r="{_R}" fill="none" stroke="{W}" stroke-opacity="0.5" stroke-width="4"/>'),
    g("observer", f'<circle cx="300" cy="120" r="15" fill="{W}"/>', f'<circle cx="300" cy="120" r="10" fill="{Y}"/>'))

# ---------- Tia trưa (ô 130×422 → viewBox 186×600): Mặt Trời nhỏ trên cao, tia thẳng đứng tới người quan sát ở đáy ----------
_r2, _b2 = sun(93, 70, 40, rays=8, ray_len=14, core=False)
A["A-TIA-TRUA"] = svg("0 0 186 600",
    g("beam", f'<path d="M93 140 L93 586" stroke="{W}" stroke-width="16" stroke-linecap="round"/>'),
    g("sun", _r2, _b2))

# ---------- Tia hoàng hôn (ô 475×173 → viewBox 1100×400): từ Mặt Trời thấp bên trái tới người quan sát (1100, 369) ----------
_s0, _s1 = (110, 60), (1096, 369)


def _pt(t):
    return _s0[0] + (_s1[0] - _s0[0]) * t, _s0[1] + (_s1[1] - _s0[1]) * t


_segs = [(0.0, 0.28, W), (0.28, 0.52, YEL), (0.52, 0.76, ORA), (0.76, 0.93, RED)]
_r3, _b3 = sun(60, 60, 44, rays=8, ray_len=14, core=False)
A["A-TIA-CHIEU"] = svg("0 0 1100 400",
    g("beam", *[f'<line x1="{_pt(a)[0]:.0f}" y1="{_pt(a)[1]:.0f}" x2="{_pt(b)[0]:.0f}" y2="{_pt(b)[1]:.0f}" '
                f'stroke="{c}" stroke-width="18" stroke-linecap="round"/>' for a, b, c in _segs],
      arrow(*_pt(0.9), *_s1, RED, 18, head=44)),
    g("sun", _r3, _b3))

# ---------- Ánh xanh rơi rụng dọc tia hoàng hôn (ô 475×346 → viewBox 550×400; cùng đường tia) ----------
# tia (khung %): (8,4 %; 33,9 %) → (50 %; 41,3 %) ⇒ trong ô x 6–50 %, y 28–46 %: (30, 131) → (550, 296)
random.seed(9)
_dots = []
for i in range(34):
    t = (i / 34) ** 1.6                      # dày ở đầu tia, thưa dần về cuối
    bx, by = 30 + 520 * t, 131 + 165 * t
    side = random.choice((-1, 1))
    off = random.uniform(16, 70)
    nx, ny = -0.30, 0.95                     # pháp tuyến của tia (xấp xỉ)
    _dots.append(f'<circle cx="{bx + side * nx * off:.0f}" cy="{by + side * ny * off:.0f}" r="{random.choice((8, 9, 11))}" '
                 f'fill="{BLU}" stroke="{W}" stroke-width="2.5" stroke-opacity="{0.9 - 0.4 * t:.2f}" fill-opacity="{1 - 0.35 * t:.2f}"/>')
A["A-XANH-RUNG"] = svg("0 0 550 400", g("dots", *_dots))

# ---------- Icon ngày / hoàng hôn (ô 497×497 → 400×400) ----------
_r4, _b4 = sun(200, 200, 70, rays=10, ray_len=26, core=False)
A["A-ICON-NGAY"] = svg("0 0 400 400",
    f'<rect x="28" y="30" width="352" height="352" rx="60" {SHADOW}/>',
    g("tile", f'<rect x="20" y="20" width="352" height="352" rx="60" fill="{N}"/>'),
    g("sun", _r4, _b4))

A["A-ICON-CHIEU"] = svg("0 0 400 400",
    f'<rect x="28" y="30" width="352" height="352" rx="60" {SHADOW}/>',
    f'<clipPath id="tile"><rect x="20" y="20" width="352" height="352" rx="60"/></clipPath>',
    g("tile", f'<g clip-path="url(#tile)"><rect x="20" y="20" width="352" height="352" fill="{O}"/>'
              f'<circle cx="196" cy="262" r="92" fill="{Y}"/>'
              f'<rect x="20" y="262" width="352" height="120" fill="{NAVY}"/>'
              f'<rect x="130" y="286" width="132" height="10" rx="5" fill="{Y}"/>'
              f'<rect x="160" y="316" width="72" height="10" rx="5" fill="{Y}"/></g>'))

# ---------- Nút đăng ký (ô 497×173 → 520×180) ----------
A["A-NUT-DANG-KY"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" {SHADOW}/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">ĐĂNG KÝ</text>'))

LAYERS = {
    "A-MAT-TROI": ["rays", "core"], "A-TIA-NANG": ["beams"], "A-DAU-HOI": ["mark"],
    "A-LANG-KINH": ["beam", "spectrum", "prism"], "A-SONG-DO": ["wave", "marks", "crest"], "A-SONG-XANH": ["waves", "crest"],
    "A-PHAN-TU": ["molecules"], "A-TAN-XA": ["beam", "arrows", "molecule"], "A-XANH-TOE": ["beam", "splash"],
    "A-TIA-DO": ["beam"], "A-MUI-TEN-XANH": ["arrows"], "A-COT-SO-SANH": ["bars", "base"], "A-MAT": ["rays", "eye"],
    "A-KHI-QUYEN": ["atmosphere", "earth", "observer"], "A-TIA-TRUA": ["beam", "sun"], "A-TIA-CHIEU": ["beam", "sun"],
    "A-XANH-RUNG": ["dots"], "A-ICON-NGAY": ["tile", "sun"], "A-ICON-CHIEU": ["tile"], "A-NUT-DANG-KY": ["button", "label"],
}
MOTION = {
    # sóng lan đi: chấm sáng trắng chạy dọc sóng (thay vòng 'flow' trôi xuống của storyboard, vốn sai cho sóng ngang)
    "A-SONG-DO": [{"layer": "crest", "recipe": "along", "path": "flow", "spacing": 206, "period_s": 2.4, "r": 9, "fade": 0.4, "opacity": 0.95}],
    "A-SONG-XANH": [{"layer": "crest", "recipe": "along", "path": "flow", "spacing": 120, "period_s": 1.4, "r": 7, "fade": 0.4, "opacity": 0.95}],
    # tán xạ: các mũi tên sáng lên nhịp nhàng, phân tử đứng yên (thay 'pulse' làm mờ cả hình)
    "A-TAN-XA": [{"layer": "arrows", "recipe": "twinkle", "lo": 0.55, "hi": 1, "period_s": 1.4}],
}

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

A.update(canh.S)
LAYERS.update(canh.LAYERS)
MOTION.update(canh.MOTION)

if __name__ == "__main__":
    import yaml
    OUT.mkdir(parents=True, exist_ok=True)
    for k, v in A.items():
        (OUT / f"{k}.svg").write_text(v, encoding="utf-8")
    man_f = OUT.parent / "assets.yaml"
    man = yaml.safe_load(man_f.read_text(encoding="utf-8"))
    for a in man["assets"]:
        if a["id"] in LAYERS:
            a["layers"] = LAYERS[a["id"]]
        if a["id"] in MOTION:
            a["motion"] = MOTION[a["id"]]
    man_f.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print(f"Đã vẽ {len(A)} hình vào {OUT}")
