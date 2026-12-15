"""Cảnh (kind=scene) cho 'Tép tỏi nguyên không có mùi'. Khung 540×960. Tỏi theo bản chủ dự án duyệt 15/12/2026 (toi.py)."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from toi import cu_toi, tep_toi, W, DEEP, IVORY, SKIN, GR1, GR2, BROWN, ORG, RED  # noqa: E402

NAVY, SKY, GRASS, GRASS2, BROWN_D, GR3, RED_D, SAND, GREEN, GREEN_D = "#0A2A66", "#8AA6CF", "#5AA84C", "#7CC36A", "#6B4A2E", "#5E5E66", "#A8231B", "#F2D49B", "#3E9B4F", "#2F7A3A"
V = "0 0 540 960"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def song(cx, cy, r0=60, n=3, col=SAND):
    return "".join(f'<path d="M{cx - r0 - 40 * k} {cy} A{r0 + 40 * k} {r0 + 40 * k} 0 0 1 {cx + r0 + 40 * k} {cy}" stroke="{col}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="{0.9 - 0.25 * k}"/>' for k in range(n))


def sau(x, y, s=1.0, flip=False):
    f = -1 if flip else 1
    o = f'<g transform="translate({x} {y}) scale({s * f} {s})">'
    o += "".join(f'<circle cx="{-22 * k}" cy="{-6 * (k % 2)}" r="{18 - k}" fill="{GRASS2 if k % 2 else GRASS}"/>' for k in range(5, -1, -1))
    o += f'<circle cx="6" cy="-6" r="4" fill="{NAVY}"/><path d="M4 -20 l-4 -14 M10 -20 l6 -14" stroke="{GREEN_D}" stroke-width="3" stroke-linecap="round"/>'
    return o + "</g>"


def dong_ho(x, y, r=60):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}" stroke="{GR3}" stroke-width="8"/>'
            f'<path d="M{x} {y} L{x} {y - r * 0.7} M{x} {y} L{x + r * 0.5} {y}" stroke="{GR3}" stroke-width="8" stroke-linecap="round"/>')


def toi_no():
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("waves", song(270, 330, 150)), g("clove", tep_toi(270, 660, 2.0, -6)))


def ong_thong():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="720" width="540" height="240" fill="{BROWN}"/>'
    bed = f'<rect x="40" y="560" width="460" height="60" rx="20" fill="{W}"/><rect x="40" y="610" width="20" height="140" fill="{GR2}"/><rect x="480" y="610" width="20" height="140" fill="{GR2}"/>'
    body = (f'<path d="M140 560 C140 480 440 480 470 560Z" fill="{SAND}" stroke="{GR1}" stroke-width="6"/>'
            f'<circle cx="110" cy="520" r="56" fill="{SAND}"/><path d="M70 500 C80 470 120 460 150 480" stroke="{BROWN_D}" stroke-width="14" fill="none" stroke-linecap="round"/>'
            f'<circle cx="126" cy="512" r="5" fill="{NAVY}"/>')
    tube = f'<path d="M300 200 C300 320 300 400 300 520" stroke="{GR3}" stroke-width="10" fill="none" stroke-dasharray="2 0"/><rect x="270" y="150" width="60" height="70" rx="10" fill="{W}" stroke="{GR2}" stroke-width="6"/><circle cx="300" cy="530" r="16" fill="{ORG}"/>'
    breath = "".join(f'<path d="M{x} 460 C{x - 16} 430 {x + 16} 410 {x} 380" stroke="{GR3}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>' for x in (190, 220, 250))
    return svg(V, o, g("bed", bed + body), g("tube", tube), g("breath", breath))


def cu_hoi():
    q = f'<path d="M370 300 C370 240 450 240 450 300 C450 340 410 344 410 390" stroke="{ORG}" stroke-width="24" fill="none" stroke-linecap="round"/><circle cx="410" cy="445" r="16" fill="{ORG}"/>'
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("bulb", cu_toi(230, 680, 1.3)), g("q", q))


def dat(worm_x=420, flee=False):
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="300" width="540" height="660" fill="{BROWN}"/><rect y="290" width="540" height="24" fill="{GRASS}"/>'
    o += "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{BROWN_D}"/>' for x, y in ((60, 420), (480, 520), (90, 800), (430, 860), (250, 880)))
    clove = tep_toi(220, 700, 1.4, -6)
    parts = [o, g("clove", clove)]
    if flee:
        parts.append(g("burst", song(250, 520, 110, 3, ORG)))
        parts.append(g("worm", sau(470, 560, 1.4)))
    else:
        parts.append(g("worm", sau(worm_x, 640, 1.4, flip=True)))
    return svg(V, *parts)


def ban_chai():
    o = f'<rect width="540" height="960" fill="{SKY}"/>'
    brush = f'<g transform="rotate(-30 270 400)"><rect x="120" y="380" width="300" height="34" rx="17" fill="{W}"/><rect x="330" y="330" width="90" height="50" rx="8" fill="{GR1}"/></g>'
    x = f'<path d="M110 240 L430 560 M430 240 L110 560" stroke="{ORG}" stroke-width="22" stroke-linecap="round"/>'
    return svg(V, o, g("brush", brush), g("x", x), g("clock", dong_ho(270, 700, 80)))


def thot():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="640" width="540" height="320" fill="{BROWN}"/>'
    board = f'<rect x="60" y="560" width="420" height="110" rx="24" fill="{SKIN}"/><rect x="60" y="560" width="420" height="20" rx="10" fill="{IVORY}"/>'
    crushed = "".join(f'<ellipse cx="{x}" cy="{y}" rx="34" ry="16" fill="{W}"/>' for x, y in ((170, 590), (240, 600), (310, 586), (370, 598)))
    return svg(V, o, g("board", board + crushed), g("clock", dong_ho(270, 330, 100)))


def tao():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{BROWN}"/>'
    apple = (f'<path d="M270 360 C180 300 90 380 110 500 C130 620 210 680 270 650 C330 680 410 620 430 500 C450 380 360 300 270 360Z" fill="{RED}"/>'
             f'<path d="M400 420 C370 450 380 520 420 540 C430 500 430 450 400 420Z" fill="{IVORY}"/>'
             f'<path d="M270 360 C270 330 280 300 300 280" stroke="{BROWN_D}" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="320" cy="300" rx="30" ry="14" fill="{GREEN}" transform="rotate(-25 320 300)"/>'
             f'<path d="M160 430 C160 400 180 380 200 370" stroke="{W}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="0.6"/>')
    return svg(V, o, g("waves", song(270, 300, 140, 3, GR1)), g("apple", apple))


def tep_yen():
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("clove", tep_toi(270, 660, 2.0, -6)), g("glow", f'<ellipse cx="270" cy="680" rx="160" ry="20" fill="{SAND}" fill-opacity="0.25"/>'))


def hanh():
    onion = (f'<path d="M270 300 C230 360 120 400 120 520 C120 620 190 670 270 670 C350 670 420 620 420 520 C420 400 310 360 270 300Z" fill="{RED_D}"/>'
             f'<path d="M270 320 C250 380 200 430 200 520 C200 600 230 650 270 660" stroke="{RED}" stroke-width="12" fill="none"/>'
             f'<path d="M270 320 C290 380 340 430 340 520 C340 600 310 650 270 660" stroke="{RED}" stroke-width="12" fill="none"/>'
             f'<path d="M270 300 C268 260 280 240 296 226" stroke="{SKIN}" stroke-width="12" fill="none" stroke-linecap="round"/>')
    tear = f'<path d="M430 280 C410 320 400 340 400 360 C400 384 460 384 460 360 C460 340 450 320 430 280Z" fill="{SKY}"/>'
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("onion", onion), g("tear", tear))


S = {"A-TOI-NO": toi_no(), "A-ONG-THONG": ong_thong(), "A-CU-HOI": cu_hoi(), "A-SAU-DAT": dat(), "A-SAU-CHAY": dat(flee=True),
     "A-BAN-CHAI": ban_chai(), "A-THOT": thot(), "A-TAO": tao(), "A-TEP-YEN": tep_yen(), "A-HANH": hanh()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-TOI-NO": [_B("waves", 30, 0, 0.7), _T("waves", 0.2, 0.5), _B("clove", 12, 8, 0.6)],
    "A-ONG-THONG": [_B("breath", 50, 20, 0.8), _P("breath", 0.0, 0.8), _B("tube", 16, 0, 1.0), _B("bed", 8, 0, 1.2)],
    "A-CU-HOI": [_B("q", 24, 0, 0.9), _B("bulb", 8, 0, 1.4)],
    "A-SAU-DAT": [_B("worm", 4, 40, 1.0), _B("clove", 6, 0, 1.6)],
    "A-SAU-CHAY": [_B("burst", 24, 0, 0.5), _P("burst", 0.3, 0.5), _B("worm", 6, 40, 0.5)],
    "A-BAN-CHAI": [_B("brush", 0, 40, 0.5), _P("x", 0.4, 0.8), {"layer": "clock", "recipe": "rotate", "center": [270, 700], "period_s": 2}],
    "A-THOT": [{"layer": "clock", "recipe": "rotate", "center": [270, 330], "period_s": 2}, _B("board", 6, 0, 1.4)],
    "A-TAO": [_B("waves", 30, 0, 0.9), _P("waves", 0.0, 1.2), _B("apple", 10, 0, 1.2)],
    "A-TEP-YEN": [_B("clove", 8, 0, 1.6), _P("glow", 0.3, 1.4)],
    "A-HANH": [_B("tear", 40, 0, 0.9), _B("onion", 8, 0, 1.4)],
}
