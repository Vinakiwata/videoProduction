"""Cảnh (kind=scene) cho 'Lông gấu Bắc Cực không hề có màu trắng'. Khung 540×960. Gấu theo bản duyệt 15/12/2026 (gau.py)."""
import sys
sys.dont_write_bytecode = True
import random
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from gau import bear, hair, W, DEEP, SHADE, SHADE2, DARK, GREEN  # noqa: E402

SKY, SKY2, SEA, SEA2, ICE, SUN = "#8AA6CF", "#4A98D6", "#1F7FC4", "#145A9E", "#B4B4BC", "#FF7A2F"
GRASS, GRASS2, WOOD, WOOD2, TAN, SAND = "#5AA84C", "#2F7A3A", "#8A5A2B", "#6B4A2E", "#E3BC78", "#F2D49B"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


V = "0 0 540 960"


def arctic(h=620):
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="{h}" width="540" height="{960 - h}" fill="{SEA2}"/>'
    o += f'<path d="M-10 {h + 10} L560 {h - 10} L560 {h + 130} L-10 {h + 150}Z" fill="{W}"/><path d="M-10 {h + 150} L560 {h + 130} L560 {h + 170} L-10 {h + 190}Z" fill="{ICE}"/>'
    o += f'<path d="M0 {h} L0 {h - 110} L70 {h - 50} L140 {h - 90} L200 {h}Z" fill="{ICE}" fill-opacity="0.9"/>'
    return o


def snow(seed=1, n=30):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, 900):.0f}" r="{r.uniform(2, 4):.1f}" fill="{W}" fill-opacity="0.8"/>' for _ in range(n))


def qmark(x, y, s=1.0, col=W):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 -40 C-30 -80 30 -80 30 -40 C30 -10 0 -6 0 20" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="50" r="10" fill="{col}"/></g>')


def bang():
    return svg(V, arctic(), g("snow", snow()), g("bear", bear(215, 760, 0.95)), g("hair", hair(90, 170, 300, 44)))


def da():
    """Cận lông gấu được vén ra để lộ da đen."""
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="120" width="540" height="760" fill="{W}"/>'
    r = random.Random(3)
    fur = "".join(f'<path d="M{x:.0f} {y:.0f} q{r.uniform(-10, 10):.0f} 30 {r.uniform(-6, 6):.0f} 60" stroke="{SHADE}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((r.uniform(0, 540), r.uniform(130, 820)) for _ in range(90)))
    skin = f'<ellipse cx="270" cy="470" rx="140" ry="110" fill="{DARK}"/><ellipse cx="270" cy="470" rx="140" ry="110" fill="#0A2A66" fill-opacity="0.7"/>'
    part = (f'<path d="M110 470 C130 340 200 330 270 330 C340 330 410 340 430 470" stroke="{W}" stroke-width="40" fill="none" stroke-linecap="round"/>'
            f'<path d="M110 470 C130 600 200 610 270 610 C340 610 410 600 430 470" stroke="{W}" stroke-width="40" fill="none" stroke-linecap="round"/>')
    return svg(V, o, g("fur", fur), g("skin", skin), g("part", part))


def hoi():
    return svg(V, arctic(), g("snow", snow(2)), g("q", qmark(380, 260, 1.6)), g("bear", bear(170, 740, 0.75)))


def xanh():
    """Chuồng vườn thú nóng ẩm: cây xanh, hồ nước, gấu ngả màu rêu."""
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="560" width="540" height="400" fill="{TAN}"/>'
    o += f'<rect y="760" width="540" height="200" fill="{SEA}"/>'
    trees = "".join(f'<path d="M{x} 600 L{x} 380" stroke="{WOOD}" stroke-width="16"/><circle cx="{x}" cy="360" r="70" fill="{GRASS}"/><circle cx="{x + 40}" cy="400" r="50" fill="{GRASS2}"/>' for x in (70, 470))
    sunb = f'<circle cx="270" cy="160" r="50" fill="{SUN}"/>'
    return svg(V, o, g("sun", sunb), g("trees", trees), g("bear", bear(180, 720, 0.75, "#B8D8A0".replace("#B8D8A0", GREEN))))


def da_bao():
    """Bàn bếp: cục đá trong suốt bên trái, đống đá bào trắng xoá bên phải."""
    o = f'<rect width="540" height="960" fill="{SKY2}"/><rect y="600" width="540" height="360" fill="{WOOD}"/><rect y="600" width="540" height="16" fill="{WOOD2}"/>'
    cube = f'<rect x="60" y="440" width="150" height="150" rx="14" fill="{W}" fill-opacity="0.25" stroke="{W}" stroke-width="5"/><path d="M80 460 L120 460" stroke="{W}" stroke-width="6" stroke-linecap="round"/>'
    r = random.Random(4)
    pile = f'<path d="M290 600 C300 470 360 430 400 430 C440 430 500 470 510 600Z" fill="{W}"/>' + "".join(
        f'<circle cx="{r.uniform(300, 500):.0f}" cy="{r.uniform(450, 590):.0f}" r="{r.uniform(4, 9):.1f}" fill="{ICE}"/>' for _ in range(30))
    bits = "".join(f'<rect x="{220 + 14 * k}" y="{520 - 8 * (k % 3)}" width="10" height="10" fill="{W}" fill-opacity="0.8" transform="rotate({20 * k} {225 + 14 * k} {525})"/>' for k in range(5))
    return svg(V, o, g("cube", cube), g("bits", bits), g("pile", pile))


def bot():
    """Ly nước trong bên trái, đống bọt xà phòng trắng bên phải."""
    o = f'<rect width="540" height="960" fill="{SKY2}"/><rect y="600" width="540" height="360" fill="{WOOD}"/><rect y="600" width="540" height="16" fill="{WOOD2}"/>'
    glass = f'<path d="M60 360 L210 360 L195 600 L75 600Z" fill="{W}" fill-opacity="0.25" stroke="{W}" stroke-width="5"/><path d="M68 420 L202 420 L195 600 L75 600Z" fill="{SEA}" fill-opacity="0.35"/>'
    r = random.Random(5)
    foam = "".join(f'<circle cx="{r.uniform(300, 500):.0f}" cy="{r.uniform(440, 590):.0f}" r="{r.uniform(18, 40):.0f}" fill="{W}" stroke="{ICE}" stroke-width="2"/>' for _ in range(26))
    return svg(V, o, g("glass", glass), g("foam", foam))


def di():
    return svg(V, arctic(640), g("snow", snow(6)), g("sun", f'<circle cx="430" cy="200" r="50" fill="{SUN}"/>'), g("bear", bear(220, 740, 0.75)))


def wombat():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="600" width="540" height="360" fill="{SAND}"/>'
    o += f'<path d="M0 600 C120 560 260 620 540 580 L540 620 L0 640Z" fill="{GRASS}"/>'
    body = (f'<g transform="translate(240 720)"><ellipse cx="0" cy="0" rx="150" ry="90" fill="{WOOD}"/>'
            f'<path d="M-110 60 L-110 100 M-50 70 L-50 104 M60 70 L60 104 M110 60 L110 100" stroke="{WOOD2}" stroke-width="30" stroke-linecap="round"/>'
            f'<ellipse cx="150" cy="-10" rx="70" ry="60" fill="{WOOD}"/><circle cx="120" cy="-64" r="18" fill="{WOOD2}"/>'
            f'<ellipse cx="208" cy="0" rx="22" ry="18" fill="#0A2A66"/><circle cx="170" cy="-24" r="7" fill="#0A2A66"/></g>')
    cubes = "".join(f'<rect x="{x}" y="{y}" width="34" height="34" rx="4" fill="{WOOD2}"/>' for x, y in ((40, 780), (80, 790), (60, 750)))
    return svg(V, o, g("wombat", body), g("cubes", cubes))


S = {"A-GB-BANG": bang(), "A-GB-DA": da(), "A-GB-HOI": hoi(), "A-GB-XANH": xanh(), "A-GB-DA-BAO": da_bao(), "A-GB-BOT": bot(),
     "A-GB-DI": di(), "A-WOMBAT": wombat()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_F = lambda l, dy, p: {"layer": l, "recipe": "fall", "dx": 0, "dy": dy, "period_s": p}
MOTION = {
    "A-GB-BANG": [_B("bear", 8, 16, 1.8), _B("hair", 20, 0, 1.2), _F("snow", 120, 3.0)],
    "A-GB-DA": [_B("part", 14, 0, 1.0), {"layer": "skin", "recipe": "pulse_opacity", "lo": 0.7, "hi": 1.0, "period_s": 0.8}, _B("fur", 6, 6, 1.4)],
    "A-GB-HOI": [_B("q", 24, 0, 0.9), _T("q", 0.4, 0.9), _B("bear", 8, 16, 1.8), _F("snow", 120, 3.0)],
    "A-GB-XANH": [_B("bear", 8, 16, 1.8), _B("trees", 6, 10, 2.0), _T("sun", 0.5, 1.2)],
    "A-GB-DA-BAO": [_B("bits", 18, 10, 0.7), _T("pile", 0.6, 0.9), _B("cube", 6, 0, 1.4)],
    "A-GB-BOT": [_B("foam", 12, 6, 1.0), _T("glass", 0.6, 1.2)],
    "A-GB-DI": [_B("bear", 10, 30, 1.6), _F("snow", 120, 3.0), _T("sun", 0.5, 1.2)],
    "A-WOMBAT": [_B("wombat", 8, 12, 1.4), _B("cubes", 10, 0, 0.9)],
}
