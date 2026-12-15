"""Cảnh (kind=scene) cho 'Con vật này thải ra phân hình khối vuông'. Khung 540×960. Wombat theo bản duyệt 15/12/2026 (wombat.py)."""
import sys
sys.dont_write_bytecode = True
import random
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from wombat import wombat, cube, W, DEEP, FUR, FUR_D, FUR_L, NOSE, DUNG  # noqa: E402

DARKG, GRASS, GRASS2, SKY, SEA, SEA2, STONE, STONE2, TABLE, SAND, ORANGE, HAND = "#2F7A3A", "#5AA84C", "#3E9B4F", "#8AA6CF", "#1F7FC4", "#145A9E", "#8C8C94", "#B4B4BC", "#8A5A2B", "#F2D49B", "#FF7A2F", "#E3BC78"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


V = "0 0 540 960"


def forest(seed=1):
    o = f'<rect width="540" height="960" fill="{DARKG}"/><rect y="700" width="540" height="260" fill="{GRASS}"/>'
    r = random.Random(seed)
    o += "".join(f'<path d="M{r.uniform(0, 540):.0f} 700 l{r.uniform(-8, 8):.0f} -{r.uniform(14, 30):.0f}" stroke="{GRASS2}" stroke-width="4" stroke-linecap="round"/>' for _ in range(30))
    o += "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{GRASS2}" fill-opacity="0.5"/>' for x, y, rr in ((60, 200, 90), (480, 260, 110), (250, 120, 70)))
    return o


def khoi():
    return svg(V, forest(), g("wombat", wombat(200, 790, 0.95)), g("cube", cube(390, 390, 3.6)))


def dong():
    cubes = "".join(cube(x, y, 1.2) for x, y in ((180, 760), (250, 760), (320, 760), (215, 715), (285, 715), (250, 670)))
    fly = "".join(cube(x, y, 0.9) for x, y in ((110, 520), (420, 480), (330, 400)))
    return svg(V, forest(2), g("pile", cubes), g("fly", fly))


def xray():
    bones = (f'<g transform="translate(220 820) scale(1.15)"><path d="M-120 -120 C-100 -170 -40 -180 -20 -130 C0 -170 60 -170 80 -120" stroke="{W}" stroke-width="10" fill="none" stroke-dasharray="14 10" stroke-linecap="round"/></g>')
    x = f'<path d="M90 520 L390 820 M390 520 L90 820" stroke="{ORANGE}" stroke-width="20" stroke-linecap="round"/>'
    return svg(V, forest(3), g("wombat", f'<g opacity="0.75">{wombat(210, 840, 1.15)}</g>'), g("bones", bones), g("x", x))


def tui(sq=False):
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="640" width="540" height="320" fill="{TABLE}"/><rect y="640" width="540" height="14" fill="{FUR_D}"/>'
    if sq:
        bag = f'<rect x="170" y="380" width="200" height="200" rx="10" fill="{ORANGE}"/>'
        sticks = "".join(f'<rect x="{x - 6}" y="370" width="12" height="220" rx="5" fill="{SAND}"/>' for x in (170, 370)) + "".join(f'<rect x="160" y="{y - 6}" width="220" height="12" rx="5" fill="{SAND}"/>' for y in (380, 580))
    else:
        bag = f'<ellipse cx="270" cy="480" rx="130" ry="120" fill="{ORANGE}"/>'
        sticks = "".join(f'<rect x="{270 + 120 * dx - 6}" y="{480 + 110 * dy - 60}" width="12" height="120" rx="5" fill="{SAND}"/>' for dx, dy in ((-0.7, 0), (0.7, 0))) + "".join(f'<rect x="{270 - 60}" y="{480 + 105 * dy - 6}" width="120" height="12" rx="5" fill="{SAND}"/>' for dy in (-0.75, 0.75))
    hands = (f'<path d="M20 470 C60 420 110 430 130 470 C110 510 60 520 20 470Z" fill="{HAND}"/><path d="M520 470 C480 420 430 430 410 470 C430 510 480 520 520 470Z" fill="{HAND}"/>'
             if not sq else f'<path d="M20 480 C60 430 120 440 160 480 C120 520 60 530 20 480Z" fill="{HAND}"/><path d="M520 480 C480 430 420 440 380 480 C420 520 480 530 520 480Z" fill="{HAND}"/>')
    return svg(V, o, g("bag", bag), g("sticks", sticks), g("hands", hands))


def da():
    rock = f'<path d="M260 760 C270 660 360 630 440 650 C500 670 520 730 510 770Z" fill="{STONE}"/><path d="M300 690 C340 660 400 656 440 670" stroke="{STONE2}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    cubes = "".join(cube(x, y, 1.0) for x, y in ((360, 630), (410, 630), (385, 595)))
    return svg(V, forest(4), g("rock", rock), g("cubes", cubes), g("wombat", wombat(150, 840, 1.0)))


def ca_heo():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="380" width="540" height="580" fill="{SEA}"/><rect y="600" width="540" height="360" fill="{SEA2}" fill-opacity="0.6"/>'
    dol = (f'<g transform="translate(270 430)"><path d="M-200 10 C-120 -60 80 -70 180 -10 C210 10 200 30 170 30 C60 50 -100 50 -200 10Z" fill="{STONE}"/>'
           f'<path d="M-20 -50 C-10 -90 20 -112 30 -104 C20 -90 20 -70 30 -48Z" fill="{STONE}"/><path d="M176 0 L230 6 L176 18Z" fill="{STONE}"/><path d="M-200 10 L-250 -20 L-240 30Z" fill="{STONE}"/>'
           f'<path d="M140 -6 q10 -6 20 0" stroke="{DEEP}" stroke-width="4" fill="none" stroke-linecap="round"/><path d="M-60 30 C0 42 80 40 150 24" stroke="{STONE2}" stroke-width="10" fill="none" stroke-linecap="round"/></g>')
    return svg(V, o, g("dolphin", dol), g("waves", "".join(f'<path d="M{x} {y} q16 -8 32 0" stroke="{W}" stroke-width="3" fill="none" stroke-opacity="0.6"/>' for x, y in ((40, 520), (380, 560), (200, 700), (450, 820)))))


S = {"A-WB-KHOI": khoi(), "A-WB-DONG": dong(), "A-WB-XRAY": xray(), "A-WB-TUI": tui(), "A-WB-TUI-VUONG": tui(True), "A-WB-DA": da(), "A-CA-HEO": ca_heo()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-WB-KHOI": [_B("wombat", 8, 10, 1.4), _B("cube", 24, 0, 1.0)],
    "A-WB-DONG": [_B("fly", 40, 20, 0.8), _B("pile", 8, 0, 1.2)],
    "A-WB-XRAY": [{"layer": "x", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.8}, {"layer": "bones", "recipe": "dashflow", "speed": 40}, _B("wombat", 6, 8, 1.6)],
    "A-WB-TUI": [_B("hands", 0, 24, 0.8), _B("bag", 10, 0, 0.8), _B("sticks", 10, 0, 0.8)],
    "A-WB-TUI-VUONG": [_B("hands", 0, 18, 0.8), _T("sticks", 0.4, 0.7), _B("bag", 8, 0, 1.0)],
    "A-WB-DA": [_B("wombat", 8, 16, 1.4), _B("cubes", 6, 0, 1.6)],
    "A-CA-HEO": [_B("dolphin", 14, 10, 1.8), _T("waves", 0.3, 1.0)],
}
