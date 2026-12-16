"""Cảnh (kind=scene) cho 'Hồng hạc nuôi con bằng sữa đỏ'. Khung 540×960. Hồng hạc: hong_hac.py (hồng = trắng phủ đỏ trong suốt)."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from hong_hac import hong_hac, chim_con, giot_sua, W, RED, RED_D, NAVY, GR1, GR2, GR3  # noqa: E402

SKY, SEA, SEA2, LAKE, SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, ORG, BLUE = "#8AA6CF", "#1F7FC4", "#145A9E", "#4A98D6", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#5AA84C", "#2F7A3A", "#FF7A2F", "#3FA7E0"
V = "0 0 540 960"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def ho(top=660):
    return (f'<rect width="540" height="960" fill="{SKY}"/><path d="M0 {top - 40} C120 {top - 70} 300 {top - 30} 540 {top - 60} L540 {top} L0 {top}Z" fill="{GRASS}"/>'
            f'<rect y="{top}" width="540" height="{960 - top}" fill="{LAKE}"/><path d="M40 {top + 60} l80 0 M300 {top + 110} l120 0 M150 {top + 170} l90 0" stroke="{W}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.5"/>')


def mom_sua(p=0.5, pc=0.0, dots=False):
    o = ho()
    parent = hong_hac(170, 720, 1.25, p, "feed")
    chick = chim_con(400, 720, 1.25, p == 0.5 and pc == 0, pc)
    milk = giot_sua(392, 360, 4, 30, 9)
    parts = [o, g("parent", parent), g("chick", chick), g("milk", milk)]
    if dots:
        parts.append(g("dots", "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{RED}"/>' for x, y in ((110, 470), (200, 450), (260, 400), (320, 360)))))
    return svg(V, *parts)


def con_dinh():
    excl = f'<path d="M420 230 L420 330" stroke="{ORG}" stroke-width="26" stroke-linecap="round"/><circle cx="420" cy="385" r="16" fill="{ORG}"/>'
    return svg(V, ho(), g("chick", chim_con(250, 720, 2.0, True)), g("excl", excl))


def bo_me_phai(arrow=False):
    o = ho()
    pale = hong_hac(110, 700, 1.0, 0.03, "up") + hong_hac(290, 700, 1.0, 0.03, "up")
    pink = hong_hac(110, 700, 1.0, 0.5, "up") + hong_hac(290, 700, 1.0, 0.5, "up")
    parts = [o, g("pale", pale), g("pink", pink), g("chick", chim_con(450, 720, 0.9))]
    if arrow:
        ar = f'<path d="M180 300 C300 200 420 300 440 560" stroke="{RED}" stroke-width="14" fill="none" stroke-linecap="round" stroke-dasharray="26 20"/><path d="M415 535 L440 575 L462 530" stroke="{RED}" stroke-width="14" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
        q = f'<path d="M300 170 C300 120 370 120 370 170 C370 206 336 210 336 250" stroke="{ORG}" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="336" cy="290" r="12" fill="{ORG}"/>'
        parts += [g("arrow", ar), g("q", q)]
    return svg(V, *parts)


def ca_rot(hand=False):
    o = f'<rect width="540" height="960" fill="{SAND}"/><rect y="640" width="540" height="320" fill="{BROWN}"/><rect x="60" y="600" width="420" height="90" rx="20" fill="{BROWN_D}"/>'
    carrot = (f'<g transform="translate(0 50)"><path d="M150 560 C200 450 360 430 420 470 C380 520 240 580 150 560Z" fill="{ORG}"/>'
              f'<path d="M420 470 C450 430 470 420 500 400 M420 470 C460 460 480 470 510 470 M420 470 C440 440 430 410 440 380" stroke="{GRASS}" stroke-width="14" fill="none" stroke-linecap="round"/>'
              + "".join(f'<path d="M{a} {b} l22 -8" stroke="{BROWN}" stroke-width="5" stroke-linecap="round" stroke-opacity="0.5"/>' for a, b in ((220, 520), (280, 500), (340, 485))) + "</g>")
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="10" fill="{ORG}" fill-opacity="0.8"/>' for x, y in ((240, 400), (300, 360), (360, 330), (280, 300)))
    parts = [o, g("carrot", carrot), g("dots", dots)]
    if hand:
        hand = (f'<path d="M150 960 L190 700 L330 700 L350 960Z" fill="{SAND2}"/>'
                + "".join(f'<rect x="{x}" y="{y}" width="40" height="110" rx="20" fill="{SAND2}"/>' for x, y in ((185, 560), (230, 548), (275, 556), (318, 580)))
                + f'<path d="M190 560 L190 700 M232 548 L232 700 M276 556 L276 700" stroke="{BROWN}" stroke-width="3" stroke-opacity="0.3"/>')
        parts.append(g("hand", hand))
    return svg(V, *parts)


def loc_nuoc():
    shrimp = "".join(f'<path d="M{x} {y} c10 -12 26 -12 30 0 c-6 4 -10 8 -6 14" stroke="{ORG}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((300, 760), (380, 820), (240, 860), (420, 740)))
    return svg(V, ho(600), g("shrimp", shrimp), g("bird", hong_hac(160, 640, 1.4, 0.5, "down")))


def vuon_thu():
    o = ho(700)
    trough = f'<rect x="120" y="640" width="300" height="70" rx="16" fill="{BROWN}"/>' + "".join(f'<circle cx="{150 + 30 * i}" cy="{640 + (i % 2) * 8}" r="11" fill="{ORG}"/>' for i in range(9))
    flock = hong_hac(110, 720, 0.85, 0.55, "up") + hong_hac(430, 720, 0.85, 0.55, "up", flip=True) + hong_hac(270, 560, 0.7, 0.55, "up")
    return svg(V, o, g("flock", flock), g("trough", trough))


def hai_chim():
    o = ho()
    return svg(V, o, g("pale", hong_hac(150, 700, 1.05, 0.12, "up")), g("deep", hong_hac(370, 700, 1.05, 0.6, "up", flip=True)))


def mom_gan():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="760" width="540" height="200" fill="{LAKE}"/>'
    head = (f'<path d="M-40 980 C-20 700 160 520 260 470" stroke="{W}" stroke-width="60" fill="none" stroke-linecap="round"/><path d="M-40 980 C-20 700 160 520 260 470" stroke="{RED}" stroke-width="60" fill="none" stroke-linecap="round" stroke-opacity="0.45"/>'
            f'<circle cx="270" cy="460" r="60" fill="{W}"/><circle cx="270" cy="460" r="60" fill="{RED}" fill-opacity="0.45"/><circle cx="262" cy="440" r="11" fill="{NAVY}"/>'
            f'<path d="M310 440 C380 440 410 480 400 540 C380 510 350 500 320 500Z" fill="{W}"/><path d="M385 500 C405 510 408 530 400 545 C390 535 380 525 375 515Z" fill="{NAVY}"/>')
    chick = (f'<circle cx="400" cy="650" r="80" fill="{GR1}"/><path d="M384 590 L404 520 L424 590Z" fill="{GR3}"/><circle cx="440" cy="640" r="10" fill="{NAVY}"/>')
    return svg(V, o, g("chick", chick), g("head", head), g("milk", giot_sua(402, 560, 1, 30, 9)))


def soi_nuoc():
    o = ho(740)
    refl = f'<g transform="translate(0 1480) scale(1 -1)" opacity="0.35">{hong_hac(230, 740, 1.05, 0.5, "up")}</g>'
    return svg(V, o, g("refl", refl), g("bird", hong_hac(230, 740, 1.05, 0.5, "up")))


def co_long():
    streak = "".join(f'<path d="M{a} {b} c20 -10 40 -10 60 0" stroke="{RED}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>' for a, b in ((190, 400), (230, 440), (270, 420)))
    return svg(V, ho(), g("bird", hong_hac(260, 720, 1.5, 0.45, "back")), g("streak", streak))


def tay_ca_rot():
    return ca_rot(hand=True)


def trao_mau():
    return mom_sua(p=0.08, pc=0.25)


def ho_dan():
    flock = hong_hac(90, 700, 0.7, 0.5, "up") + hong_hac(220, 660, 0.6, 0.55, "down") + hong_hac(350, 700, 0.75, 0.45, "up", flip=True) + chim_con(460, 720, 0.6)
    return svg(V, ho(), g("flock", flock))


def bo_namib():
    o = (f'<rect width="540" height="960" fill="{SKY}"/><rect width="540" height="400" fill="{W}" fill-opacity="0.35"/>'
         f'<path d="M0 620 C150 480 300 470 540 560 L540 960 L0 960Z" fill="{SAND2}"/><path d="M0 760 C200 700 360 740 540 700 L540 960 L0 960Z" fill="{SAND}"/>')
    beetle = (f'<g transform="translate(290 520) rotate(-30)"><ellipse cx="0" cy="0" rx="70" ry="44" fill="{GR3}"/><ellipse cx="-58" cy="0" rx="26" ry="22" fill="{GR3}"/>'
              f'<path d="M0 -44 L0 44" stroke="{GR2}" stroke-width="5"/>'
              + "".join(f'<path d="M{a} 38 l{b} 34" stroke="{GR3}" stroke-width="7" stroke-linecap="round"/><path d="M{a} -38 l{b} -34" stroke="{GR3}" stroke-width="7" stroke-linecap="round"/>' for a, b in ((-30, -14), (0, 0), (30, 14)))
              + "</g>")
    drop = f'<path d="M210 520 C196 546 196 566 210 572 C224 566 224 546 210 520Z" fill="{BLUE}"/><circle cx="330" cy="470" r="8" fill="{BLUE}"/>'
    return svg(V, o, g("beetle", beetle), g("drop", drop))


S = {"A-MOM-SUA": mom_sua(), "A-CON-DINH": con_dinh(), "A-BO-ME-PHAI": bo_me_phai(), "A-MAU-TU-DAU": bo_me_phai(True), "A-CA-ROT": ca_rot(),
     "A-LOC-NUOC": loc_nuoc(), "A-VUON-THU": vuon_thu(), "A-HAI-CHIM": hai_chim(), "A-MOM-GAN": mom_gan(), "A-MAU-CHAY": mom_sua(p=0.3, dots=True),
     "A-SOI-NUOC": soi_nuoc(), "A-CO-LONG": co_long(), "A-TAY-CA-ROT": tay_ca_rot(), "A-TRAO-MAU": trao_mau(), "A-HO-DAN": ho_dan(), "A-BO-NAMIB": bo_namib()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-MOM-SUA": [_B("milk", 40, 0, 0.7), _B("parent", 14, 0, 1.2), _B("chick", 12, 0, 0.9)],
    "A-CON-DINH": [_B("chick", 16, 0, 0.9), _P("excl", 0.3, 0.7)],
    "A-BO-ME-PHAI": [_P("pink", 0.0, 2.0), _B("chick", 12, 0, 0.9)],
    "A-MAU-TU-DAU": [_P("arrow", 0.3, 0.8), _B("q", 24, 0, 0.9), _B("chick", 12, 0, 0.9), _P("pink", 0.0, 2.0)],
    "A-CA-ROT": [_B("dots", 30, 0, 0.9), _T("dots", 0.3, 0.7), _B("carrot", 8, 0, 1.4)],
    "A-LOC-NUOC": [_B("shrimp", 30, 40, 0.9), _B("bird", 10, 0, 1.2)],
    "A-VUON-THU": [_B("flock", 14, 0, 1.1), _T("trough", 0.5, 0.8)],
    "A-HAI-CHIM": [_B("pale", 12, 0, 1.2), _B("deep", 12, 0, 1.0), _P("deep", 0.6, 1.0)],
    "A-MOM-GAN": [_B("milk", 40, 0, 0.7), _B("head", 10, 0, 1.2), _B("chick", 10, 0, 0.9)],
    "A-MAU-CHAY": [_B("dots", 40, 60, 0.9), _B("milk", 40, 0, 0.7), _B("parent", 12, 0, 1.2)],
    "A-SOI-NUOC": [_B("bird", 12, 0, 1.2), _B("refl", 12, 0, 1.2), _T("refl", 0.4, 0.9)],
    "A-CO-LONG": [_B("bird", 12, 0, 1.0), _P("streak", 0.2, 0.7), _B("streak", 20, 30, 0.7)],
    "A-TAY-CA-ROT": [_B("hand", 14, 0, 1.0), _B("dots", 30, 0, 0.9), _T("dots", 0.3, 0.7)],
    "A-TRAO-MAU": [_B("milk", 40, 0, 0.7), _B("parent", 14, 0, 1.2), _B("chick", 12, 0, 0.9)],
    "A-HO-DAN": [_B("flock", 12, 0, 1.4)],
    "A-BO-NAMIB": [_B("drop", 30, 0, 0.9), _B("beetle", 8, 0, 1.2)],
}
