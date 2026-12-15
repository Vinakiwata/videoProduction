"""Cảnh (kind=scene) cho 'Bướu lạc đà không chứa một giọt nước nào'. Khung 540×960.
Lạc đà theo bản chủ dự án duyệt 15/12/2026 (lacda.py)."""
import sys
sys.dont_write_bytecode = True
import random
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from lacda import camel, W, DEEP, TAN, TAN_L, BROWN, BROWN_D, GREY_D  # noqa: E402

SKY, SKY2, SUN, SAND, SAND2, WATER, PALM, PALM2, ORANGE = "#8AA6CF", "#4A98D6", "#FF7A2F", "#F2D49B", "#E3BC78", "#3FA7E0", "#5AA84C", "#2F7A3A", "#FF7A2F"
ICE, ICE2, SEA2 = "#B4B4BC", "#8C8C94", "#145A9E"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


V = "0 0 540 960"


def desert(horizon=600, seed=1):
    o = f'<rect width="540" height="960" fill="{SKY}"/>'
    o += f'<path d="M0 {horizon} C120 {horizon - 40} 260 {horizon + 20} 380 {horizon - 20} C450 {horizon - 40} 500 {horizon - 30} 540 {horizon - 40} L540 960 L0 960Z" fill="{SAND}"/>'
    o += f'<path d="M0 {horizon + 140} C140 {horizon + 110} 300 {horizon + 160} 540 {horizon + 120} L540 960 L0 960Z" fill="{SAND2}"/>'
    r = random.Random(seed)
    o += "".join(f'<path d="M{r.uniform(0, 500):.0f} {r.uniform(horizon + 60, 940):.0f} q14 -6 28 0" stroke="{BROWN}" stroke-width="3" fill="none" stroke-opacity="0.35"/>' for _ in range(10))
    return o


def sun(x=430, y=200, r=60):
    return g("sun", f'<circle cx="{x}" cy="{y}" r="{r + 30}" fill="{SUN}" fill-opacity="0.25"/><circle cx="{x}" cy="{y}" r="{r}" fill="{SUN}"/>')


def drop(x, y, s=1.0, col=WATER):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 -40 C14 -18 26 -2 26 14 C26 30 14 40 0 40 C-14 40 -26 30 -26 14 C-26 -2 -14 -18 0 -40Z" fill="{col}"/>'


def qmark(x, y, s=1.0, col=W):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -40 C-30 -80 30 -80 30 -40 C30 -10 0 -6 0 20" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="50" r="10" fill="{col}"/></g>')


def soi():
    """Khung móc: lạc đà to, bướu có viền soi nét đứt, giọt nước bị gạch chéo bên cạnh."""
    xr = f'<ellipse cx="258" cy="400" rx="92" ry="74" fill="none" stroke="{W}" stroke-width="6" stroke-dasharray="14 10"/>'
    nod = drop(258, 400, 0.9) + f'<path d="M222 364 L294 436 M294 364 L222 436" stroke="{ORANGE}" stroke-width="12" stroke-linecap="round"/>'
    return svg(V, desert(640), sun(110, 210, 46), g("camel", camel(240, 780, 1.25)), g("xray", xr), g("nodrop", nod))


def nang():
    heat = "".join(f'<path d="M{x} 560 q10 -12 20 0 t20 0 t20 0" stroke="{W}" stroke-width="3" fill="none" stroke-opacity="0.5"/>' for x in (60, 200, 330))
    return svg(V, desert(600, 2), sun(400, 220, 80), g("heat", heat), g("camel", camel(240, 780, 0.95)))


def hoi():
    return svg(V, desert(640, 3), g("q", qmark(300, 260, 1.6)), g("camel", camel(230, 780, 0.95)))


def gay():
    return svg(V, desert(620, 4), sun(420, 200, 50), g("camel", camel(250, 780, 1.0, 0.3)))


def uong():
    pond = f'<ellipse cx="300" cy="800" rx="220" ry="60" fill="{WATER}"/><ellipse cx="300" cy="790" rx="160" ry="34" fill="{W}" fill-opacity="0.25"/>'
    palms = "".join(f'<path d="M{x} 760 C{x + 6} 680 {x - 4} 620 {x + 10} 560" stroke="{BROWN}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                    + "".join(f'<path d="M{x + 10} 560 q{dx} -30 {dx * 2} 10" stroke="{PALM}" stroke-width="14" fill="none" stroke-linecap="round"/>' for dx in (-50, -25, 25, 50)) for x in (60, 470))
    gauge = (f'<rect x="420" y="150" width="60" height="300" rx="12" fill="{W}" fill-opacity="0.5"/>'
             f'<rect x="428" y="250" width="44" height="192" rx="8" fill="{WATER}"/>')
    cam = camel(170, 790, 0.85).replace('<g transform="translate(170 790) scale(0.85)">', '<g transform="translate(170 790) scale(0.85) rotate(8)">')
    return svg(V, desert(640, 5), g("palms", palms), g("pond", pond), g("camel", cam), g("gauge", gauge))


def giot():
    d = drop(270, 420, 4.2, ORANGE) + f'<ellipse cx="240" cy="380" rx="30" ry="50" fill="{W}" fill-opacity="0.3"/>'
    return svg(V, desert(700, 6), g("drop", d), g("camel", camel(90, 900, 0.5)))


def kho():
    hx, hy = 255, 780 - 1.1 * 300
    glow = f'<ellipse cx="{hx}" cy="{hy:.0f}" rx="90" ry="70" fill="{ORANGE}" fill-opacity="0.35"/>'
    arrows = "".join(f'<path d="M{hx + dx} {hy + 60:.0f} L{hx + dx * 1.6:.0f} {hy + 260:.0f}" stroke="{ORANGE}" stroke-width="8" stroke-dasharray="12 12" stroke-linecap="round"/>' for dx in (-60, 0, 60))
    return svg(V, desert(640, 7), g("camel", camel(255, 780, 1.1)), g("glow", glow), g("arrows", arrows))


def hoang_hon():
    sky = f'<rect width="540" height="960" fill="{SUN}" fill-opacity="0.35"/>'
    return svg(V, desert(620, 8), sky, sun(380, 470, 90), g("camel", camel(220, 760, 0.95)))


def gau():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="640" width="540" height="320" fill="{SEA2}"/>'
    o += f'<path d="M20 660 L500 640 L520 720 L40 740Z" fill="{W}"/><path d="M40 740 L520 720 L520 760 L60 780Z" fill="{ICE}"/>'
    bear = (f'<g transform="translate(260 640)"><ellipse cx="0" cy="-90" rx="150" ry="80" fill="{W}"/>'
            f'<path d="M-120 -40 L-120 10 M-60 -30 L-60 14 M70 -30 L70 14 M120 -40 L120 10" stroke="{W}" stroke-width="40" stroke-linecap="round"/>'
            f'<ellipse cx="170" cy="-130" rx="60" ry="44" fill="{W}"/><circle cx="150" cy="-168" r="14" fill="{W}"/>'
            f'<circle cx="190" cy="-140" r="6" fill="{DEEP}"/><circle cx="226" cy="-126" r="8" fill="{DEEP}"/></g>')
    return svg(V, o, sun(420, 180, 40), g("bear", bear))


S = {"A-LD-SOI": soi(), "A-LD-NANG": nang(), "A-LD-HOI": hoi(), "A-LD-GAY": gay(), "A-LD-UONG": uong(), "A-LD-GIOT": giot(),
     "A-LD-KHO": kho(), "A-LD-HOANG-HON": hoang_hon(), "A-GAU-BAC-CUC": gau()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-LD-SOI": [_B("camel", 6, 10, 1.6), {"layer": "xray", "recipe": "dashflow", "speed": 60}, _B("nodrop", 16, 0, 1.0), _T("sun", 0.6, 1.4)],
    "A-LD-NANG": [_B("camel", 8, 30, 1.2), _T("heat", 0.1, 0.6), _B("heat", 10, 0, 0.8), _T("sun", 0.5, 1.0)],
    "A-LD-HOI": [_B("q", 24, 0, 0.9), _T("q", 0.4, 0.9), _B("camel", 6, 10, 1.6)],
    "A-LD-GAY": [_B("camel", 10, 6, 2.0), _T("sun", 0.5, 1.2)],
    "A-LD-UONG": [_B("camel", 8, 0, 0.7), _B("gauge", 0, 0, 1.0), _T("gauge", 0.3, 0.5), _B("palms", 6, 10, 2.0), _T("pond", 0.6, 0.9)],
    "A-LD-GIOT": [_B("drop", 20, 0, 1.0), _T("drop", 0.6, 0.8), _B("camel", 6, 10, 1.6)],
    "A-LD-KHO": [{"layer": "glow", "recipe": "pulse_opacity", "lo": 0.3, "hi": 1.0, "period_s": 0.8}, {"layer": "arrows", "recipe": "dashflow", "speed": 70}, _B("camel", 6, 10, 1.6)],
    "A-LD-HOANG-HON": [_B("camel", 8, 20, 1.6), _T("sun", 0.6, 1.4), _B("sun", 10, 0, 2.0)],
    "A-GAU-BAC-CUC": [_B("bear", 10, 12, 1.6), _T("sun", 0.6, 1.2)],
}
