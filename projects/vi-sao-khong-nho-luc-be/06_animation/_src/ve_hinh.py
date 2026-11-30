#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao bạn không nhớ gì về lúc mình còn là em bé?' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene, có người): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920). Não, tế bào là hình minh hoạ, không phải ảnh não thật.
Chạy: python3 projects/vi-sao-khong-nho-luc-be/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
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


def brain(x0, y0, sc, fill=O):
    """Bộ não nhìn ngang (khung gốc 520×380 tại x0, y0, tỉ lệ sc)."""
    p = ("M60 230 Q20 160 70 110 Q90 40 180 40 Q230 0 300 30 Q380 10 430 70 Q500 100 490 180 Q510 250 450 280 "
         "Q420 340 330 320 Q300 360 240 340 Q200 370 150 330 Q70 320 60 230Z")
    folds = ("M120 120 Q160 100 190 130 M220 80 Q260 110 300 80 M340 110 Q380 140 420 120 M110 210 Q150 190 180 220 "
             "M260 170 Q300 200 340 170 M380 230 Q420 210 450 240 M200 270 Q240 250 280 280")
    return (f'<g transform="translate({x0} {y0}) scale({sc})"><path d="{p}" fill="{fill}"/>'
            f'<path d="{folds}" stroke="{W}" stroke-opacity="0.55" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<path d="M300 320 Q310 370 290 380" stroke="{fill}" stroke-width="40" fill="none" stroke-linecap="round"/></g>')


def seahorse(cx, cy, s, col=Y):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M0 -60 Q30 -62 32 -36 Q34 -18 14 -10 Q40 6 30 40 Q22 70 -4 66 '
            f'Q-20 62 -14 46 Q-6 36 4 44 Q12 30 -4 14 Q-20 0 -14 -24 Q-26 -30 -30 -44 Q-16 -40 -10 -50 Q-6 -60 0 -60Z" fill="{col}"/></g>')


def person(cx, cy, s, col):
    return (f'<circle cx="{cx}" cy="{cy - 34 * s}" r="{14 * s}" fill="{col}"/>'
            f'<path d="M{cx - 18 * s} {cy + 30 * s} L{cx - 18 * s} {cy - 6 * s} Q{cx - 18 * s} {cy - 18 * s} {cx - 6 * s} {cy - 18 * s} '
            f'L{cx + 6 * s} {cy - 18 * s} Q{cx + 18 * s} {cy - 18 * s} {cx + 18 * s} {cy - 6 * s} L{cx + 18 * s} {cy + 30 * s}Z" fill="{col}"/>')


def bubble(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


def calendar(day7=False):
    page = (shadow(150, 290, 110, 8) + f'<rect x="40" y="50" width="220" height="230" rx="18" fill="{W}"/>'
            f'<rect x="40" y="50" width="220" height="56" rx="18" fill="{NV}"/><rect x="40" y="86" width="220" height="20" fill="{NV}"/>'
            f'<rect x="90" y="30" width="16" height="44" rx="8" fill="{Y}"/><rect x="194" y="30" width="16" height="44" rx="8" fill="{Y}"/>')
    if day7:
        cells = "".join(f'<rect x="{58 + (k % 4) * 50}" y="{124 + (k // 4) * 62}" width="40" height="44" rx="8" fill="{NV}" fill-opacity="0.18"/>' for k in range(7))
        cells += f'<circle cx="{58 + 2 * 50 + 20}" cy="{124 + 62 + 22}" r="32" fill="none" stroke="{Y}" stroke-width="9"/>'
        return svg("0 0 300 300", g("page", page, cells))
    lines = "".join(f'<rect x="64" y="{130 + k * 34}" width="{172 - (k % 2) * 50}" height="14" rx="7" fill="{NV}" fill-opacity="0.25"/>' for k in range(4))
    flying = "".join(f'<g transform="rotate({r} 150 70)"><rect x="{40 + dx}" y="{-10 + dy}" width="200" height="120" rx="14" fill="{W}" fill-opacity="{op}"/></g>'
                     for r, dx, dy, op in ((-18, -10, 0, 0.8), (-34, -30, -20, 0.5)))
    return svg("0 0 300 300", g("page", page, lines), g("flying", flying))


A = {}
A["A-LICH"] = calendar()
A["A-LICH-7"] = calendar(True)

# dải khung ký ức 0–4 tuổi (800×300)
fr_blank, fr_full = [], []
for k in range(5):
    x = 20 + k * 156
    if k < 3:
        fr_blank.append(f'<rect x="{x}" y="50" width="130" height="150" rx="12" fill="{W}" fill-opacity="0.15" stroke="{W}" stroke-width="6" stroke-dasharray="14 10"/>')
    else:
        fr_full.append(f'<rect x="{x}" y="50" width="130" height="150" rx="12" fill="{W}"/><rect x="{x + 12}" y="62" width="106" height="126" rx="6" fill="{N}"/>'
                       f'<circle cx="{x + 92}" cy="90" r="16" fill="{Y}"/><path d="M{x + 30} 188 L{x + 30} 140 L{x + 60} 116 L{x + 90} 140 L{x + 90} 188Z" fill="{W}"/>')
arrow = f'<path d="M20 252 L760 252" stroke="{W}" stroke-width="8" stroke-linecap="round"/><path d="M748 236 L776 252 L748 268Z" fill="{W}"/>'
ticks = "".join(f'<circle cx="{85 + k * 156}" cy="252" r="10" fill="{Y if k == 3 else W}"/>' for k in range(5))
A["A-KHUNG-KY-UC"] = svg("0 0 800 300", g("axis", arrow, ticks), g("blank", *fr_blank), g("full", *fr_full))

# não có ngăn khoá (500×400)
A["A-NAO-KHOA"] = svg("0 0 500 400", shadow(250, 388, 180, 10), g("brain", brain(0, 0, 0.96)),
    g("drawer", f'<rect x="170" y="170" width="160" height="96" rx="14" fill="{NV}"/><rect x="186" y="186" width="128" height="20" rx="6" fill="{W}" fill-opacity="0.25"/>'
      f'<path d="M232 226 L232 214 Q232 198 250 198 Q268 198 268 214 L268 226" stroke="{Y}" stroke-width="8" fill="none"/><rect x="226" y="224" width="48" height="34" rx="8" fill="{Y}"/>'),
    g("glow", *[f'<circle cx="{x}" cy="{y}" r="{r}" fill="{Y}"/>' for x, y, r in ((190, 168, 6), (312, 164, 8), (250, 150, 5), (340, 200, 5))]))

# não với hồi hải mã (600×450)
A["A-NAO-HHM"] = svg("0 0 600 450", shadow(300, 438, 220, 10), g("brain", brain(40, 20, 1.0)),
    g("glow", f'<circle cx="300" cy="250" r="70" fill="{Y}" fill-opacity="0.35"/>', seahorse(300, 250, 1.0)))
A["A-TE-BAO-MOI"] = svg("0 0 600 450", f'<circle cx="300" cy="225" r="200" fill="{NV}" fill-opacity="0.35"/>',
    g("hhm", seahorse(300, 225, 2.6)),
    g("new", *[f'<circle cx="{x}" cy="{y}" r="12" fill="{W}"/><path d="M{x} {y} l{dx} {dy} M{x} {y} l{-dy * 0.6:.0f} {dx * 0.6:.0f} M{x} {y} l{dy * 0.5:.0f} {-dx * 0.7:.0f}" stroke="{W}" stroke-width="5" stroke-linecap="round"/>'
               for x, y, dx, dy in ((180, 120, -40, -20), (420, 110, 40, -24), (150, 300, -44, 20), (450, 320, 40, 26), (300, 400, 0, 36), (230, 60, -10, -36), (380, 380, 36, 20))]),
    g("sparks", *[f'<circle cx="{x}" cy="{y}" r="5" fill="{O}"/>' for x, y in ((140, 180), (470, 210), (260, 330), (350, 90))]))
A["A-NAO-LON"] = svg("0 0 600 450", g("ring", f'<ellipse cx="300" cy="215" rx="290" ry="205" fill="none" stroke="{Y}" stroke-width="10" stroke-dasharray="22 16"/>'),
    g("brain", brain(40, 20, 1.0)))

# ảnh lạ + dấu tích (300×300)
A["A-ANH-LA"] = svg("0 0 300 300", shadow(130, 286, 100, 8),
    g("photo", f'<rect x="20" y="30" width="200" height="200" rx="14" fill="{W}"/><rect x="36" y="46" width="168" height="150" rx="6" fill="{N}"/>'
      f'<ellipse cx="116" cy="122" rx="46" ry="26" fill="{W}"/><path d="M162 122 l32 -24 0 48z" fill="{W}"/><circle cx="96" cy="114" r="6" fill="{NV}"/>'),
    g("check", f'<circle cx="230" cy="220" r="52" fill="{G}"/><path d="M204 222 L224 242 L258 202" stroke="{W}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'))

# biểu đồ hai cột (600×500)
A["A-COT-NHO"] = svg("0 0 600 500",
    g("axis", f'<path d="M60 450 L560 450" stroke="{W}" stroke-width="8" stroke-linecap="round"/>',
      f'<path d="M60 250 L560 250" stroke="{W}" stroke-width="4" stroke-dasharray="16 12" stroke-opacity="0.6"/>'),
    g("bars", f'<rect x="120" y="210" width="150" height="240" rx="12" fill="{Y}"/><rect x="340" y="290" width="150" height="160" rx="12" fill="{O}"/>'),
    g("pop", *[f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="5" stroke-dasharray="6 6"/>' for x, y, r in ((370, 250, 16), (420, 222, 12), (460, 258, 10))]))

# trục thời gian 3 → 9 tuổi (800×300)
pts = [60 + k * 113 for k in range(7)]
A["A-DUONG-THOI-GIAN"] = svg("0 0 800 300",
    g("axis", f'<path d="M40 230 L770 230" stroke="{W}" stroke-width="8" stroke-linecap="round"/>',
      *[f'<circle cx="{x}" cy="230" r="{22 if k == 4 else 12}" fill="{Y if k == 4 else W}"/>' for k, x in enumerate(pts)]),
    g("mem", *[f'<circle cx="{x}" cy="{130 - (k % 2) * 16}" r="{40 - k * 3}" fill="{N}" fill-opacity="{max(0.12, 1 - k * 0.15):.2f}" stroke="{W}" stroke-width="4" stroke-opacity="{max(0.15, 1 - k * 0.15):.2f}"/>'
               for k, x in enumerate(pts)]))

# chuột con (300×300), mạch cũ (500×400), chuột + ánh sáng (600×450)
def mouse(x, y, s, ear=O):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M220 170 Q300 160 300 220" stroke="{ear}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="150" cy="180" rx="100" ry="70" fill="{W}"/><circle cx="70" cy="140" r="44" fill="{W}"/>'
            f'<circle cx="60" cy="96" r="28" fill="{ear}"/><circle cx="60" cy="96" r="16" fill="{W}"/><circle cx="52" cy="140" r="7" fill="{NV}"/><circle cx="28" cy="152" r="7" fill="{ear}"/></g>')


A["A-CHUOT-CON"] = svg("0 0 300 300", shadow(150, 282, 110, 8), g("mouse", mouse(0, 30, 0.95)))
nodes = [(80, 80), (220, 60), (380, 90), (120, 220), (260, 200), (420, 230), (90, 340), (240, 330), (400, 350)]
edges = [(0, 1), (1, 2), (0, 3), (1, 4), (2, 5), (3, 4), (4, 5), (3, 6), (4, 7), (5, 8), (6, 7), (7, 8)]
A["A-MACH-CU"] = svg("0 0 500 400",
    g("net", *[f'<path d="M{nodes[a][0]} {nodes[a][1]} L{nodes[b_][0]} {nodes[b_][1]}" stroke="{N}" stroke-width="8"/>' for a, b_ in edges],
      *[f'<circle cx="{x}" cy="{y}" r="18" fill="{W}"/>' for x, y in nodes]),
    g("mem", *[f'<circle cx="{nodes[k][0]}" cy="{nodes[k][1]}" r="12" fill="{Y}"/>' for k in (1, 4, 7)]),
    g("new", f'<path d="M40 150 Q200 120 300 270 T470 300" stroke="{O}" stroke-width="9" fill="none" stroke-linecap="round"/>'
      f'<path d="M60 280 Q240 300 330 120 T480 60" stroke="{O}" stroke-width="9" fill="none" stroke-linecap="round"/>'))
A["A-CHUOT-ANH-SANG"] = svg("0 0 600 450", shadow(300, 436, 220, 10),
    g("mouse", mouse(60, 150, 1.5, ear=Y), f'<ellipse cx="190" cy="350" rx="56" ry="38" fill="{N}" fill-opacity="0.5"/>',
      *[f'<circle cx="{x}" cy="{y}" r="8" fill="{Y}"/>' for x, y in ((180, 344), (196, 356), (204, 338))]),
    g("beam", f'<path d="M170 10 L230 10 L206 340 L186 340Z" fill="{N}" fill-opacity="0.55"/>'),
    g("memory", f'<rect x="300" y="40" width="200" height="160" rx="14" fill="{W}"/><rect x="314" y="54" width="172" height="132" rx="6" fill="{Y}"/>'
      f'<circle cx="400" cy="110" r="30" fill="{W}"/><path d="M340 186 Q400 130 470 186Z" fill="{W}"/>'))

# kệ sách không tên (600×300)
books = []
x = 30
for k in range(10):
    w = 44 + (k * 7) % 14
    h = 200 + (k * 23) % 50
    if k == 5:
        books.append(f'<rect x="{x}" y="{270 - h}" width="{w}" height="{h}" rx="5" fill="{W}"/>')
    else:
        col = N if k % 2 else O
        books.append(f'<rect x="{x}" y="{270 - h}" width="{w}" height="{h}" rx="5" fill="{col}"/><rect x="{x + 8}" y="{270 - h + 30}" width="{w - 16}" height="26" rx="4" fill="{W}"/>')
    x += w + 6
A["A-SACH-KHONG-TEN"] = svg("0 0 600 300", g("shelf", f'<rect x="10" y="270" width="580" height="20" rx="6" fill="{W}"/>', *books),
    g("lens", f'<circle cx="210" cy="130" r="56" fill="{W}" fill-opacity="0.25" stroke="{Y}" stroke-width="14"/><path d="M250 172 L300 226" stroke="{Y}" stroke-width="20" stroke-linecap="round"/>'))

# bong bóng từ (400×300)
def words(rows, cross=False):
    out = []
    for r, ws in enumerate(rows):
        x = 40
        for k, w in enumerate(ws):
            col = N if (not cross or k < 1) else O
            out.append(f'<rect x="{x}" y="{44 + r * 46}" width="{w}" height="24" rx="12" fill="{col}"/>')
            if cross and k >= 1:
                out.append(f'<path d="M{x - 4} {40 + r * 46} L{x + w + 4} {72 + r * 46}" stroke="{NV}" stroke-width="6" stroke-linecap="round"/>')
            x += w + 14
    return out


A["A-BONG-TU"] = svg("0 0 400 300", g("bubble", bubble(10, 10, 380, 230)),
    g("words", *words([(80, 60, 110, 70), (50, 120, 90), (100, 70, 60, 60), (70, 140)])))
A["A-BONG-TU-CU"] = svg("0 0 400 300", g("bubble", bubble(10, 10, 380, 230)),
    g("words", *words([(80, 90, 110), (90, 120), (70, 100)], cross=True)))

# đám đông 10 người (700×300)
crowd, babies = [], []
for k in range(10):
    cx, cy = 80 + (k % 5) * 135, 120 + (k // 5) * 130
    yel = k in (1, 3, 5, 8)
    crowd.append(person(cx, cy, 1.4, Y if yel else W))
    if yel:
        babies.append(f'<circle cx="{cx + 40}" cy="{cy - 82}" r="22" fill="{W}"/><circle cx="{cx + 40}" cy="{cy - 82}" r="12" fill="{N}"/><circle cx="{cx + 22}" cy="{cy - 60}" r="6" fill="{W}"/>')
A["A-DAM-DONG"] = svg("0 0 700 300", g("crowd", *crowd), g("babies", *babies))

# ký ức ghép (500×400)
A["A-KY-UC-GHEP"] = svg("0 0 500 400",
    g("cloud", f'<path d="M110 300 Q40 300 50 230 Q10 160 80 130 Q90 50 180 60 Q230 10 300 50 Q380 30 410 100 Q480 120 460 200 Q490 280 400 300Z" fill="{W}" fill-opacity="0.15" stroke="{W}" stroke-width="8"/>'
      f'<circle cx="120" cy="345" r="18" fill="{W}"/><circle cx="90" cy="380" r="10" fill="{W}"/>'),
    g("pieces", f'<g transform="rotate(-6 170 170)"><rect x="100" y="100" width="150" height="130" rx="8" fill="{W}"/><rect x="112" y="112" width="126" height="94" fill="{N}"/>'
      f'<circle cx="175" cy="150" r="24" fill="{W}"/><circle cx="168" cy="146" r="3" fill="{N}" /></g>',
      f'<g transform="rotate(5 340 170)">{bubble(270, 110, 150, 90, O)}</g>',
      f'<path d="M190 240 L270 240 Q270 222 286 222 Q302 222 302 240 L350 240 L350 290 L190 290Z" fill="{N}"/>'),
    g("seams", f'<path d="M250 170 L272 160 M240 236 L262 214 M330 214 L350 240" stroke="{Y}" stroke-width="8" stroke-linecap="round"/>'))

# bình luận, nút
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-LICH": ["page", "flying"], "A-LICH-7": ["page"], "A-KHUNG-KY-UC": ["axis", "blank", "full"], "A-NAO-KHOA": ["brain", "drawer", "glow"],
    "A-NAO-HHM": ["brain", "glow"], "A-TE-BAO-MOI": ["hhm", "new", "sparks"], "A-NAO-LON": ["ring", "brain"], "A-ANH-LA": ["photo", "check"],
    "A-COT-NHO": ["axis", "bars", "pop"], "A-DUONG-THOI-GIAN": ["axis", "mem"], "A-CHUOT-CON": ["mouse"], "A-MACH-CU": ["net", "mem", "new"],
    "A-CHUOT-ANH-SANG": ["mouse", "beam", "memory"], "A-SACH-KHONG-TEN": ["shelf", "lens"], "A-BONG-TU": ["bubble", "words"],
    "A-BONG-TU-CU": ["bubble", "words"], "A-DAM-DONG": ["crowd", "babies"], "A-KY-UC-GHEP": ["cloud", "pieces", "seams"],
    "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
MOTION = {
    "A-LICH": [{"layer": "flying", "recipe": "bob", "amp": 10, "ax": 6, "period_s": 0.8}],
    "A-KHUNG-KY-UC": [{"layer": "blank", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 1.4}],
    "A-NAO-KHOA": [{"layer": "glow", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 1.0}],
    "A-NAO-HHM": [{"layer": "glow", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.0}],
    "A-TE-BAO-MOI": [{"layer": "new", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 0.9},
                     {"layer": "sparks", "recipe": "bob", "amp": 6, "ax": 6, "period_s": 1.2}],
    "A-NAO-LON": [{"layer": "ring", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 1.2}],
    "A-ANH-LA": [{"layer": "check", "recipe": "twinkle", "lo": 0.7, "hi": 1, "period_s": 1.2}],
    "A-COT-NHO": [{"layer": "pop", "recipe": "twinkle", "lo": 0.1, "hi": 1, "period_s": 0.9}],
    "A-DUONG-THOI-GIAN": [{"layer": "mem", "recipe": "bob", "amp": 6, "ax": 0, "period_s": 1.8}],
    "A-MACH-CU": [{"layer": "mem", "recipe": "twinkle", "lo": 0.15, "hi": 1, "period_s": 1.4},
                  {"layer": "new", "recipe": "bob", "amp": 4, "ax": 4, "period_s": 1.4}],
    "A-CHUOT-ANH-SANG": [{"layer": "beam", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 0.8},
                         {"layer": "memory", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.0}],
    "A-SACH-KHONG-TEN": [{"layer": "lens", "recipe": "bob", "amp": 4, "ax": 60, "period_s": 2.4}],
    "A-DAM-DONG": [{"layer": "babies", "recipe": "bob", "amp": 5, "ax": 0, "period_s": 1.4}],
    "A-KY-UC-GHEP": [{"layer": "pieces", "recipe": "bob", "amp": 4, "ax": 2, "period_s": 1.6},
                     {"layer": "seams", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 1.0}],
    "A-BINH-LUAN": [{"layer": "heart", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.0}],
}

A.update(canh.S)
LAYERS.update(canh.LAYERS)
MOTION.update(canh.MOTION)

if __name__ == "__main__":
    import re as _re
    import yaml
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    sb = yaml.safe_load((Path(__file__).resolve().parents[2] / "02_design" / "storyboard.yaml").read_text(encoding="utf-8"))
    used = {a["id"] for a in sb["assets"]}
    for f in out.glob("*.svg"):
        if f.stem not in used:
            f.unlink()
    A = {k: v for k, v in A.items() if k in used}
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
    if man_f.is_file() and out == OUT:
        man = yaml.safe_load(man_f.read_text(encoding="utf-8"))
        for a in man["assets"]:
            if a["id"] in LAYERS:
                a["layers"] = LAYERS[a["id"]]
            if a["id"] in MOTION:
                a["motion"] = MOTION[a["id"]]
        man_f.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    missing = used - set(A) - {a["id"] for a in sb["assets"] if a["kind"] == "mascot"}
    print(f"Đã vẽ {len(A)} hình vào {out}" + (f" — THIẾU: {sorted(missing)}" if missing else ""))
