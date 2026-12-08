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


S = {"A-HN-MUA": hn_mua, "A-CHAU-AU": chau_au, "A-BANG": bang, "A-HOP-HOI": hop_hoi, "A-THANH": thanh,
     "A-SOI-LEN": lambda: soi(False), "A-SOI-AM": lambda: soi(True), "A-CHIM-SE": chim_se, "A-AO-PHOI": ao_phoi, "A-QUAT": quat,
     "A-BAN-DO": ban_do, "A-LOP-KHI": lop_khi, "A-XE-MAY": xe_may, "A-NHA-AU": nha_au, "A-NHA-HN": nha_hn, "A-24H": h24,
     "A-HE": he, "A-AO-XU-LANH": xu_lanh, "A-AO-LEN-GIO": len_gio, "A-NAO": nao, "A-3-LOP": ba_lop, "A-XE-CHE": xe_che,
     "A-PHONG-AM": phong_am, "A-NOM": nom}
BOB = lambda l, amp, ax, p: {"layer": l, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
TW = lambda l, lo=0.3, p=0.8: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
FALL = lambda l, p=0.9: {"layer": l, "recipe": "fall", "dx": -40, "dy": 540, "period_s": p}
MOTION = {
 "A-HN-MUA": [FALL("rain"), BOB("bikes", 4, 30, 3.0)], "A-CHAU-AU": [TW("sun", 0.6, 1.6), BOB("kid", 10, 12, 1.6), BOB("cafe", 4, 0, 2.2)],
 "A-BANG": [BOB("pins", 12, 10, 1.8)], "A-HOP-HOI": [BOB("beads", 16, 14, 1.4)], "A-THANH": [BOB("bars", 8, 30, 1.6)],
 "A-SOI-LEN": [BOB("pockets", 14, 10, 1.4)], "A-SOI-AM": [BOB("pockets", 12, 8, 1.6), {"layer": "heat", "recipe": "rise", "dx": 0, "dy": -120, "period_s": 1.2}],
 "A-CHIM-SE": [BOB("bird", 14, 8, 1.4), FALL("snow", 3.0)], "A-AO-PHOI": [BOB("clothes", 10, 14, 1.8), FALL("drops", 1.2), TW("mist", 0.3, 2.0)],
 "A-QUAT": [{"layer": "blades", "recipe": "rotate", "center": [0, 0], "period_s": 0.5}, {"layer": "wind", "recipe": "rise", "dx": 220, "dy": 0.01, "period_s": 0.8}, TW("cold", 0.2, 0.6)],
 "A-BAN-DO": [{"layer": "wind", "recipe": "dashflow", "speed": 120}, TW("star", 0.2, 0.7), BOB("wind", 10, 10, 1.6)],
 "A-LOP-KHI": [{"layer": "windarr", "recipe": "rise", "dx": 280, "dy": 0.01, "period_s": 1.0}, TW("warm", 0.2, 0.8)],
 "A-XE-MAY": [BOB("bike", 10, 6, 0.6), {"layer": "wind", "recipe": "rise", "dx": -300, "dy": 0.01, "period_s": 0.6}, FALL("rain", 0.6)],
 "A-NHA-AU": [FALL("snow", 3.0), {"layer": "heat", "recipe": "rise", "dx": 0, "dy": -100, "period_s": 1.4}, BOB("kid", 10, 10, 1.8)],
 "A-NHA-HN": [FALL("rain", 1.0), BOB("kid", 12, 8, 0.5)], "A-24H": [{"layer": "hands", "recipe": "rotate", "center": [480, 280], "period_s": 0}, BOB("hands", 16, 0, 1.2)],
 "A-HE": [TW("sun", 0.5, 1.0), {"layer": "waves", "recipe": "rise", "dx": 0, "dy": -80, "period_s": 1.0}, BOB("kid", 10, 6, 1.4)],
 "A-AO-XU-LANH": [BOB("kid", 12, 16, 1.6), FALL("snow", 3.0)], "A-AO-LEN-GIO": [{"layer": "wind", "recipe": "rise", "dx": 300, "dy": 0.01, "period_s": 0.8}, FALL("rain", 0.8), BOB("kid", 10, 8, 0.4)],
 "A-NAO": [BOB("brain", 16, 10, 1.4), FALL("rainL", 0.9)], "A-3-LOP": [BOB("l3", 14, 0, 1.6), BOB("l2", 10, 0, 1.3), BOB("l1", 8, 0, 1.0), FALL("drops", 1.2)],
 "A-XE-CHE": [BOB("bike", 10, 8, 0.6), FALL("rain", 0.6)], "A-PHONG-AM": [TW("lamp", 0.55, 1.6), BOB("kid", 10, 10, 1.6)],
 "A-NOM": [FALL("drip", 2.0), TW("shine", 0.0, 1.0), TW("fog", 0.0, 1.6), BOB("wall", 24, 0, 1.2)],
}
MOTION["A-24H"] = [BOB("hands", 18, 12, 1.2)]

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
