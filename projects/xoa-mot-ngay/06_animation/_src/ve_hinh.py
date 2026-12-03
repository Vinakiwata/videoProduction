#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Có nước từng xóa mất 1 ngày khỏi lịch' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene, có người): canh.py.
Lớp phủ cảnh dùng chung toạ độ 540×960 của canh.py; lớp phủ bản đồ dùng chung viewBox 600×700 của A-BAN-DO (Samoa ở (400, 380)).
Bản đồ giản lược, chỉ hình khối đất liền, không ranh giới, không đúng tỉ lệ.
Chạy: python3 projects/xoa-mot-ngay/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


# ---------- lớp phủ phòng ngủ ----------
hx, hy = canh.HEAD_C
cx_, cy_, cw_, ch_ = canh.CAL
A["A-ZZZ"] = svg(VB, g("z", "".join(f'<text x="{hx + 60 + k * 34}" y="{hy - 40 - k * 46}" font-family="{FONT}" font-size="{40 + k * 12}" font-weight="800" fill="{W}">Z</text>' for k in range(3))))
A["A-LICH-GACH"] = svg(VB,
    g("page", f'<rect x="{cx_ - 20}" y="{cy_ - 20}" width="{cw_ + 40}" height="{ch_ + 40}" rx="12" fill="{W}"/><rect x="{cx_ - 20}" y="{cy_ - 20}" width="{cw_ + 40}" height="44" rx="12" fill="{O}"/>'
              f'<path d="M{cx_ + 4} {cy_ + 50} L{cx_ + cw_ - 4} {cy_ + ch_ + 4} M{cx_ + cw_ - 4} {cy_ + 50} L{cx_ + 4} {cy_ + ch_ + 4}" stroke="{O}" stroke-width="18"{RC}/>'),
    g("fly", f'<g transform="rotate(-20 150 300)"><rect x="110" y="270" width="70" height="80" rx="6" fill="{W}"/><rect x="110" y="270" width="70" height="20" rx="6" fill="{O}"/></g>'
             f'<path d="M190 330 q30 -10 60 0 M180 360 q30 -10 60 0" stroke="{Y}" stroke-width="6" fill="none"{RC}/>'))
A["A-BUT-VIET"] = svg(VB,
    g("pen", f'<g transform="translate({cx_ + 60} {cy_ + 110}) rotate(35)"><path d="M0 0 L-12 -30 L12 -30Z" fill="{D}"/><rect x="-12" y="-170" width="24" height="140" rx="10" fill="{Y}"/><rect x="-12" y="-60" width="24" height="16" fill="{O}"/></g>'),
    f'<path d="M{cx_ + 16} {cy_ + 80} q20 -16 40 0 t40 0" stroke="{O}" stroke-width="7" fill="none"{RC}/>',
    g("spark", star4(cx_ - 30, cy_ + 20, 16, W) + star4(cx_ + cw_ + 20, cy_ + 60, 14, Y) + star4(cx_ + 10, cy_ + ch_ + 30, 12, Y)))

def burst(x, y, r, col, n=12):
    return "".join(f'<path d="M{pol(x, y, r * 0.3, a)[0]:.1f} {pol(x, y, r * 0.3, a)[1]:.1f} L{pol(x, y, r, a)[0]:.1f} {pol(x, y, r, a)[1]:.1f}" stroke="{col}" stroke-width="6"{RC}/>' for a in range(0, 360, 360 // n)) + f'<circle cx="{x}" cy="{y}" r="7" fill="{col}"/>'


A["A-PHAO-HOA"] = svg(VB,
    g("b1", burst(100, 270, 70, Y) + burst(420, 250, 60, W) + burst(250, 560, 40, O)),
    g("b2", burst(160, 450, 56, O, 10) + burst(430, 440, 70, Y) + burst(310, 250, 36, W, 10)))

# ---------- bản đồ Thái Bình Dương ----------
SAM = (400, 380)
ASIA = "M0 0 L250 0 Q230 60 200 110 Q160 150 170 200 Q120 230 60 220 Q20 230 0 260Z"
PHIL = [(180, 235, 10, 22, -20), (196, 268, 12, 18, 10), (176, 280, 7, 12, 0)]
AUS = "M40 450 Q120 410 200 440 Q250 470 255 540 Q240 610 170 610 Q120 590 80 600 Q30 580 40 520Z"
NZ = ["M318 570 Q340 560 346 590 L330 615 Q318 600 318 570Z", "M312 620 Q326 616 322 640 L296 668 Q290 650 312 620Z"]
AME = "M600 20 L530 30 Q500 80 520 140 Q540 200 520 250 Q540 300 580 330 L600 330Z"
land = lambda op=0.22: (f'<path d="{ASIA}" fill="{W}" fill-opacity="{op}"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" transform="rotate({r} {x} {y})" fill="{W}" fill-opacity="{op}"/>' for x, y, rx, ry, r in PHIL)
                        + f'<path d="{AUS}" fill="{W}" fill-opacity="{op}"/>' + "".join(f'<path d="{p}" fill="{W}" fill-opacity="{op}"/>' for p in NZ) + f'<path d="{AME}" fill="{W}" fill-opacity="{op}"/>')
A["A-BAN-DO"] = svg(BV,
    "".join(f'<path d="M0 {y} L600 {y}" stroke="{N}" stroke-width="2" stroke-opacity="0.5"/>' for y in range(70, 700, 90)),
    "".join(f'<path d="M{x} 0 L{x} 700" stroke="{N}" stroke-width="2" stroke-opacity="0.5"/>' for x in range(60, 600, 90)),
    land(),
    "".join(f'<circle cx="{x}" cy="{y}" r="4.5" fill="{W}"/>' for x, y in ((388, 322), (395, 314), (403, 322))),
    f'<circle cx="432" cy="388" r="6" fill="{W}"/>',
    g("samoa", f'<circle cx="{SAM[0]}" cy="{SAM[1]}" r="22" fill="{Y}" fill-opacity="0.35"/><circle cx="{SAM[0]}" cy="{SAM[1]}" r="12" fill="{Y}"/>'))
OLD = "M360 0 L362 250 Q350 300 346 340 Q340 380 350 430 L372 520 L380 700"
NEW = "M360 0 L362 230 Q420 260 424 320 L422 400 Q416 440 380 480 L372 520 L380 700"
A["A-DUONG-CU"] = svg(BV, g("line", f'<path d="{OLD}" stroke="{Y}" stroke-width="7" stroke-dasharray="16 12" fill="none"{RC}/>'), g("dots", flow(OLD)))
A["A-MUI-TEN-TAY"] = svg(BV,
    g("arrow", f'<path d="M500 160 L290 160 M330 124 L290 160 L330 196" stroke="{O}" stroke-width="18" fill="none"{RC}/>'),
    g("plus", f'<circle cx="240" cy="160" r="34" fill="{Y}"/><path d="M240 142 L240 178 M222 160 L258 160" stroke="{W}" stroke-width="9"{RC}/>'))
A["A-SAMOA-DONG"] = svg(BV,
    g("band", f'<path d="M{SAM[0] + 14} {SAM[1] - 10} Q470 260 540 200" stroke="{W}" stroke-width="26" stroke-opacity="0.35" fill="none"{RC}/>'),
    g("ring", f'<circle cx="{SAM[0]}" cy="{SAM[1]}" r="34" fill="none" stroke="{Y}" stroke-width="7"/>'))
A["A-UC-NZ"] = svg(BV, g("land", f'<path d="{AUS}" fill="{O}" fill-opacity="0.55"/>' + "".join(f'<path d="{p}" fill="{O}" fill-opacity="0.7"/>' for p in NZ)),
    g("arrow", f'<path d="M388 396 L346 548 M372 404 L388 396 L398 412 M352 530 L346 548 L332 538" stroke="{W}" stroke-width="7" fill="none"{RC}/>'))
A["A-DUONG-MOI"] = svg(BV, f'<path d="{NEW}" stroke="{Y}" stroke-width="8" fill="none"{RC}/>', g("dots", flow(NEW)),
    g("ring", f'<circle cx="{SAM[0]}" cy="{SAM[1]}" r="34" fill="none" stroke="{Y}" stroke-width="7"/>'),
    f'<path d="M{SAM[0] + 52} {SAM[1] + 40} L{SAM[0] - 20} {SAM[1] + 40} M{SAM[0] - 2} {SAM[1] + 26} L{SAM[0] - 20} {SAM[1] + 40} L{SAM[0] - 2} {SAM[1] + 54}" stroke="{W}" stroke-width="6" fill="none"{RC}/>')
A["A-TOKELAU"] = svg(BV, g("ring", f'<circle cx="395" cy="318" r="28" fill="none" stroke="{O}" stroke-width="7"/><circle cx="{SAM[0]}" cy="{SAM[1]}" r="30" fill="none" stroke="{O}" stroke-width="5" stroke-dasharray="10 8"/>'),
    f'<path d="M440 300 L380 300 M394 288 L380 300 L394 312" stroke="{W}" stroke-width="5" fill="none"{RC}/>')
A["A-PHILIPPINES"] = svg(BV, g("ring", f'<circle cx="186" cy="258" r="44" fill="none" stroke="{O}" stroke-width="8"/>'),
    g("cal", f'<rect x="250" y="170" width="70" height="80" rx="8" fill="{W}"/><rect x="250" y="170" width="70" height="20" rx="8" fill="{O}"/>'
             f'<path d="M262 202 L308 240 M308 202 L262 240" stroke="{O}" stroke-width="8"{RC}/>'))

# ---------- ba ô lịch 29 · 30 · 31 ----------
def tile(x, solid=True):
    if solid:
        return f'<rect x="{x}" y="250" width="160" height="240" rx="16" fill="{W}"/><rect x="{x}" y="250" width="160" height="50" rx="16" fill="{O}"/><rect x="{x}" y="284" width="160" height="16" fill="{O}"/>'
    return f'<rect x="{x}" y="250" width="160" height="240" rx="16" fill="none" stroke="{O}" stroke-width="7" stroke-dasharray="16 12"/>'


A["A-BA-O"] = svg(BV, tile(30), tile(410), tile(220, False),
    g("cross", f'<path d="M250 320 L350 460 M350 320 L250 460" stroke="{O}" stroke-width="16"{RC}/>'),
    g("jump", f'<path d="M110 236 Q300 60 490 236" stroke="{Y}" stroke-width="10" fill="none"{RC}/><path d="M462 214 L490 236 L456 246" stroke="{Y}" stroke-width="10" fill="none"{RC}/>'))

# ---------- lịch tuần lệch nhau ----------
def strip(x0, y, mark=None):
    out = ""
    for k in range(7):
        x = x0 + k * 72
        work = 1 <= k <= 5
        out += f'<rect x="{x}" y="{y}" width="64" height="80" rx="10" fill="{Y if work else "none"}" stroke="{W}" stroke-width="{0 if work else 5}"/>'
    return out


NZX, SAX = 20, 92
A["A-LICH-TUAN"] = svg(BV, strip(NZX, 190), strip(SAX, 400),
    "".join(f'<path d="M{NZX + k * 72 + 32} 278 L{NZX + k * 72 + 32} 392" stroke="{W}" stroke-width="4" stroke-dasharray="8 8"/>' for k in range(2, 6)),
    g("miss", "".join(f'<path d="M{x + 10} {y + 12} L{x + 54} {y + 68} M{x + 54} {y + 12} L{x + 10} {y + 68}" stroke="{O}" stroke-width="12"{RC}/>' for x, y in ((NZX + 72, 190), (SAX + 5 * 72, 400)))),
    g("shared", f'<rect x="{NZX + 2 * 72 - 8}" y="176" width="{4 * 72 + 8}" height="318" rx="16" fill="none" stroke="{W}" stroke-width="5" stroke-opacity="0.6"/>'))

# ---------- đồng hồ ----------
CC = (300, 300)
A["A-DONG-HO"] = svg(BV,
    f'<circle cx="{CC[0]}" cy="{CC[1]}" r="220" fill="{W}" stroke="{Y}" stroke-width="22"/>',
    "".join(f'<path d="M{pol(*CC, 180, a)[0]:.1f} {pol(*CC, 180, a)[1]:.1f} L{pol(*CC, 200 if a % 90 else 210, a)[0]:.1f} {pol(*CC, 200 if a % 90 else 210, a)[1]:.1f}" stroke="{NV}" stroke-width="{12 if a % 90 == 0 else 6}"{RC}/>' for a in range(0, 360, 30)),
    g("hour", f'<path d="M{CC[0]} {CC[1]} L{CC[0]} {CC[1] - 100}" stroke="{NV}" stroke-width="18"{RC}/>'),
    g("minute", f'<path d="M{CC[0]} {CC[1]} L{CC[0] + 140} {CC[1]}" stroke="{NV}" stroke-width="11"{RC}/>'),
    g("sec", f'<path d="M{CC[0]} {CC[1] + 30} L{CC[0]} {CC[1] - 170}" stroke="{O}" stroke-width="6"{RC}/>'),
    f'<circle cx="{CC[0]}" cy="{CC[1]}" r="14" fill="{O}"/>')

# ---------- tờ lịch cũ ----------
A["A-TO-LICH-CU"] = svg(BV,
    g("page", f'<g transform="rotate(-10 300 330)"><path d="M150 140 L450 140 L450 500 Q400 470 380 520 L150 520Z" fill="{Y}" fill-opacity="0.85"/>'
              f'<path d="M450 500 Q400 470 380 520 Q420 500 450 500Z" fill="{W}"/><rect x="150" y="140" width="300" height="60" fill="{D}" fill-opacity="0.6"/>'
              + "".join(f'<path d="M180 {250 + k * 50} L{420 if k < 4 else 360} {250 + k * 50}" stroke="{D}" stroke-width="6" stroke-opacity="0.5"{RC}/>' for k in range(5)) + '</g>'),
    g("wind", "".join(f'<path d="M{x} {y} q40 -20 80 0 t80 0" stroke="{W}" stroke-width="7" fill="none" stroke-opacity="0.8"{RC}/>' for x, y in ((40, 580), (300, 610), (120, 650)))))

# ---------- hai tờ 4/7 ----------
pg = lambda x: f'<rect x="{x}" y="220" width="240" height="320" rx="18" fill="{W}"/><rect x="{x}" y="220" width="240" height="60" rx="18" fill="{O}"/><rect x="{x}" y="262" width="240" height="18" fill="{O}"/>'
A["A-HAI-TO-47"] = svg(BV, g("left", pg(30)), g("right", pg(330)),
    g("eq", f'<path d="M282 360 L318 360 M282 392 L318 392" stroke="{Y}" stroke-width="10"{RC}/>'),
    g("spark", star4(60, 190, 20, Y) + star4(560, 200, 16, Y) + star4(300, 590, 22, W)))

# ---------- cán cân ----------
A["A-CAN"] = svg(BV,
    f'<path d="M300 220 L300 560 M220 580 L380 580" stroke="{Y}" stroke-width="16"{RC}/>',
    g("beam", f'<path d="M110 240 L490 240" stroke="{Y}" stroke-width="14"{RC}/>'
              f'<path d="M110 240 L80 400 M110 240 L140 400 M490 240 L460 400 M490 240 L520 400" stroke="{Y}" stroke-width="4"/>'
              f'<path d="M60 400 Q110 440 160 400Z" fill="{Y}"/><path d="M440 400 Q490 440 540 400Z" fill="{Y}"/>'
              f'<rect x="72" y="342" width="76" height="58" rx="8" fill="{O}"/>'
              f'<rect x="452" y="342" width="76" height="58" rx="8" fill="none" stroke="{W}" stroke-width="6" stroke-dasharray="10 8"/>'),
    g("check", f'<circle cx="300" cy="160" r="40" fill="{G}"/><path d="M282 160 L296 176 L320 144" stroke="{W}" stroke-width="10" fill="none"{RC}/>'))

# ---------- địa cầu quay ----------
GC, GR = (300, 340), 220
CONT = (f'<path d="M150 200 Q210 170 250 210 Q240 280 190 300 Q150 280 150 200Z"/><path d="M210 330 Q250 320 260 380 Q240 460 210 470 Q190 420 210 330Z"/>'
        f'<path d="M330 210 Q380 190 420 220 Q440 280 400 330 Q360 340 340 300 Q320 260 330 210Z"/><path d="M380 380 Q430 370 450 410 Q430 450 390 440Z"/>'
        f'<path d="M470 230 Q520 220 540 270 Q520 300 480 290Z"/>')
A["A-DIA-CAU"] = svg(BV,
    g("sunr", "".join(f'<path d="M{70 + 46 * math.cos(math.radians(a)):.0f} {110 + 46 * math.sin(math.radians(a)):.0f} L{70 + 66 * math.cos(math.radians(a)):.0f} {110 + 66 * math.sin(math.radians(a)):.0f}" stroke="{Y}" stroke-width="8"{RC}/>' for a in range(0, 360, 45))),
    f'<circle cx="70" cy="110" r="36" fill="{Y}"/>',
    f'<defs><clipPath id="glb"><circle cx="{GC[0]}" cy="{GC[1]}" r="{GR}"/></clipPath></defs>',
    f'<circle cx="{GC[0]}" cy="{GC[1]}" r="{GR}" fill="{N}"/>',
    f'<g clip-path="url(#glb)">' + g("land", f'<g fill="{W}" fill-opacity="0.45">{CONT}<g transform="translate(-440 0)">{CONT}</g><g transform="translate(440 0)">{CONT}</g></g>')
    + f'<path d="M{GC[0]} {GC[1] - GR} A{GR} {GR} 0 0 1 {GC[0]} {GC[1] + GR}Z" fill="{NV}" fill-opacity="0.6"/></g>',
    f'<circle cx="{GC[0]}" cy="{GC[1]}" r="{GR}" fill="none" stroke="{W}" stroke-width="6"/>',
    g("arrow", f'<path d="M190 600 Q300 650 410 600" stroke="{W}" stroke-width="10" fill="none"{RC}/><path d="M386 588 L410 600 L392 622" stroke="{W}" stroke-width="10" fill="none"{RC}/>'))

# ---------- vòng 24 lát ----------
VC, VR = (300, 340), 230
A["A-VONG-24"] = svg(BV,
    f'<circle cx="{VC[0]}" cy="{VC[1]}" r="{VR}" fill="{W}" fill-opacity="0.08" stroke="{W}" stroke-width="8"/>',
    "".join(f'<path d="M{VC[0]} {VC[1]} L{pol(*VC, VR, a)[0]:.1f} {pol(*VC, VR, a)[1]:.1f}" stroke="{W}" stroke-width="3" stroke-opacity="0.6"/>' for a in range(0, 360, 15)),
    g("slice", f'<path d="M{VC[0]} {VC[1]} L{pol(*VC, VR, -90)[0]:.1f} {pol(*VC, VR, -90)[1]:.1f} A{VR} {VR} 0 0 1 {pol(*VC, VR, -75)[0]:.1f} {pol(*VC, VR, -75)[1]:.1f}Z" fill="{Y}"/>'
               f'<path d="M{pol(*VC, 90, -90)[0]:.1f} {pol(*VC, 90, -90)[1]:.1f} A90 90 0 0 1 {pol(*VC, 90, -75)[0]:.1f} {pol(*VC, 90, -75)[1]:.1f}" stroke="{O}" stroke-width="10" fill="none"/>'),
    f'<circle cx="{VC[0]}" cy="{VC[1]}" r="12" fill="{W}"/>')

# ---------- bản đồ thế giới có dải múi giờ ----------
WCONT = [("M40 180 Q120 150 210 190 Q200 260 150 300 Q90 290 60 250Z"), ("M150 310 Q200 300 230 340 Q220 420 185 460 Q160 400 150 310Z"),
         ("M285 190 Q320 175 345 200 Q335 235 300 240 Q280 220 285 190Z"), ("M280 250 Q340 240 380 270 Q370 360 330 410 Q300 360 280 250Z"),
         ("M340 170 Q450 150 560 190 Q560 260 520 300 Q480 330 440 310 Q400 290 360 260 Q340 220 340 170Z"),
         ("M425 290 Q445 290 450 330 Q440 345 430 330Z"), ("M465 300 Q490 300 495 335 Q480 340 470 325Z"), ("M480 390 Q530 375 560 400 Q555 450 505 450 Q480 430 480 390Z")]
wland = lambda op=0.4: "".join(f'<path d="{p}" fill="{W}" fill-opacity="{op}"/>' for p in WCONT)
A["A-BAN-DO-TG"] = svg(BV,
    "".join(f'<rect x="{k * 25}" y="60" width="25" height="580" fill="{N}" fill-opacity="{0.4 if k % 2 else 0.15}"/>' for k in range(24)),
    wland(),
    f'<circle cx="475" cy="300" r="9" fill="{Y}"/>',
    g("sweep", f'<rect x="288" y="60" width="25" height="580" fill="{Y}" fill-opacity="0.35"/>'))
A["A-DONG-TAY"] = svg(BV,
    g("zero", f'<path d="M300 60 L300 640" stroke="{Y}" stroke-width="8"{RC}/>'),
    g("east", f'<path d="M320 580 L470 580 M440 556 L470 580 L440 604" stroke="{O}" stroke-width="14" fill="none"{RC}/><circle cx="500" cy="580" r="24" fill="{O}"/><path d="M500 566 L500 594 M486 580 L514 580" stroke="{W}" stroke-width="7"{RC}/>'),
    g("west", f'<path d="M280 580 L130 580 M160 556 L130 580 L160 604" stroke="{W}" stroke-width="14" fill="none"{RC}/><circle cx="100" cy="580" r="24" fill="{W}"/><path d="M86 580 L114 580" stroke="{NV}" stroke-width="7"{RC}/>'))
A["A-TQ-MOT"] = svg(BV,
    "".join(f'<rect x="{400 + k * 25}" y="200" width="25" height="100" fill="{W}" fill-opacity="{0.35 if k % 2 else 0.15}"/>' for k in range(5)),
    g("one", f'<rect x="400" y="200" width="125" height="100" rx="10" fill="{O}" fill-opacity="0.75" stroke="{W}" stroke-width="5"/>'))


# ---------- đồng hồ cho ví dụ giờ ----------
def clock(cx, cy, r, hour_deg, min_deg, sid, arc_to=None):
    out = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{Y}" stroke-width="14"/>'
    if arc_to is not None:
        x1, y1 = pol(cx, cy, r - 14, -90)
        x2, y2 = pol(cx, cy, r - 14, arc_to - 90)
        big = 1 if arc_to > 180 else 0
        out += g(f"arc{sid}", f'<path d="M{cx} {cy} L{x1:.1f} {y1:.1f} A{r - 14} {r - 14} 0 {big} 1 {x2:.1f} {y2:.1f}Z" fill="{O}" fill-opacity="0.45"/>')
    out += "".join(f'<path d="M{pol(cx, cy, r - 22, a)[0]:.1f} {pol(cx, cy, r - 22, a)[1]:.1f} L{pol(cx, cy, r - 8, a)[0]:.1f} {pol(cx, cy, r - 8, a)[1]:.1f}" stroke="{NV}" stroke-width="{8 if a % 90 == 0 else 4}"{RC}/>' for a in range(0, 360, 30))
    hx, hy = pol(cx, cy, r * 0.5, hour_deg - 90)
    mx, my = pol(cx, cy, r * 0.75, min_deg - 90)
    out += f'<path d="M{cx} {cy} L{hx:.1f} {hy:.1f}" stroke="{NV}" stroke-width="14"{RC}/><path d="M{cx} {cy} L{mx:.1f} {my:.1f}" stroke="{NV}" stroke-width="8"{RC}/>'
    out += g(f"sec{sid}", f'<path d="M{cx} {cy + 16} L{cx} {cy - r * 0.8:.0f}" stroke="{O}" stroke-width="4"{RC}/>') + f'<circle cx="{cx}" cy="{cy}" r="9" fill="{O}"/>'
    return out


A["A-HAI-DONG-HO"] = svg(BV, clock(430, 200, 120, 150, 0, 1), clock(430, 520, 120, 0, 0, 2),
    g("arrow", f'<path d="M290 230 Q250 360 290 490 M268 466 L290 490 L306 462" stroke="{O}" stroke-width="12" fill="none"{RC}/>'))
A["A-DONG-HO-LECH"] = svg(BV, clock(430, 200, 120, 165, 180, 1, 180), clock(430, 520, 120, 172.5, 270, 2, 270))

# ---------- địa cầu: đi hai hướng gặp nhau ----------
EC2, ER2 = (300, 330), 200
EAST = f"M300 390 Q440 380 500 330 Q470 285 320 272"
WEST = f"M300 390 Q160 380 100 330 Q130 285 280 272"
A["A-DIA-CAU-VONG"] = svg(BV,
    f'<circle cx="{EC2[0]}" cy="{EC2[1]}" r="{ER2}" fill="{N}" stroke="{W}" stroke-width="6"/>',
    f'<ellipse cx="300" cy="330" rx="200" ry="60" fill="none" stroke="{W}" stroke-width="4" stroke-opacity="0.35" stroke-dasharray="10 10"/>',
    f'<path d="M300 130 Q220 330 300 530 M300 130 Q380 330 300 530" stroke="{W}" stroke-width="3" stroke-opacity="0.3" fill="none"/>',
    f'<path d="M300 390 Q440 380 500 330" stroke="{O}" stroke-width="12" fill="none"{RC}/><path d="M500 330 Q470 285 320 272" stroke="{O}" stroke-width="10" fill="none" stroke-dasharray="14 12"{RC}/>',
    f'<path d="M300 390 Q160 380 100 330" stroke="{W}" stroke-width="12" fill="none"{RC}/><path d="M100 330 Q130 285 280 272" stroke="{W}" stroke-width="10" fill="none" stroke-dasharray="14 12"{RC}/>',
    f'<circle cx="300" cy="390" r="16" fill="{Y}"/>',
    g("eastd", flow(EAST)), g("westd", flow(WEST)))
A["A-GAP-NHAU"] = svg(BV,
    g("burst", "".join(f'<path d="M{pol(300, 270, 18, a)[0]:.1f} {pol(300, 270, 18, a)[1]:.1f} L{pol(300, 270, 48, a)[0]:.1f} {pol(300, 270, 48, a)[1]:.1f}" stroke="{Y}" stroke-width="7"{RC}/>' for a in range(0, 360, 30)) + f'<circle cx="300" cy="270" r="14" fill="{Y}"/>'),
    g("line", f'<path d="M300 110 L300 250" stroke="{W}" stroke-width="7" stroke-dasharray="12 10"{RC}/>'))

# ---------- bình luận, nút ----------
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-DIA-CAU": ["sunr", "land", "arrow"], "A-VONG-24": ["slice"], "A-BAN-DO-TG": ["sweep"], "A-DONG-TAY": ["zero", "east", "west"], "A-TQ-MOT": ["one"],
    "A-HAI-DONG-HO": ["sec1", "sec2", "arrow"], "A-DONG-HO-LECH": ["arc1", "sec1", "arc2", "sec2"], "A-DIA-CAU-VONG": ["eastd", "westd"], "A-GAP-NHAU": ["burst", "line"],
    "A-ZZZ": ["z"], "A-PHAO-HOA": ["b1", "b2"], "A-LICH-GACH": ["page", "fly"], "A-BUT-VIET": ["pen", "spark"], "A-BAN-DO": ["samoa"],
    "A-DUONG-CU": ["line", "dots"], "A-MUI-TEN-TAY": ["arrow", "plus"], "A-SAMOA-DONG": ["band", "ring"], "A-UC-NZ": ["land", "arrow"],
    "A-DUONG-MOI": ["dots", "ring"], "A-TOKELAU": ["ring"], "A-PHILIPPINES": ["ring", "cal"], "A-BA-O": ["cross", "jump"],
    "A-LICH-TUAN": ["miss", "shared"], "A-DONG-HO": ["hour", "minute", "sec"], "A-TO-LICH-CU": ["page", "wind"],
    "A-HAI-TO-47": ["left", "right", "eq", "spark"], "A-CAN": ["beam", "check"],
    "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
TW = lambda layer, lo=0.3, p=0.8: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-DIA-CAU": [BOB("land", 0, 80, 4.0), TW("sunr", 0.2, 0.7), BOB("arrow", 0, 20, 1.0)],
    "A-VONG-24": [{"layer": "slice", "recipe": "rotate", "center": list(VC), "period_s": 6.0}],
    "A-BAN-DO-TG": [BOB("sweep", 0, 280, 6.0)],
    "A-DONG-TAY": [TW("zero", 0.4, 0.7), BOB("east", 0, 24, 0.8), BOB("west", 0, 24, 0.8)],
    "A-TQ-MOT": [TW("one", 0.15, 0.7)],
    "A-HAI-DONG-HO": [{"layer": "sec1", "recipe": "rotate", "center": [430, 200], "period_s": 2.0}, {"layer": "sec2", "recipe": "rotate", "center": [430, 520], "period_s": 2.0}, BOB("arrow", 12, 0, 0.8)],
    "A-DONG-HO-LECH": [TW("arc1", 0.2, 0.8), TW("arc2", 0.2, 0.8), {"layer": "sec1", "recipe": "rotate", "center": [430, 200], "period_s": 2.0}, {"layer": "sec2", "recipe": "rotate", "center": [430, 520], "period_s": 2.0}],
    "A-DIA-CAU-VONG": [DOT("eastd", O, 11, 44), DOT("westd", W, 11, 44)],
    "A-GAP-NHAU": [TW("burst", 0.0, 0.5), TW("line", 0.3, 0.7)],
    "A-PHAO-HOA": [TW("b1", 0.0, 0.7), TW("b2", 0.0, 0.55)],
    "A-ZZZ": [BOB("z", 18, 8, 1.4), TW("z", 0.2, 1.4)],
    "A-LICH-GACH": [TW("page", 0.55, 0.6), BOB("fly", 16, 20, 1.0)],
    "A-BUT-VIET": [BOB("pen", 10, 30, 0.6), TW("spark", 0.0, 0.5)],
    "A-BAN-DO": [TW("samoa", 0.3, 0.8)],
    "A-DUONG-CU": [DOT("dots", Y, 10, 44)],
    "A-MUI-TEN-TAY": [BOB("arrow", 0, 40, 0.8), TW("plus", 0.3, 0.6)],
    "A-SAMOA-DONG": [TW("band", 0.2, 0.7), TW("ring", 0.0, 0.5)],
    "A-UC-NZ": [TW("land", 0.2, 0.7), BOB("arrow", 8, 4, 0.8)],
    "A-DUONG-MOI": [DOT("dots", W, 10, 44), TW("ring", 0.0, 0.5)],
    "A-TOKELAU": [TW("ring", 0.0, 0.5)],
    "A-PHILIPPINES": [TW("ring", 0.0, 0.5), BOB("cal", 12, 0, 0.9)],
    "A-BA-O": [TW("cross", 0.1, 0.6), BOB("jump", 14, 0, 0.8)],
    "A-LICH-TUAN": [TW("miss", 0.0, 0.6), TW("shared", 0.2, 0.9)],
    "A-DONG-HO": [{"layer": "sec", "recipe": "rotate", "center": list(CC), "period_s": 2.0},
                  {"layer": "minute", "recipe": "rotate", "center": list(CC), "period_s": 12.0},
                  {"layer": "hour", "recipe": "rotate", "center": list(CC), "period_s": 60.0}],
    "A-TO-LICH-CU": [BOB("page", 20, 14, 1.4), BOB("wind", 0, 30, 0.8)],
    "A-HAI-TO-47": [BOB("left", 10, 0, 1.0), BOB("right", 10, 0, 1.0), TW("eq", 0.2, 0.6), TW("spark", 0.0, 0.5)],
    "A-CAN": [BOB("beam", 8, 0, 1.6), BOB("check", 10, 0, 0.8)],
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
