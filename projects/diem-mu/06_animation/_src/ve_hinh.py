#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Mắt bạn có một lỗ thủng, và não đang giấu nó đi' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene, có người): canh.py.
Lớp phủ cảnh dùng chung toạ độ 540×960 của canh.py; lớp phủ sơ đồ dùng chung viewBox 600×700 của sơ đồ nền.
Sơ đồ minh hoạ, không đúng tỉ lệ giải phẫu.
Chạy: python3 projects/diem-mu/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import math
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
VB, BV = "0 0 540 960", "0 0 600 700"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
A = {}


def pol(cx, cy, r, deg):
    return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))


def star4(x, y, r, col):
    return f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r}Z" fill="{col}"/>'


def bubble(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


def brush(x, y, ang, s=1.0):
    """Cây cọ: đầu lông tại (x, y), cán chéo lên theo góc ang."""
    return (f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
            f'<path d="M0 0 Q-14 -10 -10 -34 L10 -34 Q14 -10 0 0Z" fill="{W}"/>'
            f'<rect x="-12" y="-58" width="24" height="26" rx="4" fill="{Y}"/>'
            f'<rect x="-8" y="-170" width="16" height="114" rx="8" fill="{D}"/></g>')


# ---------- lớp phủ cảnh ----------
ex, ey = canh.EYE_R
mx, my, mr = 410, 330, 92
lx, ly = pol(ex, ey, 26, -40)
A["A-KINH-LUP"] = svg(VB,
    f'<circle cx="{ex:.1f}" cy="{ey:.1f}" r="24" fill="none" stroke="{Y}" stroke-width="7"/>',
    f'<path d="M{lx:.1f} {ly:.1f} L{mx - mr * 0.7:.1f} {my + mr * 0.7:.1f}" stroke="{Y}" stroke-width="6" stroke-dasharray="10 8"{RC}/>',
    f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="{O}"/>',
    "".join(f'<path d="M{mx - 22} {my} Q{pol(mx - 22, my, 50, a)[0]:.1f} {pol(mx - 22, my, 30, a)[1]:.1f} {pol(mx - 22, my, 96, a)[0]:.1f} {pol(mx - 22, my, 80, a)[1]:.1f}" stroke="{D}" stroke-width="5" fill="none"{RC}/>' for a in (-70, -25, 20, 65, 150, 210)),
    g("disc", f'<circle cx="{mx - 22}" cy="{my}" r="24" fill="{W}"/><circle cx="{mx - 22}" cy="{my}" r="34" fill="none" stroke="{W}" stroke-width="5" stroke-dasharray="6 6"/>'),
    f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="none" stroke="{Y}" stroke-width="12"/>')
sx_, sy_, sr_ = canh.POV_SPOT
A["A-MANG-TOI"] = svg(VB, g("patch", f'<circle cx="{sx_}" cy="{sy_}" r="{sr_}" fill="{NV}"/>'),
                      g("ring", f'<circle cx="{sx_}" cy="{sy_}" r="{sr_ + 8}" fill="none" stroke="{Y}" stroke-width="7" stroke-dasharray="14 10"/>'))
A["A-CO-TO"] = svg(VB, g("brush", brush(sx_ + 10, sy_ + 20, 40, 1.15)),
                   g("spark", "".join(star4(x, y, r, c) for x, y, r, c in ((sx_ - 60, sy_ - 50, 16, W), (sx_ + 70, sy_ - 70, 12, Y), (sx_ - 40, sy_ + 70, 12, Y), (sx_ + 80, sy_ + 50, 16, W), (sx_ - 80, sy_ + 10, 10, O)))))
A["A-KHUNG-TRANH"] = svg(VB,
    g("frame", f'<rect x="14" y="196" width="512" height="560" rx="8" fill="none" stroke="{Y}" stroke-width="26"/>'
               f'<rect x="32" y="214" width="476" height="524" rx="4" fill="none" stroke="{D}" stroke-width="6"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{Y}"/>' for x in (14, 526) for y in (196, 756))),
    g("brush", brush(440, 640, 35, 1.0)),
    g("spark", "".join(star4(x, y, r, c) for x, y, r, c in ((400, 600, 16, W), (470, 560, 12, Y), (380, 680, 12, W), (90, 260, 14, W), (480, 260, 12, Y), (70, 680, 12, Y)))))
A["A-CHIN-TRANG"] = svg(VB,
    f'<ellipse cx="300" cy="400" rx="140" ry="112" fill="{W}" fill-opacity="0.06" stroke="{Y}" stroke-width="7" stroke-dasharray="16 12"/>',
    g("moons", "".join(f'<circle cx="{238 + c * 62}" cy="{338 + r * 62}" r="27" fill="{W}"/><circle cx="{230 + c * 62}" cy="{332 + r * 62}" r="6" fill="{Y}" fill-opacity="0.5"/>' for r in range(3) for c in range(3))))
pl, pr, prad = canh.PAPER_L, canh.PAPER_R, canh.PAPER_RAD
paper = lambda x, y: f'<circle cx="{x + 4}" cy="{y + 5}" r="{prad}" fill="{D}" fill-opacity="0.25"/><circle cx="{x}" cy="{y}" r="{prad}" fill="{W}"/><circle cx="{x}" cy="{y - prad + 8}" r="5" fill="{D}"/>'
A["A-GIAY-TRAI"] = svg(VB, paper(*pl))
A["A-GIAY-PHAI"] = svg(VB, paper(*pr))

# ---------- mặt cắt mắt ----------
EC, ER = (320, 330), 200
cornea = f"M150 220 Q70 330 150 440"
A["A-MAT-CAT"] = svg(BV,
    f'<circle cx="{EC[0]}" cy="{EC[1]}" r="{ER}" fill="{W}" fill-opacity="0.08" stroke="{W}" stroke-width="8"/>',
    f'<path d="{cornea}" stroke="{W}" stroke-width="8" fill="{W}" fill-opacity="0.12"{RC}/>',
    f'<ellipse cx="170" cy="330" rx="24" ry="72" fill="{W}" fill-opacity="0.5"/>',
    f'<path d="M500 410 Q560 420 600 440 L600 490 Q550 470 494 450Z" fill="{W}"/>',
    g("retina", f'<path d="M{pol(*EC, ER - 12, -75)[0]:.1f} {pol(*EC, ER - 12, -75)[1]:.1f} A{ER - 12} {ER - 12} 0 0 1 {pol(*EC, ER - 12, 75)[0]:.1f} {pol(*EC, ER - 12, 75)[1]:.1f}" stroke="{O}" stroke-width="20" fill="none"{RC}/>'),
    "".join(f'<path d="M0 {y} L170 {y + (330 - y) * 0.15:.0f} L508 {330 + (y - 330) * -0.1:.0f}" stroke="{Y}" stroke-width="5" stroke-opacity="0.55" fill="none"{RC}/>' for y in (260, 330, 400)),
    g("rays", "".join(flow(f"M0 {y} L170 {y + (330 - y) * 0.15:.0f} L508 {330 + (y - 330) * -0.1:.0f}") for y in (260, 330, 400))))

# ---------- võng mạc phóng to ----------
RODS = [130 + k * 52 for k in range(9)]
nerve = "".join(f'<path d="M{170 + k * 30} 90 C{150 + k * 30} 250 {200 + k * 30} 400 {170 + k * 30} 600" stroke="{W}" stroke-width="7" fill="none"{RC}/>' for k in range(5))
A["A-VONG-MAC-ZOOM"] = svg(BV,
    g("nerve", nerve, "".join(f'<circle cx="{180 + (k % 3) * 40}" cy="{150 + k * 70}" r="16" fill="{W}"/>' for k in range(7))),
    "".join(f'<path d="M{300} {y + 13} L370 {y + 13}" stroke="{W}" stroke-width="4" stroke-opacity="0.6"{RC}/>' for y in RODS),
    g("rods", "".join(f'<rect x="370" y="{y}" width="160" height="26" rx="13" fill="{O}"/>' for y in RODS)),
    "".join(f'<path d="M20 {y} L360 {y}" stroke="{Y}" stroke-width="6" stroke-opacity="0.45"{RC}/><path d="M340 {y - 16} L366 {y} L340 {y + 16}" stroke="{Y}" stroke-width="6" fill="none"{RC}/>' for y in (195, 351, 507)),
    g("light", "".join(flow(f"M20 {y} L360 {y}") for y in (195, 351, 507))))

# ---------- bó dây chui ra ----------
DX, DY = 430, 330          # chỗ dây chui ra (đĩa thị)
cells = ""
for k in range(-9, 10):
    yy = DY + k * 30
    if abs(yy - DY) < 50:
        continue
    xx = DX + (k * 30) ** 2 / 900
    cells += f'<rect x="{xx + 8:.1f}" y="{yy - 9}" width="54" height="18" rx="9" fill="{O}"/>'
FIB = [f"M{DX - 20 + (k * 50) ** 2 / 1400:.1f} {DY + k * 50} Q{DX - 30} {DY + k * 25} {DX} {DY} L{600} {DY + 40}" for k in (-5, -3, -1, 1, 3, 5)]
A["A-BO-DAY"] = svg(BV,
    f'<path d="M{DX - 340} 20 Q{DX - 470} 330 {DX - 340} 640" stroke="{W}" stroke-width="5" stroke-opacity="0.3" fill="none" stroke-dasharray="10 12"/>',
    g("cells", cells),
    "".join(f'<path d="{p}" stroke="{W}" stroke-width="6" stroke-opacity="0.75" fill="none"{RC}/>' for p in FIB),
    g("bundle", f'<path d="M{DX} {DY - 22} L600 {DY + 14} L600 {DY + 66} L{DX} {DY + 22}Z" fill="{W}"/>'),
    g("fibers", "".join(flow(p) for p in FIB)))
A["A-DIA-THI"] = svg(BV, g("ring", f'<circle cx="{DX + 6}" cy="{DY}" r="62" fill="{Y}" fill-opacity="0.12" stroke="{Y}" stroke-width="9" stroke-dasharray="16 10"/>'))

# ---------- máy ảnh ----------
SXL = 430
WIRES = [f"M{SXL - 30} {y} Q{SXL - 40} {(y + 370) / 2:.0f} {SXL + 8} 370 L600 400" for y in (240, 300, 440, 500)]
A["A-MAY-ANH"] = svg(BV,
    f'<rect x="70" y="190" width="460" height="360" rx="40" fill="{N}" fill-opacity="0.25" stroke="{W}" stroke-width="8"/>',
    f'<rect x="20" y="270" width="70" height="200" rx="16" fill="{W}"/><rect x="40" y="250" width="30" height="240" rx="10" fill="{W}" fill-opacity="0.6"/>',
    g("sensor", "".join(f'<rect x="{SXL}" y="{y}" width="40" height="34" rx="4" fill="{N}" stroke="{W}" stroke-width="3"/>' for y in range(220, 520, 38) if abs(y + 17 - 370) > 22)),
    "".join(f'<path d="{p}" stroke="{O}" stroke-width="9" fill="none"{RC}/>' for p in WIRES),
    "".join(f'<path d="M90 {y} L{SXL - 4} {370 + (y - 370) * 0.8:.0f}" stroke="{Y}" stroke-width="5" stroke-opacity="0.5"{RC}/>' for y in (300, 370, 440)),
    g("wires", "".join(flow(p) for p in WIRES)),
    g("rays", "".join(flow(f"M90 {y} L{SXL - 4} {370 + (y - 370) * 0.8:.0f}") for y in (300, 370, 440))))

# ---------- hai mắt che cho nhau ----------
LE, RE_ = (230, 600), (370, 600)
SPL, SPR = (126, 214), (474, 214)


def fan(c, a0, a1, r=470):
    p0, p1 = pol(*c, r, a0), pol(*c, r, a1)
    return f'<path d="M{c[0]} {c[1]} L{p0[0]:.1f} {p0[1]:.1f} A{r} {r} 0 0 1 {p1[0]:.1f} {p1[1]:.1f}Z" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="4" stroke-opacity="0.5"/>'


A["A-HAI-MAT"] = svg(BV, fan(LE, -160, -20), fan(RE_, -160, -20),
    "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="36" fill="{W}"/><circle cx="{c[0]}" cy="{c[1] - 14}" r="14" fill="{Y}"/>' for c in (LE, RE_)),
    g("spots", "".join(f'<ellipse cx="{x}" cy="{y}" rx="26" ry="34" fill="{O}"/>' for x, y in (SPL, SPR))))
A["A-PHU-CHE"] = svg(BV,
    g("beams", "".join(f'<path d="M{c[0]} {c[1] - 30} L{s[0] - 52} {s[1] + 10} L{s[0] + 52} {s[1] - 10}Z" fill="{Y}" fill-opacity="0.5"/>' for c, s in ((RE_, SPL), (LE, SPR)))),
    g("checks", "".join(f'<circle cx="{s[0] + dx}" cy="{s[1] - 56}" r="24" fill="{Y}"/><path d="M{s[0] + dx - 11} {s[1] - 56} L{s[0] + dx - 2} {s[1] - 46} L{s[0] + dx + 12} {s[1] - 66}" stroke="{W}" stroke-width="6" fill="none"{RC}/>' for s, dx in ((SPL, 40), (SPR, -40)))))

# ---------- đường thẳng qua điểm mù ----------
A["A-DUONG-THANG"] = svg(BV,
    f'<path d="M210 130 Q300 60 390 130 Q300 200 210 130Z" fill="{W}"/><circle cx="300" cy="130" r="28" fill="{Y}"/><circle cx="300" cy="130" r="12" fill="{NV}"/>',
    g("oval", f'<ellipse cx="300" cy="400" rx="100" ry="130" fill="{O}" fill-opacity="0.25" stroke="{O}" stroke-width="9" stroke-dasharray="14 10"/>'),
    f'<path d="M40 400 L200 400 M400 400 L560 400" stroke="{W}" stroke-width="22"{RC}/>',
    g("fill", f'<path d="M200 400 L400 400" stroke="{Y}" stroke-width="22"{RC}/>'),
    g("spark", star4(300, 330, 18, Y) + star4(360, 470, 14, W) + star4(240, 470, 12, W)))

# ---------- màn thử ----------
A["A-THE-THU"] = svg("0 0 600 415", f'<rect x="0" y="0" width="600" height="415" rx="30" fill="{W}"/>',
    g("aim", f'<circle cx="51" cy="186" r="46" fill="{NV}" fill-opacity="0.22"/><circle cx="51" cy="186" r="42" fill="none" stroke="{NV}" stroke-width="9" stroke-dasharray="12 9"/>'))   # vòng nhắc nhìn dấu cộng (tâm dấu cộng 13 %, 40,45 %); xa chấm tròn
A["A-DAU-CONG"] = svg("0 0 100 100", f'<path d="M50 10 L50 90 M10 50 L90 50" stroke="{NV}" stroke-width="16"/>')
A["A-CHAM-TRON"] = svg("0 0 100 100", f'<circle cx="50" cy="50" r="38" fill="{NV}"/>')
A["A-GOI-Y"] = svg("0 0 440 270",
    f'<path d="M150 30 C80 20 40 70 44 130 C46 170 60 200 90 230 L150 250 L150 210 Q172 206 168 186 L178 180 L170 168 L176 160 L166 150 L186 130 L162 112 C168 60 160 40 150 30Z" fill="{W}"/>',
    f'<path d="M126 100 Q140 110 154 100" stroke="{NV}" stroke-width="7" fill="none"{RC}/>',
    g("arrow", f'<path d="M206 135 L290 135 M222 118 L206 135 L222 152 M274 118 L290 135 L274 152" stroke="{Y}" stroke-width="12" fill="none"{RC}/>'),
    g("phone", f'<rect x="320" y="60" width="80" height="150" rx="14" fill="{W}"/><rect x="330" y="76" width="60" height="112" rx="6" fill="{NV}"/>'
               f'<path d="M352 132 L368 132 M360 124 L360 140" stroke="{W}" stroke-width="5"/>'))
A["A-CO-TO-NHO"] = svg("0 0 180 240", g("brush", brush(100, 140, 35, 0.9)),
    g("spark", star4(40, 120, 14, Y) + star4(150, 190, 12, Y) + star4(60, 200, 10, W)))

# ---------- mắt bạch tuộc ----------
octo_icon = lambda x, y: (f'<ellipse cx="{x}" cy="{y}" rx="22" ry="18" fill="{O}"/>' + "".join(f'<path d="M{x + dx} {y + 12} q{dx * 0.4} 14 {dx * 0.9} 12" stroke="{O}" stroke-width="5" fill="none"{RC}/>' for dx in (-14, -5, 5, 14)))
eye_icon = lambda x, y: f'<path d="M{x - 26} {y} Q{x} {y - 20} {x + 26} {y} Q{x} {y + 20} {x - 26} {y}Z" fill="none" stroke="{N}" stroke-width="5"/><circle cx="{x}" cy="{y}" r="8" fill="{N}"/>'
rods_row = lambda x0, gap: "".join(f'<rect x="{x0 + k * 22}" y="150" width="14" height="60" rx="7" fill="{O}"/>' for k in range(7) if not (gap and k == 3))
A["A-MAT-BACH-TUOC"] = svg("0 0 400 300",
    f'<rect x="0" y="0" width="400" height="300" rx="24" fill="{W}"/><path d="M200 24 L200 276" stroke="{N}" stroke-width="4" stroke-dasharray="8 8"/>',
    eye_icon(100, 60), octo_icon(300, 56),
    rods_row(26, True), "".join(f'<path d="M{30 + k * 22} 132 Q{60 + k * 10} 120 100 140 L100 260" stroke="{N}" stroke-width="5" fill="none"{RC}/>' for k in range(0, 7, 2)),
    rods_row(226, False), "".join(f'<path d="M{233 + k * 22} 212 Q{250 + k * 10} 246 300 262" stroke="{N}" stroke-width="5" fill="none"{RC}/>' for k in range(0, 7, 2)),
    g("check", f'<circle cx="366" cy="44" r="24" fill="{G}"/><path d="M354 44 L363 54 L378 34" stroke="{W}" stroke-width="6" fill="none"{RC}/>'))

# ---------- bình luận, nút ----------
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-KINH-LUP": ["disc"], "A-MANG-TOI": ["patch", "ring"], "A-CO-TO": ["brush", "spark"], "A-KHUNG-TRANH": ["frame", "brush", "spark"],
    "A-CHIN-TRANG": ["moons"], "A-MAT-CAT": ["retina", "rays"], "A-VONG-MAC-ZOOM": ["nerve", "rods", "light"],
    "A-BO-DAY": ["cells", "bundle", "fibers"], "A-DIA-THI": ["ring"], "A-MAY-ANH": ["sensor", "wires", "rays"],
    "A-HAI-MAT": ["spots"], "A-PHU-CHE": ["beams", "checks"], "A-DUONG-THANG": ["oval", "fill", "spark"],
    "A-GOI-Y": ["arrow", "phone"], "A-THE-THU": ["aim"], "A-CO-TO-NHO": ["brush", "spark"], "A-MAT-BACH-TUOC": ["check"],
    "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
TW = lambda layer, lo=0.3, p=0.8: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
MOTION = {
    "A-KINH-LUP": [TW("disc", 0.2, 0.6)],
    "A-MANG-TOI": [TW("ring", 0.3, 0.6)],
    "A-CO-TO": [{"layer": "brush", "recipe": "bob", "amp": 14, "ax": 26, "period_s": 0.6}, TW("spark", 0.1, 0.5)],
    "A-KHUNG-TRANH": [{"layer": "brush", "recipe": "bob", "amp": 14, "ax": 24, "period_s": 0.6}, TW("spark", 0.1, 0.5), TW("frame", 0.6, 1.2)],
    "A-CHIN-TRANG": [TW("moons", 0.4, 0.8)],
    "A-MAT-CAT": [TW("retina", 0.3, 0.7), DOT("rays", Y, 10, 46)],
    "A-VONG-MAC-ZOOM": [DOT("light", Y, 12, 50), TW("rods", 0.4, 0.6), {"layer": "nerve", "recipe": "bob", "amp": 4, "ax": 4, "period_s": 1.2}],
    "A-BO-DAY": [DOT("fibers", W, 9, 36, 0.7), TW("bundle", 0.45, 0.7)],
    "A-DIA-THI": [TW("ring", 0.2, 0.5)],
    "A-MAY-ANH": [DOT("wires", Y, 9, 40), DOT("rays", W, 8, 46), TW("sensor", 0.5, 0.8)],
    "A-HAI-MAT": [TW("spots", 0.0, 0.6)],
    "A-PHU-CHE": [TW("beams", 0.0, 0.6), {"layer": "checks", "recipe": "bob", "amp": 18, "ax": 0, "period_s": 0.8}],
    "A-DUONG-THANG": [TW("fill", 0.0, 0.7), TW("spark", 0.0, 0.5), TW("oval", 0.2, 0.6)],
    "A-THE-THU": [{"layer": "aim", "recipe": "rotate", "center": [51, 186], "period_s": 3.0}, TW("aim", 0.0, 0.6)],
    "A-GOI-Y": [{"layer": "phone", "recipe": "bob", "amp": 0, "ax": 70, "period_s": 1.6}, TW("arrow", 0.3, 0.8)],
    "A-CO-TO-NHO": [{"layer": "brush", "recipe": "bob", "amp": 6, "ax": 14, "period_s": 0.6}, TW("spark", 0.1, 0.5)],
    "A-MAT-BACH-TUOC": [{"layer": "check", "recipe": "bob", "amp": 8, "ax": 0, "period_s": 1.0}],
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
