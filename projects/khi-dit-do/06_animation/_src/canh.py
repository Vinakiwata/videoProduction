"""Cảnh (kind=scene) cho 'Mông khỉ đỏ không phải vì ngồi nhiều'. Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
Luật kín khung (22/12/2026): mọi cảnh tràn bốn mép, có chi tiết ở hai mép và dải dưới (cây, đá, cỏ, lá),
không để mảng một màu quanh nội dung (Facebook coi là video có viền).
Vật chính trong vùng an toàn chia 2 (x 32–454, y 230–730); tấm chữ chiếm đỉnh khung (y 115–250).
Khỉ vàng vẽ hoạt hình, tế nhị: vùng da trần ở mông chỉ là mảng đỏ khi khỉ ngồi, nhìn từ sau."""
import math
import random
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
G1, G2, G3, G4 = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A"
SEA, SEA2, CYAN = "#1F7FC4", "#145A9E", "#3FA7E0"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
SKY1, SL2, SL3 = "#4A98D6", "#8AA6CF", "#5B7DB1"
YB = "#FFC907"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    body = "\n".join(parts)
    used = set(_re.findall(r'url\(#([^)]+)\)', body))
    body = _re.sub(r'<(linear|radial)Gradient id="([^"]+)".*?</\1Gradient>', lambda m: m.group(0) if m.group(2) in used else "", body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + body + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def lg(i, a, b, x2=0, y2=1):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


def rg(i, a, b, cx=0.5, cy=0.5, r=0.6):
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'


def defs(p):
    return ("<defs>" + lg(f"{p}sky", SKY1, SL2) + lg(f"{p}fur", SAND2, BROWN) + lg(f"{p}wood", BROWN, BROWN_D) + lg(f"{p}ground", G2, G4)
            + lg(f"{p}sea", SEA, SEA2) + lg(f"{p}sav", SL2, SAND) + lg(f"{p}skin", SAND, SAND2) + lg(f"{p}rock", GR1, GR2)
            + lg(f"{p}spec", SAND, RED, 1, 0) + lg(f"{p}room", SL2, SL3) + "</defs>")


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def E(cx, cy, rx, ry, fill, extra=""):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{extra}/>'


# ---------- Khỉ vàng hoạt hình ----------
def khi(p, x, y, s=1.0, mode="front", do=0.55, mong=0.9, flip=False, lid=None, tail_id=None):
    """Khỉ vàng ngồi, gốc toạ độ ở đáy (chỗ ngồi). mode: front | back (nhìn từ sau, ngoái đầu) | side (nhìn nghiêng sang phải).
    do: độ đỏ của mặt; mong: độ đỏ vùng da mông. lid: id nhóm chứa các lớp đỏ (để đập sáng)."""
    fur = f"url(#{p}fur)"
    dark = BROWN_D
    red = ""   # lớp đỏ phủ lên da trần
    o = ""
    if mode == "front":
        o += E(-34, -18, 30, 20, fur) + E(34, -18, 30, 20, fur) + E(-46, -3, 18, 8, dark) + E(46, -3, 18, 8, dark)
        o += E(0, -82, 52, 68, fur) + E(0, -72, 30, 44, SAND, ' fill-opacity="0.55"')
        o += (f'<path d="M-46 -112 C-70 -72 -62 -42 -40 -24" stroke="{BROWN}" stroke-width="20" fill="none"{RC}/>'
              f'<path d="M46 -112 C70 -72 62 -42 40 -24" stroke="{BROWN}" stroke-width="20" fill="none"{RC}/>')
        o += E(-40, -22, 10, 8, dark) + E(40, -22, 10, 8, dark)
        o += E(-44, -172, 14, 14, fur) + E(44, -172, 14, 14, fur) + E(-44, -172, 7, 7, SAND) + E(44, -172, 7, 7, SAND)
        o += f'<circle cx="0" cy="-168" r="46" fill="{fur}"/><path d="M-20 -210 Q0 -226 20 -210 Q0 -204 -20 -210Z" fill="{BROWN}"/>'
        o += E(0, -158, 32, 35, SAND)
        red += E(0, -158, 32, 35, RED, f' fill-opacity="{do}"')
        face = (E(-12, -168, 6, 7, dark) + E(12, -168, 6, 7, dark) + E(-10, -170, 2, 2, W) + E(14, -170, 2, 2, W)
                + f'<path d="M-24 -181 Q0 -189 24 -181" stroke="{dark}" stroke-opacity="0.5" stroke-width="4" fill="none"{RC}/>'
                + E(-4, -150, 2.4, 2.4, dark) + E(4, -150, 2.4, 2.4, dark)
                + f'<path d="M-10 -138 Q0 -132 10 -138" stroke="{dark}" stroke-width="3" fill="none"{RC}/>')
    elif mode == "back":
        tail = f'<path d="M14 -30 C44 -34 58 -10 52 16" stroke="{BROWN}" stroke-width="14" fill="none"{RC}/>'
        o += g(tail_id, tail) if tail_id else tail
        o += E(-56, -72, 16, 42, BROWN) + E(56, -72, 16, 42, BROWN)
        o += E(0, -90, 58, 74, fur) + f'<path d="M0 -158 C-6 -120 6 -80 0 -40" stroke="{BROWN}" stroke-opacity="0.45" stroke-width="14" fill="none"{RC}/>'
        o += E(0, -24, 40, 24, SAND, ' fill-opacity="0.95"')
        red += E(0, -24, 40, 24, RED, f' fill-opacity="{mong}"') + E(-15, -22, 15, 13, BROWN_D, f' fill-opacity="{mong * 0.5:.2f}"') + E(15, -22, 15, 13, BROWN_D, f' fill-opacity="{mong * 0.5:.2f}"')
        o += E(-36, -188, 13, 13, fur) + f'<circle cx="6" cy="-184" r="44" fill="{fur}"/><path d="M-12 -224 Q8 -238 26 -222 Q8 -218 -12 -224Z" fill="{BROWN}"/>'
        o += E(34, -174, 22, 28, SAND)
        red += E(34, -174, 22, 28, RED, f' fill-opacity="{do}"')
        face = (E(41, -184, 4.6, 5.6, dark) + E(42, -185, 1.6, 1.6, W) + E(54, -166, 2.4, 2.4, dark)
                + f'<path d="M30 -196 Q42 -200 52 -194" stroke="{dark}" stroke-opacity="0.5" stroke-width="3.5" fill="none"{RC}/>'
                + f'<path d="M42 -154 Q48 -151 54 -155" stroke="{dark}" stroke-width="3" fill="none"{RC}/>')
    else:  # side
        o += f'<path d="M-56 -52 C-82 -42 -88 -12 -78 10" stroke="{BROWN}" stroke-width="12" fill="none"{RC}/>'
        o += f'<ellipse cx="-6" cy="-84" rx="56" ry="70" fill="{fur}" transform="rotate(-12 -6 -84)"/>'
        o += E(-46, -28, 20, 26, SAND)
        red += E(-46, -28, 20, 26, RED, f' fill-opacity="{mong}"')
        o += E(18, -34, 40, 26, fur) + E(52, -6, 22, 8, dark)
        o += f'<path d="M24 -112 C40 -82 46 -52 44 -16" stroke="{BROWN}" stroke-width="18" fill="none"{RC}/>' + E(46, -12, 10, 7, dark)
        o += f'<circle cx="38" cy="-166" r="42" fill="{fur}"/>' + E(14, -170, 12, 12, fur) + E(14, -170, 6, 6, SAND)
        o += f'<path d="M20 -204 Q38 -218 56 -204 Q38 -200 20 -204Z" fill="{BROWN}"/>'
        o += E(62, -160, 26, 30, SAND)
        red += E(62, -160, 26, 30, RED, f' fill-opacity="{do}"')
        face = (E(66, -172, 5, 6, dark) + E(67, -173, 1.8, 1.8, W) + E(84, -156, 2.4, 2.4, dark)
                + f'<path d="M54 -185 Q66 -190 78 -184" stroke="{dark}" stroke-opacity="0.5" stroke-width="3.5" fill="none"{RC}/>'
                + f'<path d="M70 -140 Q78 -137 84 -142" stroke="{dark}" stroke-width="3" fill="none"{RC}/>')
    body = o + (g(lid, red) if lid else red) + face
    sx = -s if flip else s
    shadow = E(x, y + 2, 60 * s, 8 * s, BROWN_D, ' fill-opacity="0.25"')
    return shadow + f'<g transform="translate({x} {y}) scale({sx} {s})">{body}</g>'


# ---------- Người (phẳng, không nhận dạng) ----------
def nguoi(x, y, s, shirt, shirt_d):
    o = (f'<rect x="-22" y="-112" width="18" height="110" rx="8" fill="{BROWN_D}"/><rect x="4" y="-112" width="18" height="110" rx="8" fill="{BROWN_D}"/>'
         + E(-14, -2, 16, 7, BROWN) + E(14, -2, 16, 7, BROWN)
         + f'<rect x="-42" y="-232" width="84" height="132" rx="24" fill="{shirt}"/><rect x="-42" y="-120" width="84" height="18" rx="6" fill="{BROWN_D}" fill-opacity="0.4"/>'
         + f'<path d="M-36 -218 C-58 -180 -58 -150 -50 -118" stroke="{shirt}" stroke-width="20" fill="none"{RC}/>'
         + f'<path d="M36 -218 C58 -180 58 -150 50 -118" stroke="{shirt}" stroke-width="20" fill="none"{RC}/>'
         + E(-50, -112, 10, 10, SAND2) + E(50, -112, 10, 10, SAND2)
         + f'<rect x="-10" y="-246" width="20" height="18" fill="{SAND2}"/><circle cx="0" cy="-268" r="30" fill="{SAND2}"/>'
         + f'<path d="M-31 -268 C-34 -304 34 -304 31 -268 C22 -286 -22 -286 -31 -268Z" fill="{BROWN_D}"/>')
    return E(x, y + 2, 50 * s, 8 * s, BROWN_D, ' fill-opacity="0.2"') + f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def khay(x, y, s=1.0):
    """Khay trái cây trên chân gỗ; gốc ở chân đứng."""
    o = (f'<path d="M-6 0 L-6 -80 M6 0 L6 -80" stroke="{BROWN_D}" stroke-width="8"{RC}/><path d="M-30 0 L30 0" stroke="{BROWN_D}" stroke-width="8"{RC}/>'
         + E(0, -86, 62, 14, BROWN) + E(0, -90, 56, 10, SAND2)
         + E(-30, -102, 14, 14, ORG) + E(-6, -106, 14, 14, RED) + E(26, -100, 13, 13, ORG)
         + f'<path d="M-30 -118 C-10 -140 20 -140 40 -116 C20 -126 -8 -126 -30 -118Z" fill="{YB}"/>'
         + f'<path d="M-24 -126 C-4 -150 26 -148 44 -124 C24 -134 -2 -136 -24 -126Z" fill="{YB}"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


# ---------- Rừng núi đá vôi dùng chung ----------
def nui_da(base, r, cols=(G4, G3), op=0.75):
    o = ""
    for x in (-30, 70, 170, 290, 400, 510, 590):
        h = r.uniform(220, 380)
        w = r.uniform(60, 85)
        c = r.choice(cols)
        o += (f'<path d="M{x - w:.0f} {base} C{x - w:.0f} {base - h * 0.6:.0f} {x - w * 0.55:.0f} {base - h:.0f} {x:.0f} {base - h:.0f} '
              f'C{x + w * 0.55:.0f} {base - h:.0f} {x + w:.0f} {base - h * 0.6:.0f} {x + w:.0f} {base}Z" fill="{c}" fill-opacity="{op}"/>')
        o += f'<path d="M{x - w * 0.3:.0f} {base - h * 0.8:.0f} L{x - w * 0.4:.0f} {base - h * 0.3:.0f}" stroke="{GR2}" stroke-opacity="0.5" stroke-width="8"{RC}/>'
    return o


def tan_cay(cx, cy, rad, r, cols=(G2, G3, G4, G1)):
    o = ""
    for _ in range(7):
        o += f'<circle cx="{cx + r.uniform(-rad, rad):.0f}" cy="{cy + r.uniform(-rad * 0.6, rad * 0.6):.0f}" r="{r.uniform(rad * 0.45, rad * 0.75):.0f}" fill="{r.choice(cols)}"/>'
    return o


def rung(p, r, ground=800, haze=False):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    o += "".join(f'<g fill="{W}" fill-opacity="0.75"><circle cx="{cx}" cy="{cy}" r="22"/><circle cx="{cx + 26}" cy="{cy - 8}" r="28"/><circle cx="{cx + 54}" cy="{cy}" r="20"/></g>' for cx, cy in ((150, 90), (330, 150)))
    o += nui_da(ground - 140, r, (SL2, GR2), 0.55) + nui_da(ground - 40, r)
    o += "".join(f'<circle cx="{x}" cy="{ground - 30 + r.uniform(-14, 14):.0f}" r="{r.uniform(40, 60):.0f}" fill="{r.choice((G2, G3))}"/>' for x in range(-20, 580, 60))
    o += f'<rect x="0" y="{ground}" width="540" height="{960 - ground}" fill="url(#{p}ground)"/>'
    for _ in range(26):
        gx, gy = r.uniform(0, 540), r.uniform(ground + 10, 950)
        o += f'<path d="M{gx:.0f} {gy:.0f} l-6 -22 M{gx:.0f} {gy:.0f} l4 -26 M{gx:.0f} {gy:.0f} l12 -18" stroke="{G1}" stroke-width="4"{RC}/>'
    for _ in range(5):
        gx, gy = r.uniform(20, 520), r.uniform(ground + 40, 930)
        o += E(gx, gy, r.uniform(22, 40), r.uniform(12, 20), GR2)
    # cây hai mép
    o += f'<path d="M-10 960 L-10 0 L34 0 C30 300 44 600 52 960Z" fill="{BROWN_D}"/><path d="M550 960 L550 0 L506 0 C510 300 496 600 490 960Z" fill="{BROWN_D}"/>'
    o += "".join(f'<path d="M{a} {y} q8 -14 0 -28" stroke="{BROWN}" stroke-width="5" fill="none"{RC}/>' for a in (14, 520) for y in range(120, 900, 110))
    o += tan_cay(20, 60, 90, r) + tan_cay(520, 70, 90, r) + tan_cay(-10, 380, 60, r) + tan_cay(550, 420, 60, r)
    if haze:
        o += f'<rect width="540" height="960" fill="{SL2}" fill-opacity="0.45"/>'
    return o


def nhanh(y, r, x0=-20, x1=560, w=30):
    """Cành lớn chạy ngang, vỏ cây và vài chùm lá."""
    o = f'<path d="M{x0} {y + 10} C150 {y - 14} 360 {y + 16} {x1} {y - 6}" stroke="{BROWN}" stroke-width="{w}" fill="none"{RC}/>'
    o += f'<path d="M{x0} {y + 18} C150 {y - 6} 360 {y + 24} {x1} {y + 2}" stroke="{BROWN_D}" stroke-width="{w * 0.3:.0f}" stroke-opacity="0.6" fill="none"{RC}/>'
    return o


def la(x, y, a, c, rx=56, ry=20):
    return (f'<g transform="rotate({a} {x} {y})"><ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{c}"/>'
            f'<path d="M{x - rx * 0.9:.0f} {y} L{x + rx * 0.9:.0f} {y}" stroke="{G4}" stroke-opacity="0.6" stroke-width="3"/></g>')


def vien_la(r, n=34):
    """Khung lá dày ở bốn mép (cận cảnh trong rừng)."""
    o = ""
    pts = [(r.uniform(-20, 560), r.choice((r.uniform(-20, 60), r.uniform(880, 980)))) for _ in range(n // 2)]
    pts += [(r.choice((r.uniform(-30, 60), r.uniform(480, 570))), r.uniform(0, 960)) for _ in range(n // 2)]
    for x, y in pts:
        o += la(x, y, r.uniform(0, 180), r.choice((G1, G2, G3, G4)), r.uniform(50, 80), r.uniform(18, 28))
    return o


def nen_la(p, r):
    """Nền tán rừng sâu cho cận cảnh."""
    o = f'<rect width="540" height="960" fill="url(#{p}ground)"/>'
    o += "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, 960):.0f}" r="{r.uniform(50, 110):.0f}" fill="{r.choice((G2, G3, G4))}" fill-opacity="0.8"/>' for _ in range(18))
    o += "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, 960):.0f}" r="{r.uniform(6, 14):.0f}" fill="{SAND}" fill-opacity="0.35"/>' for _ in range(14))
    return o


# ---------- 1. Khỉ ngồi trên cành nhìn từ sau (ảnh bìa, chốt) ----------
def c_khi_canh(p="kc"):
    r = random.Random(1)
    o = rung(p, r, 820) + nhanh(660, r)
    leaves = "".join(la(x, y, a, c) for x, y, a, c in ((110, 650, -30, G2), (440, 640, 25, G3), (480, 680, -15, G1), (70, 690, 20, G3)))
    monkey = khi(p, 230, 652, 1.45, "back", do=0.8, mong=0.95, lid="do", tail_id="tail")
    return svg(defs(p), o, g("la", leaves), monkey)


# ---------- 2. Mùa ghép đôi: khỉ đỏ dần, lịch lật trang ----------
def c_mua_do(p="md"):
    r = random.Random(2)
    o = rung(p, r, 830) + nhanh(700, r)
    vine = f'<path d="M400 0 C392 120 410 220 400 300" stroke="{G4}" stroke-width="6" fill="none"/>'
    cal = (f'<rect x="346" y="300" width="108" height="120" rx="10" fill="{W}"/><rect x="346" y="300" width="108" height="30" rx="10" fill="{RED}"/>'
           + "".join(f'<rect x="{356 + i * 24}" y="{342 + j * 22}" width="16" height="14" rx="3" fill="{GR1}"/>' for i in range(4) for j in range(3))
           + f'<path d="M400 404 C388 392 388 380 400 386 C412 380 412 392 400 404Z" fill="{RED}"/>')
    page = f'<path d="M454 330 L454 420 L420 420 Q440 380 454 330Z" fill="{GR1}"/>'
    monkey = khi(p, 210, 692, 1.45, "side", do=0.9, mong=0.95, lid="do")
    pale = khi(p, 210, 692, 1.45, "side", do=0.0, mong=0.0)
    return svg(defs(p), o, vine, cal, g("trang", page), pale, monkey)


# ---------- 3. Cận cảnh mắt khỉ giữa lá ----------
def c_mat_khi(p="mk"):
    r = random.Random(3)
    o = nen_la(p, r)
    head = khi(p, 260, 1060, 3.3, "front", do=0.45)
    ex, ey = 260, 1060 - 168 * 3.3
    refl = "".join(E(ex + dx * 3.3 + 6, ey - 6, 6, 6, RED) for dx in (-12, 12))
    return svg(defs(p), o, head, g("phan", refl), g("la", vien_la(r)))


# ---------- 4. Bầy khỉ trên vách đá bên biển ----------
def c_bay_khi(p="bk"):
    r = random.Random(4)
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + nui_da(560, r, (SL2, GR2), 0.5)
    o += f'<rect x="0" y="700" width="540" height="260" fill="url(#{p}sea)"/>'
    waves = "".join(f'<path d="M{x} {y} q20 -10 40 0 q20 10 40 0" stroke="{W}" stroke-opacity="0.6" stroke-width="5" fill="none"{RC}/>' for x, y in ((40, 870), (220, 900), (360, 860), (120, 935), (400, 930)))
    rock = (f'<path d="M-20 820 L-20 300 C40 260 90 300 120 380 C180 340 240 320 300 300 C360 290 420 360 470 420 C520 400 560 430 560 460 L560 830 C500 800 440 840 380 810 C320 790 260 830 200 800 C140 780 80 830 -20 820Z" fill="url(#{p}rock)"/>'
            f'<path d="M-20 300 C40 260 90 300 120 380 C180 340 240 320 300 300 C360 290 420 360 470 420 C520 400 560 430 560 460 L560 490 C500 460 460 470 430 440 C380 380 330 340 280 340 C220 350 160 380 120 420 C90 340 40 310 -20 340Z" fill="{G3}"/>'
            + "".join(f'<path d="M{x} {y} l30 40" stroke="{BROWN_D}" stroke-opacity="0.3" stroke-width="6"{RC}/>' for x, y in ((60, 560), (230, 520), (400, 620), (130, 740), (470, 720))))
    ledges = "".join(f'<path d="M{x - 60} {y} L{x + 60} {y} L{x + 46} {y + 20} L{x - 46} {y + 20}Z" fill="{GR2}"/>' for x, y in ((110, 470), (290, 430), (420, 560), (170, 640), (340, 700)))
    pos = ((110, 470, "front", False), (290, 430, "back", False), (420, 560, "front", True), (170, 640, "back", False), (340, 700, "side", True))
    monkeys = "".join(khi(p, x, y, 0.62, m, do=0.75, mong=0.9, flip=f) for x, y, m, f in pos)
    halo = ""
    for x, y, m, f in pos:
        if m == "back":
            halo += f'<circle cx="{x}" cy="{y - 15}" r="34" fill="none" stroke="{W}" stroke-width="5"/>'
        fx = x + (0 if m == "front" else (21 if m == "back" else 39) * (-1 if f else 1)) * 0.62
        fy = y - (158 if m == "front" else 172 if m == "back" else 160) * 0.62
        halo += f'<circle cx="{fx:.0f}" cy="{fy:.0f}" r="30" fill="none" stroke="{W}" stroke-width="5"/>'
    trees = tan_cay(-10, 280, 70, r) + tan_cay(550, 400, 70, r)
    return svg(defs(p), o, g("song", waves), rock, ledges, trees, monkeys, g("halo", halo))


# ---------- 5–6. Mặt cắt da ----------
def mach(dx=0, scale=1.0):
    """Mạng mạch máu trong lớp da (toạ độ khối 40..500 × 310..720)."""
    main = ["M30 640 C140 600 230 690 340 630 C420 590 470 650 520 620",
            "M30 520 C120 480 220 560 300 500 C380 450 450 520 520 480"]
    caps = []
    r = random.Random(6)
    for k in range(13):
        x = 60 + k * 34
        y0 = r.choice((500, 630)) - r.uniform(0, 20)
        caps.append(f"M{x} {y0:.0f} C{x + r.uniform(-30, 30):.0f} {y0 - 80:.0f} {x + r.uniform(-30, 30):.0f} {y0 - 120:.0f} {x + r.uniform(-20, 20):.0f} 330")
    return main, caps


def mat_cat(p, red_top, thick, r):
    o = rung(p, r, 820, haze=True)
    block = (f'<path d="M40 300 L500 300 L520 320 L520 740 L60 740 L40 720Z" fill="{BROWN_D}" fill-opacity="0.5"/>'
             f'<rect x="40" y="300" width="470" height="430" rx="20" fill="url(#{p}skin)"/>'
             f'<rect x="40" y="300" width="470" height="44" rx="20" fill="{SAND}"/>')
    top = f'<rect x="40" y="300" width="470" height="44" rx="20" fill="{RED}" fill-opacity="{red_top}"/>'
    hairs = "".join(f'<path d="M{x} 300 C{x - 6} 270 {x + 10} 250 {x + 4} 226" stroke="{BROWN}" stroke-width="5" fill="none"{RC}/>' for x in (56, 74, 470, 492))
    main, caps = mach()
    vess = "".join(f'<path d="{d}" stroke="{RED_D}" stroke-width="{18 * thick:.0f}" fill="none"{RC}/>' for d in main)
    vess += "".join(f'<path d="{d}" stroke="{RED}" stroke-width="{6 * thick:.1f}" fill="none"{RC}/>' for d in caps)
    pores = "".join(E(r.uniform(70, 480), r.uniform(380, 700), 5, 4, SAND, ' fill-opacity="0.6"') for _ in range(18))
    return o, block, top, hairs, pores + f'<g clip-path="url(#{p}blk)">' + vess + "</g>", main, caps


def c_mat_cat_da(p="cd"):
    r = random.Random(5)
    o, block, top, hairs, vess, main, caps = mat_cat(p, 0.4, 1.0, r)
    clip = f'<defs><clipPath id="{p}blk"><rect x="40" y="300" width="470" height="430" rx="20"/></clipPath></defs>'
    return svg(defs(p), clip, o, block, top, hairs, vess, g("chay", flow(main[0])), g("chay2", flow(main[1])))


def c_mach_phong(p="mp"):
    r = random.Random(5)
    o, block, top, hairs, vess, main, caps = mat_cat(p, 0.9, 1.6, r)
    clip = f'<defs><clipPath id="{p}blk"><rect x="40" y="300" width="470" height="430" rx="20"/></clipPath></defs>'
    glow = f'<rect x="40" y="300" width="470" height="200" rx="20" fill="{RED}" fill-opacity="0.35"/>'
    arrows = "".join(f'<path d="M{x} 700 L{x} 560 M{x - 22} 584 L{x} 560 L{x + 22} 584" stroke="{W}" stroke-width="12" fill="none"{RC}/>' for x in (150, 275, 400))
    cap0 = caps[3]
    return svg(defs(p), clip, o, block, top, f'<g clip-path="url(#{p}blk)">{glow}</g>', hairs, vess, g("mui", arrows),
               g("chay", flow(main[0])), g("chay2", flow(main[1])), g("chay3", flow(cap0)))


# ---------- 7. Hai ảnh mặt khỉ đực trên tấm gỗ ----------
def mat_anh(p, x, y, do):
    clipid = f"{p}f{x}"
    face = khi(p, x + 90, y + 400, 1.6, "front", do=do)
    return (f'<rect x="{x - 10}" y="{y - 10}" width="200" height="220" rx="12" fill="{BROWN_D}"/>'
            f'<defs><clipPath id="{clipid}"><rect x="{x}" y="{y}" width="180" height="200" rx="6"/></clipPath></defs>'
            f'<g clip-path="url(#{clipid})"><rect x="{x}" y="{y}" width="180" height="200" fill="{G3}"/>{face}</g>')


def c_hai_anh(p="ha"):
    r = random.Random(7)
    o = rung(p, r, 760)
    board = (f'<rect x="70" y="560" width="16" height="200" fill="{BROWN_D}"/><rect x="454" y="560" width="16" height="200" fill="{BROWN_D}"/>'
             f'<rect x="30" y="250" width="480" height="330" rx="14" fill="url(#{p}wood)"/>'
             + "".join(f'<path d="M30 {y} L510 {y}" stroke="{BROWN_D}" stroke-width="4"/>' for y in (330, 410, 490)))
    photos = mat_anh(p, 56, 300, 0.95) + mat_anh(p, 304, 300, 0.12)
    log = f'<rect x="150" y="800" width="260" height="56" rx="28" fill="{BROWN}"/><ellipse cx="410" cy="828" rx="16" ry="28" fill="{SAND2}"/>'
    female = khi(p, 280, 806, 0.95, "front", do=0.35)
    hg = (f'<path d="M440 660 L500 660 M440 760 L500 760" stroke="{BROWN_D}" stroke-width="10"{RC}/>'
          f'<path d="M448 668 L492 668 L470 710 L492 752 L448 752 L470 710Z" fill="{W}" fill-opacity="0.75"/>')
    sand = f'<path d="M456 676 L484 676 L470 704Z" fill="{SAND2}"/><path d="M452 748 L488 748 L470 726Z" fill="{SAND2}"/>'
    gaze = f'<path d="M262 640 L170 520" stroke="{W}" stroke-width="5" stroke-dasharray="10 10" fill="none"{RC}/>'
    return svg(defs(p), o, board, photos, log, g("cai", female), hg, g("cat", sand), g("nhin", gaze))


# ---------- 8. Bãi rừng: con đực đỏ đậm được tìm đến ----------
def c_rung_tu(p="rt"):
    r = random.Random(8)
    o = rung(p, r, 640)
    rock = E(170, 560, 96, 46, f"url(#{p}rock)") + E(160, 546, 70, 22, GR1, ' fill-opacity="0.6"')
    halo = f'<circle cx="170" cy="400" r="70" fill="{SAND}" fill-opacity="0.35"/>'
    male = khi(p, 170, 548, 1.05, "front", do=0.95)
    pale = khi(p, 440, 600, 0.6, "front", do=0.08)
    fem = "".join(khi(p, x, y, 0.72, "side", do=0.3, mong=0.4, flip=True) for x, y in ((330, 700), (400, 640), (300, 800)))
    return svg(defs(p), o, rock, g("sang", halo), male, pale, g("cai", fem))


# ---------- 9. Khỉ cái ửng đỏ ----------
def c_khi_cai(p="kca"):
    r = random.Random(9)
    o = nen_la(p, r)
    head = khi(p, 260, 1080, 3.1, "front", do=0.2)
    cx, cy = 260, 1080 - 158 * 3.1
    blush = E(cx, cy, 32 * 3.1, 35 * 3.1, RED, ' fill-opacity="0.6"')
    def tim(x, y, s, c):
        return f'<path transform="translate({x} {y}) scale({s})" d="M0 18 C-26 0 -26 -20 -10 -20 C-4 -20 0 -14 0 -10 C0 -14 4 -20 10 -20 C26 -20 26 0 0 18Z" fill="{c}"/>'
    hearts = tim(110, 300, 1.6, RED) + tim(420, 260, 1.3, ORG) + tim(400, 420, 1.0, RED) + tim(130, 470, 1.1, ORG)
    return svg(defs(p), o, head, g("hong", blush), g("tim", hearts), g("la", vien_la(r)))


# ---------- 10–11. Lối mòn: người áo đỏ, áo xanh ----------
def loi_mon(p, r):
    o = rung(p, r, 560)
    o += f'<path d="M230 560 C200 640 120 720 90 960 L450 960 C420 760 330 660 310 560Z" fill="{SAND2}"/>'
    o += "".join(E(r.uniform(150, 400), r.uniform(700, 940), r.uniform(6, 12), 5, BROWN, ' fill-opacity="0.5"') for _ in range(14))
    o += nhanh(310, r, -20, 250, 22)
    return o


def c_ao_do(p="ad"):
    r = random.Random(10)
    o = loi_mon(p, r)
    people = nguoi(110, 590, 0.95, RED, RED_D) + nguoi(420, 590, 0.95, SEA, SEA2)
    trays = khay(190, 590, 1.0) + khay(340, 590, 1.0)
    monkey = khi(p, 120, 318, 0.62, "front", do=0.9)
    eyes = f'<path d="M150 230 L330 420" stroke="{W}" stroke-width="4" stroke-dasharray="8 10" fill="none"{RC}/>'
    return svg(defs(p), o, people, trays, g("khi", monkey), g("nhin", eyes))


def c_giat_chuoi(p="gc"):
    r = random.Random(10)
    o = loi_mon(p, r)
    people = nguoi(110, 590, 0.95, RED, RED_D) + nguoi(420, 590, 0.95, SEA, SEA2)
    trays = khay(190, 590, 1.0) + khay(340, 590, 1.0, )
    route = "M60 330 C40 470 20 640 150 690 C250 720 300 640 320 520"
    path = f'<path d="{route}" stroke="{W}" stroke-width="6" stroke-dasharray="4 16" fill="none"{RC}/>'
    no = f'<circle cx="110" cy="420" r="66" fill="none" stroke="{W}" stroke-opacity="0.8" stroke-width="6"/>'
    monkey = khi(p, 300, 560, 0.6, "side", do=0.9, mong=0.9)
    banana = f'<path d="M332 440 C350 420 380 424 392 446 C376 436 352 436 340 452Z" fill="{YB}"/>'
    return svg(defs(p), o, people, trays, path, no, g("khi", monkey, banana), g("chay", flow(route)))


# ---------- 12. Mắt khỉ và mắt người, dải màu da ----------
def mat(cx, cy, w, iris, pupil, lid_col, skin):
    h = w * 0.42
    return (f'<path d="M{cx - w} {cy} Q{cx} {cy - h * 2.1:.0f} {cx + w} {cy} Q{cx} {cy + h * 1.9:.0f} {cx - w} {cy}Z" fill="{W}"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{h * 1.05:.0f}" fill="{iris}"/><circle cx="{cx}" cy="{cy}" r="{h * 0.5:.0f}" fill="{pupil}"/>'
            f'<circle cx="{cx - h * 0.35:.0f}" cy="{cy - h * 0.35:.0f}" r="{h * 0.2:.0f}" fill="{W}"/>'
            f'<path d="M{cx - w} {cy} Q{cx} {cy - h * 2.1:.0f} {cx + w} {cy}" stroke="{lid_col}" stroke-width="10" fill="none"{RC}/>')


def c_hai_mat(p="hm"):
    r = random.Random(12)
    top = nen_la(p, r) + f'<rect x="0" y="180" width="540" height="250" fill="{SAND}"/><rect x="0" y="180" width="540" height="250" fill="{RED}" fill-opacity="0.45"/>'
    top += "".join(f'<path d="M{x} 180 q-10 -40 6 -70" stroke="{BROWN}" stroke-width="8" fill="none"{RC}/>' for x in range(10, 540, 26))
    top += mat(250, 310, 120, BROWN, BROWN_D, BROWN_D, SAND)
    top += f'<path d="M100 240 Q250 196 400 240" stroke="{BROWN_D}" stroke-opacity="0.5" stroke-width="14" fill="none"{RC}/>'
    bot = f'<rect x="0" y="530" width="540" height="430" fill="url(#{p}room)"/>'
    bot += f'<rect x="420" y="560" width="140" height="160" rx="8" fill="{SKY1}" stroke="{W}" stroke-width="10"/><rect x="-20" y="880" width="580" height="80" fill="{BROWN}"/>'
    bot += f'<rect x="40" y="590" width="440" height="230" rx="110" fill="{SAND2}"/>'
    bot += mat(250, 700, 120, SEA, NAVY, BROWN_D, SAND2) + f'<path d="M110 615 Q250 580 390 615" stroke="{BROWN_D}" stroke-width="16" fill="none"{RC}/>'
    strip = (f'<rect x="0" y="430" width="540" height="100" fill="{NAVY}"/><rect x="40" y="450" width="460" height="60" rx="30" fill="url(#{p}spec)"/>')
    track = "M60 480 L480 480"
    return svg(defs(p), top, bot, strip, g("chay", flow(track)), g("la", vien_la(random.Random(13), 18)))


# ---------- 13. Teaser: hươu cao cổ ----------
def c_huou(p="hu"):
    r = random.Random(13)
    o = f'<rect width="540" height="960" fill="url(#{p}sav)"/>'
    o += f'<circle cx="420" cy="240" r="50" fill="{W}" fill-opacity="0.7"/>'
    o += f'<path d="M0 700 C140 660 400 680 540 650 L540 960 L0 960Z" fill="{SAND2}"/>'
    o += "".join(f'<path d="M{x} {y} l-4 -20 M{x} {y} l6 -22" stroke="{BROWN}" stroke-width="4"{RC}/>' for x, y in ((r.uniform(0, 540), r.uniform(720, 950)) for _ in range(30)))
    tree = (f'<path d="M470 700 L478 480 L500 480 L510 700Z" fill="{BROWN_D}"/><path d="M478 520 L430 470 M500 520 L540 470" stroke="{BROWN_D}" stroke-width="10"{RC}/>'
            f'<path d="M370 470 C390 420 560 420 580 470Z" fill="{G3}"/>'
            f'<path d="M-30 760 L-24 560 L-6 560 L4 760Z" fill="{BROWN_D}"/><path d="M-80 560 C-60 510 60 510 80 560Z" fill="{G3}"/>')
    # hươu: thân (200..360, 620..720), cổ chéo lên đầu ở (330, 280)
    body = (f'<ellipse cx="250" cy="650" rx="110" ry="62" fill="{SAND}"/>'
            + "".join(f'<rect x="{x}" y="690" width="22" height="200" rx="10" fill="{SAND}"/>' for x in (170, 210, 290, 330))
            + "".join(E(x, 892, 14, 8, BROWN_D) for x in (181, 221, 301, 341))
            + f'<path d="M150 630 C120 650 116 700 124 730" stroke="{SAND}" stroke-width="10" fill="none"{RC}/>'
            + f'<path d="M290 620 L340 300 L380 310 L350 640Z" fill="{SAND}"/>'
            + f'<ellipse cx="372" cy="290" rx="54" ry="30" fill="{SAND}" transform="rotate(20 372 290)"/>'
            + f'<path d="M352 262 L346 230 M372 266 L372 232" stroke="{BROWN}" stroke-width="8"{RC}/>' + E(346, 228, 7, 7, BROWN_D) + E(372, 230, 7, 7, BROWN_D)
            + E(370, 280, 5, 5, BROWN_D) + E(414, 306, 4, 3, BROWN_D))
    spots = "".join(f'<path d="M{x} {y} l18 -6 l10 14 l-8 16 l-20 -4Z" fill="{ORG}" fill-opacity="0.85"/>' for x, y in ((180, 630), (220, 610), (260, 640), (300, 620), (210, 670), (270, 680), (320, 660), (190, 720), (300, 730), (320, 560), (330, 480), (340, 400)))
    verts = [g(f"v{k}", E(316 + k * 5.5, 600 - k * 46, 15, 11, W, f' stroke="{RED}" stroke-width="4"')) for k in range(7)]
    return svg(defs(p), o, tree, body, spots, *verts)


# ---------- 14. Màn kết: góc học tập của Khỉ ----------
def ke_sach(x0, x1, ys, r, cols=(ORG, SAND2, SEA, G1, GR1)):
    o = ""
    for y in ys:
        o += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="14" fill="{BROWN}"/>'
        x = x0 + 6
        while x < x1 - 14:
            w = r.choice((12, 16, 20))
            h = r.choice((60, 72, 84))
            o += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="3" fill="{r.choice(cols)}"/>'
            x += w + 3
    return o


def ban_go(p, y):
    o = f'<rect x="0" y="{y}" width="540" height="{960 - y}" fill="url(#{p}wood)"/>'
    o += f'<rect x="0" y="{y}" width="540" height="14" fill="{SAND2}" fill-opacity="0.55"/>'
    r = random.Random(y)
    for k in range(7):
        yy = y + 40 + k * (960 - y - 40) / 7
        o += f'<path d="M{r.uniform(-40, 0):.0f} {yy:.0f} C140 {yy + r.uniform(-12, 12):.0f} 380 {yy + r.uniform(-12, 12):.0f} 580 {yy:.0f}" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="3" fill="none"/>'
    return o


def c_nen_ket(p="nk"):
    r = random.Random(11)
    wall = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    win = (f'<rect x="150" y="60" width="240" height="190" rx="10" fill="{SL2}" stroke="{BROWN}" stroke-width="12"/>'
           f'<path d="M270 60 L270 250 M150 155 L390 155" stroke="{BROWN}" stroke-width="8"/>'
           f'<g fill="{W}" fill-opacity="0.9"><circle cx="210" cy="120" r="18"/><circle cx="232" cy="112" r="22"/><circle cx="254" cy="122" r="16"/></g>')
    shelves = ke_sach(-10, 110, (300, 440, 580), r, (SAND2, G2, BROWN_D, W)) + ke_sach(440, 560, (300, 440, 580), r, (SAND, G1, BROWN, GR3))
    desk = ban_go(p, 760)
    plant = (f'<path d="M440 760 L456 690 L520 690 L536 760Z" fill="{BROWN}"/>'
             + g("leaves", "".join(f'<ellipse cx="{488 + dx}" cy="{650 + dy}" rx="18" ry="44" fill="{c}" transform="rotate({a} {488 + dx} {650 + dy})"/>' for dx, dy, a, c in ((-20, 0, -24, G2), (0, -14, 0, G1), (22, 0, 26, G2)))))
    phone = (f'<rect x="60" y="820" width="56" height="110" rx="10" fill="{GR3}"/><rect x="66" y="828" width="44" height="94" rx="6" fill="{G1}"/>'
             f'<path d="M86 850 L78 874 L88 874 L82 898 L98 868 L88 868 L94 850Z" fill="{W}"/>')
    books = f'<rect x="200" y="840" width="150" height="26" rx="4" fill="{SAND2}"/><rect x="214" y="814" width="130" height="26" rx="4" fill="{G2}"/>'
    return svg(defs(p), wall, win, shelves, desk, plant, phone, books)


S = {"A-KHI-CANH": c_khi_canh(), "A-MUA-DO": c_mua_do(), "A-MAT-KHI": c_mat_khi(), "A-BAY-KHI": c_bay_khi(), "A-MAT-CAT-DA": c_mat_cat_da(),
     "A-MACH-PHONG": c_mach_phong(), "A-HAI-ANH": c_hai_anh(), "A-RUNG-TU": c_rung_tu(), "A-KHI-CAI": c_khi_cai(), "A-AO-DO": c_ao_do(),
     "A-GIAT-CHUOI": c_giat_chuoi(), "A-HAI-MAT": c_hai_mat(), "A-HUOU": c_huou(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_A = lambda l, sp, per, r=9, col=W: {"layer": l, "recipe": "along", "path": "flow", "spacing": sp, "period_s": per, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": col}
MOTION = {
    "A-KHI-CANH": [_B("tail", 6, 4, 1.6), _B("la", 4, 3, 2.4), _P("do", 0.75, 1.8)],
    "A-MUA-DO": [_P("do", 0.0, 2.4), _B("trang", 6, 0, 1.2)],
    "A-MAT-KHI": [_T("phan", 0.3, 0.9), _B("la", 5, 4, 2.2)],
    "A-BAY-KHI": [_P("halo", 0.2, 1.2), _B("song", 6, 10, 2.0)],
    "A-MAT-CAT-DA": [_A("chay", 70, 1.4, 8, "#E0362B"), _A("chay2", 70, 1.6, 8, "#E0362B")],
    "A-MACH-PHONG": [_A("chay", 50, 0.8, 11, "#E0362B"), _A("chay2", 50, 0.9, 11, "#E0362B"), _A("chay3", 40, 0.7, 7, "#E0362B"), _P("mui", 0.3, 0.9)],
    "A-HAI-ANH": [_B("cai", 8, 10, 1.6), _P("cat", 0.3, 1.0), _P("nhin", 0.2, 1.2)],
    "A-RUNG-TU": [_B("cai", 14, 18, 1.4), _P("sang", 0.3, 1.2)],
    "A-KHI-CAI": [_P("hong", 0.1, 2.0), _B("tim", 18, 0, 1.6), _B("la", 5, 4, 2.2)],
    "A-AO-DO": [_B("khi", 6, 0, 1.0), _P("nhin", 0.2, 1.0)],
    "A-GIAT-CHUOI": [_A("chay", 120, 1.2, 10), _B("khi", 10, 12, 0.8)],
    "A-HAI-MAT": [_A("chay", 900, 2.6, 16), _B("la", 4, 3, 2.2)],
    "A-HUOU": [_P(f"v{k}", 0.25, 1.4 + 0.1 * k) for k in range(7)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
