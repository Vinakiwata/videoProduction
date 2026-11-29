#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao Black Friday lại là Thứ Sáu Đen?' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu của brand.colors (≤ 4 màu/hình), gồm đen #1B1B1F và đỏ mực #D32F2F riêng cho chủ đề.
Cảnh (kind=scene): canh.py. viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920).
Không chữ trong hình (trừ nút ĐĂNG KÝ); số, ngày tháng, tên gọi đặt bằng phần tử chữ của storyboard.
Chạy: python3 projects/nguon-goc-black-friday/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
import math  # noqa: E402
from pathlib import Path  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G, NAVY, K, R = "#FD8305", "#669F2D", "#0B3D91", "#1B1B1F", "#D32F2F"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def poly(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts) + "Z"


def line(pts):
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def shadow(cx, cy, rx, ry, col=D):
    return f'<ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}" fill="{col}" fill-opacity="0.25"/>'


def arrow_v(cx, y_tail, y_head, w, head_w, head_h, fill, stroke=W, sw=6):
    s = -1 if y_head < y_tail else 1
    yb = y_head - s * head_h
    pts = [(cx - w / 2, y_tail), (cx - w / 2, yb), (cx - head_w / 2, yb), (cx, y_head), (cx + head_w / 2, yb), (cx + w / 2, yb), (cx + w / 2, y_tail)]
    return f'<path d="{poly(pts)}" fill="{fill}" stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"/>'


def pct(cx, cy, s, col):
    """Dấu phần trăm bằng hình: hai vòng tròn + gạch chéo."""
    return (f'<circle cx="{cx - 9 * s:.1f}" cy="{cy - 9 * s:.1f}" r="{5 * s:.1f}" fill="none" stroke="{col}" stroke-width="{3 * s:.1f}"/>'
            f'<circle cx="{cx + 9 * s:.1f}" cy="{cy + 9 * s:.1f}" r="{5 * s:.1f}" fill="none" stroke="{col}" stroke-width="{3 * s:.1f}"/>'
            f'<line x1="{cx + 12 * s:.1f}" y1="{cy - 14 * s:.1f}" x2="{cx - 12 * s:.1f}" y2="{cy + 14 * s:.1f}" stroke="{col}" stroke-width="{3.4 * s:.1f}" stroke-linecap="round"/>')


def blob_cloud(cx, cy, s, col, op=1.0):
    c = lambda dx, dy, r: f'<circle cx="{cx + dx * s:.1f}" cy="{cy + dy * s:.1f}" r="{r * s:.1f}" fill="{col}" fill-opacity="{op}"/>'
    return (c(-120, 10, 70) + c(-40, -40, 95) + c(70, -20, 85) + c(140, 20, 60)
            + f'<rect x="{cx - 170 * s:.1f}" y="{cy + 10 * s:.1f}" width="{330 * s:.1f}" height="{70 * s:.1f}" rx="{35 * s:.1f}" fill="{col}" fill-opacity="{op}"/>')


def star4(cx, cy, r, col):
    q = r * 0.28
    return f'<path d="M{cx} {cy - r} L{cx + q} {cy - q} L{cx + r} {cy} L{cx + q} {cy + q} L{cx} {cy + r} L{cx - q} {cy + q} L{cx - r} {cy} L{cx - q} {cy - q}Z" fill="{col}"/>'


def scribble(x, y, w, seed):
    """Một 'số viết tay' giả: chuỗi nét gạch ngắn như chữ số, không đọc ra chữ thật."""
    pts, cx, k = [], x, seed
    while cx < x + w:
        k = (k * 1103515245 + 12345) & 0x7FFFFFFF
        h = 14 + k % 10
        pts.append(f"M{cx:.0f} {y + 8:.0f} L{cx + 6:.0f} {y + 8 - h:.0f} L{cx + 12:.0f} {y + 8 - h * 0.4:.0f}")
        cx += 20 + k % 6
    return " ".join(pts)


A = {}

# ---------- lịch đen / lịch cũ (400×440) ----------
def calendar(page, page_op=1.0, torn=False, page2=None):
    top = 74
    edge = (f'<path d="M40 {top} ' + " ".join(f"L{40 + 20 * i} {top + (8 if i % 2 else 0)}" for i in range(17)) + f' L360 410 L40 410Z"'
            if torn else f'<path d="M40 {top} L360 {top} L360 410 L40 410Z"')
    curl = f'<path d="M360 360 L360 410 L310 410Z" fill="{W}" fill-opacity="0.9"/><path d="M310 410 L360 360 L322 372Z" fill="{page2 or page}" fill-opacity="0.5"/>'
    return [shadow(206, 420, 170, 14),
            g("page", f'{edge} fill="{page}" fill-opacity="{page_op}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>', curl),
            g("binding", f'<rect x="30" y="40" width="340" height="56" rx="16" fill="{D}"/>',
              f'<circle cx="130" cy="44" r="16" fill="none" stroke="{W}" stroke-width="9"/><circle cx="270" cy="44" r="16" fill="none" stroke="{W}" stroke-width="9"/>')]


A["A-LICH-DEN"] = svg("0 0 400 440", *calendar(K))
A["A-LICH-CO"] = svg("0 0 400 440", f'<rect x="40" y="80" width="320" height="330" fill="{W}"/>', *calendar(Y, 0.55, torn=True, page2=D))

# ---------- túi mua sắm (500×400) ----------
def bag(x, y, w, h, col, mark):
    return (f'<path d="M{x + w * 0.3} {y} C{x + w * 0.3} {y - 70} {x + w * 0.7} {y - 70} {x + w * 0.7} {y}" stroke="{mark}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M{x} {y} L{x + w} {y} L{x + w + 12} {y + h} L{x - 12} {y + h}Z" fill="{col}" stroke="{W}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{x} {y} L{x + w} {y} L{x + w + 2} {y + 22} L{x - 2} {y + 22}Z" fill="{W}" fill-opacity="0.35"/>' + pct(x + w / 2, y + h / 2 + 10, 2.0, mark))


A["A-TUI-MUA-SAM"] = svg("0 0 500 400", shadow(250, 384, 220, 14, N),
    g("bags", bag(30, 150, 170, 220, O, W), bag(290, 130, 170, 240, N, W), bag(160, 110, 180, 270, Y, N)))

# ---------- nhãn giảm giá (300×300) ----------
A["A-NHAN-GIAM"] = svg("0 0 300 300",
    g("tag", f'<path d="M150 20 Q130 40 120 70" stroke="{D}" stroke-width="5" fill="none" stroke-linecap="round"/>',
      f'<path d="M70 90 L150 60 L230 90 L230 270 L70 270Z" fill="{R}" stroke="{W}" stroke-width="7" stroke-linejoin="round"/>',
      f'<circle cx="150" cy="96" r="11" fill="{W}"/>', pct(150, 180, 3.4, W)))

# ---------- mây đen (600×300) / mây sét (600×500) ----------
A["A-MAY-DEN"] = svg("0 0 600 300",
    g("rain", *[f'<line x1="{x}" y1="210" x2="{x - 26}" y2="290" stroke="{W}" stroke-opacity="0.55" stroke-width="6" stroke-linecap="round"/>' for x in range(140, 520, 48)]),
    g("cloud", blob_cloud(300, 140, 1.25, K), blob_cloud(300, 170, 1.05, NAVY, 0.55)))
A["A-MAY-SET"] = svg("0 0 600 500",
    g("rain", *[f'<line x1="{x}" y1="250" x2="{x - 30}" y2="340" stroke="{W}" stroke-opacity="0.5" stroke-width="6" stroke-linecap="round"/>' for x in (130, 190, 410, 470, 520)]),
    g("cloud", blob_cloud(300, 150, 1.3, K)),
    g("bolt", f'<path d="M318 210 L250 350 L300 350 L262 480 L380 310 L322 310 L362 210Z" fill="{Y}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>'))

# ---------- sổ sách (800×520) và mực đỏ / mực đen (cùng viewBox) ----------
LINES = [118 + 40 * i for i in range(9)]
A["A-SO-SACH"] = svg("0 0 800 520", shadow(400, 505, 380, 14),
    g("cover", f'<rect x="20" y="28" width="760" height="470" rx="22" fill="{D}"/>'),
    g("pages", f'<path d="M48 50 L392 58 L392 480 L48 472Z" fill="{W}"/>', f'<path d="M408 58 L752 50 L752 472 L408 480Z" fill="{W}"/>',
      *[f'<line x1="70" y1="{y}" x2="372" y2="{y + 4}" stroke="{N}" stroke-opacity="0.3" stroke-width="3"/>'
        f'<line x1="428" y1="{y + 4}" x2="730" y2="{y}" stroke="{N}" stroke-opacity="0.3" stroke-width="3"/>' for y in LINES],
      f'<line x1="70" y1="98" x2="372" y2="102" stroke="{K}" stroke-width="6" stroke-linecap="round"/>',
      f'<line x1="428" y1="102" x2="730" y2="98" stroke="{K}" stroke-width="6" stroke-linecap="round"/>',
      f'<rect x="392" y="52" width="16" height="432" fill="{D}" fill-opacity="0.6"/>'))
A["A-MUC-DO"] = svg("0 0 800 520",
    g("ink", *[f'<path d="{scribble(96 + (i % 3) * 30, y - 6, 170 - (i % 2) * 40, 7 + i)}" stroke="{R}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               for i, y in enumerate(LINES[:7])]))
A["A-MUC-DEN"] = svg("0 0 800 520",
    g("ink", *[f'<path d="{scribble(470 + (i % 3) * 24, y - 6, 150 - (i % 2) * 30, 31 + i)}" stroke="{K}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
               for i, y in enumerate(LINES[:5])]),
    g("pen", f'<path d="M690 240 L760 120 L784 134 L714 254Z" fill="{D}" stroke="{W}" stroke-width="4" stroke-linejoin="round"/>',
      f'<path d="M690 240 L714 254 L694 274Z" fill="{Y}"/>'))

# ---------- thanh cả năm (800×300) và ô cuối hoá đen ----------
CELL = 60
A["A-THANH-NAM"] = svg("0 0 800 400",
    g("bar", f'<rect x="40" y="170" width="720" height="140" rx="18" fill="none" stroke="{W}" stroke-width="7"/>',
      *[f'<rect x="{40 + CELL * i + 5}" y="175" width="{CELL - 10}" height="130" rx="8" fill="{R}"/>' for i in range(11)],
      *[f'<line x1="{40 + CELL * i}" y1="170" x2="{40 + CELL * i}" y2="310" stroke="{W}" stroke-width="5"/>' for i in range(1, 12)]),
    g("arrow", f'<path d="M50 350 L700 350" stroke="{W}" stroke-width="7" stroke-linecap="round"/><path d="M700 336 L728 350 L700 364Z" fill="{W}"/>'))
A["A-NGAY-DEN"] = svg("0 0 800 400",
    g("cell", f'<rect x="705" y="175" width="50" height="130" rx="8" fill="{K}" stroke="{W}" stroke-width="3"/>'),
    g("up", arrow_v(730, 164, 16, 26, 70, 48, Y)))

# ---------- dòng thời gian dọc (200×1200) ----------
A["A-TRUC-DOC"] = svg("0 0 200 1200",
    g("span", f'<rect x="76" y="60" width="48" height="1080" rx="24" fill="{Y}" fill-opacity="0.3"/>'),
    g("axis", f'<path d="M100 60 L100 1140" stroke="{W}" stroke-width="12" stroke-linecap="round"/>'),
    g("dots", f'<circle cx="100" cy="60" r="36" fill="{Y}" stroke="{W}" stroke-width="8"/>',
      f'<circle cx="100" cy="1140" r="36" fill="{Y}" stroke="{W}" stroke-width="8"/>'))

# ---------- toà nhà giao dịch thế kỷ 19 (800×500) ----------
A["A-SAN-GIAO-DICH"] = svg("0 0 800 500",
    g("steps", *[f'<rect x="{80 - 20 * i}" y="{430 + 22 * i}" width="{640 + 40 * i}" height="22" fill="{W}" fill-opacity="{0.75 - 0.15 * i}"/>' for i in range(3)]),
    g("body", f'<rect x="110" y="190" width="580" height="240" fill="{W}" fill-opacity="0.85"/>',
      f'<rect x="340" y="280" width="120" height="150" rx="6" fill="{NAVY}"/>',
      *[f'<rect x="{130 + 98 * i}" y="196" width="42" height="234" fill="{W}"/><rect x="{130 + 98 * i + 28}" y="196" width="14" height="234" fill="{D}" fill-opacity="0.25"/>'
        f'<rect x="{124 + 98 * i}" y="186" width="54" height="14" fill="{W}"/><rect x="{124 + 98 * i}" y="418" width="54" height="14" fill="{W}"/>' for i in range(6)]),
    g("roof", f'<rect x="90" y="150" width="620" height="40" fill="{W}"/><rect x="90" y="182" width="620" height="8" fill="{D}" fill-opacity="0.3"/>',
      f'<path d="M80 152 L400 40 L720 152Z" fill="{W}" stroke="{D}" stroke-opacity="0.5" stroke-width="6" stroke-linejoin="round"/>',
      f'<line x1="400" y1="44" x2="400" y2="2" stroke="{D}" stroke-width="6" stroke-linecap="round"/>'),
    g("medal", f'<circle cx="400" cy="108" r="22" fill="{Y}"/>'),
    g("flag", f'<path d="M403 4 Q430 -2 455 8 Q480 18 505 10 L505 34 Q480 42 455 32 Q430 22 403 28Z" fill="{NAVY}" stroke="{W}" stroke-width="4" stroke-linejoin="round"/>'))

# ---------- vàng: chồng thỏi (400×300) / túi đổ (400×360) ----------
def ingot(x, y):
    return (f'<path d="M{x} {y + 34} L{x + 14} {y} L{x + 90} {y} L{x + 104} {y + 34}Z" fill="{Y}" stroke="{W}" stroke-width="3" stroke-linejoin="round"/>'
            f'<path d="M{x + 90} {y} L{x + 104} {y + 34} L{x + 104} {y + 44} L{x + 90} {y + 10}Z" fill="{O}"/>'
            f'<rect x="{x}" y="{y + 34}" width="104" height="12" fill="{O}"/>')


A["A-VANG-CHONG"] = svg("0 0 400 300", shadow(200, 288, 180, 10),
    g("bars", *[ingot(30 + 104 * i, 230) for i in range(3)], *[ingot(82 + 104 * i, 184) for i in range(2)], ingot(134, 138), ingot(134, 92)),
    g("sparkle", star4(110, 70, 20, W), star4(300, 120, 16, W), star4(250, 40, 12, W)))

A["A-TUI-VANG"] = svg("0 0 400 360",
    g("coins", *[f'<ellipse cx="{x}" cy="{y}" rx="26" ry="12" fill="{Y}" stroke="{O}" stroke-width="5"/>'
                 for x, y in ((120, 330), (170, 340), (220, 326), (90, 300), (150, 296), (200, 300), (130, 262), (176, 250), (110, 216))]),
    g("sack", f'<path d="M200 60 C300 50 370 140 340 230 C320 280 220 280 180 230 C150 190 140 110 200 60Z" fill="{D}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>',
      f'<path d="M200 60 C190 40 220 24 250 36" stroke="{Y}" stroke-width="10" fill="none" stroke-linecap="round"/>',
      f'<path d="M184 226 C160 236 146 222 140 206" stroke="{W}" stroke-width="5" fill="none"/>'))

# ---------- biểu đồ giá vàng (800×500): đỉnh (480, 80), đáy (520, 330) ----------
UP = [(70, 420), (160, 404), (250, 366), (330, 304), (400, 222), (450, 140), (480, 80)]
DN = [(480, 80), (504, 300), (520, 330), (700, 336)]
AXES = (f'<path d="M60 450 L760 450" stroke="{W}" stroke-width="6" stroke-linecap="round"/><path d="M760 438 L784 450 L760 462Z" fill="{W}"/>'
        f'<path d="M60 450 L60 40" stroke="{W}" stroke-width="6" stroke-linecap="round"/><path d="M48 40 L60 16 L72 40Z" fill="{W}"/>')
A["A-GIA-LEN"] = svg("0 0 800 500", g("axes", AXES),
    g("line", f'<path d="{line(UP)}" stroke="{Y}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<circle cx="480" cy="80" r="16" fill="{Y}" stroke="{W}" stroke-width="5"/>'))
A["A-GIA-SUP"] = svg("0 0 800 500",
    g("line", f'<path d="{line(DN)}" stroke="{R}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<circle cx="520" cy="330" r="16" fill="{R}" stroke="{W}" stroke-width="5"/>'))

# ---------- bản đồ Mỹ (800×500) ----------
US = [(-124.7, 48.4), (-123.0, 46.2), (-124.0, 42.0), (-122.4, 37.8), (-120.6, 34.6), (-117.1, 32.5), (-114.7, 32.7), (-111.0, 31.3),
      (-108.2, 31.3), (-106.5, 31.8), (-104.5, 29.6), (-103.0, 29.0), (-101.4, 29.8), (-99.5, 27.5), (-97.4, 25.9), (-97.2, 27.8),
      (-95.0, 29.2), (-93.8, 29.7), (-91.0, 29.2), (-89.4, 29.0), (-88.0, 30.6), (-85.4, 29.7), (-83.0, 29.0), (-82.6, 27.5),
      (-81.2, 25.2), (-80.1, 25.8), (-80.6, 28.5), (-81.4, 30.7), (-79.0, 33.5), (-75.5, 35.2), (-76.0, 37.0), (-75.0, 38.8),
      (-74.0, 40.6), (-71.8, 41.3), (-70.0, 41.7), (-70.6, 43.0), (-67.0, 44.8), (-68.6, 47.3), (-69.9, 47.4), (-71.5, 45.0),
      (-74.9, 45.0), (-76.8, 43.6), (-79.0, 43.3), (-79.1, 42.9), (-82.4, 41.7), (-83.4, 42.1), (-82.5, 43.6), (-83.5, 46.1),
      (-84.6, 46.5), (-88.0, 48.0), (-89.6, 48.0), (-95.2, 49.0), (-123.0, 49.0)]


def proj(lon, lat):
    return 40 + (lon + 125) / 58 * 720, 60 + (49 - lat) / 24 * 400


US_XY = [proj(*p) for p in US]
PHL = proj(-75.16, 39.95)


def inside(x, y, pts):
    c = False
    for i in range(len(pts)):
        (x1, y1), (x2, y2) = pts[i], pts[i - 1]
        if (y1 > y) != (y2 > y) and x < (x2 - x1) * (y - y1) / (y2 - y1) + x1:
            c = not c
    return c


A["A-BAN-DO-MY"] = svg("0 0 800 500", shadow(400, 476, 330, 12),
    g("land", f'<path d="{poly(US_XY)}" fill="{G}" stroke="{W}" stroke-width="7" stroke-linejoin="round"/>'),
    g("ring", f'<circle cx="{PHL[0]:.0f}" cy="{PHL[1]:.0f}" r="34" fill="none" stroke="{Y}" stroke-width="6"/>'),
    g("dot", f'<circle cx="{PHL[0]:.0f}" cy="{PHL[1]:.0f}" r="15" fill="{Y}" stroke="{W}" stroke-width="5"/>'))
_dots = []
for gy in range(90, 450, 46):
    for gx in range(70, 760, 52):
        x, y = gx + (13 if (gy // 46) % 2 else 0), gy
        if inside(x, y, US_XY) and math.hypot(x - PHL[0], y - PHL[1]) > 30:
            r = 6 + 8 * (x - 40) / 720
            _dots.append(f'<circle cx="{x}" cy="{y}" r="{r:.1f}" fill="{Y}" stroke="{W}" stroke-width="3"/>')
A["A-CHAM-LAN"] = svg("0 0 800 500", g("dots", *_dots))

# ---------- quả địa cầu (300×300) ----------
A["A-QUA-DIA-CAU"] = svg("0 0 300 300",
    g("orbit", f'<ellipse cx="150" cy="150" rx="140" ry="44" fill="none" stroke="{W}" stroke-width="4" transform="rotate(-18 150 150)"/>'),
    g("globe", f'<circle cx="150" cy="150" r="104" fill="{N}" stroke="{W}" stroke-width="6"/>',
      f'<path d="M80 90 C110 70 150 80 150 110 C150 140 120 140 112 170 C104 196 84 180 78 150 C72 126 60 104 80 90Z" fill="{G}"/>',
      f'<path d="M170 70 C200 64 236 86 230 116 C224 146 196 130 186 150 C178 168 196 190 180 214 C164 236 150 206 156 180 C162 150 150 120 160 96Z" fill="{G}"/>',
      f'<path d="M206 196 C226 190 240 204 232 220 C222 236 200 230 206 196Z" fill="{G}"/>'),
    g("dots", *[f'<circle cx="{x}" cy="{y}" r="7" fill="{Y}" stroke="{W}" stroke-width="2"/>' for x, y in ((100, 110), (130, 150), (96, 160), (190, 96), (210, 120), (178, 180), (220, 212), (170, 140))]))

# ---------- lịch tháng 11 (700×600) ----------
CW, CH = (670 - 30) / 7, 90
cells = []
for r in range(5):
    for c in range(7):
        x, y = 30 + c * CW, 130 + r * CH
        fill = K if (r, c) == (3, 5) else W
        cells.append(f'<rect x="{x + 4:.1f}" y="{y + 4}" width="{CW - 8:.1f}" height="{CH - 8}" rx="8" fill="{fill}" stroke="{N}" stroke-opacity="0.45" stroke-width="3"/>')
A["A-LICH-THANG-11"] = svg("0 0 700 600", shadow(350, 590, 320, 10, K),
    g("sheet", f'<rect x="20" y="30" width="660" height="560" rx="22" fill="{W}"/>',
      f'<rect x="20" y="30" width="660" height="90" rx="22" fill="{N}"/><rect x="20" y="90" width="660" height="30" fill="{N}"/>',
      f'<circle cx="200" cy="34" r="14" fill="none" stroke="{W}" stroke-width="8"/><circle cx="500" cy="34" r="14" fill="none" stroke="{W}" stroke-width="8"/>'),
    g("cells", *cells),
    g("circle", f'<ellipse cx="{30 + 4.5 * CW:.1f}" cy="{130 + 3.5 * CH}" rx="{CW * 0.62:.1f}" ry="{CH * 0.62}" fill="none" stroke="{Y}" stroke-width="9"/>'))

# ---------- đoàn ô tô thập niên 1960 (800×200) ----------
def car60(x, col):
    return (f'<path d="M{x} 150 L{x} 118 Q{x + 4} 104 {x + 20} 102 L{x + 40} 100 Q{x + 52} 74 {x + 74} 72 L{x + 112} 72 Q{x + 128} 76 {x + 136} 100 L{x + 152} 102 L{x + 154} 92 L{x + 160} 104 L{x + 160} 150Z" fill="{col}"/>'
            f'<path d="M{x + 48} 100 Q{x + 58} 82 {x + 74} 80 L{x + 92} 80 L{x + 92} 100Z" fill="{K}" fill-opacity="0.55"/>'
            f'<path d="M{x + 98} 80 L{x + 112} 80 Q{x + 122} 84 {x + 128} 100 L{x + 98} 100Z" fill="{K}" fill-opacity="0.55"/>'
            f'<circle cx="{x + 34}" cy="152" r="17" fill="{K}"/><circle cx="{x + 128}" cy="152" r="17" fill="{K}"/>'
            f'<circle cx="{x + 34}" cy="152" r="6" fill="{col}"/><circle cx="{x + 128}" cy="152" r="6" fill="{col}"/>')


A["A-DOAN-XE"] = svg("0 0 800 200", f'<rect x="0" y="166" width="800" height="12" rx="6" fill="{K}" fill-opacity="0.25"/>',
    g("cars", *[car60(4 + 159 * i, c) for i, c in enumerate((N, Y, O, N, Y))]))

# ---------- bóng bầu dục (200×130) ----------
A["A-BONG-BAU-DUC"] = svg("0 0 200 130",
    g("wind", *[f'<line x1="{8}" y1="{y}" x2="{56}" y2="{y}" stroke="{W}" stroke-opacity="0.7" stroke-width="5" stroke-linecap="round"/>' for y in (44, 66, 88)]),
    g("ball", f'<path d="M60 66 Q124 6 192 66 Q124 126 60 66Z" fill="{D}" stroke="{W}" stroke-width="4" stroke-linejoin="round"/>',
      f'<line x1="100" y1="66" x2="156" y2="66" stroke="{W}" stroke-width="5" stroke-linecap="round"/>',
      *[f'<line x1="{x}" y1="58" x2="{x}" y2="74" stroke="{W}" stroke-width="4" stroke-linecap="round"/>' for x in (110, 122, 134, 146)]))

# ---------- đám đông (800×240) ----------
def person(x, y, s, body, bag_):
    out = (f'<path d="M{x - 22 * s:.1f} {y:.1f} L{x - 16 * s:.1f} {y - 70 * s:.1f} Q{x:.1f} {y - 80 * s:.1f} {x + 16 * s:.1f} {y - 70 * s:.1f} L{x + 22 * s:.1f} {y:.1f}Z" fill="{body}"/>'
           f'<circle cx="{x:.1f}" cy="{y - 94 * s:.1f}" r="{17 * s:.1f}" fill="{D}"/>')
    if bag_:
        out += f'<rect x="{x + 18 * s:.1f}" y="{y - 40 * s:.1f}" width="{20 * s:.1f}" height="{24 * s:.1f}" rx="3" fill="{Y}"/>'
    return out


_ppl = []
for i in range(16):
    x = 30 + i * 50 + (12 if i % 2 else 0)
    s = 1.25 if i % 3 == 0 else (1.05 if i % 3 == 1 else 1.15)
    _ppl.append(person(x, 236, s, (N, O, Y, N)[i % 4] if i % 4 != 2 else O, i % 3 == 1))
A["A-DAM-DONG"] = svg("0 0 800 240", g("people", *_ppl))

# ---------- mũ cảnh sát + còi (300×240) ----------
A["A-MU-CANH-SAT"] = svg("0 0 300 240", shadow(150, 226, 130, 10, K),
    g("cap", f'<path d="M40 110 Q50 40 150 34 Q250 40 262 110Z" fill="{NAVY}" stroke="{W}" stroke-width="5" stroke-linejoin="round"/>',
      f'<rect x="44" y="104" width="214" height="30" rx="8" fill="{K}"/>',
      f'<path d="M60 132 Q150 182 246 132Z" fill="{K}" stroke="{W}" stroke-width="4" stroke-linejoin="round"/>',
      f'<path d="M150 56 L164 74 L150 92 L136 74Z" fill="{Y}" stroke="{W}" stroke-width="3"/>'),
    g("whistle", f'<path d="M230 170 Q262 150 276 176" stroke="{W}" stroke-width="4" fill="none"/>',
      f'<rect x="168" y="176" width="72" height="34" rx="17" fill="{Y}" stroke="{W}" stroke-width="4"/><rect x="226" y="166" width="26" height="22" rx="6" fill="{Y}" stroke="{W}" stroke-width="4"/>'))

# ---------- biểu tượng tròn (200×200) ----------
def mini_car(x, y, s, col, flip=False):
    tr = f' transform="translate({x} {y}) scale({-s if flip else s} {s})"'
    return (f'<g{tr}><path d="M-30 10 L-30 -2 Q-28 -8 -20 -9 L-12 -10 Q-6 -22 6 -22 L14 -22 Q22 -20 24 -10 L30 -8 L30 10Z" fill="{col}"/>'
            f'<circle cx="-16" cy="11" r="7" fill="{K}"/><circle cx="16" cy="11" r="7" fill="{K}"/></g>')


def icon(*parts, sh=K):
    return svg("0 0 200 200", f'<circle cx="104" cy="106" r="90" fill="{sh}" fill-opacity="0.25"/>', g("disc", f'<circle cx="100" cy="100" r="90" fill="{W}"/>'), g("glyph", *parts))


A["A-ICON-TAC"] = icon(mini_car(48, 116, 0.95, N), mini_car(102, 116, 0.95, N), mini_car(156, 116, 0.95, N),
                       f'<path d="M40 140 L160 140" stroke="{K}" stroke-width="5" stroke-linecap="round"/>')
A["A-ICON-VA-CHAM"] = icon(mini_car(62, 120, 1.15, N), mini_car(140, 120, 1.15, N, flip=True),
                           f'<path d="M101 64 L109 86 L132 82 L116 100 L130 118 L106 112 L98 134 L92 110 L68 114 L84 98 L72 78 L94 86Z" fill="{O}"/>')
A["A-ICON-DONG"] = icon(*[f'<path d="M{x - 22 * k:.0f} 170 L{x - 16 * k:.0f} {170 - 70 * k:.0f} Q{x} {160 - 80 * k:.0f} {x + 16 * k:.0f} {170 - 70 * k:.0f} L{x + 22 * k:.0f} 170Z" fill="{c}"/>'
                          f'<circle cx="{x}" cy="{170 - 96 * k:.0f}" r="{17 * k:.0f}" fill="{D}"/>' for x, k, c in ((62, 0.8, O), (138, 0.8, N), (100, 1.0, N))],
                        f'<rect x="150" y="128" width="22" height="26" rx="4" fill="{O}"/>', sh=D)
A["A-ICON-TROM"] = icon(f'<path d="M76 100 C76 70 116 70 116 100" stroke="{Y}" stroke-width="8" fill="none"/>',
                        f'<rect x="58" y="96" width="76" height="62" rx="12" fill="{Y}"/>',
                        f'<path d="M150 60 C130 64 120 80 116 96 L128 102 C134 88 144 80 158 78Z" fill="{K}"/><circle cx="160" cy="68" r="14" fill="{K}"/>',
                        *[f'<line x1="{x}" y1="{y}" x2="{x + 22}" y2="{y - 8}" stroke="{K}" stroke-width="4" stroke-linecap="round"/>' for x, y in ((140, 110), (146, 128))])

# ---------- đồng hồ ca trực (200×200) ----------
A["A-DONG-HO-CA"] = svg("0 0 200 200", f'<circle cx="104" cy="106" r="88" fill="{NAVY}" fill-opacity="0.25"/>',
    g("face", f'<circle cx="100" cy="100" r="86" fill="{W}" stroke="{NAVY}" stroke-width="10"/>',
      *[f'<line x1="{100 + 64 * math.sin(i * math.pi / 6):.1f}" y1="{100 - 64 * math.cos(i * math.pi / 6):.1f}" x2="{100 + 74 * math.sin(i * math.pi / 6):.1f}" y2="{100 - 74 * math.cos(i * math.pi / 6):.1f}" stroke="{NAVY}" stroke-width="6" stroke-linecap="round"/>' for i in range(12)],
      f'<line x1="100" y1="100" x2="132" y2="122" stroke="{NAVY}" stroke-width="9" stroke-linecap="round"/>'),
    g("hand", f'<line x1="100" y1="100" x2="100" y2="34" stroke="{Y}" stroke-width="7" stroke-linecap="round"/><circle cx="100" cy="100" r="9" fill="{Y}"/>'))

# ---------- băng rôn (700×360), dấu X (200×200), nơ (300×200), tin đồn (500×600) ----------
A["A-BIEN-TREO"] = svg("0 0 700 360",
    g("ropes", f'<line x1="90" y1="0" x2="110" y2="110" stroke="{D}" stroke-width="7" stroke-linecap="round"/><line x1="610" y1="0" x2="590" y2="110" stroke="{D}" stroke-width="7" stroke-linecap="round"/>'),
    g("banner", f'<rect x="30" y="100" width="640" height="220" rx="18" fill="{Y}" stroke="{D}" stroke-width="10"/>',
      f'<rect x="50" y="118" width="600" height="14" rx="7" fill="{W}" fill-opacity="0.5"/>'))
A["A-SAI-X"] = svg("0 0 200 200", g("x", *[f'<line x1="{100 + dx}" y1="{100 + dy}" x2="{100 - dx}" y2="{100 - dy}" stroke="{W}" stroke-width="40" stroke-linecap="round"/>'
                                          for dx, dy in ((64, 64), (64, -64))],
                                        *[f'<line x1="{100 + dx}" y1="{100 + dy}" x2="{100 - dx}" y2="{100 - dy}" stroke="{R}" stroke-width="24" stroke-linecap="round"/>'
                                          for dx, dy in ((64, 64), (64, -64))]))
A["A-NO"] = svg("0 0 300 200",
    g("bow", f'<path d="M150 100 C110 40 50 50 60 100 C50 150 110 160 150 100Z" fill="{Y}" stroke="{W}" stroke-width="5" stroke-linejoin="round"/>',
      f'<path d="M150 100 C190 40 250 50 240 100 C250 150 190 160 150 100Z" fill="{Y}" stroke="{W}" stroke-width="5" stroke-linejoin="round"/>',
      f'<path d="M140 108 L110 186 L132 176 L146 194 L150 110Z" fill="{O}"/><path d="M160 108 L190 186 L168 176 L154 194 L150 110Z" fill="{O}"/>',
      f'<circle cx="150" cy="100" r="18" fill="{O}" stroke="{W}" stroke-width="4"/>'),
    g("sparkle", star4(40, 40, 16, W), star4(262, 34, 13, W), star4(272, 150, 11, W)))
A["A-TIN-DON"] = svg("0 0 500 600",
    g("phone", f'<rect x="150" y="290" width="200" height="300" rx="30" fill="{K}"/><rect x="164" y="318" width="172" height="246" rx="12" fill="{NAVY}"/>',
      f'<rect x="220" y="300" width="60" height="8" rx="4" fill="{W}" fill-opacity="0.5"/>'),
    g("bubble", f'<path d="M80 40 L420 40 Q460 40 460 80 L460 210 Q460 250 420 250 L280 250 L250 300 L240 250 L80 250 Q40 250 40 210 L40 80 Q40 40 80 40Z" fill="{W}"/>',
      f'<path d="M218 98 Q218 70 250 70 Q284 70 284 100 Q284 122 262 132 Q252 138 252 156" stroke="{O}" stroke-width="22" fill="none" stroke-linecap="round"/>',
      f'<circle cx="252" cy="196" r="13" fill="{O}"/>'),
    g("dots", *[f'<circle cx="{x}" cy="442" r="12" fill="{W}"/>' for x in (210, 250, 290)]))

A["A-NUT-DANG-KY"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">ĐĂNG KÝ</text>'))

LAYERS = {
    "A-LICH-DEN": ["page", "binding"], "A-LICH-CO": ["page", "binding"], "A-TUI-MUA-SAM": ["bags"], "A-NHAN-GIAM": ["tag"],
    "A-MAY-DEN": ["rain", "cloud"], "A-MAY-SET": ["rain", "cloud", "bolt"], "A-SO-SACH": ["cover", "pages"],
    "A-MUC-DO": ["ink"], "A-MUC-DEN": ["ink", "pen"], "A-THANH-NAM": ["bar", "arrow"], "A-NGAY-DEN": ["cell", "up"],
    "A-TRUC-DOC": ["span", "axis", "dots"], "A-SAN-GIAO-DICH": ["steps", "body", "roof", "medal", "flag"], "A-VANG-CHONG": ["bars", "sparkle"],
    "A-TUI-VANG": ["coins", "sack"], "A-GIA-LEN": ["axes", "line"], "A-GIA-SUP": ["line"], "A-BAN-DO-MY": ["land", "ring", "dot"],
    "A-CHAM-LAN": ["dots"], "A-QUA-DIA-CAU": ["orbit", "globe", "dots"], "A-LICH-THANG-11": ["sheet", "cells", "circle"],
    "A-DOAN-XE": ["cars"], "A-BONG-BAU-DUC": ["wind", "ball"], "A-DAM-DONG": ["people"], "A-MU-CANH-SAT": ["cap", "whistle"],
    "A-ICON-TAC": ["disc", "glyph"], "A-ICON-VA-CHAM": ["disc", "glyph"], "A-ICON-TROM": ["disc", "glyph"], "A-ICON-DONG": ["disc", "glyph"],
    "A-DONG-HO-CA": ["face", "hand"], "A-BIEN-TREO": ["ropes", "banner"], "A-SAI-X": ["x"], "A-NO": ["bow", "sparkle"],
    "A-TIN-DON": ["phone", "bubble", "dots"], "A-NUT-DANG-KY": ["button", "label"],
}
MOTION = {
    "A-MAY-DEN": [{"layer": "rain", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.5}],
    "A-SAN-GIAO-DICH": [{"layer": "flag", "recipe": "bob", "amp": 4, "ax": 6, "period_s": 1.4},
                        {"layer": "medal", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.2}],
    "A-MAY-SET": [{"layer": "bolt", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 0.7}],
    "A-THANH-NAM": [{"layer": "arrow", "recipe": "bob", "amp": 0.01, "ax": 10, "period_s": 1.2}],
    "A-VANG-CHONG": [{"layer": "sparkle", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 0.9}],
    "A-BAN-DO-MY": [{"layer": "ring", "recipe": "twinkle", "lo": 0.15, "hi": 1, "period_s": 1.0}],
    "A-QUA-DIA-CAU": [{"layer": "dots", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 1.1}],
    "A-DONG-HO-CA": [{"layer": "hand", "recipe": "rotate", "center": [100, 100], "period_s": 0.8}],
    "A-NO": [{"layer": "sparkle", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 0.8}],
    "A-TIN-DON": [{"layer": "dots", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.8}],
    "A-BONG-BAU-DUC": [{"layer": "wind", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.4}],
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
