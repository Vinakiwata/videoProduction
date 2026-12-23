"""Cảnh (kind=scene) cho 'Điện thoại của bạn cố tình sạc chậm ở 80%'. Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
Luật kín khung (22/12/2026): mọi cảnh tràn bốn mép, có chi tiết ở hai mép và dải dưới (kệ, bàn, cây, đường phố),
không để mảng một màu quanh nội dung (Facebook coi là video có viền).
Vật chính trong vùng an toàn chia 2 (x 32–454, y 230–730); tấm chữ chiếm đỉnh khung (y 115–250)."""
import math
import random
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
G1, G2 = "#7CC36A", "#5AA84C"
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
    return ("<defs>" + lg(f"{p}room", NAVY, SEA2) + lg(f"{p}lab", SEA2, NAVY) + lg(f"{p}wood", BROWN, BROWN_D) + lg(f"{p}sky", SKY1, SL2)
            + lg(f"{p}screen", SEA, NAVY) + lg(f"{p}phone", GR2, GR3, 1, 0) + lg(f"{p}dawn", SL2, SAND) + lg(f"{p}board", SEA2, NAVY)
            + rg(f"{p}heat", ORG, RED_D, 0.5, 0.5, 0.55) + rg(f"{p}lamp", SAND, SEA2, 0.5, 0.1, 0.7) + lg(f"{p}glass", W, CYAN) + "</defs>")


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


# ---------- vật dụng dùng chung ----------
def ban_go(p, y, objects=True, w_col=None):
    """Mặt bàn gỗ tràn hai mép từ y xuống đáy, vân gỗ; vài đồ vật ở hai đầu."""
    o = f'<rect x="0" y="{y}" width="540" height="{960 - y}" fill="url(#{p}wood)"/>'
    o += f'<rect x="0" y="{y}" width="540" height="14" fill="{SAND2}" fill-opacity="0.55"/>'
    r = random.Random(y)
    for k in range(7):
        yy = y + 40 + k * (960 - y - 40) / 7
        o += f'<path d="M{r.uniform(-40, 0):.0f} {yy:.0f} C140 {yy + r.uniform(-12, 12):.0f} 380 {yy + r.uniform(-12, 12):.0f} 580 {yy:.0f}" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="3" fill="none"/>'
    return o


def coc(x, y, s=1.0, col=SAND2):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-34 -50 L34 -50 L28 40 Q0 52 -28 40Z" fill="{col}"/>'
            f'<path d="M34 -30 C62 -30 62 16 30 14" stroke="{col}" stroke-width="10" fill="none"{RC}/>'
            f'<ellipse cx="0" cy="-50" rx="34" ry="9" fill="{BROWN_D}" fill-opacity="0.7"/></g>')


def ke_chai(x0, x1, ys, r):
    """Kệ gỗ có chai lọ, chạy ra mép khung."""
    o = ""
    for y in ys:
        o += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="14" fill="{BROWN}"/>'
        x = x0 + 8
        while x < x1 - 24:
            w = r.choice((22, 28, 34))
            h = r.choice((50, 64, 80))
            c = r.choice((CYAN, SAND, GR1, ORG))
            o += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="7" fill="{c}" fill-opacity="0.85"/><rect x="{x + w / 2 - 5:.0f}" y="{y - h - 12}" width="10" height="14" rx="3" fill="{GR3}"/>'
            x += w + r.choice((6, 10, 14))
    return o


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


def phong_lab(p, r):
    """Phòng thí nghiệm: tường, đèn trần, kệ chai lọ hai mép, ổ điện, bàn gỗ dưới có tua vít, cuộn dây, cốc."""
    o = f'<rect width="540" height="960" fill="url(#{p}lab)"/>'
    o += f'<path d="M0 0 L540 0 L540 40 L0 40Z" fill="{NAVY}"/><path d="M230 40 L310 40 L330 70 L210 70Z" fill="{GR1}"/>'
    o += f'<path d="M210 70 L330 70 L470 760 L70 760Z" fill="{SAND}" fill-opacity="0.07"/>'
    o += ke_chai(-10, 96, (330, 500), r) + ke_chai(444, 550, (300, 470), r)
    o += "".join(f'<path d="M{x} 40 C{x + 10} 200 {x - 14} 400 {x} 760" stroke="{GR3}" stroke-width="5" fill="none"/>' for x in (24, 520))
    o += f'<rect x="470" y="610" width="48" height="70" rx="8" fill="{GR1}"/><circle cx="486" cy="640" r="5" fill="{GR3}"/><circle cx="502" cy="640" r="5" fill="{GR3}"/>'
    o += ban_go(p, 760)
    o += (f'<path d="M40 860 L170 830" stroke="{GR1}" stroke-width="10"{RC}/><path d="M150 834 L200 822" stroke="{ORG}" stroke-width="18"{RC}/>'
          f'<circle cx="430" cy="880" r="38" fill="none" stroke="{ORG}" stroke-width="10"/><circle cx="430" cy="880" r="22" fill="none" stroke="{ORG}" stroke-width="8"/>'
          + coc(500, 820, 0.8))
    return o


def hat(x, y, r=14, face=True):
    """Hạt lithium cam, mặt cười nhỏ."""
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ORG}"/><circle cx="{x - r * 0.35:.1f}" cy="{y - r * 0.35:.1f}" r="{r * 0.3:.1f}" fill="{SAND}" fill-opacity="0.8"/>'
    if face:
        o += (f'<circle cx="{x - r * 0.32:.1f}" cy="{y - r * 0.05:.1f}" r="{r * 0.12:.1f}" fill="{NAVY}"/><circle cx="{x + r * 0.32:.1f}" cy="{y - r * 0.05:.1f}" r="{r * 0.12:.1f}" fill="{NAVY}"/>'
              f'<path d="M{x - r * 0.35:.1f} {y + r * 0.3:.1f} Q{x} {y + r * 0.6:.1f} {x + r * 0.35:.1f} {y + r * 0.3:.1f}" stroke="{NAVY}" stroke-width="{max(1.5, r * 0.12):.1f}" fill="none"{RC}/>')
    return o


def dien_thoai(p, x, y, w, h, screen=None):
    screen = screen or f"url(#{p}screen)"
    return (f'<rect x="{x + 8}" y="{y + 12}" width="{w}" height="{h}" rx="{w * 0.17:.0f}" fill="{NAVY}" fill-opacity="0.35"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * 0.17:.0f}" fill="url(#{p}phone)"/>'
            f'<rect x="{x + w * 0.06:.0f}" y="{y + w * 0.06:.0f}" width="{w * 0.88:.0f}" height="{h - w * 0.12:.0f}" rx="{w * 0.12:.0f}" fill="{screen}"/>'
            f'<rect x="{x + w / 2 - w * 0.12:.0f}" y="{y + w * 0.09:.0f}" width="{w * 0.24:.0f}" height="{w * 0.06:.0f}" rx="{w * 0.03:.0f}" fill="{GR3}"/>')


def pin_ngang(x, y, w, h, frac, col=G1, outline=W):
    """Vạch pin nhỏ vẽ trong cảnh (màn hình điện thoại ở phòng ngủ)."""
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{h * 0.25:.0f}" fill="none" stroke="{outline}" stroke-width="{h * 0.12:.0f}"/>'
            f'<rect x="{x + w}" y="{y + h * 0.3:.0f}" width="{h * 0.18:.0f}" height="{h * 0.4:.0f}" rx="3" fill="{outline}"/>'
            f'<rect x="{x + h * 0.16:.0f}" y="{y + h * 0.16:.0f}" width="{(w - h * 0.32) * frac:.0f}" height="{h * 0.68:.0f}" rx="{h * 0.12:.0f}" fill="{col}"/>')


# ---------- 1. Phòng tối ấm: điện thoại đang sạc trên bàn ----------
def c_sac_pin(p="sp"):
    r = random.Random(1)
    wall = f'<rect width="540" height="960" fill="url(#{p}room)"/>'
    win = (f'<rect x="-20" y="250" width="120" height="250" rx="8" fill="{SEA}"/><path d="M40 250 L40 500 M-20 375 L100 375" stroke="{BROWN}" stroke-width="10"/>'
           f'<rect x="-20" y="250" width="120" height="250" rx="8" fill="none" stroke="{BROWN}" stroke-width="12"/>'
           f'<circle cx="70" cy="300" r="16" fill="{SAND}"/>')
    shelf = ke_sach(440, 560, (330, 470), r, (SAND2, GR1, BROWN_D, SEA))
    lamp = (f'<path d="M30 760 L30 600 L90 560" stroke="{GR3}" stroke-width="10" fill="none"{RC}/><path d="M60 540 L130 540 L120 590 L70 590Z" fill="{SAND2}"/>'
            f'<path d="M70 590 L120 590 L190 760 L0 760Z" fill="{SAND}" fill-opacity="0.12"/>')
    desk = ban_go(p, 740)
    cable = (f'<path d="M270 772 C270 830 300 880 360 890 C420 900 470 880 560 900" stroke="{GR1}" stroke-width="12" fill="none"{RC}/>'
             f'<rect x="254" y="764" width="32" height="20" rx="5" fill="{GR1}"/>')
    phone = dien_thoai(p, 120, 262, 300, 510)
    glow = f'<rect x="138" y="280" width="264" height="474" rx="36" fill="{SEA}" fill-opacity="0.35"/>'
    bolt = f'<path d="M282 300 L250 362 L274 362 L258 416 L304 342 L278 342 L294 300Z" fill="{SAND}"/>'
    mug = coc(70, 830, 0.9)
    return svg(defs(p), wall, win, shelf, lamp, desk, cable, phone, g("glow", glow), g("bolt", bolt), mug)


# ---------- 2. Đường chạy: viên pin dựng đứng, thỏ cạnh 0–80%, ốc cạnh 80–100% ----------
def tho(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="52" ry="32" fill="{GR1}"/><circle cx="46" cy="-26" r="26" fill="{GR1}"/>'
            f'<ellipse cx="44" cy="-74" rx="10" ry="34" fill="{GR1}" transform="rotate(-12 44 -74)"/><ellipse cx="62" cy="-70" rx="10" ry="32" fill="{GR1}" transform="rotate(14 62 -70)"/>'
            f'<ellipse cx="46" cy="-72" rx="4" ry="22" fill="{W}" fill-opacity="0.7" transform="rotate(-12 46 -72)"/>'
            f'<circle cx="56" cy="-30" r="5" fill="{NAVY}"/><circle cx="-52" cy="-6" r="12" fill="{W}"/>'
            f'<ellipse cx="-30" cy="28" rx="30" ry="10" fill="{GR1}" transform="rotate(-20 -30 28)"/><ellipse cx="34" cy="24" rx="18" ry="8" fill="{GR1}"/></g>')


def oc(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-50 20 C-50 4 40 4 64 14 L70 24 L-56 26Z" fill="{SAND2}"/>'
            f'<path d="M56 14 L66 -18 M48 14 L50 -16" stroke="{SAND2}" stroke-width="5"{RC}/><circle cx="66" cy="-20" r="4" fill="{NAVY}"/><circle cx="50" cy="-18" r="4" fill="{NAVY}"/>'
            f'<circle cx="-4" cy="-14" r="34" fill="{ORG}"/><path d="M-4 -14 m-22 0 a22 22 0 1 1 22 22 a14 14 0 1 1 -14 -14 a7 7 0 1 1 7 7" stroke="{BROWN}" stroke-width="5" fill="none"{RC}/></g>')


def c_tho_oc(p="to"):
    r = random.Random(2)
    sky = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    clouds = "".join(f'<g fill="{W}" fill-opacity="0.85"><circle cx="{x}" cy="{y}" r="26"/><circle cx="{x + 30}" cy="{y - 10}" r="32"/><circle cx="{x + 62}" cy="{y}" r="24"/></g>' for x, y in ((40, 90), (360, 60)))
    trees = ""
    for x, y, s in ((10, 560, 1.2), (80, 600, 0.9), (470, 570, 1.1), (540, 610, 1.0)):
        trees += f'<rect x="{x - 8}" y="{y}" width="16" height="{90 * s:.0f}" fill="{BROWN}"/><circle cx="{x}" cy="{y - 10}" r="{60 * s:.0f}" fill="{G2}"/><circle cx="{x - 20}" cy="{y - 40 * s:.0f}" r="{40 * s:.0f}" fill="{G1}"/>'
    grass = f'<path d="M0 640 C160 620 380 650 540 630 L540 960 L0 960Z" fill="{G1}"/>' + "".join(
        f'<path d="M{x} {r.uniform(680, 760):.0f} q-4 -16 3 -28 M{x + 8} {r.uniform(680, 760):.0f} q5 -14 -1 -24" stroke="{G2}" stroke-width="4" fill="none"{RC}/>' for x in range(10, 540, 38))
    track = (f'<path d="M0 820 L540 800 L540 960 L0 960Z" fill="{SAND2}"/>'
             + "".join(f'<path d="M{x} {852 - x * 0.04:.0f} L{x + 40} {852 - (x + 40) * 0.04:.0f}" stroke="{W}" stroke-width="6"{RC}/>' for x in range(10, 540, 80))
             + f'<path d="M0 900 L540 884" stroke="{W}" stroke-width="5"/><path d="M0 820 L540 800" stroke="{BROWN}" stroke-width="4"/>')
    # viên pin đứng: đáy 790, đỉnh 270 (thân 500), mốc 80% ở y 390
    bat = (f'<rect x="215" y="270" width="110" height="520" rx="22" fill="{NAVY}" fill-opacity="0.55" stroke="{W}" stroke-width="10"/>'
           f'<rect x="245" y="248" width="50" height="22" rx="6" fill="{W}"/>'
           f'<rect x="227" y="390" width="86" height="388" rx="12" fill="{G1}"/>'
           f'<rect x="227" y="284" width="86" height="100" rx="12" fill="{ORG}" fill-opacity="0.35"/>'
           f'<path d="M200 388 L340 388" stroke="{W}" stroke-width="6" stroke-dasharray="12 8"/>')
    speed = "".join(f'<path d="M{x} {y} L{x + 50} {y}" stroke="{W}" stroke-width="6"{RC}/>' for x, y in ((20, 640), (34, 670), (12, 700)))
    rabbit = g("rabbit", tho(130, 670, 0.95), speed)
    snail = g("snail", oc(400, 360, 0.95))
    return svg(defs(p), sky, g("clouds", clouds), trees, grass, track, bat, rabbit, snail)


# ---------- 3. Mặt cắt viên pin trong phòng thí nghiệm, hạt lithium chạy sang than chì ----------
def mat_cat(p, x0=105, y0=300, x1=435, y1=720):
    o = (f'<rect x="{x0 + 6}" y="{y0 + 10}" width="{x1 - x0}" height="{y1 - y0}" rx="30" fill="{NAVY}" fill-opacity="0.4"/>'
         f'<rect x="{x0}" y="{y0}" width="{x1 - x0}" height="{y1 - y0}" rx="30" fill="{CYAN}" fill-opacity="0.22" stroke="{W}" stroke-width="8"/>'
         f'<rect x="{(x0 + x1) / 2 - 30:.0f}" y="{y0 - 24}" width="60" height="26" rx="6" fill="{W}"/>')
    # than chì: các lớp xám như kệ (bên trái)
    for k in range(9):
        y = y0 + 40 + k * 40
        o += f'<rect x="{x0 + 22}" y="{y}" width="118" height="16" rx="5" fill="{GR2 if k % 2 else GR3}"/>'
    o += f'<rect x="{x0 + 16}" y="{y0 + 26}" width="10" height="{y1 - y0 - 52}" fill="{GR1}"/>'
    # màng ngăn
    o += f'<path d="M270 {y0 + 20} L270 {y1 - 20}" stroke="{W}" stroke-width="4" stroke-dasharray="10 10"/>'
    # cực dương: khối xám có hạt cam ngồi sẵn (bên phải)
    o += f'<rect x="300" y="{y0 + 30}" width="112" height="{y1 - y0 - 60}" rx="12" fill="{GR1}" fill-opacity="0.85"/>'
    for k in range(6):
        for j in range(2):
            o += hat(328 + j * 54, y0 + 70 + k * 58, 15)
    return o


def c_pin_mo(p="pm"):
    r = random.Random(3)
    bg = phong_lab(p, r)
    cut = mat_cat(p)
    paths = ""
    for k in range(6):
        ys = 370 + k * 58
        yd = 356 + k * 40 + (k % 2) * 160
        yd = 348 + ((k * 3) % 8) * 40
        d = f"M300 {ys} C250 {ys - 20} 220 {yd + 30} 150 {yd + 8}"
        paths += flow(d)
    return svg(defs(p), bg, cut, g("ions", paths))


# ---------- 4. Kính lúp trên bàn: lớp than chì nhiều khe trống, hạt ùa vào ----------
def c_lop_trong(p="lt"):
    r = random.Random(4)
    bg = phong_lab(p, r)
    cx, cy, R = 262, 470, 205
    lens = f'<circle cx="{cx + 8}" cy="{cy + 12}" r="{R + 20}" fill="{NAVY}" fill-opacity="0.45"/><circle cx="{cx}" cy="{cy}" r="{R}" fill="{NAVY}"/>'
    layers = ""
    for k in range(7):
        y = cy - 160 + k * 54
        hw = math.sqrt(max(R * R - (y - cy) ** 2, 0)) - 10
        layers += f'<rect x="{cx - hw:.0f}" y="{y}" width="{hw * 2:.0f}" height="20" rx="8" fill="{GR2 if k % 2 else GR1}"/>'
    sit = "".join(hat(x, y, 13) for x, y in ((170, 371), (200, 425), (150, 479), (190, 533)))
    paths = "".join(flow(f"M{cx + R + 40} {cy - 133 + k * 54} L{cx - R + 40} {cy - 133 + k * 54}") for k in range(6))
    rim = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GR3}" stroke-width="24"/><circle cx="{cx}" cy="{cy}" r="{R - 12}" fill="none" stroke="{GR1}" stroke-width="4"/>'
           f'<path d="M{cx + 150} {cy + 150} L{cx + 250} {cy + 290}" stroke="{BROWN_D}" stroke-width="44"{RC}/>'
           f'<path d="M{cx - 120} {cy - 120} A170 170 0 0 1 {cx + 40} {cy - 168}" stroke="{W}" stroke-opacity="0.35" stroke-width="14" fill="none"{RC}/>')
    return svg(defs(p), bg, lens, layers, sit, g("ions", paths), rim)


# ---------- 5. Phố: xe buýt cắt ngang chật kín hạt lithium, còn hai ghế trống cuối xe ----------
def c_xe_buyt(p="xb"):
    sky = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    r = random.Random(5)
    city = ""
    x = -20
    while x < 560:
        w, h = r.choice((70, 90, 110)), r.choice((180, 240, 300))
        city += f'<rect x="{x}" y="{560 - h}" width="{w}" height="{h + 20}" fill="{SL2 if r.random() < 0.5 else GR1}"/>'
        for yy in range(560 - h + 20, 540, 36):
            for xx in range(x + 12, x + w - 16, 26):
                city += f'<rect x="{xx}" y="{yy}" width="14" height="18" rx="2" fill="{W}" fill-opacity="0.55"/>'
        x += w + 6
    walk = f'<rect x="0" y="560" width="540" height="40" fill="{GR1}"/><path d="M0 600 L540 600" stroke="{GR2}" stroke-width="6"/>'
    road = (f'<rect x="0" y="600" width="540" height="360" fill="{GR3}"/>'
            + "".join(f'<rect x="{x}" y="860" width="60" height="12" rx="4" fill="{W}"/>' for x in range(0, 540, 110)))
    poles = f'<rect x="20" y="380" width="10" height="200" fill="{GR2}"/><circle cx="25" cy="376" r="18" fill="{YB}"/><rect x="500" y="420" width="10" height="160" fill="{GR2}"/>'
    bus = (f'<rect x="38" y="410" width="470" height="300" rx="36" fill="{RED}"/>'
           f'<rect x="38" y="650" width="470" height="20" fill="{RED_D}"/>'
           f'<rect x="60" y="440" width="426" height="170" rx="14" fill="{SAND}"/>'
           f'<rect x="488" y="460" width="20" height="120" rx="6" fill="{YB}"/>')
    seats = ""
    full = ""
    for k in range(7):
        sx = 74 + k * 60
        seats += f'<rect x="{sx}" y="540" width="46" height="60" rx="8" fill="{ORG if k < 5 else BROWN}" fill-opacity="{0.35 if k < 5 else 0.6}"/>'
        if k < 5:
            full += hat(sx + 23, 508, 20) + hat(sx + 23, 562, 16)
    empty = "".join(f'<rect x="{74 + k * 60}" y="540" width="46" height="60" rx="8" fill="none" stroke="{W}" stroke-width="4" stroke-dasharray="8 6"/>' for k in (5, 6))
    wheels = "".join(f'<circle cx="{x}" cy="712" r="46" fill="{GR3}" stroke="{GR2}" stroke-width="10"/><circle cx="{x}" cy="712" r="16" fill="{GR1}"/>' for x in (140, 410))
    return svg(defs(p), sky, city, walk, road, poles, g("bus", bus, seats, g("riders", full), empty), wheels)


# ---------- 6–8. Bảng đen: biểu đồ hai chặng sạc ----------
def bang(p, r):
    o = f'<rect width="540" height="960" fill="url(#{p}board)"/>'
    o += "".join(f'<ellipse cx="{r.uniform(20, 520):.0f}" cy="{r.uniform(40, 740):.0f}" rx="{r.uniform(30, 90):.0f}" ry="{r.uniform(10, 30):.0f}" fill="{W}" fill-opacity="{r.uniform(0.04, 0.09):.2f}"/>' for _ in range(22))
    o += "".join(f'<path d="M{r.uniform(20, 500):.0f} {r.uniform(40, 740):.0f} l{r.uniform(20, 60):.0f} {r.uniform(-10, 10):.0f}" stroke="{W}" stroke-opacity="0.1" stroke-width="3"/>' for _ in range(16))
    o += (f'<rect x="0" y="0" width="540" height="22" fill="{BROWN}"/><rect x="0" y="0" width="22" height="780" fill="{BROWN}"/><rect x="518" y="0" width="22" height="780" fill="{BROWN}"/>'
          f'<rect x="0" y="760" width="540" height="34" fill="{BROWN_D}"/>'
          f'<rect x="120" y="752" width="46" height="12" rx="5" fill="{W}"/><rect x="190" y="754" width="30" height="10" rx="4" fill="{SAND}"/><rect x="380" y="748" width="60" height="16" rx="5" fill="{BROWN}"/>')
    o += ban_go(p, 794)
    o += dien_thoai(p, 40, 830, 60, 120)
    return o


# Trục: gốc (90, 690), trục ngang tới 470, trục đứng lên 290. Chặng 1: 90–300; chặng 2: 300–470.
D_I = "M90 380 L300 380 C360 380 400 640 470 678"
D_I2 = "M300 380 C360 380 400 640 470 678"
D_PCT = "M90 680 L300 430 C360 380 410 352 470 340"
D_PCT1 = "M90 680 L300 430"


def bieu_do(p, stage):
    o = (f'<path d="M90 280 L90 690 L480 690" stroke="{W}" stroke-width="7" fill="none"{RC}/>'
         f'<path d="M80 296 L90 276 L100 296 M464 680 L484 690 L464 700" stroke="{W}" stroke-width="7" fill="none"{RC}/>'
         f'<path d="M300 290 L300 690" stroke="{W}" stroke-width="4" stroke-dasharray="10 10"/>')
    hl1 = f'<rect x="94" y="290" width="204" height="396" rx="10" fill="{SAND}" fill-opacity="0.13"/>'
    hl2 = f'<rect x="302" y="290" width="172" height="396" rx="10" fill="{SAND}" fill-opacity="0.13"/>'
    lines = (f'<path d="{D_I}" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>'
             f'<path d="{D_PCT}" stroke="{G1}" stroke-width="12" fill="none"{RC}/>')
    # chú giải bằng hình: tia chớp cạnh đường cam, viên pin cạnh đường xanh
    leg = (f'<path d="M58 352 L44 380 L56 380 L48 404 L70 372 L58 372 L66 352Z" fill="{ORG}"/>'
           + pin_ngang(36, 640, 40, 22, 0.8, G1, W).replace(f'stroke-width="3"', 'stroke-width="3"'))
    hl = g("hl", hl1 if stage == 1 else hl2) if stage in (1, 2) else ""
    return hl, o, lines, leg


def c_bieu_do(p, stage):
    r = random.Random(6)
    bg = bang(p, r)
    hl, axes, lines, leg = bieu_do(p, stage)
    extra = ""
    if stage == 1:
        extra = g("run", flow(D_PCT1), flow("M90 380 L300 380"))
    elif stage == 2:
        jug = (f'<path d="M330 820 L410 800 L420 846 L346 870Z" fill="{SAND2}"/><path d="M412 806 C440 800 446 840 420 846" stroke="{SAND2}" stroke-width="8" fill="none"{RC}/>')
        stream = f'<path d="M336 846 C330 870 332 900 334 916" stroke="{CYAN}" stroke-width="5" fill="none"{RC}/>'
        glass = (f'<path d="M296 910 L372 910 L364 960 L304 960Z" fill="url(#{p}glass)" fill-opacity="0.5"/>'
                 f'<path d="M300 922 L368 922 L364 960 L304 960Z" fill="{CYAN}" fill-opacity="0.8"/>'
                 f'<path d="M296 910 L304 960 M372 910 L364 960" stroke="{W}" stroke-width="4"/>')
        extra = jug + g("stream", stream) + glass + g("run", flow(D_I2))
    else:
        tick = (f'<circle cx="470" cy="340" r="30" fill="{G1}"/><path d="M456 340 L466 352 L486 326" stroke="{W}" stroke-width="8" fill="none"{RC}/>'
                f'<circle cx="470" cy="678" r="16" fill="{ORG}"/>')
        extra = g("tick", tick)
    return svg(defs(p), bg, hl, axes, lines, leg, extra)


# ---------- 9. Pin bị ép khi gần đầy: phồng, nóng, cảnh báo ----------
def c_pin_nong(p="pn"):
    r = random.Random(7)
    bg = phong_lab(p, r)
    heat = f'<ellipse cx="270" cy="520" rx="210" ry="240" fill="url(#{p}heat)" fill-opacity="0.55"/>'
    bat = (f'<path d="M180 330 C170 420 160 600 182 700 L358 700 C380 600 370 420 360 330Z" fill="{GR1}" stroke="{W}" stroke-width="8"/>'
           f'<path d="M190 340 C230 420 310 420 350 340" fill="{GR2}" fill-opacity="0.6"/>'
           f'<rect x="240" y="306" width="60" height="26" rx="6" fill="{W}"/>'
           f'<path d="M200 460 C240 440 300 440 340 460" stroke="{RED}" stroke-width="8" fill="none" stroke-opacity="0.6"{RC}/>'
           f'<path d="M200 560 C240 540 300 540 340 560" stroke="{RED}" stroke-width="8" fill="none" stroke-opacity="0.6"{RC}/>')
    arrows = ""
    for y in (420, 560):
        arrows += f'<path d="M60 {y} L150 {y} M126 {y - 24} L152 {y} L126 {y + 24}" stroke="{ORG}" stroke-width="14" fill="none"{RC}/>'
        arrows += f'<path d="M480 {y} L390 {y} M414 {y - 24} L388 {y} L414 {y + 24}" stroke="{ORG}" stroke-width="14" fill="none"{RC}/>'
    haze = "".join(f'<path d="M{x} 300 q14 -20 0 -40 q-14 -20 0 -40" stroke="{SAND}" stroke-opacity="0.7" stroke-width="6" fill="none"{RC}/>' for x in (220, 270, 320))
    tri = (f'<path d="M400 600 L470 724 L330 724Z" fill="{SAND}" stroke="{RED}" stroke-width="12" stroke-linejoin="round"/>'
           f'<path d="M400 640 L400 688" stroke="{NAVY}" stroke-width="14"{RC}/><circle cx="400" cy="708" r="8" fill="{NAVY}"/>')
    return svg(defs(p), bg, g("heat", heat), bat, g("arrows", arrows), g("haze", haze), g("tri", tri))


# ---------- 10–11. Phòng ngủ: đêm (pin 80%) và rạng sáng (pin 100%) ----------
def phong_ngu(p, dawn):
    r = random.Random(8)
    o = f'<rect width="540" height="960" fill="url(#{p}{"dawn" if dawn else "room"})"/>'
    if dawn:
        o += (f'<rect x="-10" y="230" width="220" height="300" rx="10" fill="url(#{p}sky)"/>'
              f'<path d="M-10 430 C60 400 140 420 210 400 L210 530 L-10 530Z" fill="{ORG}" fill-opacity="0.85"/>'
              + g("sun", f'<circle cx="110" cy="420" r="40" fill="{SAND}"/>'))
    else:
        o += (f'<rect x="-10" y="230" width="220" height="300" rx="10" fill="{SEA2}"/>'
              + g("stars", "".join(f'<circle cx="{r.uniform(5, 200):.0f}" cy="{r.uniform(250, 510):.0f}" r="{r.uniform(1.5, 3):.1f}" fill="{W}"/>' for _ in range(14)))
              + f'<circle cx="150" cy="300" r="30" fill="{SAND}"/><circle cx="164" cy="290" r="26" fill="{SEA2}"/>')
    o += (f'<path d="M100 230 L100 530 M-10 380 L210 380" stroke="{BROWN}" stroke-width="10"/><rect x="-10" y="230" width="220" height="300" rx="10" fill="none" stroke="{BROWN}" stroke-width="14"/>'
          f'<path d="M210 210 C230 320 220 460 240 560 L270 560 C250 440 262 320 246 210Z" fill="{BROWN_D}" fill-opacity="0.7"/>')
    o += ke_sach(400, 560, (330,), r, (SAND2, BROWN_D, GR3, SAND))
    # giường bên trái dưới, tủ đầu giường giữa
    o += (f'<path d="M-20 700 L190 690 L200 960 L-20 960Z" fill="{SL2 if dawn else SEA}"/><path d="M-20 700 C40 660 150 660 190 690" fill="{W}" fill-opacity="0.85"/>'
          f'<rect x="200" y="640" width="250" height="320" fill="url(#{p}wood)"/><rect x="190" y="628" width="270" height="22" rx="6" fill="{BROWN_D}"/>'
          f'<rect x="230" y="730" width="190" height="80" rx="8" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="4"/><circle cx="325" cy="770" r="8" fill="{SAND2}"/>'
          f'<rect x="460" y="700" width="100" height="260" fill="{SAND2 if dawn else GR3}" fill-opacity="0.8"/>')
    # đồng hồ để bàn bên trái tủ
    o += (f'<circle cx="236" cy="590" r="34" fill="{SAND}" stroke="{BROWN_D}" stroke-width="6"/>'
          f'<path d="M236 590 L236 570 M236 590 L{252 if dawn else 222} {598 if dawn else 600}" stroke="{GR3}" stroke-width="5"{RC}/>')
    # điện thoại dựng trên đế, màn hình có vạch pin
    o += f'<rect x="270" y="610" width="110" height="22" rx="6" fill="{GR3}"/>'
    o += dien_thoai(p, 280, 380, 90, 236, GR3 if dawn else f"url(#{p}screen)")
    o += pin_ngang(292, 482, 58, 30, 1.0 if dawn else 0.8, G1, W)
    if not dawn:
        o += f'<path d="M292 470 L292 520" stroke="{YB}" stroke-width="0"/><rect x="333" y="476" width="5" height="42" rx="2" fill="{YB}"/>'
        o += f'<path d="M312 430 a16 16 0 1 0 18 22 a12 12 0 1 1 -18 -22Z" fill="{SAND}"/>'
    else:
        o += f'<circle cx="325" cy="440" r="18" fill="{G1}"/><path d="M316 440 L323 448 L336 432" stroke="{W}" stroke-width="5" fill="none"{RC}/>'
    glow = f'<rect x="286" y="386" width="78" height="224" rx="12" fill="{SEA if not dawn else W}" fill-opacity="0.25"/>'
    return o, glow


def c_dem_sac(p="ds"):
    o, glow = phong_ngu(p, False)
    return svg(defs(p), o, g("glow", glow))


def c_sang_sac(p="ss"):
    o, glow = phong_ngu(p, True)
    return svg(defs(p), o, g("glow", glow))


# ---------- 12. Hao mòn: lịch lật trang trên tường, hai kệ pin theo năm ----------
def pin_dung(x, y, h, frac, col, w=None):
    w = w or h * 0.5
    return (f'<rect x="{x - w / 2:.0f}" y="{y - h:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{w * 0.18:.0f}" fill="{NAVY}" fill-opacity="0.5" stroke="{W}" stroke-width="5"/>'
            f'<rect x="{x - w * 0.22:.0f}" y="{y - h - 10:.0f}" width="{w * 0.44:.0f}" height="12" rx="3" fill="{W}"/>'
            f'<rect x="{x - w / 2 + 7:.0f}" y="{y - 7 - (h - 14) * frac:.0f}" width="{w - 14:.0f}" height="{(h - 14) * frac:.0f}" rx="5" fill="{col}"/>')


def c_hao_mon(p="hm"):
    r = random.Random(9)
    wall = f'<rect width="540" height="960" fill="url(#{p}lab)"/>'
    wall += "".join(f'<rect x="{x}" y="{y}" width="60" height="26" rx="3" fill="{SEA}" fill-opacity="0.18"/>' for y in range(40, 560, 34) for x in range(((y // 34) % 2) * 32 - 20, 560, 66))
    cal = (f'<rect x="180" y="250" width="180" height="200" rx="14" fill="{W}"/><rect x="180" y="250" width="180" height="56" rx="14" fill="{ORG}"/>'
           f'<rect x="180" y="290" width="180" height="16" fill="{ORG}"/><circle cx="220" cy="250" r="9" fill="{GR1}"/><circle cx="320" cy="250" r="9" fill="{GR1}"/>'
           + "".join(f'<rect x="{196 + c * 30}" y="{322 + rr * 30}" width="20" height="18" rx="3" fill="{GR1}"/>' for rr in range(4) for c in range(5)))
    page = f'<path d="M180 306 L360 306 L360 380 Q270 420 180 380Z" fill="{SAND}" fill-opacity="0.9"/>'
    shelf1 = f'<rect x="0" y="600" width="540" height="18" fill="{BROWN}"/><rect x="0" y="618" width="540" height="8" fill="{BROWN_D}"/>'
    top = "".join(pin_dung(70 + k * 96, 598, 120 - k * 14, 1.0 - k * 0.12, ORG) for k in range(5))
    shelf2 = ban_go(p, 790)
    bot = "".join(pin_dung(70 + k * 96, 780, 120, 0.8, G1) for k in range(5))
    mark = f'<rect x="10" y="462" width="520" height="146" rx="16" fill="{SAND}" fill-opacity="0.12"/>'
    return svg(defs(p), wall, cal, g("page", page), g("mark", mark), shelf1, g("fade", top), bot, shelf2)


# ---------- 13. Teaser: phố đêm, nhiều ảnh tối chồng lệch gộp thành một ảnh sáng ----------
def anh(x, y, w, h, rot, bright, op=1.0):
    sky = SL2 if bright else SL3
    o = (f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})" opacity="{op}">'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{W}"/>'
         f'<rect x="{x + 10}" y="{y + 10}" width="{w - 20}" height="{h - 20}" rx="6" fill="{sky if bright else NAVY}"/>')
    for k in range(4):
        bx = x + 18 + k * (w - 36) / 4
        bh = (h - 40) * (0.4 + 0.15 * (k % 3))
        o += f'<rect x="{bx:.0f}" y="{y + h - 10 - bh:.0f}" width="{(w - 36) / 4 - 6:.0f}" height="{bh:.0f}" fill="{GR3 if not bright else SEA2}"/>'
        if bright:
            o += "".join(f'<rect x="{bx + 6:.0f}" y="{y + h - bh + yy:.0f}" width="8" height="10" fill="{SAND}"/>' for yy in range(4, int(bh) - 20, 20))
    if bright:
        o += f'<circle cx="{x + w - 40}" cy="{y + 40}" r="16" fill="{SAND}"/>'
    return o + "</g>"


def c_anh_dem(p="ad"):
    r = random.Random(10)
    sky = f'<rect width="540" height="960" fill="url(#{p}room)"/>'
    city = ""
    lights = ""
    x = -20
    while x < 560:
        w, h = r.choice((60, 80, 100)), r.choice((260, 340, 420))
        city += f'<rect x="{x}" y="{800 - h}" width="{w}" height="{h}" fill="{SEA2 if r.random() < 0.5 else NAVY}"/>'
        for yy in range(800 - h + 16, 780, 30):
            for xx in range(x + 10, x + w - 12, 22):
                if r.random() < 0.45:
                    lights += f'<rect x="{xx}" y="{yy}" width="10" height="14" fill="{SAND}"/>'
        x += w + 4
    road = f'<rect x="0" y="800" width="540" height="160" fill="{GR3}"/>' + "".join(f'<rect x="{x}" y="880" width="50" height="10" rx="4" fill="{W}" fill-opacity="0.7"/>' for x in range(10, 540, 100))
    cars = f'<circle cx="80" cy="840" r="10" fill="{SAND}"/><circle cx="120" cy="840" r="10" fill="{SAND}"/><circle cx="420" cy="850" r="8" fill="{ORG}"/><circle cx="460" cy="850" r="8" fill="{ORG}"/>'
    stack = "".join(anh(150 + dx, 330 + dy, 230, 300, rot, False, 0.75) for dx, dy, rot in ((-60, -30, -14), (50, -40, 12), (-40, 60, 8), (60, 50, -10)))
    final = anh(140, 340, 260, 330, 0, True)
    return svg(defs(p), sky, city, g("lights", lights), road, cars, g("stack", stack), g("final", final))


# ---------- 14. Màn kết: góc học tập của Khỉ ----------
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


S = {"A-SAC-PIN": c_sac_pin(), "A-THO-OC": c_tho_oc(), "A-PIN-MO": c_pin_mo(), "A-LOP-TRONG": c_lop_trong(), "A-XE-BUYT": c_xe_buyt(),
     "A-BIEU-DO-1": c_bieu_do("b1", 1), "A-BIEU-DO-2": c_bieu_do("b2", 2), "A-BIEU-DO-3": c_bieu_do("b3", 3), "A-PIN-NONG": c_pin_nong(),
     "A-DEM-SAC": c_dem_sac(), "A-SANG-SAC": c_sang_sac(), "A-HAO-MON": c_hao_mon(), "A-ANH-DEM": c_anh_dem(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_A = lambda l, sp, per, r=9, col=ORG: {"layer": l, "recipe": "along", "path": "flow", "spacing": sp, "period_s": per, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": col}
MOTION = {
    "A-SAC-PIN": [_T("bolt", 0.25, 0.8), _P("glow", 0.2, 1.4)],
    "A-THO-OC": [_B("rabbit", 18, 10, 0.45), _B("snail", 0, 6, 2.4), _B("clouds", 0, 14, 4.0)],
    "A-PIN-MO": [_A("ions", 70, 0.9, 12)],
    "A-LOP-TRONG": [_A("ions", 60, 0.6, 11)],
    "A-XE-BUYT": [_B("bus", 4, 0, 0.5), _B("riders", 3, 0, 0.35)],
    "A-BIEU-DO-1": [_P("hl", 0.3, 1.0), _A("run", 90, 1.0, 12, W)],
    "A-BIEU-DO-2": [_P("hl", 0.3, 1.0), _A("run", 80, 1.4, 12, W), _T("stream", 0.3, 0.6)],
    "A-BIEU-DO-3": [_P("tick", 0.4, 0.8)],
    "A-PIN-NONG": [_P("heat", 0.35, 0.9), _B("arrows", 0, 12, 0.6), _B("haze", 10, 0, 1.0), _P("tri", 0.4, 0.7)],
    "A-DEM-SAC": [_T("stars", 0.3, 1.6), _P("glow", 0.2, 1.6)],
    "A-SANG-SAC": [_B("sun", 8, 0, 2.0), _P("glow", 0.2, 1.2)],
    "A-HAO-MON": [_P("page", 0.2, 0.8), _P("fade", 0.45, 1.6), _P("mark", 0.2, 1.0)],
    "A-ANH-DEM": [_T("lights", 0.4, 1.2), _B("stack", 10, 10, 1.4), _P("final", 0.75, 1.2)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
