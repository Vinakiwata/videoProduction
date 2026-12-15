"""Cảnh (kind=scene) cho 'Có con chim bay 13.560 km không hề đáp xuống'. Khung 540×960.
Chim theo bản chủ dự án duyệt 15/12/2026 (chim.py)."""
import sys
sys.dont_write_bytecode = True
import math
import random
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from chim import godwit_stand, godwit_fly, W, DEEP, BROWN, BROWN_D, BUFF, BUFF_D, GREY, GREY_D, PALE, BILL  # noqa: E402

SKY, SKY2, SEA, SEA2, SEA3 = "#8AA6CF", "#4A98D6", "#1F7FC4", "#145A9E", "#3FA7E0"
MUD, MUD2, GRASS, GRASS2, ORANGE = "#6F879E", "#5E5E66", "#7CC36A", "#5AA84C", "#FF7A2F"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


V = "0 0 540 960"


def sky_sea(horizon=620):
    o = f'<rect width="540" height="960" fill="{SKY}"/>'
    o += "".join(f'<rect y="{k * 50}" width="540" height="{horizon - k * 50}" fill="{SKY2}" fill-opacity="0.06"/>' for k in range(8) if horizon - k * 50 > 0)
    o += f'<rect y="{horizon}" width="540" height="{960 - horizon}" fill="{SEA}"/>'
    o += f'<rect y="{horizon + 120}" width="540" height="{840 - horizon}" fill="{SEA2}" fill-opacity="0.5"/>'
    return o


def clouds(seed=1, n=4):
    r = random.Random(seed)
    o = ""
    for _ in range(n):
        x, y, s = r.uniform(-20, 520), r.uniform(150, 520), r.uniform(0.6, 1.1)
        o += f'<g transform="translate({x:.0f} {y:.0f}) scale({s:.2f})"><ellipse cx="0" cy="0" rx="60" ry="20" fill="{W}" fill-opacity="0.85"/><ellipse cx="-22" cy="-12" rx="30" ry="20" fill="{W}" fill-opacity="0.85"/><ellipse cx="20" cy="-14" rx="34" ry="22" fill="{W}" fill-opacity="0.85"/></g>'
    return o


def waves(seed=2, y0=640, y1=940, n=14):
    r = random.Random(seed)
    return "".join(f'<path d="M{r.uniform(0, 500):.0f} {r.uniform(y0, y1):.0f} q16 -8 32 0" stroke="{W}" stroke-width="3" fill="none" stroke-opacity="0.5"/>' for _ in range(n))


def flap(x, y, s):
    """Hai lớp cánh: giương (up) và hạ (down) — twinkle ngược pha tạo vỗ cánh."""
    return g("bird_up", godwit_fly(x, y, s, 0)), g("bird_down", godwit_fly(x, y, s, 1))


def bay():
    path = f'<path d="M30 760 C140 640 260 560 300 470" stroke="{W}" stroke-width="7" stroke-dasharray="18 16" fill="none" stroke-linecap="round"/>'
    up, down = flap(300, 420, 0.95)
    return svg(V, sky_sea(), g("clouds", clouds()), g("waves", waves()), g("path", path), up, down)


def bun(worms=False, seed=4):
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="560" width="540" height="400" fill="{MUD}"/>'
    o += f'<path d="M0 560 C120 540 260 580 540 556 L540 600 L0 600Z" fill="{SEA3}" fill-opacity="0.7"/>'
    r = random.Random(seed)
    o += "".join(f'<ellipse cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(640, 930):.0f}" rx="{r.uniform(14, 30):.0f}" ry="5" fill="{SEA3}" fill-opacity="0.45"/>' for _ in range(12))
    o += f'<path d="M0 520 L80 470 L150 510 L230 450 L330 500 L420 460 L540 510 L540 560 L0 560Z" fill="{GRASS2}"/>'
    wm = ""
    if worms:
        wm = "".join(f'<path d="M{x} {y} q8 -10 16 0 q8 10 16 0" stroke="{ORANGE}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((90, 820), (370, 760), (430, 880), (160, 700)))
    return o, wm


def bun_chim():
    o, _ = bun()
    return svg(V, o, g("bird", godwit_stand(250, 760, 1.2)))


def an_giun():
    o, wm = bun(True, 5)
    return svg(V, o, g("worms", wm), g("bird", godwit_stand(230, 780, 1.15)))


def lich():
    cal = (f'<g transform="translate(270 310)"><rect x="-120" y="-130" width="240" height="250" rx="16" fill="{W}"/>'
           f'<rect x="-120" y="-130" width="240" height="60" rx="16" fill="{ORANGE}"/><rect x="-120" y="-90" width="240" height="20" fill="{ORANGE}"/>'
           + "".join(f'<rect x="{-100 + (k % 4) * 52}" y="{-50 + (k // 4) * 52}" width="40" height="40" rx="6" fill="{PALE}"/>' for k in range(11)) + "</g>")
    up, down = flap(270, 690, 0.7)
    return svg(V, sky_sea(780), g("clouds", clouds(3, 3)), g("cal", cal), up, down)


def bien():
    up, down = flap(270, 300, 0.32)
    return svg(V, sky_sea(240), g("waves", waves(6, 260, 940, 40)), up, down)


def chan():
    """Cận chân dài không màng chạm mặt nước, gợn sóng."""
    o = sky_sea(560)
    legs = (f'<path d="M230 120 L240 560 M300 120 L292 560" stroke="{GREY_D}" stroke-width="16" stroke-linecap="round"/>'
            f'<path d="M240 560 l-50 20 M240 560 l40 26 M240 560 l-6 34 M292 560 l-44 24 M292 560 l46 20 M292 560 l6 34" stroke="{GREY_D}" stroke-width="10" stroke-linecap="round"/>'
            f'<path d="M150 0 L380 0 L360 120 L170 120Z" fill="{BUFF}"/>')
    ripple = "".join(f'<ellipse cx="266" cy="590" rx="{60 + 40 * k}" ry="{14 + 8 * k}" fill="none" stroke="{W}" stroke-width="4" stroke-opacity="{0.7 - 0.2 * k:.1f}"/>' for k in range(3))
    return svg(V, o, g("ripple", ripple), g("legs", legs))


def rada():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="620" width="540" height="340" fill="{SEA}"/>'
    o += f'<path d="M0 640 L0 560 C120 520 200 560 300 540 C380 524 460 560 540 540 L540 720 C400 700 200 720 0 700Z" fill="{GRASS2}"/>'
    dome = (f'<rect x="170" y="440" width="140" height="120" fill="{PALE}"/><path d="M150 450 A90 90 0 0 1 330 450Z" fill="{W}"/>'
            f'<path d="M180 420 L300 420 M200 390 L280 390" stroke="{PALE}" stroke-width="3"/>')
    flock = "".join(godwit_fly(x, y, 0.2, k % 2) for k, (x, y) in enumerate(((380, 250), (430, 290), (330, 300), (470, 220), (400, 330))))
    return svg(V, o, g("dome", dome), g("flock", flock))


def soi():
    """Bàn nghiên cứu: đèn bàn, kính lúp soi bóng chim, sổ ghi chép."""
    o = f'<rect width="540" height="960" fill="{SEA2}"/><rect y="600" width="540" height="360" fill="{BROWN}"/>'
    o += f'<path d="M0 600 L540 600" stroke="{BROWN_D}" stroke-width="8"/>'
    lamp = f'<path d="M440 600 L440 330 L330 260" stroke="{GREY}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M290 240 L370 240 L350 300 L310 300Z" fill="{ORANGE}"/>'
    light = f'<path d="M310 300 L350 300 L420 600 L160 600Z" fill="{BUFF}" fill-opacity="0.35"/>'
    sil = godwit_stand(220, 640, 0.9).replace(f'fill="{BUFF}"', f'fill="{GREY_D}"').replace(f'fill="{BROWN}"', f'fill="{GREY_D}"').replace(f'fill="{BUFF_D}"', f'fill="{GREY_D}"').replace(f'fill="{BILL}"', f'fill="{GREY_D}"')
    glass = f'<circle cx="230" cy="470" r="80" fill="{W}" fill-opacity="0.25" stroke="{GREY}" stroke-width="14"/><path d="M286 528 L350 600" stroke="{BROWN_D}" stroke-width="22" stroke-linecap="round"/>'
    note = f'<rect x="40" y="680" width="150" height="110" rx="6" fill="{W}"/>' + "".join(f'<path d="M58 {706 + 20 * k} l110 0" stroke="{PALE}" stroke-width="5"/>' for k in range(4))
    return svg(V, o, g("light", light), g("lamp", lamp), g("note", note), g("sil", sil), g("glass", glass))


def tim():
    """Chim bay, ngực sáng: tim và cơ ngực vẫn khoẻ."""
    up, down = flap(270, 450, 0.95)
    glow = f'<circle cx="{270 + 0.95 * 30:.0f}" cy="{450 + 0.95 * 8:.0f}" r="40" fill="{ORANGE}" fill-opacity="0.35"/><circle cx="{270 + 0.95 * 30:.0f}" cy="{450 + 0.95 * 8:.0f}" r="16" fill="{ORANGE}"/>'
    return svg(V, sky_sea(), g("clouds", clouds(7)), g("waves", waves(8)), up, down, g("glow", glow))


def lac_da():
    o = f'<rect width="540" height="960" fill="{SKY}"/><path d="M0 600 C120 560 260 620 380 580 C450 560 500 570 540 560 L540 960 L0 960Z" fill="{BUFF}"/>'
    o += f'<path d="M0 720 C140 690 300 740 540 700 L540 960 L0 960Z" fill="{BUFF_D}"/>'
    camel = (f'<g transform="translate(270 640)"><path d="M-110 0 L-104 120 M-70 0 L-66 120 M60 0 L56 120 M90 0 L94 120" stroke="{BROWN}" stroke-width="16" stroke-linecap="round"/>'
             f'<path d="M-130 -10 C-130 -60 -80 -80 -40 -80 C-20 -150 40 -150 60 -80 C100 -80 120 -40 110 0 C60 20 -90 20 -130 -10Z" fill="{BROWN}"/>'
             f'<path d="M100 -30 C130 -60 140 -120 150 -150 C170 -170 200 -160 204 -140 L190 -130 C176 -136 170 -120 162 -90 C150 -50 130 -20 110 0Z" fill="{BROWN}"/>'
             f'<circle cx="184" cy="-150" r="4" fill="{DEEP}"/></g>')
    sun = f'<circle cx="420" cy="220" r="60" fill="{ORANGE}"/>'
    return svg(V, o, g("sun", sun), g("camel", camel))


S = {"A-CB-BAY": bay(), "A-CB-BUN": bun_chim(), "A-CB-LICH": lich(), "A-CB-BIEN": bien(), "A-CB-CHAN": chan(), "A-CB-AN": an_giun(),
     "A-CB-RADA": rada(), "A-CB-SOI": soi(), "A-CB-TIM": tim(), "A-LAC-DA": lac_da()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
FLAP = [{"layer": "bird_up", "recipe": "pulse_opacity", "lo": 0, "hi": 1, "period_s": 0.5},
        {"layer": "bird_down", "recipe": "pulse_opacity", "lo": 1, "hi": 0, "period_s": 0.5}]
MOTION = {
    "A-CB-BAY": FLAP + [_B("bird_up", 16, 0, 1.4), _B("bird_down", 16, 0, 1.4), {"layer": "path", "recipe": "dashflow", "speed": 90}, _B("clouds", 20, 6, 3.0), _T("waves", 0.3, 1.2)],
    "A-CB-BUN": [_B("bird", 6, 0, 1.6)],
    "A-CB-LICH": FLAP + [_B("bird_up", 12, 0, 1.4), _B("bird_down", 12, 0, 1.4), _B("cal", 10, 0, 1.0), _B("clouds", 16, 6, 3.0)],
    "A-CB-BIEN": FLAP + [_B("bird_up", 50, 60, 2.4), _B("bird_down", 50, 60, 2.4), _T("waves", 0.1, 0.9), _B("waves", 18, 30, 1.8)],
    "A-CB-CHAN": [_T("ripple", 0.2, 0.8), _B("ripple", 10, 0, 1.2), _B("legs", 8, 0, 1.6)],
    "A-CB-AN": [_B("bird", 10, 0, 0.8), _B("worms", 6, 6, 0.6)],
    "A-CB-RADA": [_B("flock", 24, 6, 1.6), _T("dome", 0.6, 1.2)],
    "A-CB-SOI": [_B("glass", 22, 6, 1.6), _T("light", 0.4, 1.4)],
    "A-CB-TIM": FLAP + [_B("bird_up", 12, 0, 1.4), _B("bird_down", 12, 0, 1.4), {"layer": "glow", "recipe": "pulse_opacity", "lo": 0.3, "hi": 1.0, "period_s": 0.7}, _B("glow", 12, 0, 1.4), _T("waves", 0.3, 1.2)],
    "A-LAC-DA": [_B("camel", 8, 6, 1.6), _T("sun", 0.6, 1.4)],
}
