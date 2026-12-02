#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao giọng bạn nghe qua ghi âm lại lạ thế?' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene, có người): canh.py.
Lớp phủ cảnh dùng chung toạ độ 540×960 của canh.py; lớp phủ sơ đồ đầu dùng chung viewBox 600×700 của A-DAU-NGHIENG.
Sơ đồ minh hoạ, không đúng tỉ lệ giải phẫu.
Chạy: python3 projects/giong-ghi-am/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


def sine(x0, x1, yc, amp, cycles, step=4):
    pts = []
    for i in range(int((x1 - x0) / step) + 1):
        x = x0 + i * step
        pts.append(f"{x:.1f} {yc + amp * math.sin((x - x0) / (x1 - x0) * cycles * 2 * math.pi):.1f}")
    return "M" + " L".join(pts)


def spiky(x0, x1, yc, amp, n):
    w = (x1 - x0) / n
    return f"M{x0} {yc} " + " ".join(f"L{x0 + (i + 0.5) * w:.1f} {yc + (-amp if i % 2 else amp) * (0.6 + 0.4 * ((i * 7) % 5) / 4):.1f}" for i in range(n)) + f" L{x1} {yc}"


def bubble(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


def clip(cid, x, y, w, h, *parts):
    return f'<defs><clipPath id="{cid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="24"/></clipPath></defs><g clip-path="url(#{cid})">' + "".join(parts) + "</g>"


# ---------- lớp phủ cảnh phòng ngủ ----------
px, py = canh.PHONE_C
A["A-SONG-MONG"] = svg(VB, g("wave", f'<path d="{spiky(px + 26, 526, py - 6, 26, 22)}" stroke="{W}" stroke-width="5" fill="none"{RC}/>'
                             f'<path d="{spiky(px + 40, 510, py + 40, 16, 18)}" stroke="{Y}" stroke-width="4" fill="none"{RC}/>'))
hx, hy = canh.HEAD_C
A["A-THUNG-PHUY"] = svg(VB,
    g("barrel", f'<path d="M{hx - 120} {hy - 150} Q{hx - 150} {hy} {hx - 120} {hy + 160} L{hx + 120} {hy + 160} Q{hx + 150} {hy} {hx + 120} {hy - 150}Z" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="7" stroke-dasharray="16 12"{RC}/>'
               + "".join(f'<path d="M{hx - 136 + abs(k) * 6} {hy + k * 100} L{hx + 136 - abs(k) * 6} {hy + k * 100}" stroke="{W}" stroke-width="6" stroke-opacity="0.7"{RC}/>' for k in (-1, 1))),
    g("echo", "".join(f'<path d="M{hx + sx * 70} {hy - 40} Q{hx + sx * (92 + k * 16)} {hy} {hx + sx * 70} {hy + 40}" stroke="{O}" stroke-width="6" fill="none" transform="translate({sx * k * 16} 0)"{RC}/>' for sx in (-1, 1) for k in range(3))))

A["A-GIONG-AN"] = svg(VB, g("mine", f'<rect x="312" y="514" width="82" height="30" rx="15" fill="{O}"/><rect x="318" y="520" width="70" height="18" rx="9" fill="{W}" fill-opacity="0.9"/>'),
    g("ask", f'<circle cx="300" cy="470" r="30" fill="{Y}" stroke="{W}" stroke-width="5"/>'
             f'<text x="300" y="486" font-family="{FONT}" font-size="46" font-weight="800" text-anchor="middle" fill="{NV}">?</text>'))

# ---------- điện thoại ghi đúng ----------
A["A-DIEN-THOAI"] = svg(BV,
    g("waves", "".join(f'<path d="M{300 + sx * (150 + k * 46)} {260} Q{300 + sx * (178 + k * 46)} 340 {300 + sx * (150 + k * 46)} 420" stroke="{W}" stroke-width="10" fill="none" stroke-opacity="{0.9 - k * 0.25}"{RC}/>' for sx in (-1, 1) for k in range(3))),
    g("phone", f'<rect x="200" y="110" width="200" height="420" rx="40" fill="{W}"/><rect x="220" y="160" width="160" height="320" rx="14" fill="{N}"/>'
               + "".join(f'<rect x="{236 + k * 22}" y="{320 - h / 2}" width="12" height="{h}" rx="6" fill="{Y}"/>' for k, h in enumerate((40, 90, 150, 70, 120, 60))),
      f'<rect x="270" y="128" width="60" height="12" rx="6" fill="{N}"/>'),
    g("check", f'<circle cx="420" cy="140" r="62" fill="{G}" stroke="{W}" stroke-width="10"/><path d="M392 140 L414 164 L452 116" stroke="{W}" stroke-width="16" fill="none"{RC}/>'))

# ---------- mặt cắt đầu ----------
HEAD = ("M190 700 L180 520 C90 460 70 330 110 230 C160 110 330 60 430 120 C480 150 500 210 490 290 "
        "L530 355 L497 375 L507 405 L494 425 L503 448 C498 490 470 505 440 510 C420 520 400 540 385 560 L395 700Z")
SKULL = "M140 480 C100 360 110 230 185 165 C265 100 390 110 448 175 C478 215 482 260 470 300"
JAW = "M220 470 C270 500 360 510 450 492"
EAR = (260, 335)
COCH = (212, 345)
CORD = (330, 600)


def spiral(cx, cy, r, turns=2.2):
    pts = []
    for i in range(60):
        t = i / 59 * turns * 2 * math.pi
        rr = r * (1 - i / 70)
        pts.append(f"{cx + rr * math.cos(t):.1f} {cy + rr * math.sin(t):.1f}")
    return "M" + " L".join(pts)


A["A-DAU-NGHIENG"] = svg(BV,
    g("head", f'<path d="{HEAD}" fill="{W}" fill-opacity="0.14" stroke="{W}" stroke-width="7"{RC}/>',
      f'<path d="{SKULL}" stroke="{Y}" stroke-width="16" stroke-opacity="0.55" fill="none"{RC}/>',
      f'<path d="{JAW}" stroke="{Y}" stroke-width="14" stroke-opacity="0.55" fill="none"{RC}/>',
      f'<circle cx="430" cy="270" r="13" fill="{W}"/>'),
    g("ear", f'<path d="M{EAR[0] + 6} {EAR[1] - 52} C{EAR[0] - 40} {EAR[1] - 52} {EAR[0] - 44} {EAR[1] + 50} {EAR[0] + 4} {EAR[1] + 56}" stroke="{W}" stroke-width="12" fill="{W}" fill-opacity="0.3"{RC}/>',
      f'<circle cx="{EAR[0] - 4}" cy="{EAR[1]}" r="9" fill="{NV}"/>',
      f'<path d="{spiral(*COCH, 22)}" stroke="{O}" stroke-width="7" fill="none"{RC}/>'),
    g("cord", f'<path d="M{CORD[0] - 22} {CORD[1] - 8} L{CORD[0] + 22} {CORD[1] - 8} M{CORD[0] - 22} {CORD[1] + 8} L{CORD[0] + 22} {CORD[1] + 8}" stroke="{O}" stroke-width="8"{RC}/>'))
AIR = f"M525 430 C600 450 600 575 500 590 C400 605 300 520 {EAR[0] + 8} {EAR[1] + 30}"
BONE = f"M{CORD[0]} {CORD[1] - 14} C{CORD[0] - 10} 520 300 470 270 430 C245 400 226 378 {COCH[0]} {COCH[1] + 6}"
A["A-DUONG-KHI"] = svg(BV, f'<path d="{AIR}" stroke="{W}" stroke-width="5" stroke-opacity="0.45" stroke-dasharray="4 14" fill="none"{RC}/>', g("air", flow(AIR)))
A["A-DUONG-XUONG"] = svg(BV, g("skull", f'<path d="{SKULL}" stroke="{O}" stroke-width="18" fill="none"{RC}/><path d="{JAW}" stroke="{O}" stroke-width="16" fill="none"{RC}/>'),
                         g("hum", "".join(f'<circle cx="{c[0]}" cy="{c[1]}" r="{r}" fill="none" stroke="{Y}" stroke-width="6" stroke-opacity="{op}"/>' for c in (COCH, CORD) for r, op in ((34, 0.9), (54, 0.6), (74, 0.35)))),
                         f'<path d="{BONE}" stroke="{O}" stroke-width="5" stroke-opacity="0.5" stroke-dasharray="4 14" fill="none"{RC}/>', g("bone", flow(BONE)))

# ---------- cột âm ----------
BASE = 590
XS = [70 + k * 62 for k in range(8)]
FULLH = [330, 340, 330, 300, 260, 220, 180, 140]


def bars(hs, col=W):
    return "".join(f'<rect x="{x}" y="{BASE - h}" width="44" height="{h}" rx="12" fill="{col}"/>' for x, h in zip(XS, hs))


def head_icon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 50 L-32 20 C-55 0 -50 -40 -20 -52 C10 -62 40 -45 42 -10 L54 8 L42 14 L44 30 C30 40 15 40 10 50Z" fill="{W}"/>'
            f'<circle cx="-8" cy="-6" r="7" fill="{O}"/></g>')


def mic_icon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-22" y="-60" width="44" height="76" rx="22" fill="{W}"/>'
            f'<path d="M-36 -6 Q-36 36 0 36 Q36 36 36 -6" stroke="{W}" stroke-width="8" fill="none"{RC}/><path d="M0 36 L0 58 M-20 58 L20 58" stroke="{W}" stroke-width="8"{RC}/></g>')


EXTRA = [110, 90, 70, 50]
A["A-COT-TU-NGHE"] = svg(BV, head_icon(90, 90),
    g("bars", bars([h - e for h, e in zip(FULLH[:4], EXTRA)] + FULLH[4:])),
    g("extra", "".join(f'<rect x="{x}" y="{BASE - h - 6}" width="44" height="{e}" rx="12" fill="{O}"/>' for x, h, e in zip(XS, [h - e for h, e in zip(FULLH[:4], EXTRA)], EXTRA))
      + "".join(f'<path d="M{x + 22} {BASE - h - e - 40} L{x + 22} {BASE - h - e - 16} M{x + 10} {BASE - h - e - 28} L{x + 34} {BASE - h - e - 28}" stroke="{Y}" stroke-width="7"{RC}/>' for x, h, e in zip(XS, [h - e for h, e in zip(FULLH[:4], EXTRA)], EXTRA))),
    f'<path d="M50 {BASE + 8} L560 {BASE + 8}" stroke="{W}" stroke-width="6" stroke-opacity="0.6"{RC}/>')
LOW = [70, 90, 110, 150]
A["A-COT-MICRO"] = svg(BV, mic_icon(470, 110),
    g("bars", bars(LOW + FULLH[4:])),
    g("lost", "".join(f'<rect x="{x}" y="{BASE - H}" width="44" height="{H - h - 8}" rx="12" fill="none" stroke="{O}" stroke-width="6" stroke-dasharray="12 9"/>' for x, H, h in zip(XS, FULLH[:4], LOW))),
    f'<path d="M50 {BASE + 8} L560 {BASE + 8}" stroke="{W}" stroke-width="6" stroke-opacity="0.6"{RC}/>')

# ---------- núm vặn âm trầm ----------
KX, KY = 300, 200
ticks = ""
for i in range(11):
    a = math.radians(135 + i * 27)
    c = Y if i < 3 else W
    op = 1 if i < 3 else 0.3
    ticks += f'<path d="M{KX + 128 * math.cos(a):.1f} {KY + 128 * math.sin(a):.1f} L{KX + 150 * math.cos(a):.1f} {KY + 150 * math.sin(a):.1f}" stroke="{c}" stroke-opacity="{op}" stroke-width="12"{RC}/>'
ia = math.radians(190)
arc = []
for i in range(25):
    a = math.radians(-60 - i * 4.2)
    arc.append(f"{KX + 178 * math.cos(a):.1f} {KY + 178 * math.sin(a):.1f}")
ex_, ey_ = map(float, arc[-1].split())
A["A-NUT-BASS"] = svg(BV, g("ticks", ticks),
    g("knob", f'<circle cx="{KX}" cy="{KY + 8}" r="108" fill="{NV}" fill-opacity="0.5"/><circle cx="{KX}" cy="{KY}" r="104" fill="{W}"/>'
              f'<path d="M{KX + 30 * math.cos(ia):.1f} {KY + 30 * math.sin(ia):.1f} L{KX + 86 * math.cos(ia):.1f} {KY + 86 * math.sin(ia):.1f}" stroke="{O}" stroke-width="16"{RC}/>'),
    g("arrow", f'<path d="M{" L".join(arc)}" stroke="{O}" stroke-width="12" fill="none"{RC}/>'
               f'<path d="M{ex_ - 26:.1f} {ey_ - 4:.1f} L{ex_:.1f} {ey_ + 6:.1f} L{ex_ + 4:.1f} {ey_ - 22:.1f}" stroke="{O}" stroke-width="12" fill="none"{RC}/>'),
    f'<path d="M180 500 L220 500 L270 455 L270 625 L220 580 L180 580Z" fill="{W}"/>',
    g("waves", "".join(f'<path d="M{300 + k * 44} 480 Q{330 + k * 44} 540 {300 + k * 44} 600" stroke="{W}" stroke-width="12" stroke-opacity="{0.9 - k * 0.35}" fill="none"{RC}/>' for k in range(3))))


# ---------- thanh đề xi ben ----------
def meter(top_fill, part, up=True):
    out = f'<rect x="240" y="80" width="120" height="540" rx="60" fill="{NV}" stroke="{W}" stroke-width="8"/>'
    out += "".join(f'<path d="M372 {y} L392 {y}" stroke="{W}" stroke-width="5" stroke-opacity="0.6"{RC}/>' for y in range(120, 600, 60))
    out += f'<g id="level"><rect x="256" y="{top_fill}" width="88" height="{604 - top_fill}" rx="44" fill="{W}"/></g>'
    return out


A["A-DB-TANG"] = svg(BV, meter(380, None),
    g("boost", f'<rect x="256" y="140" width="88" height="270" rx="44" fill="{O}"/>'),
    g("arrow", f'<path d="M470 420 L470 200 M430 250 L470 200 L510 250" stroke="{Y}" stroke-width="20" fill="none"{RC}/>'),
    head_icon(110, 360, 1.2), f'<circle cx="98" cy="350" r="16" fill="{Y}"/>')
A["A-DB-GIAM"] = svg(BV, meter(380, None),
    g("lost", f'<rect x="256" y="140" width="88" height="226" rx="44" fill="none" stroke="{O}" stroke-width="7" stroke-dasharray="14 10"/>'),
    g("arrow", f'<path d="M470 180 L470 400 M430 350 L470 400 L510 350" stroke="{Y}" stroke-width="20" fill="none"{RC}/>'),
    head_icon(110, 360, 1.2),
    g("talk", "".join(f'<path d="M{160 + k * 18} {350} Q{172 + k * 18} 372 {160 + k * 18} 394" stroke="{W}" stroke-width="7" fill="none" stroke-opacity="{0.9 - k * 0.3}"{RC}/>' for k in range(3))))

# ---------- tai giữa phóng to ----------
STAP = (352, 330)
A["A-TAI-GIUA"] = svg(BV,
    f'<circle cx="290" cy="310" r="235" fill="{N}" fill-opacity="0.3"/>',
    f'<path d="M80 270 L188 270 M80 370 L188 370" stroke="{W}" stroke-width="10"{RC}/>',
    f'<ellipse cx="200" cy="320" rx="16" ry="78" fill="{W}" fill-opacity="0.85"/>',
    f'<path d="M212 330 L268 252" stroke="{W}" stroke-width="18"{RC}/><circle cx="276" cy="240" r="26" fill="{W}"/>',
    f'<circle cx="326" cy="246" r="24" fill="{W}"/><path d="M330 262 L340 318" stroke="{W}" stroke-width="16"{RC}/>',
    f'<path d="M340 318 L356 340 M332 344 L332 400 M382 344 L382 400 M318 404 L396 404 M330 344 Q357 326 384 344" stroke="{W}" stroke-width="12" fill="none"{RC}/>',
    g("muscle", f'<path d="M360 336 L398 296" stroke="{O}" stroke-width="7"{RC}/><ellipse cx="418" cy="276" rx="34" ry="16" fill="{O}" transform="rotate(-40 418 276)"/>'),
    f'<path d="{spiral(432, 398, 44, 2.4)}" stroke="{O}" stroke-width="11" fill="none"{RC}/>',
    f'<circle cx="290" cy="310" r="235" fill="none" stroke="{Y}" stroke-width="16"/><path d="M130 485 L58 600" stroke="{Y}" stroke-width="34"{RC}/>')

# ---------- hai giọng ----------
A["A-HAI-GIONG"] = svg(BV,
    f'<rect x="30" y="90" width="540" height="210" rx="24" fill="{N}" fill-opacity="0.35" stroke="{Y}" stroke-width="7"/>',
    clip("c1", 30, 90, 540, 210, g("wave1", f'<path d="{sine(-60, 660, 195, 58, 3)}" stroke="{Y}" stroke-width="16" fill="none"{RC}/>')),
    f'<rect x="30" y="440" width="540" height="210" rx="24" fill="{N}" fill-opacity="0.35" stroke="{W}" stroke-width="7"/>',
    clip("c2", 30, 440, 540, 210, g("wave2", f'<path d="{spiky(-60, 660, 545, 50, 46)}" stroke="{W}" stroke-width="6" fill="none"{RC}/>')),
    g("bolt", f'<path d="M318 310 L270 372 L304 372 L280 430 L340 358 L304 358Z" fill="{O}" stroke="{W}" stroke-width="5"{RC}/>'))


# ---------- biểu đồ tự chấm ----------
def star(cx, cy, r, col):
    pts = " ".join(f"{cx + (r if i % 2 == 0 else r * 0.45) * math.cos(math.radians(-90 + i * 36)):.1f},{cy + (r if i % 2 == 0 else r * 0.45) * math.sin(math.radians(-90 + i * 36)):.1f}" for i in range(10))
    return f'<polygon points="{pts}" fill="{col}"{RC}/>'


A["A-BIEU-DO-CHAM"] = svg(BV,
    f'<rect x="110" y="330" width="140" height="260" rx="20" fill="{W}"/>',
    g("tall", f'<rect x="350" y="190" width="140" height="400" rx="20" fill="{Y}"/>'),
    g("star", star(420, 120, 50, W)),
    f'<path d="M60 594 L550 594" stroke="{W}" stroke-width="8"{RC}/>')


# ---------- sóng giọng 1966 ----------
def tape(cx, cy):
    return f'<rect x="{cx - 110}" y="{cy - 62}" width="220" height="124" rx="16" fill="{Y}"/><rect x="{cx - 74}" y="{cy - 28}" width="148" height="56" rx="10" fill="{NV}"/>'


def reel(cx, cy):
    return f'<circle cx="{cx}" cy="{cy}" r="20" fill="{W}"/>' + "".join(f'<path d="M{cx} {cy} L{cx + 14 * math.cos(math.radians(a)):.1f} {cy + 14 * math.sin(math.radians(a)):.1f}" stroke="{NV}" stroke-width="5"{RC}/>' for a in (0, 120, 240))


CARD = f'<rect x="30" y="230" width="540" height="300" rx="24" fill="{W}" fill-opacity="0.08" stroke="{W}" stroke-width="7"/>'
A["A-SONG-EM"] = svg(BV, tape(300, 110), g("reel1", reel(262, 110)), g("reel2", reel(338, 110)), CARD,
    clip("c3", 30, 230, 540, 300, g("wave", f'<path d="{sine(-80, 680, 380, 70, 5)}" stroke="{W}" stroke-width="10" fill="none"{RC}/>')))
JIT = "M250 380 " + " ".join(f"L{250 + i * 5} {380 + (-16 if i % 2 else 16) * (0.5 + 0.5 * ((i * 3) % 4) / 3):.1f}" for i in range(1, 21))
A["A-SONG-RUN"] = svg(BV, tape(300, 110), g("reel1", reel(262, 110)), g("reel2", reel(338, 110)), CARD,
    f'<path d="{sine(40, 250, 380, 70, 1.4)}" stroke="{W}" stroke-width="10" fill="none"{RC}/>',
    f'<path d="{sine(350, 560, 380, -70, 1.4)}" stroke="{W}" stroke-width="10" fill="none"{RC}/>',
    g("jitter", f'<path d="{JIT}" stroke="{O}" stroke-width="8" fill="none"{RC}/>'),
    g("lens", f'<circle cx="300" cy="380" r="88" fill="none" stroke="{Y}" stroke-width="14"/><path d="M362 442 L420 500" stroke="{Y}" stroke-width="22"{RC}/>'))

# ---------- bình luận, nút ----------
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-SONG-MONG": ["wave"], "A-GIONG-AN": ["mine", "ask"], "A-THUNG-PHUY": ["barrel", "echo"], "A-DIEN-THOAI": ["waves", "phone", "check"],
    "A-DAU-NGHIENG": ["head", "ear", "cord"], "A-DUONG-KHI": ["air"], "A-DUONG-XUONG": ["skull", "hum", "bone"],
    "A-COT-TU-NGHE": ["bars", "extra"], "A-COT-MICRO": ["bars", "lost"], "A-NUT-BASS": ["ticks", "knob", "arrow", "waves"],
    "A-DB-TANG": ["level", "boost", "arrow"], "A-DB-GIAM": ["level", "lost", "arrow", "talk"], "A-TAI-GIUA": ["muscle"],
    "A-HAI-GIONG": ["wave1", "wave2", "bolt"], "A-BIEU-DO-CHAM": ["tall", "star"], "A-SONG-EM": ["reel1", "reel2", "wave"],
    "A-SONG-RUN": ["reel1", "reel2", "jitter", "lens"], "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
TW = lambda layer, lo=0.3, p=0.8: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-SONG-MONG": [TW("wave", 0.25, 0.35), {"layer": "wave", "recipe": "bob", "amp": 0, "ax": 10, "period_s": 0.5}],
    "A-GIONG-AN": [TW("mine", 0.3, 0.6), {"layer": "ask", "recipe": "bob", "amp": 12, "ax": 0, "period_s": 0.9}],
    "A-THUNG-PHUY": [TW("echo", 0.15, 0.45), {"layer": "barrel", "recipe": "bob", "amp": 4, "ax": 4, "period_s": 0.6}],
    "A-DIEN-THOAI": [TW("waves", 0.15, 0.7), {"layer": "check", "recipe": "bob", "amp": 10, "ax": 0, "period_s": 1.2}],
    "A-DUONG-KHI": [dict(canh.RIP, layer="air", size=26, width=9, spacing=64, period_s=0.6)],
    "A-DUONG-XUONG": [dict(canh.RIP, layer="bone", size=30, width=11, spacing=46, period_s=0.6, color=O), TW("skull", 0.0, 0.5), TW("hum", 0.0, 0.4)],
    "A-DAU-NGHIENG": [TW("ear", 0.35, 0.7), TW("cord", 0.1, 0.4)],
    "A-COT-TU-NGHE": [TW("extra", 0.2, 0.6), {"layer": "bars", "recipe": "bob", "amp": 6, "ax": 0, "period_s": 0.8}],
    "A-COT-MICRO": [TW("lost", 0.1, 0.6), {"layer": "bars", "recipe": "bob", "amp": 6, "ax": 0, "period_s": 0.8}],
    "A-NUT-BASS": [TW("arrow", 0.15, 0.6), {"layer": "knob", "recipe": "rotate", "center": [KX, KY], "period_s": -16.0}, TW("waves", 0.1, 0.5)],
    "A-DB-TANG": [TW("boost", 0.15, 0.6), {"layer": "arrow", "recipe": "bob", "amp": 28, "ax": 0, "period_s": 0.8}, {"layer": "level", "recipe": "bob", "amp": 10, "ax": 0, "period_s": 0.6}],
    "A-DB-GIAM": [TW("lost", 0.1, 0.6), {"layer": "arrow", "recipe": "bob", "amp": 28, "ax": 0, "period_s": 0.8}, {"layer": "level", "recipe": "bob", "amp": 10, "ax": 0, "period_s": 0.6}, TW("talk", 0.1, 0.4)],
    "A-TAI-GIUA": [TW("muscle", 0.25, 0.5), {"layer": "muscle", "recipe": "bob", "amp": 8, "ax": 8, "period_s": 0.5}],
    "A-HAI-GIONG": [{"layer": "wave1", "recipe": "bob", "amp": 0, "ax": 60, "period_s": 2.4},
                    {"layer": "wave2", "recipe": "bob", "amp": 0, "ax": 30, "period_s": 1.0}, TW("bolt", 0.2, 0.5)],
    "A-BIEU-DO-CHAM": [{"layer": "tall", "recipe": "bob", "amp": 10, "ax": 0, "period_s": 1.2}, TW("star", 0.3, 0.6)],
    "A-SONG-EM": [{"layer": "reel1", "recipe": "rotate", "center": [262, 110], "period_s": 1.6},
                  {"layer": "reel2", "recipe": "rotate", "center": [338, 110], "period_s": 1.6},
                  {"layer": "wave", "recipe": "bob", "amp": 0, "ax": 60, "period_s": 2.0}],
    "A-SONG-RUN": [{"layer": "reel1", "recipe": "rotate", "center": [262, 110], "period_s": 1.6},
                   {"layer": "reel2", "recipe": "rotate", "center": [338, 110], "period_s": 1.6},
                   TW("jitter", 0.2, 0.3), {"layer": "lens", "recipe": "bob", "amp": 8, "ax": 8, "period_s": 1.2}],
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
