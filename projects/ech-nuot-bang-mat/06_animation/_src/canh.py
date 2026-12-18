"""Cảnh (kind=scene) cho 'Ếch nuốt mồi bằng chính đôi mắt'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Ếch vẽ như ếch đồng thật nhìn nghiêng: thân xanh lục có đốm sẫm, bụng kem, mắt lồi to trên đỉnh đầu (mống vàng, con ngươi ngang),
màng nhĩ tròn sau mắt, nếp da dọc lưng, chân sau gập có màng. Cách dẫn hình tập này: mặt cắt đầu ếch và phim X quang."""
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
    return (f'<defs><linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="1" stop-color="{SL2}"/></linearGradient>'
            f'<linearGradient id="{p}pond" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SEA}"/><stop offset="1" stop-color="{SEA2}"/></linearGradient>'
            f'<radialGradient id="{p}frog" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{G1}"/><stop offset="0.6" stop-color="{G2}"/><stop offset="1" stop-color="{G3}"/></radialGradient>'
            f'<radialGradient id="{p}belly" cx="0.5" cy="0.3" r="0.8"><stop offset="0" stop-color="{W}"/><stop offset="1" stop-color="{SAND}"/></radialGradient>'
            f'<radialGradient id="{p}eye" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{ORG}"/></radialGradient>'
            f'<linearGradient id="{p}dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SEA2}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
            f'<linearGradient id="{p}xray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GR3}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
            f'<linearGradient id="{p}grass" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{G2}"/><stop offset="1" stop-color="{G4}"/></linearGradient>'
            '</defs>')


def ao(p, bank=700):
    """Bờ ao: trời xanh, mặt ao, lá súng, bờ cỏ, vài cây cỏ lác."""
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect y="480" width="540" height="480" fill="url(#{p}pond)"/>'
    o += "".join(f'<path d="M{x} {y} q30 -8 60 0" stroke="{W}" stroke-opacity="0.35" stroke-width="5" fill="none"{RC}/>' for x, y in ((40, 530), (300, 560), (160, 600)))
    o += "".join(f'<path d="M{x} {y} a50 18 0 1 0 6 -18 L{x} {y}Z" fill="{G3}"/>' for x, y in ((420, 540), (90, 620)))
    o += f'<path d="M0 {bank} C140 {bank - 30} 400 {bank - 20} 540 {bank} L540 960 L0 960Z" fill="url(#{p}grass)"/>'
    o += "".join(f'<path d="M{x} {bank + 10} C{x - 10} {bank - 60} {x + 10} {bank - 110} {x} {bank - 160}" stroke="{G4}" stroke-width="8" fill="none"{RC}/>' for x in (20, 46, 500, 524))
    return o


def toi(p):
    return f'<rect width="540" height="960" fill="url(#{p}dark)"/>' + "".join(f'<circle cx="{(k * 97) % 520 + 10}" cy="{(k * 173) % 900 + 30}" r="3" fill="{SL2}" fill-opacity="0.4"/>' for k in range(14))


def de(x, y, s=1.0, rot=0):
    """Con dế nâu: thân dài, đầu tròn, râu dài, chân sau to có gai."""
    o = (f'<ellipse cx="0" cy="0" rx="40" ry="14" fill="{BROWN_D}"/><circle cx="-40" cy="-2" r="12" fill="{BROWN}"/>'
         f'<path d="M-48 -8 C-80 -40 -110 -40 -130 -30 M-46 -10 C-70 -50 -90 -60 -110 -56" stroke="{BROWN}" stroke-width="3" fill="none"{RC}/>'
         f'<path d="M10 6 L34 -18 L60 14" stroke="{BROWN}" stroke-width="7" fill="none"{RC}/><path d="M-14 10 L-24 30 M0 10 L4 30" stroke="{BROWN}" stroke-width="4"{RC}/>'
         f'<path d="M-20 -10 C0 -18 20 -16 40 -8" stroke="{SAND2}" stroke-opacity="0.5" stroke-width="4" fill="none"{RC}/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def mat_ech(p, x, y, r=34, drop=0.0, closed=False):
    """Mắt ếch lồi: mí xanh bao quanh, nhãn cầu vàng cam, con ngươi ngang đen; drop 0..1 tụt xuống, closed nhắm."""
    dy = r * 1.1 * drop
    lid = f'<path d="M{x - r - 6} {y + 6} C{x - r - 6} {y - r * 1.5} {x + r + 6} {y - r * 1.5} {x + r + 6} {y + 6}Z" fill="url(#{p}frog)"/>'
    if closed or drop > 0.85:
        ball = f'<path d="M{x - r} {y + dy:.0f} C{x - r / 2} {y + dy + 10:.0f} {x + r / 2} {y + dy + 10:.0f} {x + r} {y + dy:.0f}" stroke="{G4}" stroke-width="7" fill="none"{RC}/>'
    else:
        ball = (f'<circle cx="{x}" cy="{y - r * 0.4 + dy:.0f}" r="{r}" fill="url(#{p}eye)"/>'
                f'<ellipse cx="{x}" cy="{y - r * 0.4 + dy:.0f}" rx="{r * 0.55:.0f}" ry="{r * 0.28:.0f}" fill="{NAVY}"/>'
                f'<circle cx="{x - r * 0.35:.0f}" cy="{y - r * 0.75 + dy:.0f}" r="{r * 0.18:.0f}" fill="{W}"/>')
    clip = f'<path d="M{x - r - 8} {y + 8} C{x - r - 8} {y + r * 0.9} {x + r + 8} {y + r * 0.9} {x + r + 8} {y + 8}" stroke="{G2}" stroke-width="10" fill="none"/>'
    return lid + ball + clip


def ech(p, x, y, s=1.0, drop=0.0, mouth_prey=True, flip=False, open_mouth=False):
    """Ếch đồng nhìn nghiêng quay phải; lớp mắt tách riêng bằng frog_eye()."""
    body = (f'<path d="M-150 40 C-160 -30 -100 -90 -10 -96 C60 -100 120 -80 150 -40 C175 -10 170 20 150 36 C110 70 -120 80 -150 40Z" fill="url(#{p}frog)"/>'
            f'<path d="M-130 46 C-60 72 60 70 140 34" stroke="url(#{p}belly)" stroke-width="26" fill="none"{RC}/>'
            f'<path d="M-120 -40 C-60 -76 40 -86 110 -66" stroke="{G1}" stroke-width="8" fill="none"{RC}/>'
            + "".join(f'<ellipse cx="{-110 + k * 40}" cy="{-30 + (k % 2) * 22}" rx="12" ry="8" fill="{G4}" fill-opacity="0.55"/>' for k in range(6))
            + f'<circle cx="60" cy="-28" r="20" fill="{G3}"/><circle cx="60" cy="-28" r="13" fill="{G2}"/>')
    mouth = (f'<path d="M100 10 C130 14 160 8 172 -6" stroke="{G4}" stroke-width="6" fill="none"{RC}/>' if not open_mouth else
             f'<path d="M96 6 L176 -14 L170 34 Z" fill="{RED_D}"/>')
    legs = (f'<path d="M-120 30 C-190 40 -200 100 -150 110 L-60 112" stroke="{G3}" stroke-width="34" fill="none"{RC}/>'
            f'<path d="M-60 112 l40 -6 M-60 112 l38 8 M-60 112 l30 18" stroke="{G3}" stroke-width="8"{RC}/>'
            f'<path d="M90 40 L104 104 L140 110" stroke="{G3}" stroke-width="20" fill="none"{RC}/>'
            f'<path d="M140 110 l20 -6 M140 110 l22 6" stroke="{G3}" stroke-width="7"{RC}/>')
    prey = de(178, 2, 0.75, -10) if mouth_prey else ""
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{legs}{body}{mouth}{prey}</g>'


def ech_mat(p, x, y, s=1.0, drop=0.0, closed=False, flip=False):
    """Lớp mắt của ech() cùng toạ độ, để chuyển động riêng."""
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{mat_ech(p, 92, -84, 40, drop, closed)}</g>'


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def mui_ten(x1, y1, x2, y2, col=W, w=10):
    ang = math.atan2(y2 - y1, x2 - x1)
    a = (x2 - 22 * math.cos(ang - 0.5), y2 - 22 * math.sin(ang - 0.5))
    b = (x2 - 22 * math.cos(ang + 0.5), y2 - 22 * math.sin(ang + 0.5))
    return f'<path d="M{x1} {y1} L{x2} {y2} M{a[0]:.0f} {a[1]:.0f} L{x2} {y2} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'


def dau_cat(p, x, y, s=1.0, drop=0.0, prey=True, xray=False, muscle=False, membrane=False, part='all'):
    """Mặt cắt dọc đầu ếch quay phải: hộp sọ, hốc mắt, nhãn cầu trên lớp màng, khoang miệng đỏ, con dế trong miệng, họng ở bên trái."""
    skin = GR2 if xray else None
    head = (f'<path d="M-200 -20 C-200 -120 -60 -150 60 -130 C150 -116 230 -70 250 0 C240 40 180 60 100 70 L-200 80Z" fill="{GR3 if xray else "url(#" + p + "frog)"}" fill-opacity="{0.6 if xray else 1}"/>')
    cav = f'<path d="M-200 0 C-120 -10 40 -20 230 0 C180 40 60 50 -200 50Z" fill="{NAVY if xray else RED_D}"/>'
    bone = f'<path d="M-180 -40 C-80 -70 60 -80 200 -40" stroke="{W if xray else SAND}" stroke-width="10" fill="none" stroke-dasharray="60 26"{RC}/>'
    mem = f'<path d="M-30 -28 C10 -18 50 -18 90 -28" stroke="{SL2}" stroke-width="8" fill="none"{RC}/>' if membrane else ""
    ey = -70 + 60 * drop
    eye = (f'<circle cx="30" cy="{ey:.0f}" r="44" fill="{W if xray else "url(#" + p + "eye)"}" fill-opacity="{0.85 if xray else 1}"/>'
           + ("" if xray else f'<ellipse cx="30" cy="{ey:.0f}" rx="24" ry="12" fill="{NAVY}"/>'))
    mus = f'<path d="M-40 {ey - 30:.0f} C-60 {ey - 10:.0f} -60 {ey + 30:.0f} -30 {ey + 34:.0f}" stroke="{RED}" stroke-width="18" fill="none"{RC}/>' if muscle else ""
    pr = ""
    if prey:
        pr = de(60, 22, 0.8, 4) if not xray else f'<g opacity="0.75">{de(60, 22, 0.8, 4)}</g>'
    throat = mui_ten(-40, 30, -170, 30, W, 9)
    if part == 'eye':
        return f'<g transform="translate({x} {y}) scale({s})">{mus}{eye}</g>'
    if part == 'head':
        return f'<g transform="translate({x} {y}) scale({s})">{head}{cav}{pr}{bone}{mem}{throat}</g>'
    return f'<g transform="translate({x} {y}) scale({s})">{head}{cav}{pr}{bone}{mem}{mus}{eye}{throat}</g>'


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    return svg(defs(p), ao(p), g("frog", ech(p, 230, 640, 1.15)), g("eyes", ech_mat(p, 230, 640, 1.15, 0.6)))


def c_mattut(p="mt"):
    big = ech(p, 160, 640, 2.2, mouth_prey=False)
    eyes = ech_mat(p, 160, 640, 2.2, 0.3)
    return svg(defs(p), ao(p, 900), g("frog", big), g("eyes", eyes), g("arrow", mui_ten(470, 300, 470, 420, W, 12)))


def c_nham(p="nh"):
    return svg(defs(p), ao(p), g("frog", ech(p, 230, 640, 1.15, mouth_prey=False)), g("eyes", ech_mat(p, 230, 640, 1.15, 0, True)), g("q", hoi(420, 380, 0.9)))


def c_matcat(p="mc"):
    return svg(defs(p), toi(p), g("head", dau_cat(p, 250, 560, 1.0, part='head')), g("eye", dau_cat(p, 250, 560, 1.0, 0.55, part='eye')), g("arrow", mui_ten(150, 600, 60, 600, ORG, 10)))


def c_rang(p="rg"):
    """Miệng ếch há to nhìn nghiêng: hàng răng nhỏ li ti ở hàm trên, hàm dưới trơn, lưỡi hồng."""
    up = f'<path d="M60 560 C200 470 380 470 470 540 L470 560 Z" fill="url(#{p}frog)"/>'
    lo = f'<path d="M60 600 C200 700 380 700 470 620 L470 600 Z" fill="url(#{p}frog)"/>'
    cav = f'<path d="M80 565 C200 520 380 520 460 560 L460 610 C380 650 200 650 80 600Z" fill="{RED_D}"/>'
    teeth = "".join(f'<path d="M{110 + k * 26} {548 - (k * 9 if k < 6 else 54 - (k - 6) * 6)} l6 14 l6 -14Z" fill="{W}"/>' for k in range(13))
    tongue = f'<path d="M100 600 C200 640 300 630 360 600" stroke="{RED}" stroke-width="26" fill="none"{RC}/>'
    return svg(defs(p), ao(p), g("jaw", up, lo), cav, g("teeth", teeth), g("tongue", tongue))


def c_nuot(p="nc"):
    return svg(defs(p), ao(p), g("frog", ech(p, 200, 650, 1.2, mouth_prey=False, open_mouth=True)), g("eyes", ech_mat(p, 200, 650, 1.2, 0.3)), g("prey", de(430, 590, 1.0, 10)))


def c_luoi(p="lu"):
    excl = f'<rect x="420" y="300" width="22" height="90" rx="11" fill="{ORG}"/><circle cx="431" cy="420" r="13" fill="{ORG}"/>'
    return svg(defs(p), toi(p), g("head", dau_cat(p, 250, 580, 1.0, 0.0)), g("tongue", f'<path d="M-60 40 C0 20 40 20 80 30" transform="translate(250 580)" stroke="{RED}" stroke-width="22" fill="none"{RC}/>'), g("excl", excl))


def so(p, x, y, s=1.0):
    """Sọ ếch nhìn từ trên: viền xương kem hình bán nguyệt, hai hốc mắt to rỗng, vòm miệng có khoảng hở lớn."""
    o = (f'<path d="M-170 80 C-180 -60 -100 -160 0 -170 C100 -160 180 -60 170 80 Z" fill="{SAND}"/>'
         f'<ellipse cx="-70" cy="-30" rx="62" ry="80" fill="{NAVY}"/><ellipse cx="70" cy="-30" rx="62" ry="80" fill="{NAVY}"/>'
         f'<rect x="-14" y="-150" width="28" height="220" rx="14" fill="{SAND2}"/>'
         f'<path d="M-170 80 L170 80" stroke="{SAND2}" stroke-width="18"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_so(p="so"):
    ring = f'<ellipse cx="200" cy="510" rx="70" ry="88" fill="none" stroke="{ORG}" stroke-width="8" stroke-dasharray="16 12"/><ellipse cx="340" cy="510" rx="70" ry="88" fill="none" stroke="{ORG}" stroke-width="8" stroke-dasharray="16 12"/>'
    return svg(defs(p), toi(p), g("skull", so(p, 270, 540, 1.0)), g("ring", ring))


def c_mang(p="mg"):
    return svg(defs(p), toi(p), g("head", dau_cat(p, 250, 580, 1.0, 0.0, prey=False, membrane=True)), g("mem", f'<path d="M220 552 C260 562 300 562 340 552" stroke="{W}" stroke-width="6" fill="none" stroke-dasharray="10 8"/>'))


def c_co(p="co"):
    return svg(defs(p), toi(p), g("head", dau_cat(p, 250, 580, 1.0, prey=False, membrane=True, part='head')), g("eyedown", dau_cat(p, 250, 580, 1.0, 0.45, muscle=True, part='eye')), g("arrow", mui_ten(420, 380, 420, 480, W, 10)))


def c_xq(p="xq"):
    film = f'<rect x="40" y="300" width="460" height="460" rx="20" fill="url(#{p}xray)"/><rect x="40" y="300" width="460" height="460" rx="20" fill="none" stroke="{GR1}" stroke-width="10"/>'
    return svg(defs(p), toi(p), film, g("head", dau_cat(p, 260, 560, 0.85, 0.75, xray=True)), g("arrow", mui_ten(200, 600, 110, 600, ORG, 10)))


def c_giu(p="gi"):
    return svg(defs(p), toi(p), g("head", dau_cat(p, 250, 580, 1.0, 0.75)), g("tongue", f'<path d="M-80 46 C-20 40 30 40 70 40" transform="translate(250 580)" stroke="{RED}" stroke-width="20" fill="none"{RC}/>'))


def ech_truoc(p, x, y, s=1.0):
    """Ếch nhìn thẳng từ trước (không mắt): đầu bè, miệng rộng, hai chân trước chống."""
    o = (f'<path d="M-150 60 C-160 -40 -80 -100 0 -100 C80 -100 160 -40 150 60 C120 100 -120 100 -150 60Z" fill="url(#{p}frog)"/>'
         f'<path d="M-110 30 C-50 60 50 60 110 30" stroke="{G4}" stroke-width="7" fill="none"{RC}/>'
         f'<path d="M-90 60 L-110 140 M90 60 L110 140" stroke="{G3}" stroke-width="22"{RC}/><ellipse cx="0" cy="80" rx="90" ry="30" fill="url(#{p}belly)"/>'
         f'<circle cx="-16" cy="-30" r="5" fill="{G4}"/><circle cx="16" cy="-30" r="5" fill="{G4}"/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_motai(p="mh"):
    eL = f'<g transform="translate(270 560) scale(1.4)">{mat_ech(p, -70, -90, 34, 0.0)}</g>'
    eR = f'<g transform="translate(270 560) scale(1.4)">{mat_ech(p, 70, -90, 34, 0.0)}</g>'
    return svg(defs(p), ao(p), g("frog", ech_truoc(p, 270, 560, 1.4)), g("eyeL", eL), g("eyeR", eR))


def c_hoi(p="ho"):
    return svg(defs(p), ao(p), g("frog", ech(p, 200, 650, 1.0)), g("eyes", ech_mat(p, 200, 650, 1.0, 0.5)), g("q", hoi(430, 380, 0.9)))


def c_sach(p="sa"):
    page = (f'<rect x="60" y="300" width="420" height="440" rx="14" fill="{SAND}"/><rect x="60" y="300" width="420" height="440" rx="14" fill="none" stroke="{BROWN}" stroke-width="8"/>'
            + "".join(f'<path d="M100 {600 + k * 30} L{440 - (k % 2) * 60} {600 + k * 30}" stroke="{BROWN}" stroke-opacity="0.5" stroke-width="6"{RC}/>' for k in range(4)))
    toad = (f'<g transform="translate(270 470) scale(0.55)"><path d="M-150 40 C-160 -30 -100 -90 -10 -96 C60 -100 120 -80 150 -40 C175 -10 170 20 150 36 C110 70 -120 80 -150 40Z" fill="none" stroke="{BROWN_D}" stroke-width="7"/>'
            f'<circle cx="90" cy="-96" r="26" fill="none" stroke="{BROWN_D}" stroke-width="7"/><path d="M60 -60 l40 60" stroke="{BROWN_D}" stroke-width="5" stroke-dasharray="8 8"/>'
            + "".join(f'<circle cx="{-100 + k * 40}" cy="{-30 + (k % 2) * 20}" r="8" fill="none" stroke="{BROWN_D}" stroke-width="5"/>' for k in range(5)) + '</g>')
    return svg(defs(p), toi(p), g("page", page, toad), g("q", hoi(440, 340, 0.6)))


def c_tn(p="tn"):
    dish = f'<ellipse cx="270" cy="700" rx="210" ry="50" fill="{GR1}"/><ellipse cx="270" cy="690" rx="190" ry="40" fill="{W}" fill-opacity="0.6"/>'
    lock = f'<g transform="translate(400 420)"><path d="M-22 -10 L-22 -36 C-22 -66 22 -66 22 -36 L22 -10" stroke="{GR2}" stroke-width="10" fill="none"/><rect x="-34" y="-14" width="68" height="56" rx="12" fill="{ORG}"/></g>'
    return svg(defs(p), toi(p), dish, g("frog", ech(p, 250, 680, 0.9, mouth_prey=False)), g("eyes", ech_mat(p, 250, 680, 0.9, 0.0)), g("lock", lock))


def c_dem(p="dm"):
    def vach(y, n, col):
        return "".join(f'<rect x="{60 + k * 34}" y="{y}" width="18" height="90" rx="9" fill="{col}"/>' for k in range(n))
    row1 = vach(380, 5, G1)
    row2 = vach(620, 9, ORG)
    icons = f'<g transform="translate(-90 0)">{ech_truoc(p, 0, 0, 0.1)}</g>'
    return svg(defs(p), toi(p), f'<path d="M40 500 L500 500 M40 740 L500 740" stroke="{W}" stroke-width="4"/>', g("row1", row1), g("row2", row2), icons)


def c_nghiaden(p="nd"):
    return svg(defs(p), ao(p), g("frog", ech(p, 230, 640, 1.15, mouth_prey=False)), g("eyes", ech_mat(p, 230, 640, 1.15, 0.0)), g("sparkle", "".join(f'<path d="M{x} {y - 14} L{x} {y + 14} M{x - 14} {y} L{x + 14} {y}" stroke="{W}" stroke-width="6"{RC}/>' for x, y in ((440, 400), (120, 380), (470, 300)))))


def c_quansat(p="qs"):
    ring = f'<circle cx="335" cy="514" r="60" fill="none" stroke="{W}" stroke-width="8" stroke-dasharray="14 10"/>'
    return svg(defs(p), ao(p), g("frog", ech(p, 230, 640, 1.15)), g("eyes", ech_mat(p, 230, 640, 1.15, 0.6)), g("ring", ring))


def c_ngat(p="ng"):
    rip = "".join(f'<ellipse cx="270" cy="600" rx="{40 + k * 50}" ry="{12 + k * 14}" fill="none" stroke="{W}" stroke-opacity="{0.6 - k * 0.12:.2f}" stroke-width="5"/>' for k in range(4))
    return svg(defs(p), ao(p), g("ripple", rip))


def cu(p, x, y, s=1.0):
    """Con cú nâu đậu cành, đầu quay hẳn ra sau: lưng thân quay về người xem, mặt tròn trắng ngà nhìn qua vai."""
    o = (f'<path d="M-200 120 L200 120" stroke="{BROWN_D}" stroke-width="26"{RC}/>'
         f'<path d="M-70 110 C-90 20 -80 -60 0 -70 C80 -60 90 20 70 110Z" fill="{BROWN}"/>'
         + "".join(f'<path d="M{-50 + k * 25} {0 + (k % 2) * 30} q10 10 20 0" stroke="{SAND2}" stroke-width="5" fill="none"{RC}/>' for k in range(5))
         + f'<circle cx="0" cy="-110" r="70" fill="{BROWN}"/><ellipse cx="0" cy="-106" rx="58" ry="52" fill="{SAND}"/>'
         f'<circle cx="-24" cy="-110" r="20" fill="{ORG}"/><circle cx="24" cy="-110" r="20" fill="{ORG}"/><circle cx="-24" cy="-110" r="10" fill="{NAVY}"/><circle cx="24" cy="-110" r="10" fill="{NAVY}"/>'
         f'<path d="M-8 -90 L0 -72 L8 -90Z" fill="{BROWN_D}"/>'
         f'<path d="M-30 110 L-30 130 M30 110 L30 130" stroke="{ORG}" stroke-width="10"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_cu(p="cu"):
    night = f'<rect width="540" height="960" fill="url(#{p}dark)"/><circle cx="450" cy="330" r="50" fill="{SAND}"/>'
    turn = f'<path d="M150 360 A130 130 0 1 1 390 360" stroke="{W}" stroke-width="8" fill="none" stroke-dasharray="14 10"/><path d="M372 340 L392 364 L404 336" stroke="{W}" stroke-width="8" fill="none"{RC}/>'
    return svg(defs(p), night, g("owl", cu(p, 270, 620, 1.3)), g("turn", turn), g("q", hoi(100, 300, 0.7, W)))


S = {"A-MO": c_mo(), "A-MAT-TUT": c_mattut(), "A-NHAM": c_nham(), "A-MAT-CAT": c_matcat(), "A-RANG": c_rang(), "A-NUOT": c_nuot(),
     "A-LUOI": c_luoi(), "A-SO": c_so(), "A-MANG": c_mang(), "A-CO": c_co(), "A-XQUANG": c_xq(), "A-GIU": c_giu(), "A-MOT-HAI": c_motai(),
     "A-HOI": c_hoi(), "A-SACH": c_sach(), "A-THI-NGHIEM": c_tn(), "A-DEM": c_dem(), "A-NGHIA-DEN": c_nghiaden(), "A-QUAN-SAT": c_quansat(),
     "A-NGAT": c_ngat(), "A-CU": c_cu()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-MO": [_B("eyes", 18, 0, 0.7), _B("frog", 4, 0, 1.4)],
    "A-MAT-TUT": [_B("eyes", 26, 0, 0.8), _P("arrow", 0.3, 0.8), _B("frog", 3, 0, 1.6)],
    "A-NHAM": [_B("q", 18, 0, 0.9), _B("frog", 4, 0, 1.4), _B("eyes", 4, 0, 1.4)],
    "A-MAT-CAT": [_B("eye", 22, 0, 0.8), _B("arrow", 4, 14, 0.7)],
    "A-RANG": [_P("teeth", 0.5, 0.8), _B("tongue", 8, 6, 1.0), _B("jaw", 4, 0, 1.4)],
    "A-NUOT": [_B("prey", 14, 30, 0.8), _B("eyes", 10, 0, 0.8), _B("frog", 3, 0, 1.4)],
    "A-LUOI": [_B("tongue", 6, 14, 0.5), _P("excl", 0.3, 0.6), _B("head", 3, 0, 1.6)],
    "A-SO": [_P("ring", 0.3, 0.8), _B("skull", 4, 0, 1.6)],
    "A-MANG": [_P("mem", 0.3, 0.7), _B("head", 3, 0, 1.6)],
    "A-CO": [_B("eyedown", 20, 0, 0.8), _P("arrow", 0.3, 0.8), _B("head", 3, 0, 1.6)],
    "A-XQUANG": [_P("head", 0.6, 0.9), _B("arrow", 4, 16, 0.7)],
    "A-GIU": [_B("tongue", 6, 12, 0.6), _B("head", 3, 0, 1.6)],
    "A-MOT-HAI": [_B("eyeL", 20, 0, 0.9), _B("eyeR", 20, 0, 1.8), _B("frog", 3, 0, 1.6)],
    "A-HOI": [_B("q", 18, 0, 0.9), _B("eyes", 12, 0, 0.8), _B("frog", 3, 0, 1.4)],
    "A-SACH": [_B("page", 4, 0, 1.6), _B("q", 14, 0, 0.9)],
    "A-THI-NGHIEM": [_P("lock", 0.4, 0.8), _B("frog", 4, 0, 1.2), _B("eyes", 4, 0, 1.2)],
    "A-DEM": [_P("row2", 0.5, 0.7), _B("row1", 4, 0, 1.2)],
    "A-NGHIA-DEN": [_T("sparkle", 0.2, 0.6), _B("frog", 5, 0, 1.2), _B("eyes", 5, 0, 1.2)],
    "A-QUAN-SAT": [_B("eyes", 18, 0, 0.7), _P("ring", 0.4, 0.8), _B("frog", 3, 0, 1.4)],
    "A-NGAT": [_P("ripple", 0.3, 1.0)],
    "A-CU": [_P("turn", 0.3, 0.8), _B("owl", 6, 0, 1.4), _B("q", 16, 0, 0.9)],
}
