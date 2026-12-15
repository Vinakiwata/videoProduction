"""Cảnh (kind=scene) cho 'Ớt không hề nóng'. Khung 540×960. Quả ớt theo bản chủ dự án duyệt 15/12/2026 (ot.py)."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ot import ot, lua, W, DEEP, RED, RED_D, ORG, GRN, GRN_D  # noqa: E402

SKY, SKY2, GRASS, GRASS2, BROWN, BROWN_D, SAND, SAND2 = "#8AA6CF", "#5B7DB1", "#5AA84C", "#7CC36A", "#8A5A2B", "#6B4A2E", "#F2D49B", "#E3BC78"
GR1, GR2, GR3, NAVY = "#B4B4BC", "#8C8C94", "#5E5E66", "#0A2A66"
V = "0 0 540 960"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def chim(x, y, s=1.0, flip=False):
    """Chim sẻ nâu xám đứng, mỏ cam; gốc ở chân."""
    f = -1 if flip else 1
    o = f'<g transform="translate({x} {y}) scale({s * f} {s})">'
    o += f'<path d="M-10 0 L-14 -24 M10 0 L6 -24" stroke="{ORG}" stroke-width="5" stroke-linecap="round"/>'
    o += f'<path d="M-70 -60 C-80 -40 -60 -20 -10 -22 C40 -24 60 -60 50 -90 C40 -120 0 -130 -30 -110 L-100 -80Z" fill="{GR2}"/>'
    o += f'<path d="M-60 -70 C-40 -50 0 -50 20 -70 C0 -60 -30 -62 -60 -70Z" fill="{GR3}"/>'
    o += f'<path d="M-30 -110 C-10 -150 50 -150 60 -110 C64 -90 50 -80 40 -82Z" fill="{BROWN}"/>'
    o += f'<path d="M58 -112 L88 -104 L58 -96Z" fill="{ORG}"/><circle cx="40" cy="-114" r="6" fill="{NAVY}"/><circle cx="42" cy="-116" r="2" fill="{W}"/>'
    o += f'<path d="M-10 -40 C10 -30 30 -36 40 -50" stroke="{GR1}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    return o + "</g>"


def chuot(x, y, s=1.0):
    """Chuột xám nhìn phải, tai tròn hồng nhạt, đuôi dài; gốc ở chân."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<path d="M-70 -20 C-120 -10 -150 -40 -170 -20" stroke="{GR2}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M-80 -10 C-90 -70 -20 -100 30 -80 C70 -64 90 -30 70 -8 C40 4 -60 6 -80 -10Z" fill="{GR1}"/>'
    o += f'<circle cx="30" cy="-92" r="22" fill="{GR1}"/><circle cx="30" cy="-92" r="12" fill="{SAND}"/>'
    o += f'<path d="M50 -70 C80 -66 100 -50 104 -40 C90 -34 70 -34 56 -40Z" fill="{GR1}"/><circle cx="104" cy="-41" r="6" fill="{GR3}"/>'
    o += f'<circle cx="66" cy="-60" r="5" fill="{NAVY}"/><path d="M96 -44 l20 -6 M96 -40 l22 2" stroke="{GR3}" stroke-width="2"/>'
    return o + "</g>"


def dia(x, y, w=150):
    return f'<ellipse cx="{x}" cy="{y}" rx="{w / 2}" ry="{w / 8}" fill="{W}"/><ellipse cx="{x}" cy="{y - 4}" rx="{w / 2 - 14}" ry="{w / 8 - 5}" fill="{GR1}" fill-opacity="0.5"/>'


def ot_nho(x, y, s, col=RED, dark=RED_D, rot=60):
    return ot(x, y, s, col=col, dark=dark, rot=rot)


def toi(x, y, s=1.0):
    """Củ tỏi trắng ngà, khía múi, chóp xoắn."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<path d="M0 -150 C-20 -120 -110 -100 -110 -20 C-110 40 -50 60 0 60 C50 60 110 40 110 -20 C110 -100 20 -120 0 -150Z" fill="{W}"/>'
    o += "".join(f'<path d="M0 -140 C{k * 20} -100 {k * 50} -40 {k * 40} 54" stroke="{GR1}" stroke-width="4" fill="none"/>' for k in (-2, -1, 1, 2))
    o += f'<path d="M-6 -150 C-4 -180 10 -190 18 -200" stroke="{SAND2}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M-60 58 l10 14 M0 60 l0 16 M60 58 l-10 14" stroke="{SAND2}" stroke-width="5" stroke-linecap="round"/>'
    return o + "</g>"


def ot_lua():
    flames = lua(270, 520, 1.4) + lua(150, 420, 0.9) + lua(400, 400, 0.9)
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("flames", f'<g opacity="0.9">{flames}</g>'), g("chili", ot(240, 420, 1.25, rot=-15)))


def chim_ot():
    sky = f'<rect width="540" height="960" fill="{SKY}"/><circle cx="430" cy="180" r="60" fill="{SAND}"/>'
    branch = f'<path d="M-20 720 C150 690 350 700 560 650" stroke="{BROWN}" stroke-width="26" stroke-linecap="round" fill="none"/><path d="M300 700 C320 650 360 640 390 620" stroke="{BROWN}" stroke-width="12" fill="none" stroke-linecap="round"/><ellipse cx="400" cy="610" rx="40" ry="16" fill="{GRASS}" transform="rotate(-25 400 610)"/>'
    bird = chim(240, 700, 2.2) + ot(430, 460, 0.55, rot=-5)
    return svg(V, sky, g("branch", branch), g("bird", bird))


def hai_dia(focus=None):
    o = f'<rect width="540" height="960" fill="{SAND2}"/><rect y="560" width="540" height="400" fill="{BROWN}"/>'
    plates = dia(140, 520, 220) + dia(400, 520, 220) + ot_nho(90, 470, 0.3, rot=-75) + ot_nho(110, 500, 0.3, rot=-75) + ot_nho(350, 470, 0.3, col=GRN, dark=GRN_D, rot=-75) + ot_nho(370, 500, 0.3, col=GRN, dark=GRN_D, rot=-75)
    return svg(V, o, g("plates", plates), g("mouse", chuot(150, 780, 1.4)), g("bird", chim(400, 790, 1.5, flip=True)))


def gieo_hat():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="760" width="540" height="200" fill="{GRASS}"/>'
    seeds = "".join(f'<ellipse cx="{x}" cy="{y}" rx="16" ry="11" fill="{SAND2}"/>' for x, y in ((280, 440), (250, 540), (220, 640)))
    sprouts = "".join(f'<path d="M{x} 770 C{x} 740 {x + 4} 720 {x} 700" stroke="{GRN}" stroke-width="10" fill="none" stroke-linecap="round"/><ellipse cx="{x - 20}" cy="704" rx="26" ry="12" fill="{GRASS2}"/><ellipse cx="{x + 20}" cy="712" rx="26" ry="12" fill="{GRASS2}"/>' for x in (110, 270, 420))
    bird = f'<g transform="translate(330 450) rotate(-10) scale(1.5)">{chim(0, 0, 1.0)}<path d="M-60 -90 C-40 -160 40 -170 60 -120 C20 -130 -20 -120 -60 -90Z" fill="{GR3}"/></g>'
    return svg(V, o, g("sprouts", sprouts), g("seeds", seeds), g("bird", bird))


def khien():
    o = f'<rect width="540" height="960" fill="{GRASS2}"/><rect y="720" width="540" height="240" fill="{GRASS}"/>'
    shield = f'<path d="M270 300 C200 320 180 360 180 420 C180 560 230 640 270 680 C310 640 360 560 360 420 C360 360 340 320 270 300Z" fill="{RED}" fill-opacity="0.25"/>'
    x = f'<path d="M40 560 L180 700 M180 560 L40 700" stroke="{ORG}" stroke-width="16" stroke-linecap="round"/>'
    return svg(V, o, g("shield", shield), g("chili", ot(260, 330, 0.95, rot=-10)), g("mouse", chuot(120, 720, 0.8)), g("x", x), g("bird", chim(420, 720, 0.95, flip=True)))


def tau_luon():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="820" width="540" height="140" fill="{GRASS}"/>'
    track = f'<path d="M-20 300 C120 240 180 760 300 760 C420 760 450 400 560 420" stroke="{GR3}" stroke-width="14" fill="none"/>' + "".join(f'<path d="M{x} {y} L{x} 960" stroke="{GR2}" stroke-width="8"/>' for x, y in ((60, 280), (300, 770), (480, 430)))
    car = f'<g transform="translate(160 520) rotate(62) scale(2)"><rect x="-60" y="-34" width="120" height="50" rx="14" fill="{RED}"/><circle cx="-30" cy="-46" r="16" fill="{SAND}"/><circle cx="20" cy="-46" r="16" fill="{SAND}"/><path d="M-40 -66 l-12 -22 M30 -66 l12 -22" stroke="{SAND}" stroke-width="7" stroke-linecap="round"/></g>'
    return svg(V, o, g("track", track), g("car", car))


def sua():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{BROWN}"/><rect y="700" width="540" height="14" fill="{BROWN_D}"/>'
    glass = f'<path d="M170 380 L200 720 L340 720 L370 380Z" fill="{W}" fill-opacity="0.35" stroke="{W}" stroke-width="8"/><path d="M180 460 L203 712 L337 712 L360 460Z" fill="{W}"/>'
    drops = "".join(f'<circle cx="{x}" cy="{y}" r="12" fill="{RED}"/>' for x, y in ((230, 560), (300, 600), (260, 650)))
    return svg(V, o, g("glass", glass), g("drops", drops))


def ot_khoi():
    smoke = "".join(f'<path d="M{x} 600 C{x - 30} 540 {x + 30} 480 {x} 420" stroke="{GR1}" stroke-width="14" fill="none" stroke-linecap="round" stroke-opacity="0.6"/>' for x in (200, 280, 360))
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("smoke", smoke), g("chili", ot(230, 360, 1.3, rot=-15)))


def toi_canh():
    o = f'<rect width="540" height="960" fill="{NAVY}"/>'
    bolt = f'<path d="M470 300 L420 400 L460 400 L410 500" stroke="{SAND}" stroke-width="12" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(V, o, g("garlic", toi(240, 600, 1.5)), g("bolt", bolt))


def nao_canh():
    brain = (f'<g transform="translate(270 470) scale(1.4)"><path d="M-150 20 C-170 -60 -110 -130 -40 -130 C0 -160 80 -150 110 -110 C170 -100 180 -20 150 30 C160 80 100 120 40 100 C0 130 -80 120 -100 80 C-150 80 -170 50 -150 20Z" fill="{GR1}"/>'
             f'<path d="M-90 -60 C-60 -40 -60 0 -90 20 M-20 -110 C0 -70 -30 -30 0 10 C30 40 10 80 40 100 M60 -100 C40 -60 90 -40 70 0 C60 30 110 40 120 70" stroke="{GR2}" stroke-width="8" fill="none" stroke-linecap="round"/></g>')
    q = f'<path d="M240 400 C240 340 320 340 320 400 C320 440 280 444 280 490" stroke="{ORG}" stroke-width="24" fill="none" stroke-linecap="round"/><circle cx="280" cy="545" r="16" fill="{ORG}"/>'
    return svg(V, f'<rect width="540" height="960" fill="{NAVY}"/>', g("brain", brain), g("q", q), g("chili", ot(90, 640, 0.45, rot=-30)))


def huy_chuong():
    o = f'<rect width="540" height="960" fill="{NAVY}"/>'
    rib = f'<path d="M200 200 L250 430 L290 430 L250 200Z" fill="{RED}"/><path d="M340 200 L290 430 L250 430 L290 200Z" fill="{RED_D}"/>'
    med = f'<circle cx="270" cy="540" r="140" fill="{SAND2}"/><circle cx="270" cy="540" r="108" fill="{SAND}"/><circle cx="270" cy="540" r="108" fill="none" stroke="{SAND2}" stroke-width="8" stroke-dasharray="6 10"/>'
    shine = f'<path d="M190 470 C210 440 240 430 260 428" stroke="{W}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>'
    return svg(V, o, g("ribbon", rib), g("medal", med), g("shine", shine))


S = {"A-OT-LUA": ot_lua(), "A-NAO-OT": nao_canh(), "A-HUY-CHUONG": huy_chuong(), "A-CHIM-OT": chim_ot(), "A-HAI-DIA": hai_dia(), "A-GIEO-HAT": gieo_hat(), "A-KHIEN": khien(),
     "A-TAU-LUON": tau_luon(), "A-SUA": sua(), "A-OT-KHOI": ot_khoi(), "A-TOI": toi_canh()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-NAO-OT": [_B("q", 24, 0, 0.9), _B("brain", 8, 0, 1.4), _B("chili", 10, 10, 1.1)],
    "A-HUY-CHUONG": [_B("medal", 0, 14, 1.2), _B("ribbon", 0, 14, 1.2), _T("shine", 0.2, 0.7)],
    "A-OT-LUA": [_B("flames", 24, 0, 0.6), _T("flames", 0.5, 0.4), _B("chili", 10, 6, 1.2)],
    "A-CHIM-OT": [_B("bird", 12, 6, 0.9), _B("branch", 4, 0, 1.6)],
    "A-HAI-DIA": [_B("mouse", 6, 20, 1.0), _B("bird", 14, 0, 0.7), _B("plates", 4, 0, 1.6)],
    "A-GIEO-HAT": [_B("bird", 20, 30, 1.0), {"layer": "seeds", "recipe": "bob", "amp": 40, "ax": 0, "period_s": 1.0}, _T("sprouts", 0.4, 0.9)],
    "A-KHIEN": [{"layer": "shield", "recipe": "pulse_opacity", "lo": 0.4, "hi": 1.0, "period_s": 0.9}, {"layer": "x", "recipe": "pulse_opacity", "lo": 0.3, "hi": 1.0, "period_s": 0.8}, _B("bird", 12, 0, 0.8), _B("mouse", 0, 14, 1.0)],
    "A-TAU-LUON": [_B("car", 30, 20, 1.0), _B("track", 4, 0, 1.6)],
    "A-SUA": [_B("drops", 30, 10, 0.9), _B("glass", 6, 0, 1.4)],
    "A-OT-KHOI": [_B("smoke", 20, 10, 1.4), _T("smoke", 0.3, 1.2), _B("chili", 6, 0, 1.6)],
    "A-TOI": [_B("garlic", 10, 0, 1.2), {"layer": "bolt", "recipe": "pulse_opacity", "lo": 0.2, "hi": 1.0, "period_s": 0.6}],
}
