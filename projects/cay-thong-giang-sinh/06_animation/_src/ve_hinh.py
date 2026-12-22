#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao cây thông là cây của Giáng Sinh?' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình, sắc độ bằng fill-opacity). Cảnh (kind=scene): canh.py.
viewBox mỗi hình theo đúng tỉ lệ ô storyboard (rộng 1080×w%, cao 1920×h%).
Chạy: python3 projects/cay-thong-giang-sinh/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import math
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G = "#FD8305", "#669F2D"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
g = canh.g


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def tree_tiers(x, base, h, w, col=G, tiers=5, dark=D, light=W):
    """Cây thông phẳng nhiều tầng, mép dưới lượn; nửa trái sáng bằng trắng mờ, nửa phải tối bằng nâu mờ."""
    o = ""
    for i in range(tiers):
        f = i / (tiers - 1)
        top = base - h + h * 0.15 * i
        bot = top + h * (0.24 + 0.06 * f)
        hw = w * (0.16 + 0.34 * f)
        n = 4 + i
        d = f"M{x:.1f} {top:.1f} L{x - hw:.1f} {bot:.1f}"
        for k in range(n):
            ax = x - hw + 2 * hw * k / n
            bx = x - hw + 2 * hw * (k + 1) / n
            d += f" Q{(ax + bx) / 2:.1f} {bot + h * 0.045:.1f} {bx:.1f} {bot:.1f}"
        d += "Z"
        o += f'<path d="{d}" fill="{col}"/>'
        o += f'<path d="M{x:.1f} {top:.1f} L{x + hw:.1f} {bot:.1f} L{x + hw * 0.1:.1f} {bot + h * 0.02:.1f}Z" fill="{dark}" fill-opacity="0.22"/>'
        o += f'<path d="M{x:.1f} {top + h * 0.02:.1f} L{x - hw * 0.6:.1f} {bot - h * 0.02:.1f} L{x - hw * 0.25:.1f} {bot - h * 0.01:.1f}Z" fill="{light}" fill-opacity="0.2"/>'
    return o


def star(cx, cy, r, col=Y):
    pts = " ".join(f"{cx + (r if k % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + k * math.pi / 5):.1f},{cy + (r if k % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + k * math.pi / 5):.1f}" for k in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'


A = {}

# --- Cây thông Giáng Sinh trang trí (ảnh bìa, chốt): G tán, D thân, Y đèn & sao, O quả châu ---
_vb = "0 0 548 750"
_tree = tree_tiers(274, 640, 540, 420, light=Y)
_wire = ""
_la, _lb = "", ""
for row, (y, x0, x1) in enumerate(((210, 230, 318), (300, 200, 350), (390, 160, 390), (480, 120, 430), (570, 90, 460))):
    n = 3 + row
    _wire += f'<path d="M{x0} {y - 10} Q{(x0 + x1) / 2} {y + 26} {x1} {y - 6}" stroke="{Y}" stroke-opacity="0.55" stroke-width="4" fill="none"{RC}/>'
    for k in range(n):
        c = f'<circle cx="{x0 + (x1 - x0) * (k + 0.5) / n:.0f}" cy="{y + 10 * math.sin((k + 0.5) / n * math.pi):.0f}" r="11" fill="{Y}"/>'
        if (k + row) % 2:
            _la += c
        else:
            _lb += c
_balls = "".join(f'<circle cx="{x}" cy="{y}" r="15" fill="{O}"/><circle cx="{x - 5}" cy="{y - 5}" r="5" fill="{Y}" fill-opacity="0.8"/>' for x, y in
                 ((250, 260), (320, 340), (215, 350), (290, 440), (190, 450), (360, 520), (240, 540), (150, 600), (400, 610)))
A["A-CAY-DEN"] = svg(_vb,
    f'<ellipse cx="274" cy="712" rx="220" ry="22" fill="{D}" fill-opacity="0.25"/>',
    f'<rect x="248" y="630" width="52" height="70" rx="6" fill="{D}"/>',
    f'<rect x="120" y="652" width="90" height="62" rx="8" fill="{O}"/><path d="M165 652 L165 714 M120 682 L210 682" stroke="{Y}" stroke-width="8"/>'
    f'<rect x="340" y="664" width="80" height="50" rx="8" fill="{Y}"/><path d="M380 664 L380 714" stroke="{O}" stroke-width="8"/>',
    g("sway", g("tree", _tree, _wire), g("balls", _balls), g("lightsA", _la), g("lightsB", _lb), g("star", star(274, 92, 50))))

# --- Biểu tượng sự sống: vòng xanh dương, cây thông giữa, mặt trời / vòng đời / lá quanh ---
_vb = "0 0 612 700"
_leaf = (f'<g transform="translate(510 520) rotate(-30)"><path d="M0 -56 C44 -30 44 30 0 56 C-44 30 -44 -30 0 -56Z" fill="{G}"/>'
         f'<path d="M0 -50 L0 50" stroke="{W}" stroke-width="5"{RC}/></g>')
_sun = (f'<g transform="translate(96 150)"><circle r="38" fill="{Y}"/>'
        + "".join(f'<path d="M{50 * math.cos(k * math.pi / 4):.0f} {50 * math.sin(k * math.pi / 4):.0f} L{66 * math.cos(k * math.pi / 4):.0f} {66 * math.sin(k * math.pi / 4):.0f}" stroke="{Y}" stroke-width="9"{RC}/>' for k in range(8)) + '</g>')
_cycle = (f'<g transform="translate(96 540)"><path d="M-40 -14 A42 42 0 1 1 -10 40" stroke="{W}" stroke-width="10" fill="none"{RC}/>'
          f'<path d="M-62 -6 L-40 -16 L-30 8" stroke="{W}" stroke-width="10" fill="none"{RC}/></g>')
A["A-BIEU-TUONG"] = svg(_vb,
    g("ring", f'<circle cx="306" cy="350" r="250" fill="{N}" fill-opacity="0.35"/><circle cx="306" cy="350" r="250" fill="none" stroke="{N}" stroke-width="10" stroke-dasharray="40 24"/>'),
    g("tree", f'<rect x="292" y="520" width="28" height="50" rx="5" fill="{N}"/>' + tree_tiers(306, 540, 400, 300, dark=N)),
    g("icons", _sun, _cycle, _leaf))

# --- Sân khấu kịch cổ: màn cam, sàn nâu, cây thông gắn táo vàng ---
_vb = "0 0 612 700"
_curt = (f'<path d="M0 0 L150 0 C130 160 160 360 110 640 L0 640Z" fill="{O}"/><path d="M40 0 C30 200 50 420 30 640" stroke="{D}" stroke-opacity="0.25" stroke-width="10" fill="none"/>'
         f'<path d="M612 0 L462 0 C482 160 452 360 502 640 L612 640Z" fill="{O}"/><path d="M572 0 C582 200 562 420 582 640" stroke="{D}" stroke-opacity="0.25" stroke-width="10" fill="none"/>'
         f'<path d="M0 0 L612 0 L612 60 C460 100 150 100 0 60Z" fill="{O}"/><path d="M0 60 C150 100 460 100 612 60" stroke="{D}" stroke-opacity="0.3" stroke-width="8" fill="none"/>')
_floor = f'<path d="M0 600 L612 600 L612 700 L0 700Z" fill="{D}"/>' + "".join(f'<path d="M{x} 600 L{x + (x - 306) * 0.3:.0f} 700" stroke="{O}" stroke-opacity="0.3" stroke-width="4"/>' for x in range(40, 612, 70))
_spot = f'<path d="M306 60 L150 600 L462 600Z" fill="{Y}" fill-opacity="0.12"/>'
_apples = "".join(f'<circle cx="{x}" cy="{y}" r="16" fill="{Y}"/><path d="M{x} {y - 16} L{x + 4} {y - 26}" stroke="{D}" stroke-width="4"{RC}/>' for x, y in
                  ((290, 250), (340, 320), (250, 350), (310, 420), (220, 460), (380, 470), (270, 520), (360, 540)))
A["A-KICH-SAN"] = svg(_vb, _floor, g("spot", _spot),
    g("tree", f'<rect x="290" y="560" width="32" height="50" fill="{D}"/>' + tree_tiers(306, 580, 420, 300, light=Y)),
    g("apples", _apples), g("curtains", _curt))

# --- Bản đồ: Bắc Mỹ theo đường bờ thật (Canada trắng, Mỹ vàng), Anh và Ireland ở ô bên phải, mũi tên nét đứt ---
_vb = "0 0 600 711"


def _na(lon, lat):
    return 22 + (lon + 141) * 0.7 * 6.2, 150 + (71 - lat) * 8.2


def _gb(lon, lat):
    return 440 + (lon + 11) * 0.62 * 15, 230 + (59.5 - lat) * 22


def _poly(pts, f):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in (f(a, b) for a, b in pts)) + "Z"


_USA = [(-123, 49), (-124, 46.5), (-124.5, 43), (-124, 40.5), (-122.5, 37.8), (-120, 34.5), (-117.1, 32.5), (-114.8, 32.5), (-111, 31.3), (-108.2, 31.8),
        (-106.5, 31.8), (-104.5, 29.8), (-103, 29), (-101, 29.5), (-99.5, 27.5), (-97.5, 25.9), (-97, 27.5), (-94, 29.5), (-90, 29), (-88, 30.3), (-85, 29.7),
        (-83, 29.5), (-82.5, 27.5), (-81.5, 25.2), (-80.2, 25.5), (-80.5, 28), (-81, 31.5), (-78, 33.8), (-76, 35), (-76, 38), (-74, 40.5), (-70, 41.5),
        (-70.5, 43), (-67, 44.8), (-67.8, 45.7), (-67.8, 47.1), (-69, 47.4), (-70, 46.7), (-71.5, 45), (-75, 45), (-76.5, 43.6), (-79, 42.9), (-82.4, 43),
        (-82.5, 45.3), (-84.5, 46.5), (-89.5, 48), (-95, 49.4), (-95, 49)]
_CAN = [(-123, 49), (-123, 48.4), (-125, 50), (-128, 52), (-131, 54.5), (-133, 57), (-137, 59), (-141, 60), (-141, 69.6), (-136, 68.9), (-128, 70), (-115, 68.5), (-108, 68.3), (-98, 67.5), (-94, 68.8), (-88, 68.2), (-82, 66.5), (-77, 64.5), (-72, 62.5), (-65, 60.3), (-62, 58), (-60, 55),
        (-56, 52), (-59, 48), (-64, 48.5), (-66, 45), (-67, 44.8), (-67.8, 45.7), (-67.8, 47.1), (-69, 47.4), (-70, 46.7), (-71.5, 45), (-75, 45),
        (-76.5, 43.6), (-79, 42.9), (-82.4, 43), (-82.5, 45.3), (-84.5, 46.5), (-89.5, 48), (-95, 49.4), (-95, 49)]
_HUD = [(-94, 63), (-94.5, 60), (-94, 58.7), (-92, 57), (-87, 55.5), (-82, 52.5), (-80, 51.3), (-79, 54), (-77, 56), (-77, 60), (-78, 62.5), (-82, 64.2), (-88, 64)]
_GB = [(-5.7, 50.05), (-3.5, 50.3), (-1, 50.7), (1.4, 51.2), (1.7, 52.6), (0.3, 53.4), (-0.2, 54.1), (-1.3, 54.9), (-1.6, 55.6), (-2.5, 56), (-1.8, 57.6),
       (-3.3, 58.6), (-5, 58.6), (-5.7, 57.5), (-5.6, 56.5), (-6.2, 56.3), (-5.1, 55.5), (-4.9, 54.8), (-3.4, 54.9), (-3.2, 54.2), (-3, 53.3), (-4.6, 53.3),
       (-4.2, 52.3), (-5.2, 51.8), (-3.2, 51.4), (-4.5, 51.1)]
_IE = [(-6, 52.2), (-6.2, 53.5), (-5.9, 54.6), (-7.3, 55.3), (-8.4, 55.1), (-8.6, 54.3), (-10, 54.2), (-9.9, 53.4), (-9.4, 52.6), (-10.3, 51.9), (-9.5, 51.5), (-8, 51.8)]
_ocean = f'<rect x="0" y="0" width="600" height="711" rx="40" fill="{N}" fill-opacity="0.35"/>'
_land = (f'<path d="{_poly(_CAN, _na)}" fill="{W}"{RC}/>'
         f'<path d="{_poly(_HUD, _na)}" fill="{N}" fill-opacity="0.55"/>'
         f'<path d="{_poly(_USA, _na)}" fill="{Y}" fill-opacity="0.85" stroke="{D}" stroke-width="3" stroke-opacity="0.6"{RC}/>'
         f'<rect x="412" y="200" width="176" height="300" rx="24" fill="{N}" fill-opacity="0.35" stroke="{W}" stroke-opacity="0.5" stroke-width="3"/>'
         f'<path d="{_poly(_IE, _gb)}" fill="{W}" fill-opacity="0.6"/>'
         f'<path d="{_poly(_GB, _gb)}" fill="{Y}"{RC}/>')
_ux, _uy = _gb(-0.5, 51.8)
_cx, _cy = _na(-79, 47)
_sx, _sy = _na(-90, 39)
_arrow = (f'<path d="M{_ux:.0f} {_uy:.0f} C{_ux - 40:.0f} {_uy + 160:.0f} {_cx + 100:.0f} {_cy - 130:.0f} {_cx + 8:.0f} {_cy - 10:.0f}" stroke="{Y}" stroke-width="8" stroke-dasharray="18 12" fill="none"{RC}/>'
          f'<path d="M{_ux:.0f} {_uy:.0f} C{_ux - 30:.0f} {_uy + 260:.0f} {_sx + 140:.0f} {_sy + 80:.0f} {_sx + 10:.0f} {_sy + 6:.0f}" stroke="{W}" stroke-width="7" stroke-dasharray="16 12" fill="none"{RC}/>')


def _pin(x, y):
    return f'<g transform="translate({x:.0f} {y:.0f}) scale(0.8)"><path d="M0 -30 L20 4 L-20 4Z" fill="{D}"/><path d="M0 -16 L24 22 L-24 22Z" fill="{D}"/><rect x="-4" y="22" width="8" height="8" fill="{D}"/></g>'


A["A-BAN-DO"] = svg(_vb, _ocean, _land, g("arrow", _arrow), g("pins", _pin(*_na(-105, 56)), _pin(*_na(-98, 40)), _pin(*_gb(-1.8, 52.6))))

# --- Biển cấm chặt thông: vòng trắng viền cam, gạch chéo, cây thông nhỏ, cọc ---
_vb = "0 0 300 400"
A["A-BIEN-CAM"] = svg(_vb, g("sign",
    f'<rect x="138" y="250" width="24" height="150" rx="6" fill="{W}" fill-opacity="0.75"/>',
    f'<circle cx="150" cy="140" r="124" fill="{W}"/>',
    tree_tiers(150, 220, 170, 130),
    f'<circle cx="150" cy="140" r="112" fill="none" stroke="{O}" stroke-width="22"/>',
    f'<path d="M72 62 L228 218" stroke="{O}" stroke-width="22"{RC}/>'))

# --- Sách sử cổ mở + dấu hỏi lớn ---
_vb = "0 0 548 750"
_book = (f'<ellipse cx="274" cy="660" rx="230" ry="24" fill="{D}" fill-opacity="0.25"/>'
         f'<path d="M40 340 C120 310 210 320 274 360 L274 640 C210 600 120 590 40 620Z" fill="{W}"/>'
         f'<path d="M508 340 C428 310 338 320 274 360 L274 640 C338 600 428 590 508 620Z" fill="{W}"/>'
         f'<path d="M508 340 C428 310 338 320 274 360 L274 640 C338 600 428 590 508 620Z" fill="{Y}" fill-opacity="0.18"/>'
         f'<path d="M274 360 L274 640" stroke="{D}" stroke-width="6"/>'
         f'<path d="M40 620 C120 590 210 600 274 640 C338 600 428 590 508 620 L508 640 C428 612 338 622 274 662 C210 622 120 612 40 640Z" fill="{D}"/>'
         + "".join(f'<path d="M{70} {y} C120 {y - 14} 190 {y - 10} 244 {y + 12}" stroke="{D}" stroke-opacity="0.45" stroke-width="7" fill="none"{RC}/>' for y in range(390, 600, 36))
         + "".join(f'<path d="M{304} {y + 12} C358 {y - 10} 428 {y - 14} 478 {y}" stroke="{D}" stroke-opacity="0.45" stroke-width="7" fill="none"{RC}/>' for y in range(390, 600, 36)))
_q = (f'<g transform="translate(274 170)"><path d="M-66 -50 C-66 -140 66 -140 66 -50 C66 4 0 12 0 66" stroke="{D}" stroke-width="58" fill="none"{RC}/>'
      f'<path d="M-66 -50 C-66 -140 66 -140 66 -50 C66 4 0 12 0 66" stroke="{Y}" stroke-width="38" fill="none"{RC}/>'
      f'<circle cx="0" cy="130" r="30" fill="{D}"/><circle cx="0" cy="130" r="20" fill="{Y}"/></g>')
A["A-SU-SACH"] = svg(_vb, g("book", _book), g("q", _q))

# --- Trang báo cũ có hình khắc cây thông ---
_vb = "0 0 522 750"
_paper = (f'<rect x="26" y="36" width="476" height="690" rx="10" fill="{D}" fill-opacity="0.25"/>'
          f'<rect x="16" y="20" width="476" height="690" rx="10" fill="{W}"/>'
          f'<rect x="16" y="20" width="476" height="690" rx="10" fill="{Y}" fill-opacity="0.12"/>'
          f'<rect x="50" y="56" width="408" height="44" rx="6" fill="{D}"/>'
          f'<path d="M50 120 L458 120 M50 128 L458 128" stroke="{D}" stroke-width="4"/>'
          f'<rect x="110" y="150" width="288" height="360" fill="{D}" fill-opacity="0.08" stroke="{D}" stroke-width="5"/>'
          + "".join(f'<path d="M50 {y} L{458 if k % 4 != 3 else 330} {y}" stroke="{D}" stroke-opacity="0.4" stroke-width="8"{RC}/>' for k, y in enumerate(range(546, 700, 26))))
_engr = (tree_tiers(254, 470, 270, 190) + f'<rect x="240" y="460" width="28" height="30" fill="{D}"/>'
         f'<rect x="160" y="486" width="190" height="16" rx="4" fill="{D}" fill-opacity="0.7"/>'
         + "".join(f'<path d="M{x} {y} L{x} {y + 20}" stroke="{D}" stroke-opacity="0.35" stroke-width="2"/>' for x in range(130, 390, 10) for y in (170,)))
_cand = "".join(f'<rect x="{x - 3}" y="{y - 12}" width="6" height="12" fill="{W}"/><ellipse cx="{x}" cy="{y - 18}" rx="4" ry="7" fill="{Y}"/>' for x, y in
                ((254, 230), (230, 290), (282, 300), (208, 360), (300, 370), (190, 430), (320, 430)))
A["A-BAO"] = svg(_vb, g("paper", _paper, _engr), g("candles", _cand))

# --- Con dấu CHUYỆN BỊA: chữ nhật bo góc, viền kép cam, nghiêng, mép mực loang ---
_vb = "0 0 650 400"
_ink = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{O}" fill-opacity="0.55"/>' for x, y, r in ((92, 120, 5), (560, 300, 6), (540, 96, 4), (120, 290, 4), (600, 210, 3)))
A["A-DAU-BIA"] = svg(_vb, g("stamp",
    '<g transform="rotate(-12 325 200)">',
    f'<rect x="60" y="100" width="530" height="200" rx="22" fill="{W}" fill-opacity="0.85"/>',
    f'<rect x="60" y="100" width="530" height="200" rx="22" fill="none" stroke="{O}" stroke-width="14"/>',
    f'<rect x="80" y="120" width="490" height="160" rx="12" fill="none" stroke="{O}" stroke-width="5"/>',
    f'<text x="325" y="232" font-family="{FONT}" font-size="88" font-weight="800" text-anchor="middle" fill="{O}" textLength="430" lengthAdjust="spacingAndGlyphs">CHUYỆN BỊA</text>',
    _ink, '</g>'))

# --- Nút THEO DÕI ---
A["A-NUT-THEO-DOI"] = svg("0 0 520 185",
    f'<rect x="18" y="28" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="16" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="106" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-CAY-DEN": ["sway", "tree", "balls", "lightsA", "lightsB", "star"],
    "A-BIEU-TUONG": ["ring", "tree", "icons"],
    "A-KICH-SAN": ["spot", "tree", "apples", "curtains"],
    "A-BAN-DO": ["arrow", "pins"],
    "A-BIEN-CAM": ["sign"],
    "A-SU-SACH": ["book", "q"],
    "A-BAO": ["paper", "candles"],
    "A-NUT-THEO-DOI": ["button", "label"],
    "A-DAU-BIA": ["stamp"],
}
_B = canh._B
_T = canh._T
_P = canh._P
_R = lambda l, cx, cy, per: {"layer": l, "recipe": "rotate", "center": [cx, cy], "period_s": per}
MOTION = {
    "A-CAY-DEN": [_B("sway", 3, 5, 2.6), _T("lightsA", 0.1, 0.9), _T("lightsB", 0.1, 1.3), _P("star", 0.3, 1.0)],
    "A-BIEU-TUONG": [_R("ring", 306, 350, 24.0), _B("icons", 8, 0, 1.6), _B("tree", 3, 0, 2.2)],
    "A-KICH-SAN": [_P("spot", 0.15, 1.4), _T("apples", 0.2, 0.8), _B("curtains", 4, 12, 2.2), _B("tree", 3, 4, 2.8)],
    "A-BAN-DO": [{"layer": "arrow", "recipe": "dashflow", "speed": 40}, _P("pins", 0.5, 1.0)],
    "A-BIEN-CAM": [_B("sign", 4, 3, 1.4)],
    "A-SU-SACH": [_B("q", 14, 0, 1.2), _B("book", 2, 0, 2.4)],
    "A-BAO": [_B("paper", 4, 2, 2.2), _T("candles", 0.5, 0.8)],
    "A-DAU-BIA": [_B("stamp", 3, 0, 1.6)],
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
