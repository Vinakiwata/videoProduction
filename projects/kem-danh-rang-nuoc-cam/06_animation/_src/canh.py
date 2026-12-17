"""Cảnh (kind=scene) cho 'Đánh răng xong uống nước cam thấy đắng'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Cách dẫn hình tập này: bồn rửa mặt buổi sáng (gạch men xanh, gương, kệ) cho đồ thật; bề mặt lưỡi phóng to với nụ vị giác như củ hành;
cân hai đĩa ngọt và đắng. Tế bào vị ngọt màu cam, vị đắng màu xanh lá."""
import math
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
G1, G2, G3, G4 = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A"
BLUE, SEA, SEA2 = "#3FA7E0", "#1F7FC4", "#145A9E"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
SL2 = "#8AA6CF"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    body = "\n".join(parts)
    used = set(_re.findall(r'url\(#([^)]+)\)', body))
    body = _re.sub(r'<(linear|radial)Gradient id="([^"]+)".*?</\1Gradient>', lambda m: m.group(0) if m.group(2) in used else "", body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + body + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}tile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SL2}"/><stop offset="1" stop-color="{BLUE}"/></linearGradient>'
            f'<linearGradient id="{p}oj" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="0.3" stop-color="{ORG}"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
            f'<radialGradient id="{p}foam" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="{W}"/><stop offset="1" stop-color="{SL2}"/></radialGradient>'
            f'<linearGradient id="{p}tongue" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{ORG}"/><stop offset="1" stop-color="{RED}"/></linearGradient>'
            f'<linearGradient id="{p}dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SEA2}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
            f'<radialGradient id="{p}grape" cx="0.5" cy="0.5" r="0.6"><stop offset="0" stop-color="{SAND}"/><stop offset="0.8" stop-color="{ORG}"/><stop offset="1" stop-color="{RED}"/></radialGradient>'
            '</defs>')


def bon(p, counter=700):
    """Bồn rửa mặt: tường gạch men xanh nhạt, gương bo tròn, mặt kệ đá trắng xám."""
    o = f'<rect width="540" height="960" fill="url(#{p}tile)"/>'
    o += "".join(f'<path d="M0 {y} L540 {y}" stroke="{W}" stroke-opacity="0.35" stroke-width="3"/>' for y in range(60, counter, 60))
    o += "".join(f'<path d="M{x} 0 L{x} {counter}" stroke="{W}" stroke-opacity="0.35" stroke-width="3"/>' for x in range(60, 540, 60))
    o += f'<rect x="300" y="290" width="200" height="200" rx="30" fill="{SL2}" stroke="{W}" stroke-width="12"/><path d="M340 320 L400 380" stroke="{W}" stroke-opacity="0.7" stroke-width="10"{RC}/>'
    o += f'<rect x="0" y="{counter}" width="540" height="{960 - counter}" fill="{GR1}"/><path d="M0 {counter} L540 {counter}" stroke="{W}" stroke-width="10"/>'
    return o


def toi(p):
    return f'<rect width="540" height="960" fill="url(#{p}dark)"/>' + "".join(f'<circle cx="{(k * 97) % 520 + 10}" cy="{(k * 173) % 900 + 30}" r="3" fill="{SL2}" fill-opacity="0.4"/>' for k in range(14))


def bot(p, x, y, r):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}foam)"/><circle cx="{x - r * 0.35:.0f}" cy="{y - r * 0.35:.0f}" r="{r * 0.2:.1f}" fill="{W}"/>'


def coc_cam(p, x, y, s=1.0, mat=None):
    """Cốc thuỷ tinh nước cam có lát cam cài miệng; mat='vui'/'nhan' vẽ mặt nhỏ trên cốc."""
    o = (f'<path d="M-70 -110 L70 -110 L56 110 C55 124 -55 124 -56 110Z" fill="{W}" fill-opacity="0.5"/>'
         f'<path d="M-66 -70 L66 -70 L56 110 C55 124 -55 124 -56 110Z" fill="url(#{p}oj)"/>'
         f'<path d="M-44 -50 L-38 90" stroke="{W}" stroke-opacity="0.5" stroke-width="10"{RC}/>'
         f'<g transform="translate(50 -110)"><circle r="38" fill="{ORG}"/><circle r="30" fill="{SAND}"/>'
         + "".join(f'<path d="M0 0 L{30 * math.cos(k * math.pi / 4):.0f} {30 * math.sin(k * math.pi / 4):.0f}" stroke="{ORG}" stroke-width="3"/>' for k in range(8)) + '</g>')
    if mat == "vui":
        o += f'<circle cx="-20" cy="0" r="7" fill="{NAVY}"/><circle cx="20" cy="0" r="7" fill="{NAVY}"/><path d="M-24 30 C-10 46 10 46 24 30" stroke="{NAVY}" stroke-width="7" fill="none"{RC}/>'
    elif mat == "nhan":
        o += f'<path d="M-30 -8 L-10 4 M30 -8 L10 4" stroke="{NAVY}" stroke-width="7"{RC}/><path d="M-24 44 C-10 30 10 30 24 44" stroke="{NAVY}" stroke-width="7" fill="none"{RC}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def ban_chai(p, x, y, s=1.0, rot=-12, foam=True):
    o = (f'<rect x="-170" y="-14" width="260" height="28" rx="14" fill="{BLUE}"/><rect x="-170" y="-14" width="80" height="28" rx="14" fill="{SEA}"/>'
         f'<rect x="80" y="-30" width="100" height="22" rx="6" fill="{W}"/>'
         + "".join(f'<rect x="{84 + k * 12}" y="-54" width="8" height="26" rx="3" fill="{SL2 if k % 2 else W}"/>' for k in range(8)))
    if foam:
        o += "".join(bot(p, 100 + k * 22, -64 - (k % 2) * 10, 14 + (k % 3) * 3) for k in range(5))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def luoi(p, x, y, s=1.0):
    """Cái lưỡi nhìn từ trên: hình chữ U thuôn đỏ cam, rãnh giữa, các gai nhỏ."""
    o = (f'<path d="M-130 -160 C-140 40 -100 170 0 180 C100 170 140 40 130 -160Z" fill="url(#{p}tongue)"/>'
         f'<path d="M0 -150 L0 120" stroke="{RED_D}" stroke-width="8" stroke-opacity="0.5"{RC}/>'
         + "".join(f'<circle cx="{(-90 + (k * 37) % 180)}" cy="{-130 + (k * 53) % 280}" r="5" fill="{SAND}" fill-opacity="0.6"/>' for k in range(26)))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def num(x, y, val, col, s=1.0):
    """Núm vặn tròn: vòng ngoài xám, kim chỉ theo val 0..1."""
    a = math.radians(-220 + 260 * val)
    return (f'<g transform="translate({x} {y}) scale({s})"><circle r="56" fill="{GR3}"/><circle r="44" fill="{col}"/>'
            + "".join(f'<path d="M{50 * math.cos(math.radians(-220 + k * 26)):.0f} {50 * math.sin(math.radians(-220 + k * 26)):.0f} L{60 * math.cos(math.radians(-220 + k * 26)):.0f} {60 * math.sin(math.radians(-220 + k * 26)):.0f}" stroke="{W}" stroke-width="4"/>' for k in range(11))
            + f'<path d="M0 0 L{36 * math.cos(a):.0f} {36 * math.sin(a):.0f}" stroke="{W}" stroke-width="10"{RC}/></g>')


def nu(p, x, y, s=1.0, cells=(ORG, G2, BLUE, SAND2, ORG, G2)):
    """Nụ vị giác như củ hành: vỏ ngoài hồng cam, bên trong các tế bào dài màu khác nhau, lỗ vị ở đỉnh."""
    o = f'<path d="M-70 60 C-90 -20 -40 -90 0 -100 C40 -90 90 -20 70 60 C40 90 -40 90 -70 60Z" fill="{RED}" fill-opacity="0.85"/>'
    for k, c in enumerate(cells):
        xx = -44 + k * 18
        o += f'<path d="M{xx} 60 C{xx - 4} 10 {xx + 8} -50 {k * 3 - 8} -86" stroke="{c}" stroke-width="14" fill="none"{RC}/>'
    o += f'<ellipse cx="0" cy="-96" rx="14" ry="6" fill="{NAVY}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def te_bao(x, y, col, s=1.0, fade=False, film=False):
    o = f'<rect x="-50" y="-110" width="100" height="220" rx="50" fill="{col}" fill-opacity="{0.4 if fade else 1}"/><circle cx="0" cy="20" r="22" fill="{W}" fill-opacity="0.5"/>'
    o += "".join(f'<path d="M{-30 + k * 20} -110 l0 -26" stroke="{col}" stroke-width="7" stroke-opacity="{0.4 if fade else 1}"{RC}/>' for k in range(4))
    if film:
        o += f'<path d="M-70 -120 C-30 -150 30 -150 70 -120" stroke="{SAND}" stroke-width="22" fill="none"{RC}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def can(x, y, tilt, left, right, s=1.0):
    """Cân hai đĩa: trụ xám, đòn nghiêng theo tilt (độ, dương là trái thấp), khối trên hai đĩa."""
    t = math.radians(tilt)
    lx, ly = -170 * math.cos(t), 170 * math.sin(t)
    rx, ry = 170 * math.cos(t), -170 * math.sin(t)
    o = (f'<path d="M0 -120 L0 200" stroke="{GR2}" stroke-width="18"/><path d="M-80 210 L80 210" stroke="{GR3}" stroke-width="22"{RC}/>'
         f'<path d="M{lx:.0f} {ly - 120:.0f} L{rx:.0f} {ry - 120:.0f}" stroke="{GR3}" stroke-width="14"{RC}/><circle cx="0" cy="-120" r="14" fill="{GR3}"/>')
    for (px, py), blk in (((lx, ly - 120), left), ((rx, ry - 120), right)):
        o += f'<path d="M{px:.0f} {py:.0f} L{px - 50:.0f} {py + 110:.0f} M{px:.0f} {py:.0f} L{px + 50:.0f} {py + 110:.0f}" stroke="{GR1}" stroke-width="4"/>'
        o += f'<path d="M{px - 80:.0f} {py + 110:.0f} L{px + 80:.0f} {py + 110:.0f} C{px + 70:.0f} {py + 140:.0f} {px - 70:.0f} {py + 140:.0f} {px - 80:.0f} {py + 110:.0f}Z" fill="{GR1}"/>'
        o += blk.replace("PX", f"{px:.0f}").replace("PY", f"{py + 110:.0f}")
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def khoi(col, h=90):
    return f'<rect x="PX" y="PY" width="1" height="1" fill="none"/><g transform="translate(PX PY)"><rect x="-50" y="-{h}" width="100" height="{h}" rx="16" fill="{col}"/></g>'


def nao(x, y, s=1.0):
    o = (f'<path d="M-130 20 C-150 -70 -70 -130 0 -110 C70 -130 150 -70 130 20 C140 80 70 120 0 100 C-70 120 -140 80 -130 20Z" fill="{SAND}"/>'
         f'<path d="M0 -108 L0 98 M-80 -50 C-50 -30 -70 0 -30 10 M80 -50 C50 -30 70 0 30 10 M-90 40 C-60 30 -40 60 -10 50 M90 40 C60 30 40 60 10 50" stroke="{SAND2}" stroke-width="8" fill="none"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def chai_doc(x, y, s=1.0):
    o = (f'<rect x="-40" y="-60" width="80" height="120" rx="18" fill="{G3}"/><rect x="-18" y="-100" width="36" height="44" rx="6" fill="{GR2}"/>'
         f'<circle cx="0" cy="-4" r="22" fill="{W}"/><rect x="-12" y="12" width="24" height="12" rx="3" fill="{W}"/><circle cx="-8" cy="-6" r="6" fill="{G3}"/><circle cx="8" cy="-6" r="6" fill="{G3}"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def duong(x, y, s=1.0):
    o = f'<rect x="-40" y="-40" width="80" height="80" rx="10" fill="{W}"/><path d="M-40 -40 L-20 -56 L56 -56 L40 -40Z" fill="{SL2}"/><path d="M40 -40 L56 -56 L56 24 L40 40Z" fill="{GR1}"/>'
    o += "".join(f'<path d="M{70 + k * 10} {-60 + k * 24} l30 -10" stroke="{ORG}" stroke-width="7"{RC}/>' for k in range(3))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def mat_lon(x, y, s=1.0):
    o = (f'<circle r="110" fill="{SAND}"/><path d="M-60 -40 L-20 -20 M60 -40 L20 -20" stroke="{NAVY}" stroke-width="12"{RC}/>'
         f'<circle cx="-40" cy="0" r="10" fill="{NAVY}"/><circle cx="40" cy="0" r="10" fill="{NAVY}"/>'
         f'<path d="M-50 60 C-20 30 20 30 50 60" stroke="{RED_D}" stroke-width="12" fill="none"{RC}/><path d="M-30 64 C-10 80 10 80 30 64" fill="{G2}"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def dong_ho(x, y, s=1.0):
    o = f'<circle r="90" fill="{W}"/><circle r="90" fill="none" stroke="{GR3}" stroke-width="12"/>'
    o += "".join(f'<path d="M{78 * math.cos(k * math.pi / 6):.0f} {78 * math.sin(k * math.pi / 6):.0f} L{66 * math.cos(k * math.pi / 6):.0f} {66 * math.sin(k * math.pi / 6):.0f}" stroke="{GR3}" stroke-width="5"/>' for k in range(12))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def kim(x, y, s=1.0, ln=60, ang=-90):
    a = math.radians(ang)
    return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L{ln * math.cos(a):.0f} {ln * math.sin(a):.0f}" stroke="{NAVY}" stroke-width="9"{RC}/><circle r="10" fill="{RED}"/></g>'


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    return svg(defs(p), bon(p), g("brush", ban_chai(p, 200, 650, 1.0)), g("glass", coc_cam(p, 400, 580, 1.0, "nhan")),
               g("foam", "".join(bot(p, 80 + k * 40, 520 - (k * 53) % 120, 10 + k % 3 * 4) for k in range(6))))


def c_bot(p="bt"):
    big = "".join(bot(p, 270 + 140 * math.cos(k * 1.3), 560 + 120 * math.sin(k * 1.7), 40 + (k * 13) % 40) for k in range(11))
    small = "".join(bot(p, (k * 89) % 460 + 40, 360 + (k * 67) % 420, 8 + k % 3 * 3) for k in range(14))
    return svg(defs(p), bon(p), g("foam", big), g("small", small))


def c_hoi(p="ho"):
    return svg(defs(p), toi(p), g("tongue", luoi(p, 300, 620, 0.9)), g("foam", "".join(bot(p, 300 + 60 * math.cos(k), 520 + 40 * math.sin(k * 2), 24) for k in range(5))), g("q", hoi(110, 400, 0.9)))


def c_num(p="nm"):
    return svg(defs(p), toi(p), g("tongue", luoi(p, 270, 690, 0.8)), g("sweet", num(150, 420, 0.15, ORG, 1.1)), g("bitter", num(390, 420, 0.95, G2, 1.1)))


def c_nu(p="nu"):
    surf = f'<path d="M0 760 C120 720 420 720 540 760 L540 960 L0 960Z" fill="url(#{p}tongue)"/>'
    buds = nu(p, 270, 600, 1.6) + nu(p, 90, 690, 0.8) + nu(p, 450, 690, 0.8)
    return svg(defs(p), toi(p), surf, g("buds", buds), g("dots", "".join(f'<circle cx="{(k * 71) % 500 + 20}" cy="{(k * 37) % 200 + 330}" r="6" fill="{W}" fill-opacity="0.5"/>' for k in range(8))))


def c_ngot(p="ng"):
    return svg(defs(p), toi(p), g("cell", te_bao(270, 620, ORG, 1.6, fade=True)), g("foam", "".join(bot(p, 200 + k * 34, 420 + (k % 2) * 20, 22) for k in range(5))))


def c_dem(p="de"):
    return svg(defs(p), toi(p), g("cell", te_bao(270, 640, G2, 1.6)), g("film", f'<g transform="translate(270 640) scale(1.6)"><path d="M-70 -120 C-30 -150 30 -150 70 -120" stroke="{SAND}" stroke-width="22" fill="none"{RC}/></g>'),
               g("foam", "".join(bot(p, 140 + k * 60, 380 - (k % 2) * 20, 24) for k in range(5))))


def c_dang(p="da"):
    glow = f'<circle cx="270" cy="620" r="230" fill="{G1}" fill-opacity="0.3"/>'
    drop = f'<path d="M270 300 C240 350 240 380 270 392 C300 380 300 350 270 300Z" fill="{ORG}"/>'
    return svg(defs(p), toi(p), g("glow", glow), g("cell", te_bao(270, 640, G2, 1.6)), g("drop", drop))


def c_nhan(p="nh"):
    return svg(defs(p), bon(p), g("face", mat_lon(270, 560, 1.4)), g("q", hoi(450, 380, 0.7)))


def c_nao(p="na"):
    return svg(defs(p), toi(p), g("brain", nao(270, 450, 1.3)), g("sugar", duong(110, 700, 1.0)), g("poison", chai_doc(420, 700, 1.1)))


def c_canngot(p="cn"):
    return svg(defs(p), toi(p), g("scale", can(270, 560, 14, khoi(ORG, 120), khoi(G2, 60), 1.0)))


def c_canlat(p="cl"):
    return svg(defs(p), toi(p), g("scale", can(270, 560, -14, khoi(ORG, 60), khoi(G2, 120), 1.0)))


def c_coctn(p="ct"):
    beaker = (f'<path d="M180 400 L360 400 L360 420 L340 420 L340 720 C340 740 200 740 200 720 L200 420 L180 420Z" fill="{W}" fill-opacity="0.45"/>'
              f'<path d="M204 520 L336 520 L336 720 C336 736 204 736 204 720Z" fill="{SL2}"/>')
    foam = "".join(bot(p, 220 + k * 24, 510 - (k % 2) * 12, 14) for k in range(6))
    return svg(defs(p), toi(p), beaker, g("foam", foam), g("clock", dong_ho(420, 330, 0.7)), g("hand", kim(420, 330, 0.7, 60, -90)))


def c_haicoc(p="hc"):
    cupA = f'<path d="M60 500 L200 500 L190 720 C188 736 72 736 70 720Z" fill="{W}" fill-opacity="0.55"/><path d="M66 560 L194 560 L190 720 C188 736 72 736 70 720Z" fill="{SL2}"/>' + duong(130, 450, 0.6)
    cupB = f'<path d="M300 500 L440 500 L430 720 C428 736 312 736 310 720Z" fill="{W}" fill-opacity="0.55"/><path d="M306 560 L434 560 L430 720 C428 736 312 736 310 720Z" fill="url(#{p}oj)"/><circle cx="370" cy="450" r="34" fill="{G2}"/>'
    arrows = (f'<path d="M230 540 L230 640 M210 620 L230 644 L250 620" stroke="{W}" stroke-width="10" fill="none"{RC}/>'
              f'<path d="M470 640 L470 540 M450 560 L470 536 L490 560" stroke="{G1}" stroke-width="10" fill="none"{RC}/>')
    return svg(defs(p), toi(p), g("cups", cupA, cupB), g("arrows", arrows))


def c_buoi(p="bu"):
    half = f'<circle cx="170" cy="620" r="120" fill="{SAND2}"/><circle cx="170" cy="620" r="104" fill="url(#{p}grape)"/>' + "".join(f'<path d="M170 620 L{170 + 100 * math.cos(k * math.pi / 6):.0f} {620 + 100 * math.sin(k * math.pi / 6):.0f}" stroke="{SAND}" stroke-width="5"/>' for k in range(12))
    sand = (f'<path d="M370 420 L470 420 L420 500 L470 580 L370 580 L420 500Z" fill="{W}" fill-opacity="0.5" stroke="{BROWN}" stroke-width="8"/>'
            f'<path d="M386 560 L454 560 L420 520Z" fill="{SAND2}"/>')
    return svg(defs(p), bon(p), g("grapefruit", half), g("glass", coc_cam(p, 420, 760, 0.7)), g("timer", sand))


def c_dongho(p="dh"):
    return svg(defs(p), bon(p), g("clock", dong_ho(160, 360, 1.0)), g("hand", kim(160, 360, 1.0, 70, -90)), g("glass", coc_cam(p, 360, 590, 0.8)), g("brush", ban_chai(p, 220, 720, 0.7, -8, foam=False)))


def c_rang(p="rg"):
    tooth = (f'<path d="M180 400 C140 400 130 470 150 540 C170 620 180 720 210 740 C240 740 240 620 270 620 C300 620 300 740 330 740 C360 720 370 620 390 540 C410 470 400 400 360 400 C330 400 300 420 270 420 C240 420 210 400 180 400Z" fill="{W}"/>'
             f'<path d="M190 430 C230 440 300 440 350 430" stroke="{SL2}" stroke-width="10" fill="none"{RC}/>')
    shield = f'<path d="M420 360 L500 390 L500 460 C500 520 460 550 420 570 C380 550 340 520 340 460 L340 390Z" fill="{G2}"/><path d="M390 460 L415 490 L460 430" stroke="{W}" stroke-width="12" fill="none"{RC}/>'
    return svg(defs(p), toi(p), g("tooth", tooth), g("shield", shield))


def c_tuyp(p="ty"):
    tube = (f'<path d="M90 560 L400 520 L420 620 L110 660Z" fill="{W}"/><path d="M400 520 L440 520 L450 620 L420 620Z" fill="{GR1}"/>'
            f'<rect x="440" y="540" width="40" height="60" rx="8" fill="{BLUE}"/><path d="M90 560 L80 580 L110 660 L100 640" stroke="{GR1}" stroke-width="8" fill="none"/>'
            f'<path d="M140 590 L360 560" stroke="{SL2}" stroke-width="16"{RC}/>')
    no = "".join(bot(p, 230 + k * 40, 420, 22) for k in range(3)) + f'<path d="M190 380 L330 460 M330 380 L190 460" stroke="{RED}" stroke-width="12"{RC}/>'
    return svg(defs(p), bon(p), g("tube", tube), g("nofoam", no))


def c_ngat(p="nt"):
    spark = "".join(f'<path d="M{x} {y - 14} L{x} {y + 14} M{x - 14} {y} L{x + 14} {y}" stroke="{W}" stroke-width="6"{RC}/>' for x, y in ((330, 470), (430, 520), (360, 560)))
    return svg(defs(p), bon(p), g("glass", coc_cam(p, 380, 580, 1.0)), g("spark", spark))


def c_bacha(p="bh"):
    candy = "".join(f'<g transform="translate({x} {y})"><circle r="56" fill="{W}"/><circle r="56" fill="none" stroke="{G2}" stroke-width="10"/>'
                    + "".join(f'<path d="M0 0 L{48 * math.cos(k * math.pi / 3 + 0.3):.0f} {48 * math.sin(k * math.pi / 3 + 0.3):.0f}" stroke="{G1}" stroke-width="12"/>' for k in range(6)) + '</g>' for x, y in ((180, 640), (330, 680)))
    flake = "".join(f'<path d="M400 420 L{400 + 70 * math.cos(k * math.pi / 3):.0f} {420 + 70 * math.sin(k * math.pi / 3):.0f}" stroke="{W}" stroke-width="10"{RC}/>' for k in range(6))
    return svg(defs(p), toi(p), g("candy", candy), g("flake", flake), g("q", hoi(130, 420, 0.8, W)))


S = {"A-MO": c_mo(), "A-BOT": c_bot(), "A-HOI": c_hoi(), "A-NUM": c_num(), "A-NU": c_nu(), "A-TB-NGOT": c_ngot(), "A-LOP-DEM": c_dem(),
     "A-DANG": c_dang(), "A-NHAN": c_nhan(), "A-NAO": c_nao(), "A-CAN-DE": c_canngot(), "A-CAN-LAT": c_canlat(), "A-COC-TN": c_coctn(),
     "A-HAI-COC": c_haicoc(), "A-BUOI": c_buoi(), "A-DONG-HO": c_dongho(), "A-RANG": c_rang(), "A-TUYP": c_tuyp(), "A-NGAT": c_ngat(), "A-BAC-HA": c_bacha()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_R = lambda l, cx, cy, per: {"layer": l, "recipe": "rotate", "center": [cx, cy], "period_s": per}
MOTION = {
    "A-MO": [_B("foam", 24, 6, 1.0), _B("glass", 6, 0, 0.8), _B("brush", 4, 0, 1.4)],
    "A-BOT": [_B("foam", 12, 6, 1.4), _B("small", 26, 10, 1.0)],
    "A-HOI": [_B("q", 18, 0, 0.9), _B("foam", 10, 6, 1.0), _B("tongue", 3, 0, 1.6)],
    "A-NUM": [_B("sweet", 6, 0, 0.8), _B("bitter", 6, 0, 0.8), _B("tongue", 3, 0, 1.6)],
    "A-NU": [_P("buds", 0.6, 1.0), _T("dots", 0.3, 0.7)],
    "A-TB-NGOT": [_B("foam", 20, 10, 0.9), _P("cell", 0.3, 1.0)],
    "A-LOP-DEM": [_B("film", 30, 20, 1.0), _B("foam", 14, 10, 0.9), _B("cell", 3, 0, 1.6)],
    "A-DANG": [_P("glow", 0.2, 0.6), _B("drop", 40, 0, 0.9), _B("cell", 4, 0, 0.6)],
    "A-NHAN": [_B("face", 6, 4, 0.5), _B("q", 18, 0, 0.9)],
    "A-NAO": [_B("brain", 4, 0, 1.6), _B("sugar", 10, 0, 1.0), _B("poison", 8, 6, 0.8)],
    "A-CAN-DE": [_B("scale", 6, 0, 1.2)],
    "A-CAN-LAT": [_B("scale", 10, 0, 0.8)],
    "A-COC-TN": [_B("foam", 10, 0, 0.8), _R("hand", 420, 330, 2.0), _B("clock", 3, 0, 1.6)],
    "A-HAI-COC": [_P("arrows", 0.3, 0.8), _B("cups", 3, 0, 1.6)],
    "A-BUOI": [_B("grapefruit", 6, 0, 1.2), _P("timer", 0.5, 0.9), _B("glass", 4, 0, 1.4)],
    "A-DONG-HO": [_R("hand", 160, 360, 2.0), _B("glass", 4, 0, 1.4), _B("brush", 4, 0, 1.2)],
    "A-RANG": [_P("shield", 0.5, 0.8), _B("tooth", 4, 0, 1.6)],
    "A-TUYP": [_P("nofoam", 0.4, 0.8), _B("tube", 4, 0, 1.4)],
    "A-NGAT": [_T("spark", 0.2, 0.6), _B("glass", 3, 0, 1.6)],
    "A-BAC-HA": [_R("flake", 400, 420, 6.0), _B("candy", 6, 0, 1.2), _B("q", 16, 0, 0.9)],
}
