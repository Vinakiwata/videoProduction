#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Đạp xe 20 phút, não bạn bật chế độ học' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình), sơ đồ cao viewBox 600×700. Cảnh (kind=scene): canh.py.
Lớp phủ trên cảnh dùng chung toạ độ 540×960 của canh.py; lớp phủ trên sơ đồ dùng chung viewBox 600×700 của sơ đồ nền.
Chạy: python3 projects/dap-xe-che-do-hoc/06_animation/_src/ve_hinh.py [thư_mục_ra]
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




def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def brain(cx, cy, s, fill=W, fold=N):
    """Bộ não nhìn nghiêng (cùng hình ở mọi sơ đồ)."""
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-150 60 Q-190 -20 -130 -70 Q-110 -140 -30 -130 Q30 -170 80 -120 Q160 -110 150 -30 Q180 40 110 80 Q60 130 -20 110 Q-100 130 -150 60Z" fill="{fill}"/>'
            f'<path d="M-100 -30 Q-60 -50 -30 -20 Q0 10 40 -20 M-110 40 Q-60 20 -20 50 Q30 80 80 40 M-10 -110 Q-20 -70 10 -60 M90 -80 Q70 -40 110 -20" stroke="{fold}" stroke-width="10" fill="none"{RC}/></g>')


def bike_icon(cx, cy, s, col=W, acc=Y):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><circle cx="-60" cy="30" r="40" fill="none" stroke="{col}" stroke-width="10"/>'
            f'<circle cx="60" cy="30" r="40" fill="none" stroke="{col}" stroke-width="10"/>'
            f'<path d="M-60 30 L-10 30 L35 -30 L-30 -30 Z M-10 30 L-35 -50 M35 -30 L60 30 M30 -45 L50 -45" stroke="{acc}" stroke-width="9" fill="none"{RC}/>'
            f'<path d="M-50 -52 L-20 -52" stroke="{col}" stroke-width="10"{RC}/></g>')


def book_icon(cx, cy, s, col=W, line=N):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-70 -40 Q-35 -55 0 -40 Q35 -55 70 -40 L70 40 Q35 25 0 40 Q-35 25 -70 40Z" fill="{col}"/>'
            f'<path d="M0 -40 L0 40" stroke="{line}" stroke-width="5"/>'
            + "".join(f'<path d="M{x0} {y} L{x0 + 45} {y - 5}" stroke="{line}" stroke-width="4"/>' for x0 in (-60, 12) for y in (-15, 0, 15))
            + "</g>")


def clock_icon(cx, cy, r, face=W, tick=NV, arc=Y, hand=O, frac=1 / 3, hand_layer=None):
    a1 = -90 + 360 * frac
    x1, y1 = cx + r * 0.8 * math.cos(math.radians(a1)), cy + r * 0.8 * math.sin(math.radians(a1))
    big = 1 if frac > 0.5 else 0
    sector = f'<path d="M{cx} {cy} L{cx} {cy - r * 0.8:.1f} A{r * 0.8:.1f} {r * 0.8:.1f} 0 {big} 1 {x1:.1f} {y1:.1f} Z" fill="{arc}"/>'
    ticks = "".join(f'<path d="M{cx + r * 0.86 * math.cos(math.radians(a)):.1f} {cy + r * 0.86 * math.sin(math.radians(a)):.1f} L{cx + r * 0.96 * math.cos(math.radians(a)):.1f} {cy + r * 0.96 * math.sin(math.radians(a)):.1f}" stroke="{tick}" stroke-width="6"{RC}/>' for a in range(0, 360, 30))
    body = (f'<rect x="{cx - 14}" y="{cy - r - 30}" width="28" height="24" rx="6" fill="{face}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{face}"/>' + sector + ticks)
    h = f'<path d="M{cx} {cy} L{cx} {cy - r * 0.7:.1f}" stroke="{hand}" stroke-width="9"{RC}/><circle cx="{cx}" cy="{cy}" r="10" fill="{hand}"/>'
    return body + (g(hand_layer, h) if hand_layer else h)


# ---------- lớp phủ: bong bóng ý nghĩ có bộ não sáng (toạ độ cảnh A-DAP-XE 540×960) ----------
A["A-NAO-NHO"] = svg(VB,
    g("bubble", f'<circle cx="370" cy="330" r="7" fill="{W}"/><circle cx="384" cy="314" r="10" fill="{W}"/>'
                f'<circle cx="448" cy="300" r="64" fill="{NV}" stroke="{W}" stroke-width="7"/>' + brain(448, 303, 0.33)),
    g("glow", f'<circle cx="448" cy="300" r="78" fill="none" stroke="{Y}" stroke-width="8" stroke-dasharray="16 12"/>'
              + star4(516, 244, 13, Y) + star4(384, 244, 10, Y) + star4(518, 360, 10, Y)))

# ---------- não bật công tắc ----------
A["A-NAO-BAT"] = svg(BV, brain(300, 250, 1.25),
    f'<rect x="200" y="470" width="200" height="90" rx="45" fill="{W}"/>',
    g("knob", f'<circle cx="355" cy="515" r="36" fill="{Y}"/>'),
    g("spark", star4(140, 120, 24, Y) + star4(470, 110, 20, Y) + star4(500, 330, 16, Y) + star4(100, 330, 16, Y)),
    g("ring", f'<path d="M300 40 Q470 40 520 200" stroke="{Y}" stroke-width="9" fill="none" stroke-dasharray="18 14"{RC}/>'
              f'<path d="M300 40 Q130 40 80 200" stroke="{Y}" stroke-width="9" fill="none" stroke-dasharray="18 14"{RC}/>'))

# ---------- đồng hồ 20 phút ----------
A["A-DONG-HO"] = svg(BV, clock_icon(300, 380, 210, hand_layer="hand"))

# ---------- tim bơm máu lên não ----------
VES = "M300 560 C300 470 200 430 220 330 C235 260 300 260 300 210"
A["A-TIM-NAO"] = svg(BV, brain(300, 140, 0.95),
    f'<path d="{VES}" stroke="{W}" stroke-opacity="0.35" stroke-width="30" fill="none"{RC}/>',
    g("heart", f'<g transform="translate(300 585) scale(3.2)"><path d="M0 8 C-12 -6 -30 2 -22 18 C-16 28 0 36 0 40 C0 36 16 28 22 18 C30 2 12 -6 0 8Z" fill="{O}"/></g>'),
    g("blood", flow(VES)))

# ---------- tế bào thần kinh + BDNF ----------
def neuron(cx, cy, s, flip=1):
    arms = "".join(f'<path d="M{cx} {cy} L{cx + flip * s * dx} {cy + s * dy}" stroke="{W}" stroke-width="{12 * s:.0f}"{RC}/>' for dx, dy in ((-70, -60), (-80, 10), (-60, 70), (-20, -85)))
    axon = f'<path d="M{cx} {cy} Q{cx + flip * s * 80} {cy + s * 40} {cx + flip * s * 140} {cy + s * 20}" stroke="{W}" stroke-width="{12 * s:.0f}" fill="none"{RC}/>'
    return arms + axon + f'<circle cx="{cx}" cy="{cy}" r="{34 * s:.0f}" fill="{W}"/><circle cx="{cx}" cy="{cy}" r="{14 * s:.0f}" fill="{N}"/>'


DROPS = "".join(f'<path d="M{x} {y} Q{x - 14} {y + 22} {x} {y + 30} Q{x + 14} {y + 22} {x} {y}Z" fill="{Y}"/>' for x, y in ((180, 60), (300, 20), (420, 70), (250, 140), (360, 120), (470, 160), (130, 180)))
A["A-TE-BAO"] = svg(BV, neuron(150, 420, 1.3, 1), neuron(470, 420, 1.3, -1), g("drops", DROPS))
A["A-KET-NOI"] = svg(BV, g("link", f'<path d="M332 446 Q310 500 288 446" stroke="{O}" stroke-width="16" fill="none"{RC}/>'
                                   f'<path d="M332 446 L300 420 L288 446" stroke="{O}" stroke-width="12" fill="none"{RC}/>'),
                     g("spark", star4(310, 395, 22, Y) + star4(260, 500, 14, Y) + star4(360, 500, 14, Y)))

# ---------- thí nghiệm 1: 20 phút đi bộ nhanh → đọc hiểu ----------
A["A-COT-DOC"] = svg(BV, f'<path d="M70 600 L540 600" stroke="{W}" stroke-width="8"{RC}/>',
    f'<rect x="120" y="400" width="140" height="200" rx="14" fill="{W}" fill-opacity="0.55"/>',
    g("tall", f'<rect x="340" y="230" width="140" height="370" rx="14" fill="{Y}"/>' + book_icon(410, 170, 0.8, W, NV)),
    g("up", arrow(410, 400, 410, 300, NV, 14, 30)))

# ---------- thí nghiệm 2: học từ mới nhanh hơn 20% ----------
A["A-THANH-TU"] = svg(BV,
    f'<rect x="60" y="220" width="480" height="60" rx="30" fill="{W}" fill-opacity="0.3"/>'
    f'<rect x="60" y="420" width="480" height="60" rx="30" fill="{W}" fill-opacity="0.3"/>'
    f'<path d="M444 180 L444 520" stroke="{W}" stroke-width="6" stroke-dasharray="14 10"/>'
    f'<path d="M540 180 L540 520" stroke="{W}" stroke-width="6" stroke-dasharray="14 10"/>',
    g("slow", f'<rect x="60" y="220" width="480" height="60" rx="30" fill="{W}"/>' + flow("M90 250 L520 250")),
    g("fast", f'<rect x="60" y="420" width="384" height="60" rx="30" fill="{Y}"/>' + flow("M90 450 L424 450")),
    g("flag", f'<path d="M444 380 L444 330 L490 345 L444 360" fill="{O}" stroke="{O}" stroke-width="4"{RC}/>'))

# ---------- thí nghiệm 3: đạp sau 4 tiếng ----------
A["A-BON-TIENG"] = svg(BV,
    g("row1", book_icon(80, 170, 0.6) + arrow(140, 170, 205, 170, W, 8, 16) + bike_icon(280, 165, 0.6, W, W)
              + arrow(345, 170, 410, 170, W, 8, 16) + brain(490, 170, 0.32)),
    f'<rect x="20" y="300" width="560" height="4" fill="{W}" fill-opacity="0.4"/>',
    book_icon(70, 470, 0.55) + arrow(125, 470, 160, 470, Y, 8, 16) + clock_icon(215, 470, 48, hand=NV, frac=1 / 6)
    + arrow(270, 470, 305, 470, Y, 8, 16) + bike_icon(370, 465, 0.55, W, Y) + arrow(430, 470, 460, 470, Y, 8, 16) + brain(525, 470, 0.3),
    g("check", f'<circle cx="525" cy="575" r="38" fill="{Y}"/><path d="M507 575 L521 591 L545 559" stroke="{NV}" stroke-width="10" fill="none"{RC}/>'))

# ---------- công thức: đạp 20 phút rồi học ----------
A["A-CONG-THUC"] = svg(BV, g("bike", bike_icon(150, 260, 1.1, W, Y)), clock_icon(450, 250, 95, hand=NV),
    g("arrow", arrow(300, 420, 300, 500, Y, 14, 30)), book_icon(300, 590, 1.2, W, N))

# ---------- sáng học, chiều đạp ----------
def sun(cx, cy, r, col):
    rays = "".join(f'<path d="M{cx + r * 1.3 * math.cos(math.radians(a)):.0f} {cy + r * 1.3 * math.sin(math.radians(a)):.0f} L{cx + r * 1.65 * math.cos(math.radians(a)):.0f} {cy + r * 1.65 * math.sin(math.radians(a)):.0f}" stroke="{col}" stroke-width="10"{RC}/>' for a in range(0, 360, 45))
    return rays + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{col}"/>'


A["A-SANG-CHIEU"] = svg(BV, f'<path d="M300 80 L300 640" stroke="{W}" stroke-width="5" stroke-dasharray="14 12"/>',
    g("sun1", sun(150, 200, 60, Y)), book_icon(150, 470, 1.0),
    g("sun2", sun(450, 200, 60, O)), bike_icon(450, 470, 0.95, W, Y))

# ---------- kết ----------
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-NAO-NHO": ["bubble", "glow"], "A-NAO-BAT": ["knob", "spark", "ring"], "A-DONG-HO": ["hand"], "A-TIM-NAO": ["heart", "blood"],
          "A-TE-BAO": ["drops"], "A-KET-NOI": ["link", "spark"], "A-COT-DOC": ["tall", "up"], "A-THANH-TU": ["slow", "fast", "flag"],
          "A-BON-TIENG": ["row1", "check"], "A-CONG-THUC": ["bike", "arrow"], "A-SANG-CHIEU": ["sun1", "sun2"],
          "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-NAO-NHO": [BOB("bubble", 8, 0, 1.4), TW("glow", 0.2, 0.8)],
    "A-NAO-BAT": [BOB("knob", 0, 10, 0.9), TW("spark", 0.0, 0.7), TW("ring", 0.2, 1.0)],
    "A-DONG-HO": [{"layer": "hand", "recipe": "rotate", "center": [300, 380], "period_s": 2.0}],
    "A-TIM-NAO": [BOB("heart", 12, 0, 0.6), DOT("blood", Y, 14, 70, 0.7)],
    "A-TE-BAO": [{"layer": "drops", "recipe": "fall", "dx": 0, "dy": 700, "period_s": 3.0}],
    "A-KET-NOI": [TW("link", 0.3, 0.8), TW("spark", 0.0, 0.6)],
    "A-COT-DOC": [BOB("tall", 12, 0, 1.2), BOB("up", 14, 0, 0.8)],
    "A-THANH-TU": [DOT("slow", NV, 18, 600, 2.0), DOT("fast", NV, 18, 600, 1.6), BOB("flag", 10, 0, 0.8)],
    "A-BON-TIENG": [TW("row1", 0.4, 1.4), BOB("check", 12, 0, 0.9)],
    "A-CONG-THUC": [BOB("bike", 0, 14, 1.0), BOB("arrow", 12, 0, 0.8)],
    "A-SANG-CHIEU": [BOB("sun1", 12, 0, 1.4), BOB("sun2", 12, 0, 1.8)],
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
