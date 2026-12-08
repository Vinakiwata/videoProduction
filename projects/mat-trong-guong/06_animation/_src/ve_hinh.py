#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao mặt bạn trong gương và trong ảnh lại khác nhau' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình), sơ đồ cao viewBox 600×700. Cảnh (kind=scene): canh.py.
Lớp phủ trên cảnh dùng chung toạ độ 540×960 của canh.py; lớp phủ trên sơ đồ dùng chung viewBox 600×700 của sơ đồ nền.
Chạy: python3 projects/mat-trong-guong/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a, b = pol(x2, y2, head, ang + 150), pol(x2, y2, head, ang - 150)
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'


# ---------- vòng khoanh lỗ trên cửa sổ cận ----------


def face_icon(cx, cy, r, flip=False, nose=1.0, mood="smile"):
    """Mặt bạn nhỏ dạng icon (W da, D tóc, NV nét) — cùng các chi tiết lệch như canh.kid: ngôi tóc + mái hất,
    lông mày trái ảnh cao hơn, nốt ruồi má phải ảnh, khoé miệng trái ảnh nhếch. flip=True: bản trong gương."""
    px = -r * 0.38
    o = (f'<path d="M{-r * 1.12:.1f} {-r * 0.15:.1f} Q{-r * 1.22:.1f} {r * 0.85:.1f} {-r * 0.82:.1f} {r * 0.9:.1f} L{r * 0.82:.1f} {r * 0.9:.1f} '
         f'Q{r * 1.22:.1f} {r * 0.85:.1f} {r * 1.12:.1f} {-r * 0.15:.1f}Z" fill="{D}"/>'
         f'<circle cx="0" cy="0" r="{r}" fill="{W}"/>'
         f'<path d="M{-r * 1.06:.1f} {r * 0.25:.1f} C{-r * 1.15:.1f} {-r * 1.45:.1f} {r * 1.15:.1f} {-r * 1.45:.1f} {r * 1.06:.1f} {r * 0.35:.1f} '
         f'Q{r * 0.98:.1f} {-r * 0.05:.1f} {r * 0.72:.1f} {-r * 0.12:.1f} Q{r * 0.2:.1f} {-r * 0.32:.1f} {px + r * 0.08:.1f} {-r * 0.86:.1f} '
         f'Q{-r * 0.7:.1f} {-r * 0.55:.1f} {-r * 0.86:.1f} {r * 0.25:.1f}Z" fill="{D}"/>')
    for sx in (-1, 1):
        x = sx * r * 0.36
        lift = r * 0.09 if sx < 0 else 0
        o += (f'<ellipse cx="{x:.1f}" cy="{r * 0.12:.1f}" rx="{r * 0.11:.1f}" ry="{r * 0.15:.1f}" fill="{NV}"/>'
              f'<path d="M{x - r * 0.14:.1f} {-r * 0.14 - lift:.1f} Q{x:.1f} {-r * 0.25 - lift:.1f} {x + r * 0.14:.1f} {-r * 0.15 - lift:.1f}" stroke="{NV}" stroke-width="{r * 0.06:.1f}" fill="none"{RC}/>')
    nw = r * 0.18 * nose
    o += (f'<path d="M{-nw:.1f} {r * 0.3:.1f} Q{-nw:.1f} {r * 0.42:.1f} {-nw * 0.4:.1f} {r * 0.4:.1f} Q0 {r * 0.45:.1f} {nw * 0.4:.1f} {r * 0.4:.1f} Q{nw:.1f} {r * 0.42:.1f} {nw:.1f} {r * 0.3:.1f}" stroke="{NV}" stroke-width="{r * 0.05:.1f}" fill="none"{RC}/>'
          f'<circle cx="{r * 0.48:.1f}" cy="{r * 0.5:.1f}" r="{r * 0.055:.1f}" fill="{D}"/>')
    if mood == "smile":
        o += f'<path d="M{-r * 0.22:.1f} {r * 0.48:.1f} Q{-r * 0.02:.1f} {r * 0.72:.1f} {r * 0.18:.1f} {r * 0.57:.1f}" stroke="{NV}" stroke-width="{r * 0.07:.1f}" fill="none"{RC}/>'
    else:
        o += f'<path d="M{-r * 0.16:.1f} {r * 0.6:.1f} Q0 {r * 0.6:.1f} {r * 0.16:.1f} {r * 0.64:.1f}" stroke="{NV}" stroke-width="{r * 0.065:.1f}" fill="none"{RC}/>'
    return f'<g transform="translate({cx} {cy}){" scale(-1 1)" if flip else ""}">{o}</g>'


def phone(x, y, w, h, screen=N):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="34" fill="{W}"/>'
            f'<rect x="{x + 14}" y="{y + 40}" width="{w - 28}" height="{h - 80}" rx="12" fill="{screen}"/>'
            f'<circle cx="{x + w / 2}" cy="{y + 20}" r="7" fill="{screen}"/>')


# ---------- ba lý do (dùng lại kiểu video trước) ----------
def box(x, y, num, hi=False):
    return (f'<rect x="{x}" y="{y}" width="150" height="150" rx="24" fill="{Y if hi else W}" fill-opacity="{1 if hi else 0.9}"/>'
            f'<text x="{x + 75}" y="{y + 108}" font-family="{FONT}" font-size="96" font-weight="800" text-anchor="middle" fill="{NV}">{num}</text>')


A["A-BA-LY-DO"] = svg(BV, box(40, 120, "1"), box(225, 120, "2"), box(410, 120, "3", True),
    g("q", f'<text x="485" y="470" font-family="{FONT}" font-size="200" font-weight="800" text-anchor="middle" fill="{O}">?</text>'),
    g("spark", star4(560, 110, 22, W) + star4(400, 100, 16, W) + star4(580, 300, 14, W)))

# ---------- lớp phủ trên cảnh gương / mặt lớn (toạ độ 540×960) ----------
A["A-MUI-TEN-LAT"] = svg(VB, g("arrow",
    f'<path d="M140 235 Q270 185 400 235" stroke="{Y}" stroke-width="12" fill="none"{RC}/>'
    + arrow(170, 222, 138, 236, Y, 12, 24) + arrow(370, 222, 402, 236, Y, 12, 24)))
A["A-TIM"] = svg(VB, g("heart", f'<g transform="translate(420 215) scale(2.2)"><path d="M0 8 C-12 -6 -30 2 -22 18 C-16 28 0 36 0 40 C0 36 16 28 22 18 C30 2 12 -6 0 8Z" fill="{O}"/></g>'
                                + star4(470, 170, 16, Y) + star4(372, 190, 12, Y)))
FC, FS = (270, 440), 1.6                       # tâm đầu và tỉ lệ trong canh.mat()
sp = lambda x, y, flip: (FC[0] + FS * (-x if flip else x), FC[1] + FS * y)
SPOTS = [(-52, -72, 48), (-36, -30, 30), (48, 50, 24), (-22, 46, 26)]    # ngôi tóc+kẹp, lông mày cao, nốt ruồi, khoé miệng (chiều thật, r=100)


def rings(flip):
    return "".join(f'<circle cx="{sp(x, y, flip)[0]:.0f}" cy="{sp(x, y, flip)[1]:.0f}" r="{rr * FS:.0f}" fill="none" stroke="{Y}" stroke-width="8" stroke-dasharray="18 12"{RC}/>' for x, y, rr in SPOTS)


A["A-KHOANH"] = svg(VB, g("rings", rings(True)))
A["A-KHOANH-LAT"] = svg(VB, g("rings", rings(False)))
A["A-TRUC"] = svg(VB, g("left", f'<path d="M270 250 A160 190 0 0 0 270 630Z" fill="{W}" fill-opacity="0.28"/>'),
                   g("right", f'<path d="M270 250 A160 190 0 0 1 270 630Z" fill="{Y}" fill-opacity="0.25"/>'),
                   g("line", f'<path d="M270 200 L270 700" stroke="{Y}" stroke-width="8" stroke-dasharray="22 14"{RC}/>'))
A["A-MAT-VA-MAY"] = svg("0 0 600 180",
    f'<rect x="10" y="10" width="580" height="160" rx="40" fill="{NV}" fill-opacity="0.88"/>',
    g("icons", f'<path d="M60 90 Q130 30 200 90 Q130 150 60 90Z" fill="{W}"/><circle cx="130" cy="90" r="26" fill="{NV}"/>'
               f'<rect x="250" y="55" width="120" height="80" rx="14" fill="{W}"/><rect x="285" y="40" width="40" height="20" rx="6" fill="{W}"/><circle cx="310" cy="95" r="26" fill="{NV}"/>'),
    g("arrow", arrow(400, 90, 540, 90, Y, 12, 24)))

# ---------- giơ tay phải trước gương ----------
A["A-GIO-TAY"] = svg(BV,
    f'<rect x="110" y="340" width="120" height="230" rx="30" fill="{O}"/><circle cx="170" cy="270" r="70" fill="{D}"/>'
    f'<path d="M120 360 Q95 450 110 540" stroke="{O}" stroke-width="34" fill="none"{RC}/>',
    g("armL", f'<path d="M222 360 Q270 290 262 190" stroke="{O}" stroke-width="34" fill="none"{RC}/><circle cx="262" cy="178" r="26" fill="{W}"/>'),
    f'<rect x="330" y="110" width="240" height="510" rx="40" fill="{W}" fill-opacity="0.1" stroke="{W}" stroke-width="10"/>'
    f'<rect x="395" y="330" width="110" height="210" rx="28" fill="{O}"/><circle cx="450" cy="265" r="62" fill="{W}"/>'
    f'<path d="M392 250 Q400 190 450 192 Q505 190 512 250 Q480 215 450 222 Q420 215 392 250Z" fill="{D}"/>'
    f'<ellipse cx="430" cy="272" rx="8" ry="11" fill="{NV}"/><ellipse cx="470" cy="272" rx="8" ry="11" fill="{NV}"/>'
    f'<path d="M403 350 Q380 430 392 520" stroke="{O}" stroke-width="32" fill="none"{RC}/>',
    g("armR", f'<path d="M497 350 Q545 285 535 190" stroke="{O}" stroke-width="32" fill="none"{RC}/><circle cx="535" cy="178" r="24" fill="{W}"/>'))

# ---------- lịch: ngày nào cũng soi gương ----------
cells = "".join(f'<rect x="{90 + c * 62}" y="{250 + rr * 120}" width="52" height="100" rx="10" fill="{W}"/>'
                f'<ellipse cx="{116 + c * 62}" cy="{300 + rr * 120}" rx="16" ry="24" fill="none" stroke="{N}" stroke-width="6"/>' for rr in range(3) for c in range(7))
A["A-LICH"] = svg(BV, g("cal", f'<rect x="70" y="150" width="460" height="80" rx="16" fill="{O}"/>' + cells),
    g("marks", "".join(f'<path d="M{104 + c * 62} {302 + rr * 120} L{114 + c * 62} {314 + rr * 120} L{132 + c * 62} {288 + rr * 120}" stroke="{Y}" stroke-width="7" fill="none"{RC}/>' for rr in range(3) for c in range(7))))

# ---------- hai tấm ảnh: thật và lật ----------
def photo(x, y, flip, w=230, h=290):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{W}"/><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 70}" fill="{N}"/>'
            + face_icon(x + w / 2, y + 14 + (h - 70) * 0.52, 62, flip))


A["A-HAI-ANH"] = svg(BV, g("p1", photo(40, 170, False)), g("p2", photo(330, 170, True)))
A["A-CHON"] = svg(BV, g("ticks", "".join(f'<circle cx="{cx}" cy="530" r="44" fill="{Y}"/><path d="M{cx - 20} 530 L{cx - 4} 548 L{cx + 22} 512" stroke="{NV}" stroke-width="10" fill="none"{RC}/>' for cx in (155, 445))))
A["A-NOI"] = svg(BV, g("links",
    f'<ellipse cx="445" cy="85" rx="34" ry="46" fill="none" stroke="{W}" stroke-width="9"/><path d="M445 135 L445 165" stroke="{Y}" stroke-width="8" stroke-dasharray="12 10"{RC}/>'
    f'<path d="M105 85 Q155 40 205 85 Q155 130 105 85Z" fill="{W}"/><circle cx="155" cy="85" r="18" fill="{NV}"/><path d="M155 120 L155 165" stroke="{Y}" stroke-width="8" stroke-dasharray="12 10"{RC}/>'))

# ---------- điện thoại: tự chụp ----------
A["A-DIEN-THOAI"] = svg(BV, g("hold", phone(190, 110, 220, 440) +
    f'<path d="M230 700 L235 560 Q236 520 270 515 L400 515 Q432 518 430 560 L420 700Z" fill="{D}"/>'
    + "".join(f'<rect x="388" y="{y}" width="52" height="40" rx="20" fill="{D}"/>' for y in (330, 380, 430, 478))
    + f'<path d="M238 560 Q190 520 180 440" stroke="{D}" stroke-width="40" fill="none"{RC}/>'),
    g("cam", f'<circle cx="300" cy="130" r="20" fill="none" stroke="{Y}" stroke-width="7"/>' + star4(345, 95, 18, Y)))

# ---------- sơ đồ nhìn ngang: gần ống kính thì to ra ----------
HEAD = (f'<path d="M300 150 Q470 120 500 300 Q520 450 420 520 L420 600 L300 600 L300 520 Q260 500 262 440 L240 420 Q250 390 236 370 '
        f'L214 352 L240 320 Q250 250 300 150Z" fill="{W}"/><path d="M300 150 Q470 120 500 300 Q470 230 380 210 Q330 200 300 150Z" fill="{D}"/>'
        f'<ellipse cx="420" cy="330" rx="22" ry="34" fill="{D}" fill-opacity="0.5"/>')
A["A-TIA"] = svg(BV, HEAD, f'<rect x="70" y="250" width="34" height="200" rx="12" fill="{O}"/><circle cx="104" cy="350" r="8" fill="{W}"/>',
    g("dist", arrow(124, 480, 200, 480, Y, 8, 16) + arrow(200, 480, 124, 480, Y, 8, 16)))
A["A-TIA-SANG"] = svg(BV, g("rays", f'<path d="M214 352 L108 350 M420 330 L108 350" stroke="{O}" stroke-width="7" stroke-dasharray="16 10"{RC}/>'),
    g("nose", f'<circle cx="228" cy="355" r="38" fill="none" stroke="{Y}" stroke-width="9"/>'))

# ---------- so mặt chụp gần và chụp xa ----------
A["A-SO-SANH"] = svg(BV, g("near", face_icon(160, 330, 105, nose=1.3)), g("far", face_icon(440, 330, 105, nose=1.0)))
A["A-DO"] = svg(BV, g("bars", "".join(f'<path d="M{cx - w:.0f} 392 L{cx + w:.0f} 392 M{cx - w:.0f} 378 L{cx - w:.0f} 406 M{cx + w:.0f} 378 L{cx + w:.0f} 406" stroke="{O}" stroke-width="11"{RC}/>'
                                       for cx, w in ((160, 105 * 0.18 * 1.3), (440, 105 * 0.18)))))

# ---------- để xa rồi phóng to ----------
A["A-XA-RA"] = svg(BV, face_icon(130, 520, 80),
    f'<rect x="400" y="100" width="150" height="250" rx="26" fill="{W}"/><rect x="412" y="130" width="126" height="190" rx="10" fill="{NV}"/>',
    g("zoom", f'<circle cx="465" cy="215" r="34" fill="none" stroke="{Y}" stroke-width="9"/><path d="M490 240 L515 265" stroke="{Y}" stroke-width="10"{RC}/>'
              f'<path d="M465 198 L465 232 M448 215 L482 215" stroke="{Y}" stroke-width="8"{RC}/>'),
    g("dash", arrow(220, 450, 390, 330, Y, 9, 20) + arrow(390, 330, 220, 450, Y, 9, 20)))

# ---------- xem trước như gương, ảnh lưu thì lật ----------
A["A-XEM-TRUOC"] = svg(BV, g("ph", phone(40, 120, 220, 460) + face_icon(150, 330, 72, True)))
A["A-ANH-LUU"] = svg(BV, g("arrow", arrow(272, 350, 332, 350, W, 12, 22)), g("saved", phone(340, 120, 220, 460) + face_icon(450, 330, 72, False)))
A["A-LAT-ANH"] = svg(BV, phone(40, 120, 220, 460), face_icon(150, 330, 72, False),
    g("flip", f'<path d="M270 300 Q300 260 330 300" stroke="{W}" stroke-width="9" fill="none"{RC}/>' + arrow(318, 286, 332, 302, W, 9, 16)
              + f'<path d="M330 400 Q300 440 270 400" stroke="{W}" stroke-width="9" fill="none"{RC}/>' + arrow(282, 414, 268, 398, W, 9, 16)),
    g("after", phone(340, 120, 220, 460) + face_icon(450, 330, 72, True)
               + f'<circle cx="530" cy="560" r="40" fill="{W}"/><path d="M512 560 L526 576 L550 544" stroke="{NV}" stroke-width="10" fill="none"{RC}/>'))

# ---------- não nhớ mặt mình đẹp hơn ----------
A["A-NAO-MAT"] = svg(BV,
    f'<path d="M110 520 Q70 420 140 370 Q160 300 240 310 Q300 270 350 320 Q430 330 420 420 Q450 500 380 540 Q320 590 240 570 Q160 590 110 520Z" fill="{W}"/>'
    f'<path d="M160 400 Q200 380 230 410 Q260 440 300 410 M150 480 Q200 460 240 490 Q290 520 340 480 M260 340 Q250 380 280 390" stroke="{N}" stroke-width="10" fill="none"{RC}/>',
    g("bubble", f'<circle cx="400" cy="300" r="14" fill="{W}"/><circle cx="430" cy="255" r="22" fill="{W}"/>'
                f'<circle cx="460" cy="160" r="110" fill="{N}" stroke="{W}" stroke-width="8"/>' + face_icon(460, 165, 62)))

# ---------- dãy mặt: kém hơn → đẹp hơn ----------
XS = (70, 185, 300, 415, 530)
row = "".join(face_icon(x, 330, 46, mood="flat" if i < 2 else "smile") for i, x in enumerate(XS))
A["A-DAY-MAT"] = svg(BV, g("row", row), f'<circle cx="300" cy="330" r="66" fill="none" stroke="{W}" stroke-width="6" stroke-dasharray="12 10"/>',
    g("spark", star4(395, 255, 14, Y) + star4(440, 262, 10, Y) + star4(510, 250, 18, Y) + star4(560, 270, 12, Y)),
    g("ptr", flow("M70 450 L530 450")))
A["A-CHON-DEP"] = svg(BV, g("pick", f'<circle cx="415" cy="330" r="70" fill="none" stroke="{Y}" stroke-width="10"/>'
                                    + arrow(415, 470, 415, 410, Y, 10, 20) + star4(470, 250, 20, W) + star4(360, 260, 14, W)))

# ---------- kết ----------
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-BA-LY-DO": ["q", "spark"], "A-MUI-TEN-LAT": ["arrow"], "A-TIM": ["heart"], "A-KHOANH": ["rings"], "A-KHOANH-LAT": ["rings"],
          "A-TRUC": ["left", "right", "line"], "A-MAT-VA-MAY": ["icons", "arrow"], "A-GIO-TAY": ["armL", "armR"], "A-LICH": ["cal", "marks"],
          "A-CHON": ["ticks"], "A-NOI": ["links"], "A-DIEN-THOAI": ["hold", "cam"], "A-TIA": ["dist"], "A-TIA-SANG": ["rays", "nose"], "A-DO": ["bars"], "A-HAI-ANH": ["p1", "p2"], "A-SO-SANH": ["near", "far"], "A-XEM-TRUOC": ["ph"],
          "A-XA-RA": ["zoom", "dash"], "A-ANH-LUU": ["arrow", "saved"], "A-LAT-ANH": ["flip", "after"], "A-NAO-MAT": ["bubble"],
          "A-DAY-MAT": ["row", "spark", "ptr"], "A-CHON-DEP": ["pick"], "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-BA-LY-DO": [TW("q", 0.2, 0.7), TW("spark", 0.0, 0.6)],
    "A-MUI-TEN-LAT": [BOB("arrow", 0, 14, 0.9)], "A-TIM": [BOB("heart", 10, 0, 0.8)],
    "A-KHOANH": [TW("rings", 0.2, 0.9)], "A-KHOANH-LAT": [TW("rings", 0.2, 0.9)],
    "A-TRUC": [TW("left", 0.1, 1.2), TW("right", 0.1, 1.6), TW("line", 0.4, 0.8)],
    "A-MAT-VA-MAY": [BOB("arrow", 0, 14, 0.8)],
    "A-GIO-TAY": [BOB("armL", 10, 0, 0.9), BOB("armR", 10, 0, 0.9)],
    "A-LICH": [BOB("cal", 12, 0, 1.3), TW("marks", 0.0, 1.0)],
    "A-CHON": [TW("ticks", 0.4, 0.8)], "A-NOI": [TW("links", 0.3, 1.0)],
    "A-DIEN-THOAI": [BOB("hold", 12, 6, 1.2), TW("cam", 0.1, 0.7)],
    "A-TIA": [BOB("dist", 0, 8, 1.0)], "A-TIA-SANG": [TW("rays", 0.2, 0.8), TW("nose", 0.2, 1.1)],
    "A-DO": [TW("bars", 0.0, 0.8)], "A-HAI-ANH": [BOB("p1", 12, 0, 1.3), BOB("p2", 12, 0, 1.6)], "A-SO-SANH": [BOB("near", 12, 0, 1.2), BOB("far", 12, 0, 1.5)], "A-XEM-TRUOC": [BOB("ph", 12, 0, 1.3)],
    "A-XA-RA": [TW("zoom", 0.2, 0.9), TW("dash", 0.1, 1.3)],
    "A-ANH-LUU": [BOB("arrow", 0, 12, 0.8), TW("saved", 0.6, 1.2)],
    "A-LAT-ANH": [TW("flip", 0.2, 0.8), TW("after", 0.5, 1.4)],
    "A-NAO-MAT": [BOB("bubble", 10, 0, 1.4)],
    "A-DAY-MAT": [BOB("row", 10, 0, 1.2), TW("spark", 0.0, 0.7), DOT("ptr", Y, 14, 120, 1.2)],
    "A-CHON-DEP": [TW("pick", 0.3, 0.8)],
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
