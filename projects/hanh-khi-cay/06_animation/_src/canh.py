"""Cảnh (kind=scene) cho 'Củ hành bắn sương làm bạn khóc'. Khung 540×960. Hành theo hanh.py (15/12/2026)."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hanh import cu_hanh, nua_hanh, suong, W, DEEP, RED, RED_D, SKIN, IVORY, SKY, GR1, BROWN  # noqa: E402

NAVY, GRASS, BROWN_D, GR2, GR3, SAND, ORG, GREEN, GREEN_D, YEL = "#0A2A66", "#5AA84C", "#6B4A2E", "#8C8C94", "#5E5E66", "#F2D49B", "#FF7A2F", "#3E9B4F", "#2F7A3A", "#E3BC78"
V = "0 0 540 960"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def giot(x, y, s=1.0, col=SKY):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C-14 -14 -22 0 -22 14 C-22 30 22 30 22 14 C22 0 14 -14 0 -40Z" fill="{col}"/>'


def khi(cx, cy, n=3, col=SAND):
    return "".join(f'<path d="M{cx - 60 + 60 * k} {cy} C{cx - 80 + 60 * k} {cy - 40} {cx - 40 + 60 * k} {cy - 70} {cx - 60 + 60 * k} {cy - 110}" stroke="{col}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>' for k in range(n))


def dao(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><path d="M-160 0 L60 0 L60 -14 C-40 -60 -120 -40 -160 0Z" fill="{GR1}"/>'
            f'<rect x="60" y="-22" width="120" height="30" rx="12" fill="{BROWN_D}"/><path d="M-150 -6 L50 -6" stroke="{W}" stroke-width="4" stroke-opacity="0.7"/></g>')


def chuot_chui(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="0" cy="0" rx="90" ry="50" fill="{GR3}"/><ellipse cx="-80" cy="6" rx="30" ry="22" fill="{GR3}"/>'
    o += f'<circle cx="-108" cy="2" r="10" fill="{SAND}"/><circle cx="-74" cy="-10" r="4" fill="{NAVY}"/>'
    o += f'<path d="M-60 40 l-20 14 M-40 44 l-16 16 M50 40 l14 14" stroke="{SAND}" stroke-width="8" stroke-linecap="round"/>'
    return o + "</g>"


def hanh_khoc():
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("onion", cu_hanh(260, 760, 1.35)), g("tear", giot(420, 300, 1.6)))


def suong_canh():
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("half", nua_hanh(250, 640, 1.25)), g("mist", suong(250, 500, 1.3)))


def dao_nen():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{BROWN}"/>'
    layer = (f'<path d="M40 640 C40 560 500 560 500 640 L500 700 L40 700Z" fill="{RED_D}"/>'
             f'<path d="M60 650 C120 590 420 590 480 650 L480 700 L60 700Z" fill="{W}"/><path d="M60 650 C120 590 420 590 480 650" stroke="{RED}" stroke-width="6" fill="none"/>')
    return svg(V, o, g("layer", layer), g("knife", dao(300, 580, 1.2, 0)), g("mist", suong(270, 560, 1.2, col=W)))


def chuot_chui_canh():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="300" width="540" height="660" fill="{BROWN}"/><rect y="290" width="540" height="24" fill="{GRASS}"/>'
    o += f'<path d="M270 300 C268 260 280 230 300 210" stroke="{GREEN}" stroke-width="14" fill="none" stroke-linecap="round"/><path d="M260 300 C250 250 240 220 220 200" stroke="{GREEN}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    return svg(V, o, g("onion", cu_hanh(270, 640, 0.9)), g("gas", khi(270, 480)), g("mole", chuot_chui(440, 760, 1.1)))


def luu_dan():
    ring = "".join(f'<circle cx="260" cy="560" r="{r}" fill="none" stroke="{SAND}" stroke-width="10" stroke-opacity="{0.8 - 0.2 * k}" stroke-dasharray="20 18"/>' for k, r in enumerate((230, 270, 310)))
    return svg(V, f'<rect width="540" height="960" fill="{GREEN_D}"/>', g("ring", ring), g("onion", cu_hanh(260, 720, 1.15)))


def hanh_cuoi():
    face = f'<circle cx="215" cy="560" r="10" fill="{NAVY}"/><circle cx="305" cy="560" r="10" fill="{NAVY}"/><path d="M220 610 C240 640 280 640 300 610" stroke="{NAVY}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    cup = f'<path d="M400 340 L480 340 L470 400 C460 430 420 430 410 400Z" fill="{YEL}"/><rect x="430" y="425" width="20" height="30" fill="{YEL}"/><rect x="405" y="455" width="70" height="16" rx="6" fill="{BROWN}"/>'
    return svg(V, f'<rect width="540" height="960" fill="{SKY}"/>', g("onion", cu_hanh(260, 760, 1.2) + face), g("cup", cup))


def dao_sac():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{BROWN}"/><rect x="40" y="660" width="460" height="60" rx="20" fill="{SKIN}"/>'
    few = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="{W}"/>' for x, y in ((250, 520), (290, 500)))
    return svg(V, o, g("half", nua_hanh(260, 620, 0.7)), g("knife", dao(300, 520, 1.3, -10)), g("drops", few))


def tu_lanh():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="820" width="540" height="140" fill="{BROWN}"/>'
    fridge = (f'<rect x="90" y="180" width="360" height="640" rx="30" fill="{W}"/><rect x="110" y="200" width="320" height="600" rx="20" fill="{GR1}" fill-opacity="0.4"/>'
              f'<path d="M110 460 L430 460 M110 640 L430 640" stroke="{GR2}" stroke-width="8"/>')
    snow = "".join(f'<circle cx="{x}" cy="{y}" r="6" fill="{W}"/>' for x, y in ((180, 260), (360, 300), (240, 340), (400, 400), (160, 420), (300, 250)))
    return svg(V, o, g("fridge", fridge), g("onion", cu_hanh(270, 630, 0.6)), g("snow", snow))


def hanh_yen():
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("onion", cu_hanh(260, 760, 1.35)), g("glow", f'<ellipse cx="260" cy="770" rx="180" ry="20" fill="{SAND}" fill-opacity="0.25"/>'))


def dua():
    body = f'<ellipse cx="270" cy="600" rx="140" ry="190" fill="{YEL}"/>' + "".join(f'<path d="M{150 + 40 * k} 440 L{190 + 40 * k} 480 L{150 + 40 * k} 520" stroke="{BROWN}" stroke-width="6" fill="none"/>' for k in range(6)) + "".join(f'<path d="M140 {500 + 60 * k} L400 {500 + 60 * k}" stroke="{BROWN}" stroke-width="5" stroke-opacity="0.5"/>' for k in range(4))
    crown = "".join(f'<path d="M270 420 C{270 + d} 340 {270 + d * 1.4} 300 {270 + d * 1.6} 240" stroke="{GREEN}" stroke-width="22" fill="none" stroke-linecap="round"/>' for d in (-60, -25, 0, 25, 60))
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("crown", crown), g("pine", body))


S = {"A-HANH-KHOC": hanh_khoc(), "A-SUONG": suong_canh(), "A-DAO-NEN": dao_nen(), "A-CHUOT-CHUI": chuot_chui_canh(), "A-LUU-DAN": luu_dan(),
     "A-HANH-CUOI": hanh_cuoi(), "A-DAO-SAC": dao_sac(), "A-TU-LANH": tu_lanh(), "A-HANH-YEN": hanh_yen(), "A-DUA": dua()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-HANH-KHOC": [_B("tear", 60, 0, 0.9), _B("onion", 10, 0, 1.2)],
    "A-SUONG": [_B("mist", 40, 0, 0.5), _T("mist", 0.2, 0.4), _B("half", 6, 0, 1.2)],
    "A-DAO-NEN": [_B("knife", 30, 0, 0.8), _B("mist", 40, 0, 0.5), _P("mist", 0.2, 0.5)],
    "A-CHUOT-CHUI": [_B("mole", 6, 40, 0.9), _B("gas", 30, 0, 0.8), _T("gas", 0.3, 0.6)],
    "A-LUU-DAN": [_P("ring", 0.3, 0.6), _B("ring", 20, 0, 0.6), _B("onion", 12, 0, 1.0)],
    "A-HANH-CUOI": [_B("onion", 16, 0, 0.8), _B("cup", 20, 0, 0.9)],
    "A-DAO-SAC": [_B("knife", 20, 0, 1.4), _T("drops", 0.2, 0.9)],
    "A-TU-LANH": [_B("snow", 30, 10, 1.0), _T("snow", 0.3, 0.8), _B("onion", 8, 0, 1.4)],
    "A-HANH-YEN": [_B("onion", 8, 0, 1.6), _P("glow", 0.3, 1.4)],
    "A-DUA": [_B("crown", 14, 8, 0.9), _B("pine", 10, 0, 1.2)],
}
