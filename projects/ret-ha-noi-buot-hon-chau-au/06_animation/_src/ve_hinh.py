#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Rét Hà Nội 12°C buốt hơn châu Âu 5°C' — khung ngang 960×540 (1920×1080 chia 2).
Cảnh (kind=scene): màu tự nhiên trong scene_colors, phẳng, nét tròn. Nút: màu nhận diện.
Vùng chữ góc trên trái (x 50–560, y 30–130) và góc Khỉ dưới phải (x 760–910, y 320–470) để thoáng.
Chạy: python3 projects/ret-ha-noi-buot-hon-chau-au/06_animation/_src/ve_hinh.py
"""
import math
import random
import re
import sys

sys.dont_write_bytecode = True
from pathlib import Path  # noqa: E402

OUT = Path(__file__).resolve().parents[1] / "assets"
SKY, GSKY, PALE, MIDB = "#4A98D6", "#6F879E", "#8AA6CF", "#5B7DB1"
LL, LF, LD, LDD = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A"
WOOD, WOODD, WATER, BLUE, BLUED, DEEP = "#8A5A2B", "#6B4A2E", "#3FA7E0", "#1F7FC4", "#145A9E", "#0A2A66"
SAND, SANDD, GL, GR, GD, OR, W = "#F2D49B", "#E3BC78", "#B4B4BC", "#8C8C94", "#5E5E66", "#FF7A2F", "#FFFFFF"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
VB = "0 0 960 540"
A, LAYERS, MOTION = {}, {}, {}


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{VB}" preserveAspectRatio="xMidYMid slice">\n' + "\n".join(parts) + "\n</svg>\n"


def g(i, *p):
    return f'<g id="{i}">' + "".join(p) + "</g>"


def rect(x, y, w, h, c, rx=0, op=1):
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{c}" fill-opacity="{op}"/>'


def circ(x, y, r, c, op=1):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}" fill-opacity="{op}"/>'


def line(x1, y1, x2, y2, c, w=6, op=1):
    return f'<path d="M{x1} {y1} L{x2} {y2}" stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" fill="none"{RC}/>'


def arrow(x1, y1, x2, y2, c, w=12, head=24):
    a = math.atan2(y2 - y1, x2 - x1)
    p = [(x2 + head * math.cos(a + s), y2 + head * math.sin(a + s)) for s in (2.6, -2.6)]
    return f'<path d="M{x1} {y1} L{x2} {y2} M{p[0][0]:.0f} {p[0][1]:.0f} L{x2} {y2} L{p[1][0]:.0f} {p[1][1]:.0f}" stroke="{c}" stroke-width="{w}" fill="none"{RC}/>'


def shadow(x, y, rx, ry=8):
    return f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="#0A2A66" fill-opacity="0.25"/>'


def rain(seed=1, n=70, c=W, op=0.45, ln=18):
    r = random.Random(seed)
    return "".join(line(x := r.randint(0, 960), y := r.randint(0, 540), x - 5, y + ln, c, 2.5, op) for _ in range(n))


def snow(seed=2, n=40):
    r = random.Random(seed)
    return "".join(circ(r.randint(0, 960), r.randint(0, 540), r.randint(3, 6), W, 0.9) for _ in range(n))


def therm(x, y, lvl, col=OR, h=150):
    """Nhiệt kế đứng: lvl 0..1 mức chất lỏng."""
    return (rect(x - 14, y, 28, h, W, 14) + circ(x, y + h + 10, 22, W) + circ(x, y + h + 10, 15, col)
            + rect(x - 6, y + h * (1 - lvl) + 6, 12, h * lvl, col, 6)
            + "".join(line(x + 16, y + 20 + k * 26, x + 24, y + 20 + k * 26, GD, 3) for k in range(5)))


def person(x, y, s=1.0, coat=OR, hat=None, scarf=None, mood=0):
    """Người đứng kiểu hoạt hình nhìn nghiêng nhẹ; y = chân."""
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [shadow(0, 0, 34, 7), rect(-16, -58, 13, 58, GD, 6), rect(4, -58, 13, 58, GD, 6),
         f'<path d="M-30 -60 Q-32 -140 0 -142 Q32 -140 30 -60 Z" fill="{coat}"/>',
         rect(-40, -132, 14, 64, coat, 7), rect(26, -132, 14, 64, coat, 7),
         circ(0, -168, 26, SAND), f'<path d="M-26 -172 Q-24 -200 0 -200 Q26 -200 26 -172 Q10 -186 -26 -172Z" fill="{WOODD}"/>',
         circ(-9, -168, 3.5, DEEP), circ(9, -168, 3.5, DEEP),
         f'<path d="M-7 -153 Q0 {-149 - mood * 6} 7 -153" stroke="{WOODD}" stroke-width="3" fill="none"{RC}/>',
         circ(-15, -158, 5, OR, 0.35), circ(15, -158, 5, OR, 0.35)]
    if hat:
        p.append(f'<path d="M-27 -176 Q-26 -208 0 -208 Q26 -208 27 -176Z" fill="{hat}"/>' + circ(0, -210, 7, hat))
    if scarf:
        p.append(rect(-24, -146, 48, 14, scarf, 7) + rect(8, -140, 12, 34, scarf, 6))
    return f'<g {T}>' + "".join(p) + "</g>"


def moto(x, y, s=1.0, coat=OR, cover=False):
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [shadow(0, 4, 90, 9), circ(-62, -22, 26, GD), circ(-62, -22, 11, GL), circ(66, -22, 26, GD), circ(66, -22, 11, GL),
         f'<path d="M-70 -40 Q-40 -78 20 -72 L60 -70 Q84 -60 80 -38 Z" fill="{BLUED}"/>', rect(40, -112, 10, 50, GD, 4),
         line(30, -112, 64, -118, GD, 7),
         f'<path d="M-36 -74 Q-40 -150 -4 -152 Q30 -150 26 -80 Z" fill="{coat}"/>', rect(6, -138, 48, 13, coat, 6),
         circ(-6, -176, 24, SAND), f'<path d="M-32 -178 Q-30 -212 -4 -212 Q24 -212 22 -182 Z" fill="{GL}"/>',
         circ(4, -178, 3.5, DEEP)]
    if cover:
        p.append(rect(-16, -172, 30, 16, W, 7) + rect(-30, -160, 50, 14, OR, 7))
    else:
        p.append(f'<path d="M-24 -150 Q-70 -160 -92 -138" stroke="{OR}" stroke-width="12" fill="none"{RC}/>')
    return f'<g {T}>' + "".join(p) + "</g>"


def bridge(y=330, c=GD):
    p = [rect(0, y, 960, 18, c)]
    for k in range(5):
        x0 = k * 200 - 10
        p.append(f'<path d="M{x0} {y} Q{x0 + 100} {y - 120} {x0 + 200} {y}" stroke="{c}" stroke-width="9" fill="none"/>')
        p += [line(x0 + j * 25, y, x0 + j * 25, y - 120 * (1 - ((j * 25 - 100) / 100) ** 2), c, 4) for j in range(1, 8)]
    return "".join(p)


def house(x, y, w, h, wall, roof):
    return (rect(x, y, w, h, wall) + f'<path d="M{x - 10} {y} L{x + w / 2} {y - h * 0.45} L{x + w + 10} {y} Z" fill="{roof}"/>'
            + "".join(rect(x + 14 + c * (w - 28) / 2, y + 18 + r * 46, (w - 28) / 2 - 10, 30, PALE, 3) for c in range(2) for r in range(int(h // 50))))


def board(extra=""):
    p = [rect(0, 0, 960, 540, SANDD), rect(0, 470, 960, 70, WOODD)]
    p.append(rect(150, 70, 660, 380, WOOD, 12) + rect(166, 86, 628, 348, SAND, 6))
    return "".join(p)


def suspects(lit=None):
    """Bốn ảnh thủ phạm + một ảnh nghi phạm giọt nước trên bảng; dây đỏ nối."""
    pos = [(240, 170), (420, 150), (600, 175), (330, 320), (560, 330)]
    icons = ["drop", "coat", "wind", "house", "body"]
    out = [f'<path d="M{pos[0][0]} {pos[0][1]} L{pos[1][0]} {pos[1][1]} L{pos[2][0]} {pos[2][1]} L{pos[4][0]} {pos[4][1]} L{pos[3][0]} {pos[3][1]} L{pos[1][0]} {pos[1][1]}" stroke="{OR}" stroke-width="4" fill="none"/>']
    for i, ((x, y), ic) in enumerate(zip(pos, icons)):
        op = 1 if (lit is None or i in lit) else 0.45
        out.append(f'<g opacity="{op}">' + rect(x - 52, y - 52, 104, 104, W, 6) + circ(x, y - 58, 7, OR))
        if ic == "drop":
            out.append(f'<path d="M{x} {y - 38} Q{x + 30} {y + 4} {x} {y + 30} Q{x - 30} {y + 4} {x} {y - 38}Z" fill="{WATER}"/>' + rect(x - 22, y - 8, 44, 10, DEEP, 5))
        elif ic == "coat":
            out.append(f'<path d="M{x - 30} {y + 34} L{x - 26} {y - 20} L{x - 10} {y - 32} L{x + 10} {y - 32} L{x + 26} {y - 20} L{x + 30} {y + 34}Z" fill="{SANDD}"/>' + circ(x + 14, y + 10, 7, WATER))
        elif ic == "wind":
            out.append("".join(f'<path d="M{x - 34} {y - 18 + k * 18} Q{x + 10} {y - 30 + k * 18} {x + 30} {y - 18 + k * 18}" stroke="{BLUE}" stroke-width="6" fill="none"{RC}/>' for k in range(3)))
        elif ic == "house":
            out.append(rect(x - 28, y - 6, 56, 38, GL) + f'<path d="M{x - 36} {y - 4} L{x} {y - 34} L{x + 36} {y - 4}Z" fill="{GD}"/>' + rect(x - 8, y + 10, 16, 22, BLUED))
        else:
            out.append(circ(x, y - 18, 14, SAND) + rect(x - 16, y - 2, 32, 34, OR, 8) + circ(x + 26, y - 20, 10, OR))
        out.append("</g>")
    return "".join(out)


# ---------- cảnh ----------
def hn_mua():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 0, 960, 200, GR, 1),
               f'<path d="M0 300 Q240 270 480 300 T960 290 L960 540 L0 540Z" fill="{BLUED}"/>',
               "".join(rect(40 + i * 120, 230 - (i % 3) * 22, 80, 70 + (i % 3) * 22, GL if i % 2 else GR) for i in range(8)),
               bridge(330), g("bikes", moto(520, 328, 0.62, OR), moto(760, 328, 0.62, WATER)),
               g("rain", rain(1, 90)))


def chau_au():
    return svg(rect(0, 0, 960, 540, SKY), g("sun", circ(860, 80, 46, SAND), circ(860, 80, 64, SAND, 0.3)),
               house(60, 210, 160, 220, SANDD, WOODD), house(250, 180, 150, 250, OR, WOOD), house(430, 200, 170, 230, GL, WOODD), house(630, 190, 150, 240, SAND, WOOD),
               rect(0, 430, 960, 110, GL), rect(0, 430, 960, 10, GR),
               g("cafe", rect(470, 380, 150, 12, OR, 4), line(545, 392, 545, 470, GD, 6), rect(500, 440, 90, 10, WOODD, 3)),
               g("kid", person(400, 490, 1.0, WATER, hat=OR, mood=1)),
               therm(860, 240, 0.25, WATER, 130))


def bang():
    return svg(board(), g("pins", suspects()))


def hop_hoi():
    r = random.Random(3)
    warm = "".join(circ(r.randint(140, 400), r.randint(170, 420), 11, WATER) for _ in range(34))
    cold = "".join(circ(x, y, 11, WATER) for x, y in [(640, 260), (760, 360), (700, 400)])
    box = lambda x: rect(x, 150, 290, 290, W, 14, 0.12) + f'<rect x="{x}" y="150" width="290" height="290" rx="14" fill="none" stroke="{W}" stroke-width="5"/>'
    return svg(rect(0, 0, 960, 540, DEEP), box(120), box(580), therm(450, 200, 0.85, OR, 160), therm(905, 200, 0.2, WATER, 160),
               g("beads", warm, cold))


def thanh():
    return svg(rect(0, 0, 960, 540, DEEP), circ(160, 250, 40, SAND), circ(160, 390, 40, WATER),
               g("bars", rect(230, 225, 560, 50, OR, 25), rect(230, 365, 575, 50, OR, 25)),
               line(800, 200, 800, 440, W, 4, 0.7))


def soi(wet=False):
    p = [rect(0, 0, 960, 540, DEEP), circ(480, 290, 250, PALE, 0.25)]
    r = random.Random(5)
    pockets = []
    for i in range(16):
        x, y = 290 + (i % 4) * 120 + (60 if (i // 4) % 2 else 0), 150 + (i // 4) * 90
        pockets.append(circ(x, y, 30 if not wet else 22, WATER if wet else W, 0.85 if wet else 0.55))
    fib = "".join(f'<path d="M{200 + k * 60} {80} Q{260 + k * 60} 290 {200 + k * 60} 500" stroke="{SANDD if k % 2 else SAND}" stroke-width="{18 if not wet else 12}" fill="none"{RC}/>' for k in range(10))
    fib += "".join(f'<path d="M180 {100 + k * 80} Q480 {60 + k * 80} 780 {100 + k * 80}" stroke="{WOOD}" stroke-width="{12 if not wet else 8}" fill="none"{RC}/>' for k in range(6))
    p.append(fib)
    p.append(g("pockets", *pockets))
    if wet:
        p.append(g("heat", *[arrow(480 + dx, 280, 480 + dx * 2.2, 120 if dx else 90, OR, 9) for dx in (-120, 0, 120)]))
    return svg(*p)


def chim_se():
    bird = (circ(0, 0, 70, WOOD) + circ(0, 18, 52, SAND) + circ(48, -46, 34, WOOD) + circ(58, -52, 6, DEEP) + circ(60, -54, 2, W)
            + f'<path d="M80 -44 L100 -38 L80 -32Z" fill="{OR}"/>' + f'<path d="M-60 10 L-120 30 L-66 40Z" fill="{WOODD}"/>' + rect(-20, 62, 6, 26, OR) + rect(14, 62, 6, 26, OR))
    return svg(rect(0, 0, 960, 540, PALE), f'<path d="M0 400 Q300 360 960 420" stroke="{WOODD}" stroke-width="22" fill="none"{RC}/>',
               f'<path d="M640 400 L720 330 M300 384 L240 320" stroke="{WOODD}" stroke-width="12" fill="none"{RC}/>',
               g("bird", f'<g transform="translate(480 300)">{bird}</g>'), g("snow", snow()))


def ao_phoi():
    sweater = lambda x, c: (f'<path d="M{x - 60} 210 L{x - 90} 260 L{x - 70} 280 L{x - 50} 250 L{x - 50} 370 L{x + 50} 370 L{x + 50} 250 L{x + 70} 280 L{x + 90} 260 L{x + 60} 210 Z" fill="{c}"/>')
    drops = "".join(f'<path d="M{x} {372 + k * 50} Q{x + 8} {388 + k * 50} {x} {396 + k * 50} Q{x - 8} {388 + k * 50} {x} {372 + k * 50}Z" fill="{WATER}"/>' for x in (300, 520, 700) for k in range(3))
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 0, 120, 540, GL), rect(840, 0, 120, 540, GL), rect(0, 470, 960, 70, GR),
               line(100, 200, 860, 200, GD, 5), g("clothes", sweater(300, OR), sweater(520, SANDD), sweater(720, WATER)),
               g("drops", drops), g("mist", rect(0, 0, 960, 540, W, 0, 0.12)))


def quat():
    fan = (rect(-10, 0, 20, 200, GD, 8) + rect(-70, 196, 140, 20, GD, 10) + circ(0, 0, 110, GL) + circ(0, 0, 100, W, 0.25))
    blades = "".join(f'<ellipse cx="0" cy="-50" rx="26" ry="52" fill="{GR}" transform="rotate({a})"/>' for a in (0, 120, 240)) + circ(0, 0, 16, GD)
    def hand(x, glove):
        c = SANDD if glove else SAND
        sleeve = rect(x - 38, 330, 76, 130, OR, 18)
        palm = f'<path d="M{x - 40} 340 Q{x - 46} 260 {x - 30} 236 L{x - 30} 200 Q{x - 30} 186 {x - 18} 186 Q{x - 6} 186 {x - 6} 200 L{x - 6} 180 Q{x - 6} 166 {x + 6} 166 Q{x + 18} 166 {x + 18} 180 L{x + 18} 196 Q{x + 18} 184 {x + 30} 184 Q{x + 42} 184 {x + 40} 200 L{x + 40} 340 Z" fill="{c}"/>'
        thumb = f'<path d="M{x - 40} 300 Q{x - 76} 280 {x - 70} 256 Q{x - 62} 244 {x - 46} 262 L{x - 34} 280 Z" fill="{c}"/>'
        if glove:
            palm = f'<path d="M{x - 42} 340 Q{x - 48} 200 {x} 186 Q{x + 48} 200 {x + 42} 340 Z" fill="{c}"/>' + "".join(line(x - 30, 210 + k * 22, x + 30, 210 + k * 22, WOOD, 3, 0.5) for k in range(5))
        return sleeve + thumb + palm
    return svg(rect(0, 0, 960, 540, PALE), rect(0, 430, 960, 110, WOOD),
               f'<g transform="translate(170 210)">{fan}{g("blades", blades)}</g>',
               g("wind", *[f'<path d="M300 {200 + k * 50} Q420 {180 + k * 50} 520 {200 + k * 50}" stroke="{W}" stroke-width="6" stroke-opacity="0.8" fill="none"{RC}/>' for k in range(4)]),
               hand(560, False), hand(720, True), g("cold", *[f'<path d="M{720 + dx} 230 l0 -30" stroke="{WATER}" stroke-width="7"{RC}/>' for dx in (-40, 0, 40)]))


def ban_do():
    land = (f'<path d="M0 0 L960 0 L960 210 Q820 240 760 300 Q720 360 640 380 Q600 430 560 470 L520 540 L0 540 Z" fill="{LL}"/>'
            f'<path d="M0 0 L960 0 L960 120 Q600 150 0 110Z" fill="{SANDD}"/>'
            f'<path d="M560 420 Q590 470 570 540 L520 540 Q530 470 560 420Z" fill="{LD}"/>')
    return svg(rect(0, 0, 960, 540, WATER), land, circ(560, 60, 50, W, 0.5),
               g("wind", f'<path d="M560 90 Q700 200 760 320 Q700 400 590 440" stroke="{BLUED}" stroke-width="18" fill="none" stroke-dasharray="40 26"{RC}/>',
                 arrow(620, 425, 580, 445, BLUED, 18, 36)),
               g("star", circ(560, 440, 14, OR)))


def lop_khi():
    return svg(rect(0, 0, 960, 540, DEEP), f'<path d="M0 360 Q480 300 960 360 L960 540 L0 540Z" fill="{SAND}"/>',
               g("warm", f'<path d="M0 330 Q480 268 960 330" stroke="{OR}" stroke-width="40" stroke-opacity="0.55" fill="none"/>'),
               g("windarr", *[arrow(80 + k * 280, 200 + (k % 2) * 30, 260 + k * 280, 180 + (k % 2) * 30, WATER, 12) for k in range(3)]))


def xe_may():
    return svg(rect(0, 0, 960, 540, GSKY), bridge(380), g("bike", moto(430, 380, 1.15, OR)),
               g("wind", *[line(620 + k * 40, 180 + k * 40, 880, 170 + k * 40, W, 5, 0.7) for k in range(4)]),
               g("rain", rain(4, 110)))


def nha_au():
    return svg(rect(0, 0, 960, 540, SANDD), rect(0, 430, 960, 110, WOOD),
               rect(330, 90, 300, 220, WOODD, 10) + rect(346, 106, 268, 188, PALE) + line(480, 106, 480, 294, WOODD, 8),
               g("snow", snow(7, 14)), rect(350, 320, 260, 70, GL, 10) + "".join(line(372 + k * 30, 330, 372 + k * 30, 380, GR, 6) for k in range(8)),
               g("heat", *[f'<path d="M{400 + k * 60} 310 q14 -24 0 -48 q-14 -24 0 -48" stroke="{OR}" stroke-width="6" stroke-opacity="0.7" fill="none"{RC}/>' for k in range(4)]),
               therm(170, 150, 0.75, OR, 140), g("kid", person(760, 480, 1.2, SAND, mood=1)))


def nha_hn():
    tiles = "".join(f'<path d="M0 {430 + k * 28} L960 {430 + k * 28}" stroke="{GR}" stroke-width="3"/>' for k in range(4)) + "".join(line(k * 80, 430, k * 80 - 30, 540, GR, 3) for k in range(14))
    return svg(rect(0, 0, 960, 540, GL), rect(0, 430, 960, 110, PALE), tiles,
               rect(300, 80, 360, 300, GSKY) + "".join(line(300 + k * 30, 80, 300 + k * 30, 380, GD, 5) for k in range(13)),
               f'<defs><clipPath id="door"><rect x="300" y="80" width="360" height="300"/></clipPath></defs><g clip-path="url(#door)">' + g("rain", rain(6, 120)) + '</g>' , therm(170, 150, 0.4, WATER, 140),
               g("kid", person(780, 480, 1.2, OR, scarf=WATER, hat=BLUED)))


def h24():
    def clock(x, frac, c):
        a = 2 * math.pi * frac - 1e-6
        ex, ey = x + 140 * math.sin(a), 280 - 140 * math.cos(a)
        big = 1 if frac > 0.5 else 0
        return (circ(x, 280, 160, W) + circ(x, 280, 150, BLUED)
                + f'<path d="M{x} 280 L{x} 140 A140 140 0 {big} 1 {ex:.1f} {ey:.1f} Z" fill="{c}"/>'
                + "".join(circ(x + 128 * math.sin(k * math.pi / 6), 280 - 128 * math.cos(k * math.pi / 6), 5, W) for k in range(12)))
    return svg(rect(0, 0, 960, 540, DEEP), clock(260, 0.999, WATER), clock(700, 0.021 * 1.0 + 0.02, OR),
               g("hands", line(260, 280, 260, 170, W, 8), line(700, 280, 700, 170, W, 8)))


def he():
    return svg(rect(0, 0, 960, 540, SKY), g("sun", circ(820, 100, 60, SAND), *[line(820 + 80 * math.cos(k * 0.785), 100 + 80 * math.sin(k * 0.785), 820 + 110 * math.cos(k * 0.785), 100 + 110 * math.sin(k * 0.785), SAND, 8) for k in range(8)]),
               "".join(circ(80 + k * 220, 300, 70, LF) + rect(74 + k * 220, 330, 12, 100, WOODD) for k in range(3)),
               rect(0, 430, 960, 110, GR), g("waves", *[f'<path d="M{100 + k * 160} 420 q15 -20 0 -40 q-15 -20 0 -40" stroke="{OR}" stroke-width="5" stroke-opacity="0.6" fill="none"{RC}/>' for k in range(6)]),
               g("kid", person(600, 490, 1.25, W, mood=0) + "".join(f'<path d="M{586 + k * 14} 330 q4 8 0 14" stroke="{WATER}" stroke-width="5" fill="none"{RC}/>' for k in range(2))),
               therm(880, 240, 0.95, OR, 140))


def xu_lanh():
    return svg(rect(0, 0, 960, 540, SKY), house(80, 190, 160, 240, GL, WOODD), house(700, 200, 170, 230, SANDD, WOOD),
               rect(0, 430, 960, 110, W), g("kid", person(470, 470, 1.15, BLUED, hat=OR, scarf=OR, mood=1)), g("snow", snow(9, 30)))


def len_gio():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 430, 960, 110, GR),
               g("kid", person(480, 470, 1.2, OR, scarf=SANDD)),
               g("wind", *[arrow(100, 200 + k * 60, 860, 190 + k * 60, W, 8) for k in range(4)]), g("rain", rain(8, 70)))


def nao():
    brain = (f'<path d="M-90 20 Q-110 -60 -40 -80 Q0 -110 40 -80 Q110 -60 90 20 Q60 70 0 60 Q-60 70 -90 20Z" fill="{SANDD}"/>'
             + "".join(f'<path d="M{-60 + k * 40} -60 q20 30 0 60" stroke="{OR}" stroke-width="5" stroke-opacity="0.6" fill="none"{RC}/>' for k in range(4)))
    return svg(rect(0, 0, 480, 540, GSKY), rect(480, 0, 480, 540, WATER), circ(840, 90, 50, SAND),
               g("rainL", f'<g>{rain(10, 40)}</g>'), rect(0, 0, 480, 540, GR, 0, 0.15),
               g("brain", f'<g transform="translate(480 300)">{circ(0, 0, 150, W, 0.85)}{brain}</g>'),
               therm(620, 240, 0.5, OR, 120))


def ba_lop():
    def jacket(w, c, top):
        return (f'<path d="M{480 - w * 0.5} {top} Q480 {top - 30} {480 + w * 0.5} {top} L{480 + w} {top + 60} L{480 + w * 0.85} {top + 110} L{480 + w * 0.55} {top + 80} L{480 + w * 0.55} 450 L{480 - w * 0.55} 450 L{480 - w * 0.55} {top + 80} L{480 - w * 0.85} {top + 110} L{480 - w} {top + 60} Z" fill="{c}"/>')
    return svg(rect(0, 0, 960, 540, DEEP),
               g("l3", jacket(260, OR, 150), rect(474, 160, 12, 290, WOODD)), g("l2", jacket(190, SANDD, 200)), g("l1", jacket(130, WATER, 250)),
               g("drops", *[f'<path d="M{160 + k * 40} {120 + k * 70} q12 20 0 30 q-12 -10 0 -30" fill="{WATER}"/>' for k in range(4)]))


def xe_che():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 400, 960, 140, GD), line(0, 470, 960, 470, W, 6, 0.6),
               g("bike", moto(480, 410, 1.15, BLUED, cover=True)), g("rain", rain(11, 80)))


def phong_am():
    return svg(rect(0, 0, 960, 540, SANDD), rect(0, 400, 960, 140, GL),
               f'<ellipse cx="480" cy="460" rx="330" ry="56" fill="{OR}"/>', f'<ellipse cx="480" cy="460" rx="270" ry="40" fill="{SAND}"/>',
               rect(90, 120, 150, 280, WOOD, 6), rect(90, 384, 150, 20, WOODD, 8),
               g("lamp", circ(700, 150, 120, SAND, 0.45), rect(690, 160, 20, 160, WOODD), f'<path d="M640 170 L760 170 L730 110 L670 110Z" fill="{OR}"/>'),
               g("kid", person(480, 460, 1.25, OR, scarf=WATER, mood=1)))


def nom():
    drops = "".join(f'<path d="M{x} {y} q8 14 0 22 q-8 -8 0 -22" fill="{WATER}"/>' for x, y in [(360, 150), (420, 210), (520, 170), (600, 240), (470, 300), (560, 330)])
    return svg(rect(0, 0, 960, 540, GL), rect(300, 80, 360, 280, PALE, 8), g("fog", rect(300, 80, 360, 280, W, 8, 0.85)),
               g("wall", *[rect(40 + k * 60, 60 + (k % 3) * 90, 16, 120, BLUE, 8, 0.55) for k in range(4)], *[rect(700 + k * 60, 80 + (k % 2) * 110, 16, 140, BLUE, 8, 0.55) for k in range(4)]),
               line(480, 80, 480, 360, GD, 8), line(300, 220, 660, 220, GD, 8),
               g("drip", drops, *[f'<path d="M{x} 380 q6 12 0 18 q-6 -6 0 -18" fill="{BLUE}"/>' for x in (120, 200, 780, 860)]),
               rect(0, 420, 960, 120, GR), rect(0, 420, 960, 120, WATER, 0, 0.25), g("shine", *[rect(100 + k * 200, 470, 90, 8, W, 4, 0.7) for k in range(4)]))


def nut():
    return ('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 422 119">\n'
            f'<rect x="4" y="4" width="414" height="111" rx="55" fill="#FFC907"/>'
            f'<text x="211" y="76" text-anchor="middle" font-family="Be Vietnam Pro, DejaVu Sans, sans-serif" font-weight="800" font-size="48" fill="#5E270E">ĐĂNG KÝ</text>\n</svg>\n')



# ---------- cảnh địa danh vẽ lại (08/12 tối): biểu tượng nhận ra ngay ----------
def thap_rua(x, y, s=1.0):
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [f'<ellipse cx="0" cy="8" rx="120" ry="20" fill="{LD}"/>', rect(-70, -70, 140, 74, GL), rect(-46, -128, 92, 58, GL), rect(-24, -170, 48, 42, GL),
         f'<path d="M-82 -70 L0 -96 L82 -70Z" fill="{WOODD}"/>', f'<path d="M-56 -128 L0 -148 L56 -128Z" fill="{WOODD}"/>', f'<path d="M-32 -170 L0 -200 L32 -170Z" fill="{WOODD}"/>',
         rect(-40, -50, 22, 34, GD, 11), rect(18, -50, 22, 34, GD, 11), rect(-11, -114, 22, 30, GD, 11), rect(-6, -160, 12, 20, GD, 6)]
    return f'<g {T}>' + "".join(p) + "</g>"


def lieu(x, y, s=1.0):
    br = "".join(f'<path d="M{x} {y} Q{x + dx} {y + 30} {x + dx * 1.2} {y + 220 * s}" stroke="{LF if k % 2 else LD}" stroke-width="7" fill="none"{RC}/>' for k, dx in enumerate(range(-90, 100, 18)))
    return rect(x - 8, y, 16, 260 * s, WOODD) + br


def non_la_moto(x, y, s=1.0, coat=WATER):
    """Người đi xe máy mặc áo mưa trùm và đội mũ bảo hiểm — dáng xe máy Việt Nam."""
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [shadow(0, 4, 90, 9), circ(-60, -22, 24, GD), circ(-60, -22, 10, GL), circ(62, -22, 24, GD), circ(62, -22, 10, GL),
         f'<path d="M-66 -38 Q-40 -70 16 -66 L56 -64 Q80 -56 76 -36 Z" fill="{GD}"/>', rect(38, -104, 9, 46, GD, 4), line(28, -104, 60, -110, GD, 7),
         f'<path d="M-80 -40 Q-60 -170 0 -172 Q46 -170 54 -60 Q20 -48 -80 -40Z" fill="{coat}" fill-opacity="0.95"/>',
         circ(-4, -184, 22, SAND), f'<path d="M-30 -186 Q-28 -216 -2 -216 Q24 -216 22 -186 Z" fill="{OR}"/>', circ(6, -186, 3.5, DEEP),
         rect(-10, -178, 26, 10, W, 5)]
    return f'<g {T}>' + "".join(p) + "</g>"


def long_bien(y=300, c=WOODD):
    """Cầu Long Biên: dầm thép nhiều nhịp, mỗi nhịp có thanh giằng chéo hình thoi và dầm trên cong."""
    p = [rect(0, y, 960, 22, c)]
    for k in range(-1, 5):
        x0 = k * 240 + 40
        top = [(x0 + j * 30, y - 150 + 70 * ((j - 4) / 4) ** 2) for j in range(9)]
        p.append('<path d="M' + " L".join(f"{a:.0f} {b:.0f}" for a, b in top) + f'" stroke="{c}" stroke-width="12" fill="none"{RC}/>')
        for j in range(8):
            (a1, b1), (a2, b2) = top[j], top[j + 1]
            p.append(line(a1, b1, a2, y, c, 5) + line(a2, b2, a1, y, c, 5))
        p.append(rect(x0 - 12, y, 24, 240, c))
    return "".join(p)


def hn_mua():
    """Hồ Gươm – Tháp Rùa trong mưa phùn, liễu rủ, xe máy áo mưa bên bờ."""
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 0, 960, 260, GR, 0, 0.5),
               "".join(rect(20 + i * 130, 170 - (i % 3) * 20, 100, 100 + (i % 3) * 20, GL if i % 2 else GR) for i in range(8)),
               rect(0, 260, 960, 160, MIDB), rect(0, 260, 960, 160, GSKY, 0, 0.35), thap_rua(560, 330, 0.9),
               lieu(120, 120, 1.0), rect(0, 410, 960, 130, GD),
               g("bikes", non_la_moto(400, 505, 0.85, WATER), non_la_moto(720, 505, 0.85, OR)),
               g("rain", rain(1, 90, W, 0.35, 14)))


def eiffel(x, y, s=1.0, c=WOODD):
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [f'<path d="M-90 0 Q-40 -120 -14 -300 L14 -300 Q40 -120 90 0 L56 0 Q30 -60 0 -70 Q-30 -60 -56 0Z" fill="{c}"/>',
         rect(-60, -120, 120, 12, c), rect(-30, -220, 60, 10, c), rect(-4, -360, 8, 62, c),
         "".join(line(-50 + k * 25, -110, -38 + k * 19, -210, GD, 3, 0.6) for k in range(5))]
    return f'<g {T}>' + "".join(p) + "</g>"


def cafe_table(x, y):
    return (f'<path d="M{x - 70} {y - 140} L{x + 70} {y - 140} L{x} {y - 180}Z" fill="{OR}"/>' + rect(x - 70, y - 144, 140, 10, W)
            + line(x, y - 140, x, y, GD, 5) + f'<ellipse cx="{x}" cy="{y - 40}" rx="40" ry="8" fill="{GL}"/>' + line(x, y - 40, x, y, GD, 4))


def chau_au():
    """Paris nắng mùa đông: tháp Eiffel, nhà mái dốc xanh xám, quán cà phê vỉa hè có ô."""
    return svg(rect(0, 0, 960, 540, SKY), g("sun", circ(850, 80, 44, SAND), circ(850, 80, 62, SAND, 0.3)),
               eiffel(700, 400, 0.95),
               "".join(rect(x, 230, 150, 200, c) + f'<path d="M{x - 6} 230 L{x + 20} 190 L{x + 130} 190 L{x + 156} 230Z" fill="{MIDB}"/>'
                       + "".join(rect(x + 18 + cc * 44, 250 + r * 56, 30, 36, PALE, 3) for cc in range(3) for r in range(3)) for x, c in [(20, SAND), (180, SANDD), (340, SAND)]),
               rect(0, 430, 960, 110, GL), "".join(line(k * 60, 430, k * 60 - 20, 540, GR, 2) for k in range(18)),
               g("cafe", cafe_table(560, 470), cafe_table(820, 470)),
               g("kid", person(420, 500, 1.0, WATER, hat=OR, scarf=OR, mood=1)))


def xe_may():
    """Đi xe máy trên cầu Long Biên ngày mưa phùn — khăn bay, gió."""
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 330, 960, 210, WOOD), rect(0, 330, 960, 210, GSKY, 0, 0.3),
               long_bien(300), rect(0, 322, 960, 30, GD), g("bike", moto(430, 400, 1.05, OR)),
               g("wind", *[line(640 + k * 30, 170 + k * 36, 900, 160 + k * 36, W, 5, 0.6) for k in range(4)]),
               g("rain", rain(4, 80, W, 0.35, 14)))


def nha_au():
    """Phòng ở châu Âu: lò sưởi trắng dưới cửa sổ, ngoài có tuyết, người mặc áo mỏng thoải mái."""
    return svg(rect(0, 0, 960, 540, SAND), rect(0, 440, 960, 100, WOOD),
               rect(300, 60, 360, 240, W) + rect(316, 76, 328, 208, PALE) + line(480, 76, 480, 284, W, 10) + rect(290, 296, 380, 14, SANDD),
               f'<g clip-path="url(#win)">' + g("snow", snow(7, 22)) + "</g>",
               '<defs><clipPath id="win"><rect x="316" y="76" width="328" height="208"/></clipPath></defs>',
               rect(320, 330, 320, 110, W, 8) + "".join(line(338 + k * 18, 340, 338 + k * 18, 430, GL, 5) for k in range(17)),
               g("heat", *[f'<path d="M{360 + k * 70} 326 q12 -20 0 -40 q-12 -20 0 -40" stroke="{OR}" stroke-width="6" stroke-opacity="0.55" fill="none"{RC}/>' for k in range(4)]),
               therm(150, 140, 0.75, OR, 140), g("kid", person(800, 490, 1.25, WATER, mood=1)))


def nha_hn():
    """Nhà ống Hà Nội: cửa xếp sắt mở, sàn gạch hoa, dây điện chằng chịt ngoài phố mưa phùn."""
    tiles = "".join(rect(x, 440 + r * 34, 64, 30, OR if (x // 64 + r) % 2 else SANDD, 2) for x in range(0, 960, 68) for r in range(3))
    return svg(rect(0, 0, 960, 540, GL), rect(0, 430, 960, 110, GR), tiles,
               '<defs><clipPath id="door"><rect x="280" y="70" width="400" height="320"/></clipPath></defs>',
               rect(280, 70, 400, 320, GSKY), f'<g clip-path="url(#door)">' + rect(300, 200, 70, 190, GR) + rect(590, 180, 70, 210, GL)
               + "".join(f'<path d="M280 {110 + k * 16} Q480 {150 + k * 16} 680 {100 + k * 16}" stroke="{GD}" stroke-width="3" fill="none"/>' for k in range(5))
               + g("rain", rain(6, 90, W, 0.4, 14)) + "</g>",
               "".join(line(280 + k * 24, 70, 280 + k * 24, 390, GD, 4) for k in range(3)) + "".join(line(680 - k * 24, 70, 680 - k * 24, 390, GD, 4) for k in range(3)),
               therm(150, 150, 0.4, WATER, 140), g("kid", person(800, 490, 1.25, OR, scarf=WATER, hat=BLUED)))


def xu_lanh():
    """Phố châu Âu mùa đông: nhà mái dốc nhiều màu có tuyết, người mặc áo khoác gió, mũ, găng."""
    return svg(rect(0, 0, 960, 540, PALE),
               "".join(rect(x, 200, 140, 240, c) + f'<path d="M{x} 200 L{x + 70} 120 L{x + 140} 200Z" fill="{WOODD}"/>' + f'<path d="M{x + 10} 196 L{x + 70} 130 L{x + 130} 196Z" fill="{W}"/>'
                       + "".join(rect(x + 20 + cc * 60, 230 + r * 60, 40, 40, PALE, 3) for cc in range(2) for r in range(3)) for x, c in [(0, OR), (150, SANDD), (300, MIDB), (650, LD), (800, SAND)]),
               rect(0, 440, 960, 100, W), g("kid", person(500, 490, 1.3, BLUED, hat=OR, scarf=OR, mood=1)), g("snow", snow(9, 34)))


# ---------- vẽ lại lần 2 (08/12 21h): cảnh nhìn vào hiểu ngay ----------
def moto2(x, y, s=1.0, coat=WATER, poncho=True):
    """Xe tay ga nhìn ngang rõ bánh, yên, đầu xe; người ngồi mặc áo mưa trùm, mũ bảo hiểm, khẩu trang."""
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [shadow(0, 6, 110, 10),
         circ(-72, -30, 32, GD), circ(-72, -30, 14, GL), circ(76, -30, 32, GD), circ(76, -30, 14, GL),
         f'<path d="M-104 -40 Q-100 -92 -40 -92 L30 -92 Q44 -92 50 -70 L60 -40 Z" fill="{BLUED}"/>',
         f'<path d="M50 -70 L80 -150 L96 -146 L72 -60 Z" fill="{BLUED}"/>', line(70, -154, 104, -160, GD, 8), circ(96, -132, 8, SAND),
         f'<path d="M-50 -96 Q-30 -116 20 -110 L22 -96 Z" fill="{GD}"/>']
    body = (f'<path d="M-36 -100 L-34 -190 Q-20 -210 10 -206 L24 -120 Z" fill="{OR}"/>' + rect(4, -178, 74, 16, OR, 8)
            + rect(-6, -112, 60, 20, GD, 10) + rect(44, -112, 18, 60, GD, 9))
    if poncho:
        body = (f'<path d="M-70 -80 Q-60 -220 0 -224 Q60 -222 96 -130 Q60 -100 -70 -80Z" fill="{coat}"/>' + rect(44, -112, 18, 60, GD, 9))
    head = (circ(0, -236, 26, SAND) + f'<path d="M-30 -238 Q-28 -274 0 -274 Q28 -274 28 -240 Z" fill="{OR}"/>'
            + rect(-22, -244, 50, 8, DEEP, 4, 0.8) + circ(12, -232, 3.5, DEEP) + rect(-2, -226, 26, 12, W, 6) + line(-24, -224, -2, -222, W, 2))
    return f'<g {T}>' + "".join(p) + body + head + "</g>"


def hn_mua():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 0, 960, 220, GR, 0, 0.5),
               "".join(rect(20 + i * 130, 150 - (i % 3) * 20, 100, 100 + (i % 3) * 20, GL if i % 2 else GR) for i in range(8)),
               rect(0, 240, 960, 130, MIDB), rect(0, 240, 960, 130, GSKY, 0, 0.35), thap_rua(620, 320, 0.8),
               lieu(110, 100, 0.9), rect(0, 370, 960, 170, GD),
               g("bikes", moto2(360, 520, 0.72, WATER), moto2(760, 520, 0.72, OR)),
               g("rain", rain(1, 90, W, 0.35, 14)))


def brain(x, y, s=1.0):
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [f'<path d="M-80 10 Q-100 -40 -70 -70 Q-50 -100 -10 -92 Q0 -100 10 -92 Q50 -100 70 -70 Q100 -40 80 10 Q60 50 10 44 Q0 50 -10 44 Q-60 50 -80 10Z" fill="#F2D49B" stroke="{WOODD}" stroke-width="4"/>',
         line(0, -92, 0, 44, WOODD, 4)] + [f'<path d="M{a} {b} q14 -12 28 0 q14 12 28 0" stroke="{WOODD}" stroke-width="3.5" fill="none"{RC}/>' for a, b in [(-74, -40), (-70, 0), (14, -40), (14, 0), (-56, -64), (20, -64)]]
    return f'<g {T}>' + "".join(p) + "</g>"


def face(x, y, cold):
    f = circ(x, y, 70, SAND) + circ(x - 24, y - 10, 7, DEEP) + circ(x + 24, y - 10, 7, DEEP)
    if cold:
        f += f'<path d="M{x - 26} {y + 30} q8 -10 16 0 q8 10 16 0 q8 -10 16 0" stroke="{WOODD}" stroke-width="5" fill="none"{RC}/>'
        f += "".join(line(x + d * 92, y - 30 + k * 30, x + d * 108, y - 30 + k * 30, WATER, 6) for d in (-1, 1) for k in range(3))
        f += rect(x - 70, y + 50, 140, 26, WATER, 13)
    else:
        f += f'<path d="M{x - 30} {y + 22} Q{x} {y + 50} {x + 30} {y + 22}" stroke="{WOODD}" stroke-width="6" fill="none"{RC}/>' + circ(x - 40, y + 14, 10, OR, 0.4) + circ(x + 40, y + 14, 10, OR, 0.4)
    return f


def nao():
    """Cùng nhiệt kế 12 độ: trời xám → mặt run; trời nắng → mặt cười. Bộ não ở giữa 'đoán' cảm giác."""
    return svg(rect(0, 0, 480, 540, GSKY), rect(480, 0, 480, 540, SKY), circ(860, 300, 46, SAND),
               g("rainL", rain(10, 40, W, 0.4, 14)),
               g("faces", face(230, 380, True), face(730, 380, False)),
               g("brain", brain(480, 240, 0.9)), therm(80, 260, 0.45, OR, 120), therm(890, 380, 0.45, OR, 120) if False else therm(600, 400, 0.45, OR, 90))


def day_bar(y, cold_all, icon):
    segs = (rect(260, y, 600, 70, WATER, 35) if cold_all else rect(260, y, 600, 70, OR, 35) + rect(262, y, 26, 70, WATER, 13))
    ticks = "".join(line(260 + k * 100, y + 82, 260 + k * 100, y + 96, W, 4) for k in range(7))
    return icon + segs + ticks


def h24():
    """Hai thanh 'một ngày 24 giờ': Hà Nội xanh lạnh kín cả ngày; châu Âu cam ấm, chỉ một khúc xanh nhỏ (30 phút ngoài trời)."""
    hn = thap_rua(170, 330, 0.5)
    eu = eiffel(170, 500, 0.42, SANDD)
    return svg(rect(0, 0, 960, 540, DEEP),
               g("bars", day_bar(270, True, hn), day_bar(420, False, eu)),
               g("sun", circ(905, 455, 34, SAND)), g("cold", snowflake(905, 305, 34)))


def snowflake(x, y, r):
    return "".join(line(x - r * math.cos(a), y - r * math.sin(a), x + r * math.cos(a), y + r * math.sin(a), W, 4) for a in (0, 1.047, 2.094))


def hand_open(x, y, c):
    fingers = "".join(rect(x + dx, y - h, 26, h + 40, c, 13) for dx, h in [(-52, 70), (-24, 92), (4, 86), (32, 64)])
    return (fingers + rect(-56 + x, y - 10, 116, 120, c, 30)
            + f'<path d="M{x - 52} {y + 60} Q{x - 100} {y + 30} {x - 92} {y} Q{x - 80} {y - 10} {x - 62} {y + 20}Z" fill="{c}"/>')


def mitten(x, y):
    cuff = rect(x - 62, y + 100, 124, 40, OR, 10) + "".join(line(x - 50 + k * 14, y + 104, x - 50 + k * 14, y + 136, SANDD, 4) for k in range(8))
    body = f'<path d="M{x - 58} {y + 104} L{x - 58} {y - 30} Q{x - 58} {y - 100} {x} {y - 100} Q{x + 58} {y - 100} {x + 58} {y - 30} L{x + 58} {y + 104}Z" fill="{SANDD}"/>'
    thumb = f'<path d="M{x - 56} {y + 50} Q{x - 108} {y + 20} {x - 96} {y - 14} Q{x - 82} {y - 26} {x - 58} {y + 8}Z" fill="{SANDD}"/>'
    knit = "".join(f'<path d="M{x - 46} {y - 60 + k * 30} l12 12 l12 -12 l12 12 l12 -12 l12 12 l12 -12 l12 12" stroke="{WOOD}" stroke-width="3" fill="none" stroke-opacity="0.6"{RC}/>' for k in range(5))
    wet = "".join(f'<path d="M{x + dx} {y + 140} q8 14 0 22 q-8 -8 0 -22" fill="{BLUE}"/>' for dx in (-30, 10, 40)) + rect(x - 58, y - 20, 116, 120, WATER, 0, 0.25)
    return thumb + body + knit + wet + cuff


def quat():
    fan = (rect(-10, 0, 20, 210, GD, 8) + rect(-80, 206, 160, 22, GD, 11) + circ(0, 0, 118, GD) + circ(0, 0, 108, PALE)
           + "".join(line(-108 * math.cos(a), -108 * math.sin(a), 108 * math.cos(a), 108 * math.sin(a), GD, 3) for a in (0, 0.785, 1.571, 2.356)))
    blades = "".join(f'<ellipse cx="0" cy="-52" rx="30" ry="54" fill="{WATER}" transform="rotate({a})"/>' for a in (0, 120, 240)) + circ(0, 0, 18, GD)
    return svg(rect(0, 0, 960, 540, PALE), rect(0, 450, 960, 90, WOOD),
               f'<g transform="translate(170 250)">{fan}{g("blades", blades)}</g>',
               g("wind", *[f'<path d="M310 {210 + k * 55} Q400 {196 + k * 55} 470 {210 + k * 55}" stroke="{W}" stroke-width="6" stroke-opacity="0.85" fill="none"{RC}/>' for k in range(4)]),
               rect(530, 360, 90, 100, OR, 20) + hand_open(575, 300, SAND), mitten(780, 300),
               g("cold", snowflake(860, 170, 18), snowflake(700, 160, 14), snowflake(880, 280, 12)))


def fabric(x0, wet):
    """Mặt cắt lớp áo trên da: sợi vải, giữa là túi khí trắng (khô) hoặc giọt nước xanh (ẩm); mũi tên nhiệt từ da."""
    skin = rect(x0, 440, 380, 60, SAND, 10)
    layer = rect(x0, 300, 380, 120, SANDD, 14)
    pockets = "".join((circ(x0 + 40 + c * 60, 330 + r * 55, 20, BLUE if wet else W, 1 if wet else 0.9)) for c in range(6) for r in range(2))
    fibers = "".join(f'<path d="M{x0 + 10} {310 + k * 26} Q{x0 + 190} {300 + k * 26} {x0 + 370} {310 + k * 26}" stroke="{WOOD}" stroke-width="4" fill="none" stroke-opacity="0.5"/>' for k in range(5))
    if wet:
        heat = "".join(arrow(x0 + 70 + k * 120, 440, x0 + 70 + k * 120, 230, OR, 10, 22) for k in range(3))
    else:
        heat = "".join(f'<path d="M{x0 + 70 + k * 120} 440 L{x0 + 70 + k * 120} 330 Q{x0 + 70 + k * 120} 300 {x0 + 50 + k * 120} 310 L{x0 + 40 + k * 120} 400" stroke="{OR}" stroke-width="10" fill="none"{RC}/>' for k in range(3))
    return skin + layer + fibers + g("pockets" if wet else "pocketsd", pockets) + g("heat" if wet else "heatd", heat)


def soi(wet=False):
    if not wet:
        return svg(rect(0, 0, 960, 540, DEEP), '<g transform="translate(-360 -385) scale(1.75)">' + fabric(290, False) + "</g>", g("pockets", circ(0, 0, 0, W)))
    return svg(rect(0, 0, 960, 540, DEEP), rect(40, 290, 400, 220, W, 16, 0.06), fabric(50, False), fabric(520, True))


def scale_balance():
    beam = rect(180, 200, 600, 16, W, 8) + f'<path d="M480 216 L440 460 L520 460 Z" fill="{GL}"/>' + rect(380, 456, 200, 20, GL, 8)
    pan = lambda x: line(x, 216, x - 70, 330, W, 4) + line(x, 216, x + 70, 330, W, 4) + f'<path d="M{x - 90} 330 Q{x} 380 {x + 90} 330 Z" fill="{GL}"/>'
    cloud = lambda x, wet: (circ(x - 30, 300, 30, W, 0.9) + circ(x + 10, 290, 38, W, 0.9) + circ(x + 40, 305, 26, W, 0.9)
                           + ("".join(circ(x + dx, 296 + dy, 7, BLUE) for dx, dy in [(-20, -4), (14, 10), (36, -8)]) if wet else ""))
    return beam + pan(240) + pan(720) + cloud(240, False) + cloud(720, True)


def thanh():
    """Cân thăng bằng: không khí khô và không khí ẩm (vài giọt nước) dẫn nhiệt gần như ngang nhau."""
    return svg(rect(0, 0, 960, 540, DEEP), g("bars", scale_balance()))


def suspects(lit=None):
    pos = [(250, 230), (430, 210), (620, 235), (340, 380), (570, 390)]
    out = [f'<path d="M{pos[0][0]} {pos[0][1]} L{pos[1][0]} {pos[1][1]} L{pos[2][0]} {pos[2][1]} L{pos[4][0]} {pos[4][1]} L{pos[3][0]} {pos[3][1]} L{pos[1][0]} {pos[1][1]}" stroke="{OR}" stroke-width="4" fill="none"/>']
    for i, (x, y) in enumerate(pos):
        out.append(rect(x - 56, y - 56, 112, 112, W, 6) + circ(x, y - 62, 7, OR))
        if i == 0:   # giọt nước đeo kính râm
            out.append(f'<path d="M{x} {y - 42} Q{x + 34} {y + 4} {x} {y + 34} Q{x - 34} {y + 4} {x} {y - 42}Z" fill="{WATER}"/>'
                       + circ(x - 13, y + 2, 11, DEEP) + circ(x + 13, y + 2, 11, DEEP) + line(x - 3, y + 2, x + 3, y + 2, DEEP, 3))
        elif i == 1:  # áo len có tay, ướt
            out.append(f'<path d="M{x - 20} {y - 34} L{x - 46} {y - 20} L{x - 40} {y + 4} L{x - 28} {y} L{x - 28} {y + 36} L{x + 28} {y + 36} L{x + 28} {y} L{x + 40} {y + 4} L{x + 46} {y - 20} L{x + 20} {y - 34} Q{x} {y - 22} {x - 20} {y - 34}Z" fill="{OR}"/>'
                       + "".join(f'<path d="M{x + dx} {y + 38} q5 9 0 14 q-5 -5 0 -14" fill="{BLUE}"/>' for dx in (-14, 6, 20)))
        elif i == 2:  # gió
            out.append("".join(f'<path d="M{x - 38} {y - 20 + k * 20} Q{x + 10} {y - 32 + k * 20} {x + 34} {y - 20 + k * 20}" stroke="{BLUE}" stroke-width="7" fill="none"{RC}/>' for k in range(3)))
        elif i == 3:  # nhà có bông tuyết bên trong
            out.append(rect(x - 30, y - 4, 60, 40, GL) + f'<path d="M{x - 40} {y - 2} L{x} {y - 36} L{x + 40} {y - 2}Z" fill="{GD}"/>' + snowflake(x, y + 16, 12))
        else:  # người + mặt trời (quen nóng)
            out.append(circ(x - 8, y - 16, 14, SAND) + rect(x - 24, y, 32, 36, OR, 8) + circ(x + 28, y - 28, 14, SAND) + "".join(line(x + 28 + 20 * math.cos(a), y - 28 + 20 * math.sin(a), x + 28 + 28 * math.cos(a), y - 28 + 28 * math.sin(a), SAND, 3) for a in range(0, 7)))
    return "".join(out)


VN = [(560,250),(600,236),(640,250),(660,270),(640,284),(616,296),(606,320),(626,350),(650,380),(668,410),(672,440),(660,470),(630,500),(600,516),(584,530),(596,506),(618,480),(636,446),(632,412),(612,380),(590,350),(574,320),(560,290)]


def ban_do():
    """Bản đồ: lục địa châu Á phía trên, Việt Nam hình chữ S (sao đỏ cam = Hà Nội), biển xanh; khối khí lạnh xanh từ phía bắc theo mũi tên đi qua biển vào miền Bắc."""
    asia = (f'<path d="M0 0 L960 0 L960 170 Q880 190 820 230 Q760 250 700 240 Q660 236 640 250 L560 250 Q520 250 480 280 Q420 330 380 330 L0 360 Z" fill="{LL}"/>')
    vn = '<path d="M' + " L".join(f"{a} {b}" for a, b in VN) + f'Z" fill="{LD}"/>'
    cold = circ(760, 80, 80, W, 0.55) + circ(830, 60, 60, W, 0.55) + snowflake(790, 75, 26)
    return svg(rect(0, 0, 960, 540, WATER), asia, vn, cold,
               g("wind", f'<path d="M740 150 Q760 230 720 260 Q690 280 650 270" stroke="{BLUED}" stroke-width="16" fill="none" stroke-dasharray="36 24"{RC}/>',
                 arrow(680, 282, 640, 268, BLUED, 16, 30)),
               g("star", circ(608, 262, 12, OR)))


def lop_khi():
    """Cánh tay có quầng khí ấm màu cam bao quanh; gió xanh thổi quầng ấm bay đi."""
    arm = rect(80, 340, 640, 110, SAND, 55) + rect(700, 330, 160, 130, OR, 30)
    return svg(rect(0, 0, 960, 540, DEEP),
               g("warm", rect(60, 310, 680, 170, OR, 85, 0.35)), arm,
               g("windarr", *[arrow(120 + k * 220, 270 - (k % 2) * 20, 300 + k * 220, 250 - (k % 2) * 20, WATER, 12) for k in range(3)],
                 *[circ(320 + k * 220, 250 - (k % 2) * 20, 14, OR, 0.6) for k in range(3)]))


# ---------- vẽ lại lần 3 (08/12 22h30) ----------
def person(x, y, s=1.0, coat=OR, hat=None, scarf=None, mood=0, shiver=False):
    """Người đầy đủ: đầu, tóc, cổ, áo có cổ, hai tay có bàn tay, quần, giày."""
    T = f'transform="translate({x} {y}) scale({s})"'
    p = [shadow(0, 0, 40, 7),
         rect(-20, -78, 17, 74, BLUED, 8), rect(3, -78, 17, 74, BLUED, 8),
         f'<ellipse cx="-14" cy="-4" rx="16" ry="8" fill="{WOODD}"/>', f'<ellipse cx="14" cy="-4" rx="16" ry="8" fill="{WOODD}"/>',
         f'<path d="M-32 -74 L-30 -148 Q-30 -160 -16 -162 L16 -162 Q30 -160 30 -148 L32 -74 Z" fill="{coat}"/>',
         f'<path d="M-32 -150 Q-48 -120 -44 -88" stroke="{coat}" stroke-width="16" fill="none"{RC}/>', circ(-44, -82, 9, SAND),
         f'<path d="M32 -150 Q48 -120 44 -88" stroke="{coat}" stroke-width="16" fill="none"{RC}/>', circ(44, -82, 9, SAND),
         line(0, -150, 0, -80, WOODD, 2, 0.4), rect(-7, -172, 14, 14, SAND, 4),
         circ(0, -192, 26, SAND), f'<path d="M-27 -196 Q-26 -224 0 -224 Q27 -224 27 -196 Q12 -208 -27 -196Z" fill="{WOODD}"/>',
         circ(-9, -192, 3.5, DEEP), circ(9, -192, 3.5, DEEP), circ(-15, -182, 5, OR, 0.3), circ(15, -182, 5, OR, 0.3),
         f'<path d="M-7 -178 Q0 {-178 + (8 if mood else -6)} 7 -178" stroke="{WOODD}" stroke-width="3" fill="none"{RC}/>']
    if hat:
        p.append(f'<path d="M-28 -200 Q-27 -232 0 -232 Q27 -232 28 -200Z" fill="{hat}"/>' + circ(0, -234, 7, hat))
    if scarf:
        p.append(rect(-24, -170, 48, 14, scarf, 7) + rect(8, -164, 12, 34, scarf, 6))
    if shiver:
        p.append("".join(f'<path d="M{d * 52} {-160 + k * 22} q{d * 6} 6 0 12" stroke="{WATER}" stroke-width="4" fill="none"{RC}/>' for d in (-1, 1) for k in range(3)))
    return f'<g {T}>' + "".join(p) + "</g>"


def scooter(x, y, s=1.0, coat=WATER, poncho=True, cover=False):
    """Xe tay ga: hai bánh lốp đen chạm đất, thân xe nằm giữa hai bánh, người ngồi trên yên."""
    T = f'transform="translate({x} {y}) scale({s})"'
    tire = lambda cx: circ(cx, -34, 34, DEEP) + circ(cx, -34, 16, GL) + circ(cx, -34, 6, GD)
    p = [f'<ellipse cx="0" cy="2" rx="120" ry="9" fill="#0A2A66" fill-opacity="0.3"/>', tire(-78), tire(80),
         f'<path d="M-118 -52 Q-120 -96 -70 -100 L20 -100 Q40 -100 46 -78 L58 -50 Q30 -40 -40 -44 Q-90 -40 -118 -52Z" fill="{BLUED}"/>',
         f'<path d="M52 -64 L84 -160 L104 -156 L80 -58 Z" fill="{BLUED}"/>', line(74, -164, 112, -170, GD, 8), circ(108, -140, 9, SAND),
         rect(-60, -116, 76, 18, GD, 9), rect(-6, -108, 70, 14, GD, 7)]
    rider = [rect(-14, -110, 60, 22, BLUED, 10), rect(34, -110, 20, 64, BLUED, 9), f'<ellipse cx="50" cy="-46" rx="18" ry="8" fill="{WOODD}"/>',
             f'<path d="M-34 -110 L-30 -196 Q-16 -214 12 -210 L24 -116 Z" fill="{OR}"/>',
             f'<path d="M8 -196 Q50 -186 90 -168" stroke="{OR}" stroke-width="16" fill="none"{RC}/>', circ(96, -166, 9, SAND)]
    if poncho:
        rider += [f'<path d="M-76 -96 Q-62 -226 4 -228 Q64 -226 104 -150 L96 -140 Q40 -116 -76 -96Z" fill="{coat}"/>', circ(98, -164, 9, SAND)]
    head = [circ(0, -244, 26, SAND), f'<path d="M-30 -246 Q-28 -282 0 -282 Q30 -282 30 -248 Z" fill="{OR}"/>', rect(-26, -252, 54, 8, DEEP, 4, 0.8),
            circ(12, -240, 3.5, DEEP)]
    if cover or poncho:
        head.append(rect(-2, -234, 28, 14, W, 6))
    return f'<g {T}>' + "".join(p + rider + head) + "</g>"


def gust(x, y, ln=260, c=W, w=7, op=0.9):
    """Luồng gió: đường cong mềm kết thúc bằng vòng xoắn."""
    return (f'<path d="M{x} {y} Q{x + ln * 0.35} {y - 24} {x + ln * 0.7} {y} T{x + ln} {y - 6} q34 -6 30 -34 q-4 -22 -26 -18 q-16 4 -12 20" '
            f'stroke="{c}" stroke-width="{w}" stroke-opacity="{op}" fill="none"{RC}/>')


def leaf(x, y, r=0):
    return f'<path d="M{x} {y} q14 -16 30 0 q-16 16 -30 0Z" fill="{LF}" transform="rotate({r} {x} {y})"/>'


def hn_mua():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 0, 960, 220, GR, 0, 0.5),
               "".join(rect(20 + i * 130, 150 - (i % 3) * 20, 100, 100 + (i % 3) * 20, GL if i % 2 else GR) for i in range(8)),
               rect(0, 240, 960, 130, MIDB), rect(0, 240, 960, 130, GSKY, 0, 0.35), thap_rua(620, 320, 0.8),
               lieu(110, 100, 0.9), rect(0, 370, 960, 170, GD), rect(0, 370, 960, 8, GL),
               g("bikes", scooter(330, 520, 0.72, WATER), scooter(740, 520, 0.72, OR)),
               g("rain", rain(1, 90, W, 0.35, 14)))


def xe_may():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 330, 960, 210, WOOD), rect(0, 330, 960, 210, GSKY, 0, 0.3),
               long_bien(300), rect(0, 322, 960, 30, GD), g("bike", scooter(420, 412, 0.95, OR, poncho=False, cover=True)),
               g("wind", gust(600, 160, 300), gust(640, 230, 260), leaf(880, 190, 20), leaf(820, 260, -30)),
               g("rain", rain(4, 80, W, 0.35, 14)))


def xe_che():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 400, 960, 140, GD), line(0, 470, 960, 470, W, 6, 0.6),
               g("bike", scooter(480, 440, 1.0, BLUED, poncho=False, cover=True)), g("rain", rain(11, 80)))


def len_gio():
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 430, 960, 110, GR),
               g("kid", person(560, 480, 1.4, OR, scarf=SANDD, shiver=True)),
               g("wind", gust(60, 230, 380), gust(90, 310, 340), gust(60, 390, 360), leaf(470, 200, 10), leaf(420, 360, -20)),
               g("rain", rain(8, 70)))


def lop_khi():
    """Hai người đứng ngoài trời: trái không gió, quầng khí ấm cam ôm sát người; phải có gió thổi, quầng ấm bị cuốn đi, người run."""
    glow = lambda x: f'<ellipse cx="{x}" cy="380" rx="90" ry="150" fill="{OR}" fill-opacity="0.35"/>'
    torn = "".join(f'<ellipse cx="{820 + k * 40}" cy="{300 + k * 30}" rx="{30 - k * 6}" ry="{20 - k * 4}" fill="{OR}" fill-opacity="{0.35 - k * 0.08}"/>' for k in range(3))
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 470, 960, 70, GR), line(480, 160, 480, 540, W, 4, 0.5),
               g("warm", glow(240)), person(240, 500, 1.3, SANDD, mood=1),
               f'<ellipse cx="700" cy="380" rx="70" ry="120" fill="{OR}" fill-opacity="0.12"/>', person(700, 500, 1.3, SANDD, shiver=True),
               g("windarr", gust(500, 260, 300), gust(520, 340, 280), gust(500, 420, 300), torn))


def ban_do():
    """Không dùng bản đồ: núi tuyết phương bắc (trái) → gió lạnh đi qua biển, cuốn hơi nước → Hà Nội mưa phùn (phải)."""
    mts = (f'<path d="M0 300 L90 150 L170 260 L250 120 L340 300 Z" fill="{GL}"/>'
           f'<path d="M64 194 L90 150 L116 194 L100 186 L90 198 L78 186Z" fill="{W}"/><path d="M220 170 L250 120 L280 170 L262 162 L250 176 L238 162Z" fill="{W}"/>')
    sea = rect(300, 330, 360, 210, WATER) + "".join(f'<path d="M{320 + k * 60} {370 + (k % 2) * 40} q15 -10 30 0 t30 0" stroke="{W}" stroke-width="4" fill="none"{RC}/>' for k in range(6))
    drops = "".join(f'<path d="M{380 + k * 70} {300 - (k % 2) * 30} q8 14 0 22 q-8 -8 0 -22" fill="{W}"/>' for k in range(4))
    city = rect(640, 140, 320, 400, GSKY) + rect(640, 360, 320, 180, GD) + thap_rua(800, 380, 0.55) + "".join(rect(660 + i * 60, 260 - (i % 2) * 30, 50, 100 + (i % 2) * 30, GR) for i in range(5))
    return svg(rect(0, 0, 960, 540, PALE), rect(640, 0, 320, 540, GSKY), rect(0, 300, 300, 240, W), mts, sea, city,
               g("wind", gust(120, 250, 300, BLUED, 10), gust(330, 220, 300, BLUED, 10), drops),
               g("star", rain(12, 30, W, 0.5, 14)))


def sweater_person(x, wet):
    p = person(x, 500, 1.3, SANDD if not wet else "#C9A86A" if False else SANDD, mood=0 if wet else 1, shiver=wet)
    if wet:
        p += "".join(f'<path d="M{x + dx} {330 + dy} q7 12 0 18 q-7 -6 0 -18" fill="{BLUE}"/>' for dx, dy in [(-20, 10), (14, 40), (-6, 70), (24, 0)])
    return p


def loupe(cx, cy, wet):
    r = 150
    inner = [circ(cx, cy, r, SANDD)]
    inner += [f'<path d="M{cx - r} {cy - 60 + k * 30} Q{cx} {cy - 70 + k * 30} {cx + r} {cy - 60 + k * 30}" stroke="{WOOD}" stroke-width="5" fill="none" stroke-opacity="0.6"/>' for k in range(5)]
    inner += [circ(cx - 80 + c * 80, cy - 40 + rr * 80, 28, BLUE if wet else W) for c in range(3) for rr in range(2)]
    if wet:
        inner += [arrow(cx - 40 + k * 40 + 20, cy + 80, cx - 40 + k * 40 + 20, cy - 130, OR, 6, 16) for k in range(3)]
    else:
        inner += [f'<path d="M{cx - 40 + k * 40 + 20} {cy + 80} L{cx - 40 + k * 40 + 20} {cy - 40} Q{cx - 40 + k * 40 + 20} {cy - 70} {cx - 58 + k * 40} {cy - 52} L{cx - 58 + k * 40} {cy + 40}" stroke="{OR}" stroke-width="6" fill="none"{RC}/>' for k in range(3)]
    return (f'<defs><clipPath id="lp{cx}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs><g clip-path="url(#lp{cx})">' + "".join(inner) + "</g>"
            + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GD}" stroke-width="12"/>')


def soi(wet=False):
    """Người mặc áo len + kính lúp soi vào áo. Khô: túi khí trắng giữ nhiệt quay lại. Ẩm: nước xanh chiếm chỗ, nhiệt thoát ra, người run."""
    if not wet:
        return svg(rect(0, 0, 960, 540, PALE), rect(0, 470, 960, 70, WOOD), person(330, 500, 1.4, SANDD, mood=1),
                   line(370, 320, 530, 300, GD, 8), g("pockets", loupe(680, 300, False)))
    return svg(rect(0, 0, 960, 540, GSKY), rect(0, 470, 960, 70, GR), g("rain", rain(13, 50, W, 0.35, 14)),
               sweater_person(250, True), line(290, 320, 470, 300, GD, 8), g("pockets", loupe(620, 300, True)))

S = {"A-HN-MUA": hn_mua, "A-CHAU-AU": chau_au, "A-BANG": bang, "A-HOP-HOI": hop_hoi, "A-THANH": thanh,
     "A-SOI-LEN": lambda: soi(False), "A-SOI-AM": lambda: soi(True), "A-CHIM-SE": chim_se, "A-AO-PHOI": ao_phoi, "A-QUAT": quat,
     "A-BAN-DO": ban_do, "A-LOP-KHI": lop_khi, "A-XE-MAY": xe_may, "A-NHA-AU": nha_au, "A-NHA-HN": nha_hn, "A-24H": h24,
     "A-HE": he, "A-AO-XU-LANH": xu_lanh, "A-AO-LEN-GIO": len_gio, "A-NAO": nao, "A-3-LOP": ba_lop, "A-XE-CHE": xe_che,
     "A-PHONG-AM": phong_am, "A-NOM": nom}
BOB = lambda l, amp, ax, p: {"layer": l, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
TW = lambda l, lo=0.3, p=0.8: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
FALL = lambda l, p=0.9: {"layer": l, "recipe": "fall", "dx": -20, "dy": 540, "period_s": max(p * 2.2, 2.0)}
MOTION = {
 "A-HN-MUA": [FALL("rain"), BOB("bikes", 4, 15, 3.0)], "A-CHAU-AU": [TW("sun", 0.6, 1.8), BOB("kid", 5, 6, 1.8), BOB("cafe", 4, 0, 2.2)],
 "A-BANG": [BOB("pins", 6, 5, 1.8)], "A-HOP-HOI": [BOB("beads", 8, 7, 1.8)], "A-THANH": [BOB("bars", 3, 0, 2.4)],
 "A-SOI-LEN": [BOB("pockets", 6, 0, 2.2)], "A-SOI-AM": [BOB("pockets", 8, 0, 2.0), FALL("rain", 0.9)],
 "A-CHIM-SE": [BOB("bird", 7, 4, 1.8), FALL("snow", 3.0)], "A-AO-PHOI": [BOB("clothes", 5, 7, 1.8), FALL("drops", 1.2), TW("mist", 0.35, 2.0)],
 "A-QUAT": [{"layer": "blades", "recipe": "rotate", "center": [0, 0], "period_s": 1.0}, BOB("wind", 6, 10, 2.0), TW("cold", 0.35, 1.8)],
 "A-BAN-DO": [BOB("wind", 8, 14, 2.0), FALL("star", 0.9)],
 "A-LOP-KHI": [BOB("windarr", 6, 14, 2.0), TW("warm", 0.5, 2.0)],
 "A-XE-MAY": [BOB("bike", 5, 3, 1.8), BOB("wind", 6, 10, 2.0), FALL("rain", 0.6)],
 "A-NHA-AU": [FALL("snow", 3.0), BOB("heat", 6, 10, 2.0), BOB("kid", 5, 5, 1.8)],
 "A-NHA-HN": [FALL("rain", 1.0), BOB("kid", 6, 4, 1.8)], "A-24H": [{"layer": "hands", "recipe": "rotate", "center": [480, 280], "period_s": 1.6}, BOB("hands", 8, 0, 1.8)],
 "A-HE": [TW("sun", 0.5, 1.8), BOB("waves", 6, 10, 2.0), BOB("kid", 5, 3, 1.8)],
 "A-AO-XU-LANH": [BOB("kid", 6, 8, 1.8), FALL("snow", 3.0)], "A-AO-LEN-GIO": [BOB("wind", 6, 10, 2.0), FALL("rain", 0.8), BOB("kid", 5, 4, 1.8)],
 "A-NAO": [BOB("brain", 6, 0, 2.0), FALL("rainL", 0.9), BOB("faces", 4, 0, 2.2)], "A-3-LOP": [BOB("l3", 7, 0, 1.8), BOB("l2", 5, 0, 1.8), BOB("l1", 4, 0, 1.8), FALL("drops", 1.2)],
 "A-XE-CHE": [BOB("bike", 5, 4, 1.8), FALL("rain", 0.6)], "A-PHONG-AM": [TW("lamp", 0.55, 1.8), BOB("kid", 5, 5, 1.8)],
 "A-NOM": [FALL("drip", 2.0), TW("shine", 0.35, 1.8), TW("fog", 0.35, 1.8), BOB("wall", 12, 0, 1.8)],
}
MOTION["A-24H"] = [TW("cold", 0.35, 1.8), TW("sun", 0.35, 2.0), BOB("bars", 8, 0, 2.0)]

if __name__ == "__main__":
    import yaml
    OUT.mkdir(parents=True, exist_ok=True)
    for k, f in S.items():
        v = f()
        m = re.match(r'(<svg[^>]*>\n)', v)
        cid = "clip-" + k.lower()
        v = m.group(1) + f'<defs><clipPath id="{cid}"><rect x="0" y="0" width="960" height="540"/></clipPath></defs><g clip-path="url(#{cid})">\n' + v[m.end():].replace("\n</svg>", "\n</g>\n</svg>")
        (OUT / f"{k}.svg").write_text(v, encoding="utf-8")
    (OUT / "A-NUT-DANG-KY.svg").write_text(nut(), encoding="utf-8")
    man_f = OUT.parent / "assets.yaml"
    man = yaml.safe_load(man_f.read_text(encoding="utf-8"))
    for a in man["assets"]:
        if a["id"] in MOTION:
            a["motion"] = MOTION[a["id"]]
            a["layers"] = sorted({m["layer"] for m in MOTION[a["id"]]})
    man_f.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    print("Đã vẽ", len(S) + 1, "hình")
