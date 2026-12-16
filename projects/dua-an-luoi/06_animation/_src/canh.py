"""Cảnh (kind=scene) cho 'Ăn dứa thì dứa cũng ăn bạn'. Khung 540×960, chỉ màu scene_colors."""
import sys
sys.dont_write_bytecode = True
import re as _re

SKY, LAKE, SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, ORG, BLUE = "#8AA6CF", "#4A98D6", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#5AA84C", "#2F7A3A", "#FF7A2F", "#3FA7E0"
W, RED, RED_D, NAVY, GR1, GR2, GR3, NIGHT = "#FFFFFF", "#E0362B", "#A8231B", "#0A2A66", "#B4B4BC", "#8C8C94", "#5E5E66", "#145A9E"
V = "0 0 540 960"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def bep(top=620):
    return (f'<rect width="540" height="960" fill="{SKY}"/><rect y="{top}" width="540" height="{960 - top}" fill="{BROWN}"/>'
            f'<rect y="{top}" width="540" height="14" fill="{BROWN_D}"/>')


def keo(x, y, s=1.0, rot=0, col=GR3, bent=False):
    blade = (f'<path d="M0 0 L70 -14 L74 -4 Z" fill="{GR1}"/><path d="M0 0 L70 14 L74 4 Z" fill="{GR1}"/>' if not bent else
             f'<path d="M0 0 C30 -10 50 10 70 30" stroke="{GR1}" stroke-width="10" fill="none" stroke-linecap="round"/><path d="M0 0 C30 10 40 40 40 60" stroke="{GR1}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{blade}'
            f'<circle cx="-22" cy="-16" r="14" fill="none" stroke="{col}" stroke-width="8"/><circle cx="-22" cy="16" r="14" fill="none" stroke="{col}" stroke-width="8"/><circle cx="0" cy="0" r="5" fill="{GR3}"/></g>')


def mieng_dua(x, y, s=1.0, bite=False):
    """Miếng dứa hình nêm: thịt vàng, vỏ nâu, lõi nhạt."""
    o = (f'<path d="M-110 60 L110 60 L60 -80 L-60 -80Z" fill="{SAND2}"/><path d="M-110 60 L110 60 L104 78 L-104 78Z" fill="{BROWN}"/>'
         f'<path d="M-40 -80 L40 -80 L30 -60 L-30 -60Z" fill="{SAND}"/>'
         + "".join(f'<path d="M{a} 50 L{a * 0.55:.0f} -70" stroke="{ORG}" stroke-width="3" stroke-opacity="0.4"/>' for a in (-70, -35, 0, 35, 70)))
    if bite:
        o += f'<circle cx="70" cy="-75" r="36" fill="{SKY}"/><circle cx="104" cy="-40" r="32" fill="{SKY}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def qua_dua(x, y, s=1.0):
    body = f'<ellipse cx="0" cy="0" rx="70" ry="100" fill="{SAND2}"/>' + "".join(f'<path d="M{-70 + i * 28} -95 L{-70 + i * 28 + 120} 95" stroke="{BROWN}" stroke-width="5" stroke-opacity="0.6"/><path d="M{70 - i * 28} -95 L{70 - i * 28 - 120} 95" stroke="{BROWN}" stroke-width="5" stroke-opacity="0.6"/>' for i in range(6))
    clip = f'<clipPath id="cp{x}{y}"><ellipse cx="0" cy="0" rx="70" ry="100"/></clipPath>'
    crown = "".join(f'<path d="M0 -95 C{a * 0.4} -150 {a} -190 {a * 1.1} -220 C{a * 0.6} -170 {a * 0.2} -130 0 -95Z" fill="{GRASS if a % 2 else GRASS2}"/>' for a in (-60, -30, 0, 30, 60))
    return f'<g transform="translate({x} {y}) scale({s})">{clip}<g clip-path="url(#cp{x}{y})">{body}</g>{crown}</g>'


def bat(x, y, s=1.0, dong=True):
    bowl = f'<path d="M-110 0 L110 0 C100 90 -100 90 -110 0Z" fill="{W}"/><ellipse cx="0" cy="0" rx="110" ry="22" fill="{GR1}"/>'
    if dong:
        jelly = f'<path d="M-80 0 L-70 -110 L70 -110 L80 0Z" fill="{RED}" fill-opacity="0.75"/><rect x="-40" y="-80" width="30" height="24" fill="{SAND2}"/><rect x="15" y="-50" width="30" height="24" fill="{SAND2}"/>'
    else:
        jelly = f'<ellipse cx="0" cy="0" rx="100" ry="18" fill="{RED}" fill-opacity="0.75"/><path d="M-90 -2 C-60 -14 -30 10 0 -2 C30 -14 60 10 90 -2" stroke="{RED_D}" stroke-width="5" fill="none"/><rect x="-30" y="-14" width="30" height="20" fill="{SAND2}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">' + (jelly + bowl if dong else bowl + jelly) + '</g>'


def dua_can():
    tongue = f'<path d="M90 720 C90 520 450 520 450 720Z" fill="{RED}"/><path d="M270 580 L270 700" stroke="{RED_D}" stroke-width="10" stroke-linecap="round"/>'
    return svg(V, bep(720), g("tongue", tongue), g("piece", mieng_dua(250, 370, 1.6, True)),
               g("scis", keo(150, 520, 1.2, 40), keo(370, 540, 1.2, 130), keo(260, 470, 1.0, 90)))


def hai_bat():
    return svg(V, bep(600), g("soft", bat(140, 600, 1.0, False)), g("firm", bat(390, 600, 1.0, True)))


def tuoi_hop():
    can = (f'<rect x="330" y="360" width="150" height="220" rx="14" fill="{GR1}"/><rect x="330" y="420" width="150" height="100" fill="{SAND2}"/>'
           f'<ellipse cx="405" cy="360" rx="75" ry="16" fill="{GR2}"/><circle cx="405" cy="470" r="30" fill="{ORG}" fill-opacity="0.6"/>')
    return svg(V, bep(600), g("fresh", mieng_dua(150, 520, 1.2)), g("can", f'<g transform="translate(-60 -60) scale(1.15)">{can}</g>'))


def thach_tan():
    net = "".join(f'<path d="M{100 + i * 40} 360 L{100 + i * 40} 520" stroke="{RED_D}" stroke-width="6" stroke-dasharray="40 26"/>' for i in range(9))
    return svg(V, bep(640), g("bowl", bat(270, 620, 1.8, False)), g("net", net), g("scis", keo(270, 280, 1.8, 90)))


def noi_dun():
    stove = f'<rect x="80" y="600" width="380" height="40" rx="8" fill="{GR3}"/>' + "".join(f'<path d="M{x} 640 C{x - 14} 610 {x + 14} 600 {x} 580" fill="{ORG}"/>' for x in (180, 270, 360))
    pot = f'<path d="M110 420 L430 420 L410 590 L130 590Z" fill="{GR2}"/><rect x="90" y="400" width="360" height="30" rx="10" fill="{GR3}"/>'
    steam = "".join(f'<path d="M{x} 380 C{x - 20} 340 {x + 20} 310 {x} 270" stroke="{W}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>' for x in (190, 270, 350))
    return svg(V, bep(640), g("stove", stove), g("pot", pot), g("steam", steam), g("scis", keo(250, 200, 1.8, 0, bent=True)))


def bat_dong():
    tick = f'<path d="M360 260 L410 310 L500 210" stroke="{GRASS}" stroke-width="22" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(V, bep(620), g("bowl", bat(250, 580, 1.6, True)), g("tick", tick))


def dua_nuong():
    grill = f'<rect x="60" y="560" width="420" height="40" rx="10" fill="{GR3}"/>' + "".join(f'<path d="M{x} 560 L{x} 600" stroke="{GR2}" stroke-width="6"/>' for x in range(90, 470, 40))
    fire = "".join(f'<path d="M{x} 660 C{x - 30} 620 {x - 10} 600 {x} 580 C{x + 10} 600 {x + 30} 620 {x} 660Z" fill="{ORG}"/>' for x in (150, 270, 390))
    slices = "".join(f'<g transform="translate({x} 520) scale(1.35)"><circle r="70" fill="{SAND2}"/><circle r="70" fill="none" stroke="{BROWN}" stroke-width="10"/><circle r="22" fill="{SAND}"/>'
                     f'<path d="M-50 -20 L50 -20 M-50 20 L50 20" stroke="{BROWN_D}" stroke-width="10" stroke-linecap="round"/></g>' for x in (150, 390))
    return svg(V, bep(640), g("fire", fire), g("grill", grill), g("slices", slices))


def cay_dua():
    o = f'<rect width="540" height="960" fill="{SKY}"/><path d="M0 620 C150 570 380 600 540 570 L540 960 L0 960Z" fill="{GRASS}"/>'
    leaves = "".join(f'<path d="M270 640 C{270 + a * 0.4} 560 {270 + a} 500 {270 + a * 1.3} 470 C{270 + a * 0.8} 540 {270 + a * 0.3} 600 270 640Z" fill="{GRASS2}"/>' for a in (-200, -120, -50, 50, 120, 200))
    return svg(V, o, g("leaves", leaves), g("fruit", qua_dua(270, 430, 1.4)))


def uop_thit():
    board = f'<rect x="60" y="560" width="420" height="80" rx="18" fill="{BROWN_D}"/>'
    meat = f'<path d="M110 560 C110 440 430 440 430 560Z" fill="{RED_D}"/>' + "".join(f'<path d="M{x} 470 C{x + 20} 500 {x - 10} 530 {x + 10} 555" stroke="{W}" stroke-width="5" fill="none" stroke-opacity="0.6"/>' for x in (180, 250, 320, 380))
    drops = "".join(f'<path d="M{x} {y} C{x - 10} {y + 18} {x - 10} {y + 30} {x} {y + 34} C{x + 10} {y + 30} {x + 10} {y + 18} {x} {y}Z" fill="{SAND2}"/>' for x, y in ((200, 330), (280, 300), (350, 340)))
    return svg(V, bep(600), g("board", board), g("meat", meat), g("drops", drops), g("piece", mieng_dua(400, 230, 0.8)))


def thit_nhao():
    clock = f'<circle cx="400" cy="230" r="80" fill="{W}"/><circle cx="400" cy="230" r="80" fill="none" stroke="{GR3}" stroke-width="10"/>'
    hands = f'<path d="M400 230 L400 170 M400 230 L440 250" stroke="{GR3}" stroke-width="10" stroke-linecap="round"/>'
    meat = f'<path d="M100 600 C120 520 220 560 260 520 C320 560 400 520 440 600Z" fill="{RED}" fill-opacity="0.7"/>' + "".join(f'<circle cx="{x}" cy="{y}" r="14" fill="{RED_D}" fill-opacity="0.6"/>' for x, y in ((170, 580), (260, 560), (350, 585)))
    return svg(V, bep(620), g("bowl", f'<path d="M80 600 L460 600 C440 700 100 700 80 600Z" fill="{W}"/>'), g("meat", meat), g("clock", clock), g("hands", hands))


def an_dua():
    plate = f'<ellipse cx="270" cy="600" rx="210" ry="50" fill="{W}"/>'
    return svg(V, bep(600), g("plate", plate), g("pieces", mieng_dua(170, 540, 0.95), mieng_dua(370, 545, 0.95), mieng_dua(270, 450, 0.95)))


def chuoi():
    o = f'<rect width="540" height="960" fill="{NIGHT}"/>'
    banana = f'<path d="M140 480 C200 640 400 640 450 470 C430 540 330 580 260 560 C200 540 160 500 140 480Z" fill="{SAND2}"/><path d="M140 480 L120 450" stroke="{BROWN}" stroke-width="14" stroke-linecap="round"/>'
    gas = "".join(f'<path d="M{x} 420 C{x - 20} 380 {x + 20} 350 {x} 310" stroke="{W}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="0.5"/>' for x in (220, 300, 380))
    return svg(V, o, g("banana", banana), g("gas", gas))


S = {"A-DUA-CAN": dua_can(), "A-HAI-BAT": hai_bat(), "A-TUOI-HOP": tuoi_hop(), "A-THACH-TAN": thach_tan(), "A-NOI-DUN": noi_dun(), "A-BAT-DONG": bat_dong(),
     "A-DUA-NUONG": dua_nuong(), "A-CAY-DUA": cay_dua(), "A-UOP-THIT": uop_thit(), "A-THIT-NHAO": thit_nhao(), "A-AN-DUA": an_dua(), "A-CHUOI": chuoi()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-DUA-CAN": [_B("scis", 40, 30, 0.7), _B("piece", 12, 0, 1.2), _P("tongue", 0.6, 0.8)],
    "A-HAI-BAT": [_B("soft", 14, 30, 0.6), _B("firm", 8, 0, 1.0)],
    "A-TUOI-HOP": [_B("fresh", 14, 0, 1.1), _B("can", 10, 0, 1.3)],
    "A-THACH-TAN": [_B("scis", 40, 40, 0.7), _P("net", 0.1, 0.9), _B("bowl", 8, 30, 0.6)],
    "A-NOI-DUN": [_B("steam", 30, 0, 0.8), _T("stove", 0.5, 0.5), _B("scis", 20, 30, 1.0)],
    "A-BAT-DONG": [_B("bowl", 8, 0, 1.0), _P("tick", 0.3, 0.8)],
    "A-DUA-NUONG": [_B("fire", 16, 0, 0.5), _T("fire", 0.5, 0.4), _B("slices", 8, 0, 1.2)],
    "A-CAY-DUA": [_B("leaves", 8, 20, 1.4), _B("fruit", 10, 0, 1.2)],
    "A-UOP-THIT": [_B("drops", 50, 0, 0.8), _B("piece", 10, 0, 1.2), _B("meat", 6, 0, 1.4)],
    "A-THIT-NHAO": [_B("hands", 10, 0, 0.6), _B("meat", 12, 30, 0.8), _P("clock", 0.5, 1.0)],
    "A-AN-DUA": [_B("pieces", 12, 0, 1.0)],
    "A-CHUOI": [_B("gas", 30, 0, 0.9), _P("gas", 0.2, 0.9), _B("banana", 8, 0, 1.3)],
}
