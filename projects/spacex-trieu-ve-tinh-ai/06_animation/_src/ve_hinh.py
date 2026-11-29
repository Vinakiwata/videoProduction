#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'SpaceX được phép phóng 1 TRIỆU vệ tinh làm trung tâm dữ liệu AI' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920). Tên lửa, vệ tinh vẽ chung chung, không logo.
Trái Đất và hai lớp vệ tinh dùng chung viewBox 500×500 (tâm 250,250, bán kính 200) để chồng khít.
Chạy: python3 projects/spacex-trieu-ve-tinh-ai/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


A = {}

# ---------- Trái Đất (500×500) và hai lớp vệ tinh ----------
A["A-TRAI-DAT"] = svg("0 0 500 500",
    g("glow", f'<circle cx="250" cy="250" r="216" fill="none" stroke="{N}" stroke-opacity="0.4" stroke-width="18"/>'),
    g("ocean", f'<circle cx="250" cy="250" r="200" fill="{N}"/>'),
    g("land", f'<path d="M120 150 C160 110 230 120 240 160 C250 200 200 210 190 250 C180 290 140 280 120 250 C100 220 90 180 120 150Z" fill="{G}"/>',
      f'<path d="M280 120 C330 110 380 150 370 190 C360 230 320 220 300 250 C280 280 310 320 280 350 C250 380 230 340 240 300 C250 260 240 220 255 180 C262 150 265 128 280 120Z" fill="{G}"/>',
      f'<path d="M330 330 C360 320 390 340 380 370 C370 395 330 390 330 330Z" fill="{G}"/>',
      f'<path d="M150 320 C175 315 190 335 180 352 C168 368 140 360 150 320Z" fill="{G}"/>'),
    g("clouds", *[f'<path d="M{x} {y} q{w / 2} -{h} {w} 0" stroke="{W}" stroke-opacity="0.7" stroke-width="10" fill="none" stroke-linecap="round"/>'
                  for x, y, w, h in ((110, 210, 70, 12), (290, 160, 80, 14), (200, 380, 90, 12), (330, 280, 60, 10), (170, 120, 50, 9))]),
    g("night", f'<path d="M250 50 A200 200 0 0 1 250 450 A150 200 0 0 0 250 50Z" fill="{NV}" fill-opacity="0.45"/>'))


def ring_dots(n, rx, ry, rot, seed, rmin, rmax, cols, jitter=10):
    r = rnd(seed); out = []
    c, s = math.cos(math.radians(rot)), math.sin(math.radians(rot))
    for i in range(n):
        t = next(r) * 2 * math.pi
        x0, y0 = rx * math.cos(t) + (next(r) - 0.5) * jitter, ry * math.sin(t) + (next(r) - 0.5) * jitter
        x, y = 250 + x0 * c - y0 * s, 250 + x0 * s + y0 * c
        if math.hypot(x - 250, y - 250) < 196 and (x0 * s * 0 + y0) < 0:   # phía sau Trái Đất: bị che
            continue
        rr = rmin + next(r) * (rmax - rmin)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rr:.1f}" fill="{cols[i % len(cols)]}"/>')
    return out


A["A-VE-TINH-THUA"] = svg("0 0 500 500",
    g("sats", *ring_dots(26, 238, 66, -18, 3, 4.2, 5.4, [W], 6), *ring_dots(14, 228, 120, 30, 5, 4, 5, [W, W, Y], 6)))
def ring_glow(rx, ry, rot, w):
    return (f'<ellipse cx="250" cy="250" rx="{rx}" ry="{ry}" fill="none" stroke="{Y}" stroke-opacity="0.22" stroke-width="{w}" transform="rotate({rot} 250 250)" '
            f'stroke-dasharray="{math.pi * (rx + ry) / 2:.0f} {math.pi * (rx + ry) / 2:.0f}" stroke-dashoffset="{-math.pi * (rx + ry) / 2 * 0:.0f}"/>')


A["A-VE-TINH-DAY"] = svg("0 0 500 500",
    g("glow", ring_glow(240, 64, -18, 22), ring_glow(232, 118, 28, 18), ring_glow(226, 170, -52, 14)),
    g("belt", *ring_dots(900, 240, 64, -18, 11, 2.0, 3.6, [Y, W, Y], 20), *ring_dots(650, 232, 118, 28, 13, 1.8, 3.2, [W, Y], 18),
      *ring_dots(500, 226, 170, -52, 17, 1.6, 3.0, [Y, W], 16)),
    g("sparkle", *ring_dots(70, 238, 90, 4, 23, 3.4, 5.0, [W], 60)))

# ---------- tên lửa (200×400) ----------
A["A-TEN-LUA"] = svg("0 0 200 400",
    g("flame", f'<path d="M84 300 Q100 400 116 300Z" fill="{O}"/><path d="M90 300 Q100 360 110 300Z" fill="{Y}"/>',
      f'<circle cx="80" cy="360" r="14" fill="{W}" fill-opacity="0.5"/><circle cx="122" cy="372" r="18" fill="{W}" fill-opacity="0.45"/>'),
    g("body", f'<path d="M100 18 C120 50 124 80 124 110 L124 300 L76 300 L76 110 C76 80 80 50 100 18Z" fill="{W}" stroke="{NV}" stroke-width="4" stroke-linejoin="round"/>',
      f'<path d="M76 240 L48 300 L76 292Z" fill="{NV}"/><path d="M124 240 L152 300 L124 292Z" fill="{NV}"/>',
      f'<circle cx="100" cy="120" r="12" fill="{NV}"/><rect x="76" y="190" width="48" height="10" fill="{NV}" fill-opacity="0.4"/>'))

# ---------- nhãn TIN NÓNG (420×200) ----------
A["A-NHAN-NONG"] = svg("0 0 420 200",
    g("ribbon", f'<path d="M0 30 L40 30 L40 170 L0 170 L22 100Z" fill="{O}" fill-opacity="0.75"/><path d="M420 30 L380 30 L380 170 L420 170 L398 100Z" fill="{O}" fill-opacity="0.75"/>',
      f'<rect x="30" y="16" width="360" height="168" rx="16" fill="{O}" stroke="{W}" stroke-width="7"/>'))

# ---------- giấy phép (400×500) và con dấu (200×200) ----------
A["A-GIAY-PHEP"] = svg("0 0 400 500", shadow(206, 488, 170, 10, NV),
    g("paper", f'<rect x="40" y="20" width="320" height="460" rx="14" fill="{W}" stroke="{NV}" stroke-width="10"/>',
      f'<rect x="70" y="56" width="180" height="22" rx="6" fill="{NV}"/>',
      *[f'<rect x="70" y="{110 + 34 * i}" width="{260 - (i % 3) * 50}" height="10" rx="5" fill="{N}" fill-opacity="0.4"/>' for i in range(8)],
      f'<path d="M80 430 Q120 400 150 430 T220 425" stroke="{NV}" stroke-width="5" fill="none" stroke-linecap="round"/>',
      f'<path d="M320 52 L328 72 L350 74 L333 88 L338 110 L320 98 L302 110 L307 88 L290 74 L312 72Z" fill="{Y}"/>'))
A["A-DAU-PHEP"] = svg("0 0 200 200",
    g("stamp", f'<path d="{poly([(100 + (88 if i % 2 == 0 else 78) * math.cos(i * math.pi / 16), 100 + (88 if i % 2 == 0 else 78) * math.sin(i * math.pi / 16)) for i in range(32)])}" fill="{G}" stroke="{W}" stroke-width="5" stroke-linejoin="round"/>',
      f'<circle cx="100" cy="100" r="62" fill="none" stroke="{W}" stroke-width="5"/>',
      f'<path d="M66 102 L90 126 L136 76" stroke="{W}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'))

# ---------- vệ tinh Starmind (600×300) ----------
def wing(x0, x1):
    out = f'<rect x="{x0}" y="96" width="{x1 - x0}" height="96" rx="6" fill="{NV}" stroke="{W}" stroke-width="4"/>'
    for i in range(1, 6):
        x = x0 + (x1 - x0) * i / 6
        out += f'<line x1="{x:.0f}" y1="96" x2="{x:.0f}" y2="192" stroke="{W}" stroke-opacity="0.55" stroke-width="3"/>'
    return out + f'<line x1="{x0}" y1="144" x2="{x1}" y2="144" stroke="{W}" stroke-opacity="0.55" stroke-width="3"/>'


A["A-VE-TINH"] = svg("0 0 600 300",
    g("wings", wing(20, 232), wing(368, 580), f'<rect x="232" y="138" width="136" height="12" fill="{W}"/>'),
    g("radiator", *[f'<path d="M{250 + 20 * i} 210 L{260 + 20 * i} 280 L{270 + 20 * i} 210" stroke="{W}" stroke-width="5" fill="none" stroke-linejoin="round"/>' for i in range(5)]),
    g("box", f'<rect x="250" y="70" width="100" height="140" rx="12" fill="{N}" stroke="{W}" stroke-width="5"/>',
      f'<rect x="262" y="84" width="76" height="20" rx="4" fill="{NV}"/><rect x="262" y="112" width="76" height="20" rx="4" fill="{NV}"/><rect x="262" y="140" width="76" height="20" rx="4" fill="{NV}"/>'),
    g("lights", *[f'<circle cx="{276 + 16 * (i % 4)}" cy="{94 + 28 * (i // 4)}" r="4" fill="{Y}"/>' for i in range(12)]))

# ---------- biểu tượng tròn (200×200) ----------
def icon(sh, *parts):
    return svg("0 0 200 200", f'<circle cx="104" cy="106" r="90" fill="{sh}" fill-opacity="0.3"/>', g("disc", f'<circle cx="100" cy="100" r="90" fill="{W}"/>'), g("glyph", *parts))


A["A-WIFI-GACH"] = icon(N, *[f'<path d="M{100 - r} {120 - r * 0.2} A{r} {r} 0 0 1 {100 + r} {120 - r * 0.2}" stroke="{N}" stroke-width="12" fill="none" stroke-linecap="round"/>' for r in (24, 46, 68)],
                        f'<circle cx="100" cy="128" r="9" fill="{N}"/>', f'<line x1="44" y1="150" x2="156" y2="50" stroke="{O}" stroke-width="16" stroke-linecap="round"/>')
A["A-CHIP-AI"] = icon(NV, f'<rect x="56" y="56" width="88" height="88" rx="12" fill="{NV}"/>',
                      *[f'<rect x="{66 + 18 * i}" y="40" width="8" height="18" rx="3" fill="{NV}"/><rect x="{66 + 18 * i}" y="142" width="8" height="18" rx="3" fill="{NV}"/>'
                        f'<rect x="40" y="{66 + 18 * i}" width="18" height="8" rx="3" fill="{NV}"/><rect x="142" y="{66 + 18 * i}" width="18" height="8" rx="3" fill="{NV}"/>' for i in range(4)],
                      f'<path d="M100 72 C84 70 74 82 78 94 C68 100 72 118 86 118 C90 128 110 128 114 118 C128 118 132 100 122 94 C126 82 116 70 100 72Z" fill="{Y}"/>',
                      f'<line x1="100" y1="76" x2="100" y2="122" stroke="{NV}" stroke-width="4"/>')
A["A-BINH-LUAN"] = svg("0 0 200 200", f'<path d="M30 40 L170 40 Q186 40 186 56 L186 126 Q186 142 170 142 L86 142 L56 172 L60 142 L30 142 Q14 142 14 126 L14 56 Q14 40 30 40Z" fill="{NV}" fill-opacity="0.3" transform="translate(4 6)"/>',
    g("bubble", f'<path d="M30 40 L170 40 Q186 40 186 56 L186 126 Q186 142 170 142 L86 142 L56 172 L60 142 L30 142 Q14 142 14 126 L14 56 Q14 40 30 40Z" fill="{W}"/>',
      *[f'<circle cx="{x}" cy="92" r="11" fill="{NV}"/>' for x in (64, 100, 136)]),
    g("heart", f'<path d="M168 30 C168 18 186 16 188 30 C190 16 208 18 206 32 C204 44 188 52 188 58 C188 52 170 44 168 30Z" fill="{O}" transform="translate(-24 -14)"/>'))

# ---------- khối so sánh: 1 khối (200×200), lưới 60 khối (600×400) ----------
def cube(x, y, s, face, edge, op_side=0.75):
    return (f'<path d="M{x} {y + s * 0.3} L{x + s * 0.5} {y} L{x + s} {y + s * 0.3} L{x + s * 0.5} {y + s * 0.6}Z" fill="{face}" stroke="{edge}" stroke-width="{max(1.5, s * 0.04):.1f}" stroke-linejoin="round"/>'
            f'<path d="M{x} {y + s * 0.3} L{x + s * 0.5} {y + s * 0.6} L{x + s * 0.5} {y + s * 1.1} L{x} {y + s * 0.8}Z" fill="{face}" fill-opacity="{op_side}" stroke="{edge}" stroke-width="{max(1.5, s * 0.04):.1f}" stroke-linejoin="round"/>'
            f'<path d="M{x + s} {y + s * 0.3} L{x + s * 0.5} {y + s * 0.6} L{x + s * 0.5} {y + s * 1.1} L{x + s} {y + s * 0.8}Z" fill="{face}" fill-opacity="{op_side - 0.2}" stroke="{edge}" stroke-width="{max(1.5, s * 0.04):.1f}" stroke-linejoin="round"/>')


A["A-KHOI-NHO"] = svg("0 0 200 200", g("cube", cube(40, 30, 120, W, Y)))
A["A-LUOI-60"] = svg("0 0 600 400", g("cubes", *[cube(10 + c * 58, 12 + r * 64, 52, Y, W, 0.8) for r in range(6) for c in range(10)]))

# ---------- quỹ đạo 500–1.002 km (800×600) ----------
R0, CY = 1100, 1500
r500, r1002 = R0 * (1 + 500 / 6371), R0 * (1 + 1002 / 6371)


def arc(r, a0=-0.42, a1=0.42, n=40):
    return [(400 + r * math.sin(a0 + (a1 - a0) * i / n), CY - r * math.cos(a0 + (a1 - a0) * i / n)) for i in range(n + 1)]


band = arc(r1002) + arc(r500)[::-1]
_r = rnd(41)
_sats = []
for i in range(46):
    a, rr = -0.40 + next(_r) * 0.8, r500 + 8 + next(_r) * (r1002 - r500 - 16)
    _sats.append(f'<circle cx="{400 + rr * math.sin(a):.1f}" cy="{CY - rr * math.cos(a):.1f}" r="5" fill="{W}"/>')
A["A-QUY-DAO"] = svg("0 0 800 600",
    g("band", f'<path d="{poly(band)}" fill="{Y}" fill-opacity="0.28"/>',
      *[f'<path d="M{" L".join(f"{x:.1f} {y:.1f}" for x, y in arc(r))}" stroke="{W}" stroke-width="4" stroke-dasharray="14 10" fill="none"/>' for r in (r500, r1002)]),
    g("sats", *_sats),
    g("earth", f'<circle cx="400" cy="{CY}" r="{R0}" fill="{N}"/>',
      f'<path d="M180 470 C240 440 300 452 330 480 L330 600 L150 600Z" fill="{G}"/><path d="M500 440 C560 430 620 450 650 480 L660 600 L520 600Z" fill="{G}"/>',
      f'<circle cx="400" cy="{CY}" r="{R0 + 8}" fill="none" stroke="{N}" stroke-opacity="0.45" stroke-width="16"/>'),
    g("ruler", f'<line x1="40" y1="{CY - R0 + 30:.0f}" x2="40" y2="{CY - r1002 - 30:.0f}" stroke="{W}" stroke-width="6" stroke-linecap="round"/>',
      *[f'<line x1="28" y1="{CY - r:.0f}" x2="56" y2="{CY - r:.0f}" stroke="{W}" stroke-width="6" stroke-linecap="round"/>' for r in (R0, r500, r1002)]))

# ---------- nhà kho máy chủ (800×500) ----------
A["A-NHA-KHO-MAY-CHU"] = svg("0 0 800 500", shadow(400, 486, 380, 12, NV),
    g("shell", f'<path d="M30 160 L400 60 L770 160 L770 470 L30 470Z" fill="{W}" fill-opacity="0.16" stroke="{W}" stroke-width="8" stroke-linejoin="round"/>'),
    g("racks", *[f'<rect x="{90 + 220 * k}" y="210" width="180" height="240" rx="10" fill="{NV}" stroke="{N}" stroke-width="5"/>'
                 + "".join(f'<rect x="{104 + 220 * k}" y="{226 + 28 * j}" width="152" height="18" rx="4" fill="{N}" fill-opacity="0.45"/>' for j in range(8)) for k in range(3)]),
    g("leds", *[f'<circle cx="{240 + 220 * k}" cy="{235 + 28 * j}" r="5" fill="{Y if (j + k) % 3 else N}"/>' for k in range(3) for j in range(8)]),
    g("fan", f'<circle cx="400" cy="120" r="34" fill="{NV}" stroke="{W}" stroke-width="5"/>',
      *[f'<path d="M400 120 L{400 + 28 * math.cos(a):.1f} {120 + 28 * math.sin(a):.1f} A28 28 0 0 1 {400 + 28 * math.cos(a + 0.9):.1f} {120 + 28 * math.sin(a + 0.9):.1f}Z" fill="{W}"/>' for a in (0, 2.1, 4.2)]))

# ---------- điện thoại hỏi, cột điện, giọt nước (200×300) ----------
A["A-DIEN-THOAI-HOI"] = svg("0 0 200 300",
    g("phone", f'<rect x="56" y="140" width="88" height="150" rx="16" fill="{NV}"/><rect x="66" y="156" width="68" height="114" rx="6" fill="{W}" fill-opacity="0.25"/>'),
    g("bubble", f'<path d="M30 20 L170 20 Q186 20 186 36 L186 96 Q186 112 170 112 L112 112 L100 132 L90 112 L30 112 Q14 112 14 96 L14 36 Q14 20 30 20Z" fill="{W}"/>', qmark(100, 60, 1.0, Y, 11)))
A["A-COT-DIEN"] = svg("0 0 200 300",
    g("pylon", f'<path d="M100 20 L60 290 M100 20 L140 290 M70 220 L130 220 M78 160 L122 160 M86 100 L114 100 M70 220 L122 160 L86 100 M130 220 L78 160 L114 100" stroke="{W}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>',
      f'<path d="M30 70 L170 70 M44 120 L156 120" stroke="{W}" stroke-width="7" stroke-linecap="round"/>'),
    g("bolt", f'<path d="M118 40 L80 120 L104 120 L84 190 L140 104 L114 104 L134 40Z" fill="{Y}" stroke="{NV}" stroke-width="4" stroke-linejoin="round"/>'))
A["A-GIOT-NUOC"] = svg("0 0 200 300",
    g("pipe", f'<path d="M30 220 L170 220 L170 280 L30 280Z" fill="{W}"/><rect x="88" y="190" width="24" height="34" fill="{W}"/>'),
    g("drops", *[f'<path d="M{x} {y} C{x + 18} {y + 26} {x + 22} {y + 40} {x} {y + 48} C{x - 22} {y + 40} {x - 18} {y + 26} {x} {y}Z" fill="{N}" stroke="{W}" stroke-width="4"/>' for x, y in ((100, 20), (60, 90), (140, 110))]))

# ---------- ngày – đêm (800×600) ----------
A["A-NGAY-DEM"] = svg("0 0 800 600",
    g("sun", f'<circle cx="70" cy="300" r="56" fill="{Y}"/>', *[f'<line x1="140" y1="{y}" x2="210" y2="{y}" stroke="{Y}" stroke-opacity="0.7" stroke-width="6" stroke-linecap="round"/>' for y in (220, 300, 380)]),
    g("earth", f'<circle cx="460" cy="300" r="210" fill="{N}" stroke="{W}" stroke-width="5"/>',
      f'<path d="M460 90 A210 210 0 0 1 460 510Z" fill="{NV}" stroke="{W}" stroke-width="5"/>',
      f'<line x1="460" y1="70" x2="460" y2="530" stroke="{W}" stroke-width="5" stroke-dasharray="16 12"/>',
      f'<ellipse cx="460" cy="300" rx="34" ry="262" fill="none" stroke="{W}" stroke-opacity="0.6" stroke-width="4"/>'),
    g("sat", f'<rect x="436" y="136" width="48" height="30" rx="5" fill="{W}"/><rect x="380" y="140" width="52" height="22" rx="3" fill="{Y}"/><rect x="488" y="140" width="52" height="22" rx="3" fill="{Y}"/>'))

# ---------- laser nối 3 vệ tinh (800×300) ----------
def minisat(cx, cy):
    return (f'<rect x="{cx - 70}" y="{cy - 16}" width="50" height="32" rx="4" fill="{NV}" stroke="{W}" stroke-width="3"/>'
            f'<rect x="{cx + 20}" y="{cy - 16}" width="50" height="32" rx="4" fill="{NV}" stroke="{W}" stroke-width="3"/>'
            f'<rect x="{cx - 20}" y="{cy - 26}" width="40" height="52" rx="6" fill="{W}"/>')


A["A-LASER-NOI"] = svg("0 0 800 300",
    g("beams", f'<path d="M150 170 L400 110 L650 170" stroke="{Y}" stroke-width="7" stroke-dasharray="26 14" fill="none" stroke-linecap="round"/>'),
    g("sats", minisat(110, 180), minisat(400, 110), minisat(690, 180)))

# ---------- nhiệt kế (200×400) ----------
A["A-NHIET-KE"] = svg("0 0 200 400",
    g("tube", f'<rect x="66" y="30" width="44" height="270" rx="22" fill="{W}"/><circle cx="88" cy="330" r="46" fill="{W}"/>',
      *[f'<line x1="118" y1="{70 + 36 * i}" x2="136" y2="{70 + 36 * i}" stroke="{W}" stroke-width="5" stroke-linecap="round"/>' for i in range(6)]),
    g("liquid", f'<rect x="78" y="170" width="20" height="150" rx="10" fill="{N}"/><circle cx="88" cy="330" r="32" fill="{N}"/>'),
    g("q", qmark(166, 80, 0.9, Y, 10)))

# ---------- toả nhiệt: Trái Đất vs vũ trụ (800×560) ----------
def chip(cx, cy, s=1.0):
    return f'<rect x="{cx - 40 * s}" y="{cy - 40 * s}" width="{80 * s}" height="{80 * s}" rx="{10 * s}" fill="{NV}" stroke="{W}" stroke-width="5"/>'


A["A-TOA-NHIET"] = svg("0 0 800 560",
    g("panels", f'<rect x="10" y="10" width="380" height="540" rx="24" fill="{N}" fill-opacity="0.35" stroke="{W}" stroke-width="6"/>',
      f'<rect x="410" y="10" width="380" height="540" rx="24" fill="{NV}" stroke="{W}" stroke-width="6"/>',
      *[f'<circle cx="{x}" cy="{y}" r="2.5" fill="{W}"/>' for x, y in ((450, 60), (740, 90), (700, 470), (470, 500), (760, 300))]),
    g("earthside", chip(200, 200),
      f'<path d="M60 400 C110 370 150 430 200 400 C250 370 290 430 340 400" stroke="{N}" stroke-width="18" fill="none" stroke-linecap="round"/>',
      f'<path d="M330 380 L360 400 L330 420Z" fill="{N}"/>', f'<path d="M200 250 L200 360" stroke="{O}" stroke-width="8" stroke-dasharray="12 10"/>'),
    g("fan", f'<circle cx="200" cy="90" r="40" fill="none" stroke="{W}" stroke-width="5"/>',
      *[f'<path d="M200 90 L{200 + 34 * math.cos(a):.1f} {90 + 34 * math.sin(a):.1f} A34 34 0 0 1 {200 + 34 * math.cos(a + 0.9):.1f} {90 + 34 * math.sin(a + 0.9):.1f}Z" fill="{W}"/>' for a in (0, 2.1, 4.2)]),
    g("spaceside", chip(600, 170),
      f'<rect x="490" y="260" width="220" height="150" rx="8" fill="{W}"/>',
      *[f'<line x1="{510 + 30 * i}" y1="270" x2="{510 + 30 * i}" y2="400" stroke="{NV}" stroke-opacity="0.5" stroke-width="4"/>' for i in range(7)],
      f'<line x1="600" y1="210" x2="600" y2="260" stroke="{W}" stroke-width="8"/>'),
    g("waves", *[f'<path d="M{600 - r} {420 + r * 0.6} A{r} {r * 0.6} 0 0 0 {600 + r} {420 + r * 0.6}" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round" transform="rotate(180 600 {420 + r * 0.3})"/>' for r in (130, 165)],
      *[f'<path d="M{480 - 20 * k} {280 + 40 * k} q-20 20 0 40" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round"/>'
        f'<path d="M{720 + 20 * k} {280 + 40 * k} q20 20 0 40" stroke="{O}" stroke-width="7" fill="none" stroke-linecap="round"/>' for k in range(3)]))

# ---------- tản nhiệt 1 MW vs 4 sân bóng rổ (800×700) ----------
A["A-SO-SANH-TAN-NHIET"] = svg("0 0 800 700",
    g("rack", f'<rect x="30" y="200" width="70" height="130" rx="8" fill="{NV}" stroke="{W}" stroke-width="5"/>',
      *[f'<circle cx="65" cy="{222 + 24 * j}" r="5" fill="{Y}"/>' for j in range(5)],
      f'<line x1="100" y1="265" x2="140" y2="200" stroke="{W}" stroke-width="6"/>'),
    g("radiator", f'<rect x="140" y="40" width="620" height="290" rx="10" fill="{W}"/>',
      *[f'<line x1="{140 + 620 * i / 12:.0f}" y1="40" x2="{140 + 620 * i / 12:.0f}" y2="330" stroke="{NV}" stroke-opacity="0.35" stroke-width="4"/>' for i in range(1, 12)],
      *[f'<line x1="140" y1="{40 + 290 * i / 5:.0f}" x2="760" y2="{40 + 290 * i / 5:.0f}" stroke="{NV}" stroke-opacity="0.35" stroke-width="4"/>' for i in range(1, 5)]))


def court(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{O}" stroke="{W}" stroke-width="5"/>'
            f'<line x1="{x + w / 2}" y1="{y}" x2="{x + w / 2}" y2="{y + h}" stroke="{W}" stroke-width="4"/>'
            f'<circle cx="{x + w / 2}" cy="{y + h / 2}" r="{h * 0.16:.0f}" fill="none" stroke="{W}" stroke-width="4"/>'
            f'<path d="M{x} {y + h * 0.3} A{h * 0.28:.0f} {h * 0.28:.0f} 0 0 1 {x} {y + h * 0.7}" stroke="{W}" stroke-width="4" fill="none" transform="scale(-1 1) translate({-2 * x - 2} 0)"/>'
            f'<path d="M{x + w} {y + h * 0.3} A{h * 0.28:.0f} {h * 0.28:.0f} 0 0 0 {x + w} {y + h * 0.7}" stroke="{W}" stroke-width="4" fill="none" transform="scale(-1 1) translate({-2 * (x + w) + 2} 0)"/>')


A["A-SAN-BONG-RO-4"] = svg("0 0 800 700",
    g("courts", f'<rect x="136" y="366" width="628" height="318" rx="6" fill="{D}"/>', court(140, 370, 310, 152), court(450, 370, 310, 152), court(140, 528, 310, 152), court(450, 528, 310, 152)))

# ---------- va chạm (600×600) ----------
_r = rnd(77)
A["A-VA-CHAM"] = svg("0 0 600 600",
    g("orbits", *[f'<ellipse cx="300" cy="300" rx="{rx}" ry="{ry}" fill="none" stroke="{W}" stroke-opacity="0.5" stroke-width="3" transform="rotate({rot} 300 300)"/>'
                  for rx, ry, rot in ((270, 110, 0), (260, 130, 35), (250, 120, -40), (240, 150, 75), (270, 90, -15), (230, 160, 110))]),
    g("earth", f'<circle cx="300" cy="300" r="64" fill="{N}"/><path d="M262 280 C280 260 310 270 312 290 C314 312 290 318 280 336 C268 324 254 300 262 280Z" fill="{W}" fill-opacity="0.35"/>'),
    g("sats", *[f'<circle cx="{300 + 250 * math.cos(a):.0f}" cy="{300 + 120 * math.sin(a):.0f}" r="7" fill="{Y}"/>' for a in [i * 0.52 for i in range(12)]],
      *[f'<circle cx="{300 + 240 * math.cos(a + 1):.0f}" cy="{300 + 150 * math.sin(a + 1):.0f}" r="7" fill="{Y}"/>' for a in [i * 0.7 for i in range(9)]]),
    g("warn", *[f'<circle cx="{x}" cy="{y}" r="26" fill="none" stroke="{O}" stroke-width="7"/>' for x, y in ((550, 300), (150, 210), (380, 420), (210, 440))]),
    g("debris", *[f'<path d="M{x} {y} l10 -6 l4 12Z" fill="{W}"/>' for x, y in ((520, 260), (570, 340), (130, 180), (170, 240), (400, 450))]))

# ---------- phản đối (800×300), kế hoạch chờ duyệt (400×400) ----------
def sign(cx):
    return (f'<rect x="{cx - 6}" y="140" width="12" height="150" rx="5" fill="{D}"/>'
            f'<rect x="{cx - 90}" y="20" width="180" height="130" rx="14" fill="{W}" stroke="{D}" stroke-width="6"/>'
            f'<rect x="{cx - 10}" y="44" width="20" height="58" rx="10" fill="{O}"/><circle cx="{cx}" cy="124" r="11" fill="{O}"/>'
            f'<path d="M{cx - 30} 300 L{cx - 22} 240 Q{cx} 226 {cx + 22} 240 L{cx + 30} 300Z" fill="{N}"/>'
            f'<circle cx="{cx}" cy="246" r="14" fill="{D}"/>')


A["A-PHAN-DOI"] = svg("0 0 800 300", g("signs", sign(140), sign(400), sign(660)))
A["A-KE-HOACH"] = svg("0 0 400 400", shadow(200, 388, 170, 10, NV),
    g("paper", f'<rect x="30" y="30" width="230" height="330" rx="12" fill="{W}" stroke="{NV}" stroke-width="8"/>',
      *[f'<rect x="56" y="{200 + 30 * i}" width="{170 - 30 * (i % 2)}" height="10" rx="5" fill="{NV}" fill-opacity="0.35"/>' for i in range(5)],
      f'<rect x="80" y="80" width="40" height="30" rx="5" fill="{NV}"/><rect x="56" y="88" width="22" height="14" fill="{NV}"/><rect x="122" y="88" width="22" height="14" fill="{NV}"/>',
      f'<path d="M150 96 L220 70" stroke="{NV}" stroke-width="5" stroke-dasharray="10 8"/><path d="M214 60 L232 66 L220 80Z" fill="{NV}"/>'),
    g("hourglass", f'<rect x="250" y="150" width="120" height="16" rx="6" fill="{D}"/><rect x="250" y="334" width="120" height="16" rx="6" fill="{D}"/>',
      f'<path d="M266 166 L354 166 Q354 220 314 250 Q354 280 354 334 L266 334 Q266 280 306 250 Q266 220 266 166Z" fill="{W}" stroke="{D}" stroke-width="6" stroke-linejoin="round"/>',
      f'<path d="M282 182 L338 182 Q330 214 310 236 Q290 214 282 182Z" fill="{Y}"/><path d="M276 330 L344 330 Q336 300 310 290 Q284 300 276 330Z" fill="{Y}"/>'))

# ---------- dòng thời gian 5 mốc (200×1200) ----------
A["A-DONG-THOI-GIAN"] = svg("0 0 200 1200",
    g("span", f'<rect x="80" y="60" width="40" height="1080" rx="20" fill="{Y}" fill-opacity="0.25"/>'),
    g("axis", f'<path d="M100 60 L100 1140" stroke="{W}" stroke-width="12" stroke-linecap="round"/>'),
    g("dots", *[f'<circle cx="100" cy="{y}" r="32" fill="{Y}" stroke="{W}" stroke-width="7"/>' for y in (60, 330, 600, 870, 1140)]))

# ---------- ba câu hỏi còn bỏ ngỏ (800×300) ----------
def tile(x, glyph):
    return (f'<rect x="{x}" y="30" width="230" height="240" rx="22" fill="{W}"/>' + glyph +
            f'<circle cx="{x + 200}" cy="62" r="24" fill="{O}"/>' + qmark(x + 200, 60, 0.42, W, 6))


A["A-BA-CAU-HOI"] = svg("0 0 800 300",
    g("tiles",
      tile(20, f'<path d="M135 70 C160 100 162 130 162 160 L162 220 L108 220 L108 160 C108 130 110 100 135 70Z" fill="{NV}"/><path d="M118 220 Q135 262 152 220Z" fill="{Y}"/>'),
      tile(285, f'<rect x="352" y="100" width="96" height="96" rx="12" fill="{NV}"/>' + "".join(
          f'<rect x="{362 + 22 * i}" y="84" width="8" height="18" fill="{NV}"/><rect x="{362 + 22 * i}" y="194" width="8" height="18" fill="{NV}"/>' for i in range(4)) + f'<circle cx="400" cy="148" r="20" fill="{Y}"/>'),
      tile(550, f'<rect x="590" y="100" width="150" height="110" rx="8" fill="{NV}"/>' + "".join(
          f'<line x1="{606 + 24 * i}" y1="110" x2="{606 + 24 * i}" y2="200" stroke="{W}" stroke-width="5"/>' for i in range(6)))))

A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-TRAI-DAT": ["glow", "ocean", "land", "clouds", "night"], "A-VE-TINH-THUA": ["sats"], "A-VE-TINH-DAY": ["glow", "belt", "sparkle"],
    "A-TEN-LUA": ["flame", "body"], "A-NHAN-NONG": ["ribbon"], "A-GIAY-PHEP": ["paper"], "A-DAU-PHEP": ["stamp"],
    "A-VE-TINH": ["wings", "radiator", "box", "lights"], "A-WIFI-GACH": ["disc", "glyph"], "A-CHIP-AI": ["disc", "glyph"],
    "A-BINH-LUAN": ["bubble", "heart"], "A-KHOI-NHO": ["cube"], "A-LUOI-60": ["cubes"], "A-QUY-DAO": ["band", "sats", "earth", "ruler"],
    "A-NHA-KHO-MAY-CHU": ["shell", "racks", "leds", "fan"], "A-DIEN-THOAI-HOI": ["phone", "bubble"], "A-COT-DIEN": ["pylon", "bolt"],
    "A-GIOT-NUOC": ["pipe", "drops"], "A-NGAY-DEM": ["sun", "earth", "sat"], "A-LASER-NOI": ["beams", "sats"],
    "A-NHIET-KE": ["tube", "liquid", "q"], "A-TOA-NHIET": ["panels", "earthside", "fan", "spaceside", "waves"],
    "A-SO-SANH-TAN-NHIET": ["rack", "radiator"], "A-SAN-BONG-RO-4": ["courts"], "A-VA-CHAM": ["orbits", "earth", "sats", "warn", "debris"],
    "A-PHAN-DOI": ["signs"], "A-KE-HOACH": ["paper", "hourglass"], "A-DONG-THOI-GIAN": ["span", "axis", "dots"],
    "A-BA-CAU-HOI": ["tiles"], "A-NUT-THEO-DOI": ["button", "label"],
}
MOTION = {
    "A-VE-TINH-DAY": [{"layer": "sparkle", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 0.9}],
    "A-TEN-LUA": [{"layer": "flame", "recipe": "twinkle", "lo": 0.55, "hi": 1, "period_s": 0.25}],
    "A-VE-TINH": [{"layer": "lights", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.8}],
    "A-QUY-DAO": [{"layer": "sats", "recipe": "rotate", "center": [400, 1500], "period_s": 40}],
    "A-NHA-KHO-MAY-CHU": [{"layer": "leds", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.7},
                          {"layer": "fan", "recipe": "rotate", "center": [400, 120], "period_s": 1.0}],
    "A-COT-DIEN": [{"layer": "bolt", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 0.5}],
    "A-GIOT-NUOC": [{"layer": "drops", "recipe": "bob", "amp": 8, "ax": 0, "period_s": 1.0}],
    "A-NGAY-DEM": [{"layer": "sat", "recipe": "bob", "amp": 120, "ax": 0, "period_s": 5}],
    "A-LASER-NOI": [{"layer": "beams", "recipe": "dashflow", "speed": 120}],
    "A-TOA-NHIET": [{"layer": "fan", "recipe": "rotate", "center": [200, 90], "period_s": 0.8},
                    {"layer": "waves", "recipe": "twinkle", "lo": 0.25, "hi": 1, "period_s": 0.9}],
    "A-VA-CHAM": [{"layer": "warn", "recipe": "twinkle", "lo": 0.15, "hi": 1, "period_s": 0.6},
                  {"layer": "sats", "recipe": "rotate", "center": [300, 300], "period_s": 30}],
    "A-KE-HOACH": [{"layer": "hourglass", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 1.6}],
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
