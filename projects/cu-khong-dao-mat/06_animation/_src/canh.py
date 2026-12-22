"""Cảnh (kind=scene) cho 'Mắt cú là hai cái ống, nên cú phải quay cả đầu'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Cú vẽ như cú lợn rừng thật nhìn thẳng: đầu tròn không túm lông tai, hai đĩa mặt sáng viền nâu sẫm, mắt to cam có con ngươi tối,
mỏ quặp nhỏ xám, ngực vằn nâu, cánh khép hai bên, chân có lông bám cành. Cách dẫn hình: ảnh X quang xương và mạch máu trên nền xanh đậm.
Vật chính trong vùng an toàn chia 2 (x 32–454, y 230–730): tấm chữ chiếm đỉnh khung."""
import math
import random
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
G2, G3, G4 = "#5AA84C", "#3E9B4F", "#2F7A3A"
SEA, SEA2 = "#1F7FC4", "#145A9E"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
SKY1, SL2 = "#4A98D6", "#8AA6CF"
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


def rg(i, a, b, cx=0.4, cy=0.35, r=0.8):
    return f'<radialGradient id="{i}" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></radialGradient>'


def defs(p):
    return ("<defs>" + lg(f"{p}night", NAVY, SEA2) + lg(f"{p}dark", SEA2, NAVY) + lg(f"{p}dusk", SKY1, SL2)
            + rg(f"{p}head", BROWN, BROWN_D) + rg(f"{p}body", SAND2, BROWN, 0.5, 0.25, 0.9) + rg(f"{p}disc", SAND, SAND2, 0.5, 0.45, 0.7)
            + rg(f"{p}eye", SAND, ORG, 0.35, 0.3, 0.8) + rg(f"{p}glow", SAND, SEA2, 0.5, 0.5, 0.5) + lg(f"{p}bone", W, GR1)
            + lg(f"{p}grass", G3, G4) + lg(f"{p}art", RED, RED_D, 1, 0) + "</defs>")


def toi(p, n=16):
    r = random.Random(3)
    return (f'<rect width="540" height="960" fill="url(#{p}dark)"/>'
            + "".join(f'<circle cx="{r.uniform(10, 530):.0f}" cy="{r.uniform(20, 940):.0f}" r="{r.uniform(1.5, 3):.1f}" fill="{SL2}" fill-opacity="0.35"/>' for _ in range(n)))


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


# ---------- Con cú lợn rừng nhìn thẳng ----------
def cu_than(p, x, y, s=1.0):
    """Thân, cánh, ngực vằn, chân bám cành. (x, y) = tâm đầu."""
    t = f'<g transform="translate({x} {y}) scale({s})">'
    t += f'<ellipse cx="0" cy="210" rx="128" ry="190" fill="url(#{p}body)"/>'
    for side in (-1, 1):   # cánh khép, mép lông xếp lớp
        t += f'<path d="M{side * 70} 70 C{side * 160} 120 {side * 160} 300 {side * 100} 390 C{side * 90} 330 {side * 78} 230 {side * 70} 70Z" fill="{BROWN_D}"/>'
        t += "".join(f'<path d="M{side * (112 - k * 4)} {160 + k * 44} q{side * 22} 14 {side * 30} 36" stroke="{BROWN}" stroke-width="7" fill="none"{RC}/>' for k in range(5))
    rr = random.Random(7)
    for row in range(7):        # vằn ngực
        yy = 150 + row * 34
        for k in range(5 - abs(row - 3) // 2):
            xx = -60 + k * 30 + (row % 2) * 15 + rr.uniform(-4, 4)
            t += f'<path d="M{xx:.0f} {yy} q6 9 0 18" stroke="{BROWN_D}" stroke-width="6" fill="none"{RC}/>'
    for side in (-1, 1):        # chân có lông, móng xám
        t += f'<ellipse cx="{side * 40}" cy="392" rx="30" ry="22" fill="{SAND2}"/>'
        t += "".join(f'<path d="M{side * 40 + k * 12} 404 q4 16 -2 26" stroke="{GR3}" stroke-width="6" fill="none"{RC}/>' for k in (-1, 0, 1))
    return t + "</g>"


def cu_dau(p, x, y, s=1.0):
    """Đầu tròn và đĩa mặt (lớp riêng để làm như quay đầu)."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<circle cx="0" cy="0" r="120" fill="url(#{p}head)"/>'
            + "".join(f'<path d="M{-80 + k * 32} -92 q10 -10 20 0" stroke="{SAND2}" stroke-opacity="0.6" stroke-width="5" fill="none"{RC}/>' for k in range(6))
            + "</g>")


def cu_mat(p, x, y, s=1.0):
    """Hai đĩa mặt, mắt cam, mỏ: lớp 'face' trượt ngang tạo cảm giác quay đầu."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for side in (-1, 1):
        o += f'<circle cx="{side * 48}" cy="8" r="62" fill="url(#{p}disc)"/>'
        o += f'<path d="M{side * 48} -54 A62 62 0 0 {1 if side > 0 else 0} {side * 48 + side * 58} 30" stroke="{BROWN_D}" stroke-width="9" fill="none"{RC}/>'
        o += f'<circle cx="{side * 44}" cy="2" r="32" fill="url(#{p}eye)"/><circle cx="{side * 44}" cy="2" r="17" fill="{NAVY}"/><circle cx="{side * 44 - 7}" cy="-6" r="6" fill="{W}"/>'
    o += f'<path d="M0 -30 L0 40" stroke="{BROWN_D}" stroke-width="8"{RC}/>'
    o += f'<path d="M-12 30 Q0 22 12 30 Q8 54 0 66 Q-8 54 -12 30Z" fill="{GR3}"/>'
    return o + "</g>"


def canh_cay(y, x0=-20, x1=560):
    return (f'<path d="M{x0} {y + 14} C120 {y - 6} 380 {y + 22} {x1} {y}" stroke="{BROWN_D}" stroke-width="30" fill="none"{RC}/>'
            f'<path d="M{x0} {y + 6} C120 {y - 14} 380 {y + 14} {x1} {y - 8}" stroke="{BROWN}" stroke-width="8" fill="none"{RC}/>')


def la(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})">' + "".join(
        f'<ellipse cx="{dx}" cy="{dy}" rx="26" ry="11" fill="{c}" transform="rotate({a} {dx} {dy})"/>' for dx, dy, a, c in
        ((0, 0, -20, G4), (24, -14, 25, G3), (-22, -16, 30, G3), (6, -30, -10, G4))) + "</g>"


def dem_nen(p, moon=(430, 250)):
    r = random.Random(11)
    sky = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    stars = "".join(f'<circle cx="{r.uniform(10, 530):.0f}" cy="{r.uniform(200, 620):.0f}" r="{r.uniform(1.5, 3.2):.1f}" fill="{W}"/>' for _ in range(26))
    moon_s = f'<circle cx="{moon[0]}" cy="{moon[1]}" r="90" fill="url(#{p}glow)" fill-opacity="0.5"/><circle cx="{moon[0]}" cy="{moon[1]}" r="44" fill="{SAND}"/>'
    trees = "".join(f'<path d="M{x} 960 L{x} {y} L{x - w} {y + 120} L{x - w * 0.6} {y + 110} L{x - w * 1.2} {y + 240} L{x + w * 1.2} {y + 240} L{x + w * 0.6} {y + 110} L{x + w} {y + 120} Z" fill="{NAVY}" fill-opacity="0.8"/>'
                    for x, y, w in ((40, 560, 40), (110, 620, 34), (470, 580, 42), (520, 640, 30)))
    return sky, stars, moon_s, trees


# ---------- 1. Rừng đêm, cú trên cành ----------
def c_cu_dem(p="cd"):
    sky, stars, moon, trees = dem_nen(p)
    return svg(defs(p), sky, g("stars", stars), moon, trees, canh_cay(710), g("leaves", la(60, 700, 1.2), la(500, 690, 1.1)),
               cu_than(p, 270, 330), g("head", cu_dau(p, 270, 330)), g("face", cu_mat(p, 270, 330)))


# ---------- 2. X quang hộp sọ nhìn từ trên: hai ống mắt, vòng xương ----------
def mat_ong(p, cx, side, top=330, ring=True):
    """Một mắt cú nhìn từ trên: bán cầu sau to, đoạn ống thon có vòng xương, giác mạc vòm phía trước (dưới)."""
    o = f'<circle cx="{cx}" cy="{top + 70}" r="96" fill="{SAND}" fill-opacity="0.18" stroke="{SAND}" stroke-width="6"/>'
    o += f'<path d="M{cx - 92} {top + 96} L{cx - 58} {top + 250} L{cx + 58} {top + 250} L{cx + 92} {top + 96}" fill="{SAND}" fill-opacity="0.12" stroke="{SAND}" stroke-width="6"{RC}/>'
    o += f'<path d="M{cx - 58} {top + 250} Q{cx} {top + 312} {cx + 58} {top + 250}" fill="{W}" fill-opacity="0.35" stroke="{W}" stroke-width="5"/>'
    o += f'<ellipse cx="{cx}" cy="{top + 232}" rx="44" ry="26" fill="{SAND2}" fill-opacity="0.6"/>'
    if ring:
        plates = ""
        for k in range(6):
            u = k / 5
            y = top + 110 + u * 130
            hw = 90 - u * 32
            plates += f'<rect x="{cx - hw - 6:.0f}" y="{y:.0f}" width="16" height="20" rx="4" fill="{SAND2}" transform="rotate({-20 + u * 6} {cx - hw:.0f} {y:.0f})"/>'
            plates += f'<rect x="{cx + hw - 10:.0f}" y="{y:.0f}" width="16" height="20" rx="4" fill="{SAND2}" transform="rotate({20 - u * 6} {cx + hw:.0f} {y:.0f})"/>'
        o += g(f"ring{side}", plates)
    return o


def c_so_cu(p="sc"):
    skull = (f'<path d="M270 240 C430 240 470 380 450 520 C432 640 360 700 270 720 C180 700 108 640 90 520 C70 380 110 240 270 240Z" fill="url(#{p}bone)" fill-opacity="0.16" stroke="{GR1}" stroke-width="6"/>'
             f'<ellipse cx="270" cy="320" rx="120" ry="70" fill="{GR1}" fill-opacity="0.15"/>'
             f'<path d="M250 700 L270 780 L290 700Z" fill="{GR1}" fill-opacity="0.6"/>')
    eyes = mat_ong(p, 188, "L") + mat_ong(p, 352, "R")
    septum = f'<path d="M270 400 L270 640" stroke="{GR1}" stroke-width="4" stroke-dasharray="10 10"/>'
    return svg(defs(p), toi(p), skull, septum, eyes)


# ---------- 3. Người quay đầu quá mức: động mạch bị kéo căng ----------
def nguoi_dau(p, x, y, s=1.0, art=True):
    o = (f'<g transform="translate({x} {y}) scale({s})">'
         f'<path d="M-90 -150 C-20 -210 100 -190 120 -90 C132 -30 120 10 100 30 L110 70 L70 74 L60 110 C20 130 -40 120 -60 90 L-60 150 L-120 150 L-120 60 C-150 10 -150 -100 -90 -150Z" fill="{SAND2}" fill-opacity="0.35" stroke="{SAND}" stroke-width="5"/>'
         + "".join(f'<rect x="-108" y="{150 + k * 34}" width="44" height="26" rx="6" fill="{GR1}" fill-opacity="0.55"/>' for k in range(7)))
    o += (f'<path d="M-86 150 L-86 400" stroke="{SAND2}" stroke-opacity="0.35" stroke-width="80"/>')
    if art:
        o += f'<path d="M-62 400 C-20 360 -110 320 -60 280 C-10 240 -110 200 -60 160 C-30 130 -50 100 -20 60" stroke="{RED}" stroke-width="14" fill="none"{RC}/>'
    return o + "</g>"


def c_co_nguoi(p="cn"):
    head = nguoi_dau(p, 290, 330)
    zap = "".join(f'<path d="M{x} {y} l14 -22 l-6 18 l16 -20" stroke="{RED_D}" stroke-width="6" fill="none"{RC}/>' for x, y in ((150, 560), (240, 610), (160, 660)))
    arrow = (f'<path d="M360 260 A120 70 0 1 1 330 380" stroke="{W}" stroke-width="10" fill="none"{RC}/>'
             f'<path d="M320 356 L330 386 L358 372" stroke="{W}" stroke-width="10" fill="none"{RC}/>')
    return svg(defs(p), toi(p), head, g("zap", zap), g("arrow", arrow))


# ---------- 4. Cột sống cổ cú 14 đốt, động mạch vào ở đốt 12 có đoạn chùng ----------
def cot_14(cx=270, y0=330, y1=820, k_in=12):
    pts = []
    n = 14
    for k in range(n):
        u = k / (n - 1)
        y = y0 + u * (y1 - y0)
        x = cx + 46 * math.sin(u * math.pi * 1.4 - 0.4)   # cổ cong chữ S
        pts.append((x, y))
    o = ""
    for k, (x, y) in enumerate(pts):
        o += f'<rect x="{x - 34:.0f}" y="{y - 13:.0f}" width="68" height="26" rx="9" fill="{GR1}" fill-opacity="0.8"/>'
        o += f'<circle cx="{x + 46:.0f}" cy="{y:.0f}" r="9" fill="{NAVY}" stroke="{GR1}" stroke-width="4"/>'
    return pts, o


def c_cot_song(p="cs"):
    pts, col = cot_14()
    head = (f'<g transform="translate(270 245) scale(0.62)"><circle r="120" fill="url(#{p}head)" fill-opacity="0.85"/>'
            f'<circle cx="-48" cy="8" r="58" fill="{SAND}" fill-opacity="0.5"/><circle cx="48" cy="8" r="58" fill="{SAND}" fill-opacity="0.5"/>'
            f'<circle cx="-44" cy="4" r="22" fill="{ORG}"/><circle cx="44" cy="4" r="22" fill="{ORG}"/></g>')
    # động mạch: từ thân (dưới) đi ngoài cột lên tới đốt 12 (tính từ đầu), có vòng chùng, rồi chui qua các lỗ lên não
    hx = [x + 46 for x, _ in pts]
    hy = [y for _, y in pts]
    k_in = 11  # đốt thứ 12 (chỉ số 0)
    d = f"M{hx[13] + 70:.0f} 940 L{hx[13] + 70:.0f} {hy[13]:.0f} C{hx[12] + 120:.0f} {hy[12]:.0f} {hx[12] + 130:.0f} {hy[k_in] + 60:.0f} {hx[k_in] + 70:.0f} {hy[k_in] + 20:.0f} "
    d += f"C{hx[k_in] + 20:.0f} {hy[k_in] + 40:.0f} {hx[k_in] + 90:.0f} {hy[k_in] - 30:.0f} {hx[k_in]:.0f} {hy[k_in]:.0f} "
    for k in range(k_in - 1, -1, -1):
        d += f"L{hx[k]:.0f} {hy[k]:.0f} "
    d += "L300 250"
    art = f'<path d="{d}" stroke="url(#{p}art)" stroke-width="12" fill="none"{RC}/>'
    mark = (f'<circle cx="{hx[k_in]:.0f}" cy="{hy[k_in]:.0f}" r="30" fill="none" stroke="{SAND}" stroke-width="5" stroke-dasharray="10 8"/>')
    return svg(defs(p), toi(p), head, col, art, g("mark", mark), g("blood", flow(d)))


# ---------- 5. Mắt nặng tới 5% cơ thể: lưới 100 ô, 5 ô cam ----------
def c_can(p="cn5"):
    o = ""
    for k in range(100):
        r, c = divmod(k, 10)
        x, y = 95 + c * 36, 300 + r * 36
        o += f'<rect x="{x}" y="{y}" width="30" height="30" rx="7" fill="{ORG if k >= 95 else BROWN}" fill-opacity="{1 if k >= 95 else 0.75}"/>'
    eyes = "".join(f'<g transform="translate({x} 720)"><circle r="34" fill="url(#{p}eye)"/><circle r="18" fill="{NAVY}"/><circle cx="-8" cy="-8" r="6" fill="{W}"/></g>' for x in (200, 290))
    plus = f'<path d="M400 690 L440 690 M420 670 L420 710" stroke="{GR1}" stroke-width="0"/>'
    hl = f'<rect x="275" y="618" width="182" height="42" rx="10" fill="none" stroke="{SAND}" stroke-width="5"/>'
    link = f'<path d="M366 660 C360 690 330 700 320 704" stroke="{SAND}" stroke-width="5" fill="none" stroke-dasharray="8 8"{RC}/>'
    return svg(defs(p), toi(p), o, plus, g("hl", hl, link), g("eyes", eyes))


# ---------- 6. Mặt cắt ống mắt: tia trăng đi vào, võng mạc sáng ----------
def c_ong_mat(p="om"):
    moon = f'<circle cx="90" cy="290" r="40" fill="{SAND}"/><circle cx="90" cy="290" r="76" fill="url(#{p}glow)" fill-opacity="0.45"/>'
    eye = (f'<path d="M180 400 L180 620" stroke="{GR1}" stroke-width="0"/>'
           f'<path d="M200 430 Q150 510 200 590" fill="{W}" fill-opacity="0.3" stroke="{W}" stroke-width="6"/>'           # giác mạc
           f'<path d="M200 430 L300 410 L300 610 L200 590" fill="{SAND}" fill-opacity="0.12" stroke="{SAND2}" stroke-width="8"/>'  # ống
           f'<ellipse cx="228" cy="510" rx="28" ry="62" fill="{SAND2}" fill-opacity="0.7"/>'                                 # thuỷ tinh thể
           f'<path d="M300 410 C430 380 470 640 300 610" fill="{SAND}" fill-opacity="0.12" stroke="{SAND2}" stroke-width="8"/>')   # bán cầu sau
    retina = f'<path d="M318 418 C430 400 450 620 318 602" stroke="{ORG}" stroke-width="16" fill="none"{RC}/>'
    rays = "".join(f'<path d="M110 {y0} L200 {y1} L404 {510 + (y1 - 510) * -0.15:.0f}" stroke="{SAND}" stroke-width="5" fill="none" stroke-opacity="0.9"{RC}/>' for y0, y1 in ((300, 450), (305, 490), (310, 530), (315, 570)))
    return svg(defs(p), toi(p), moon, eye, g("rays", rays), g("retina", retina))


# ---------- 7. Đồng cỏ đêm: cú trên cành nhìn chuột, hai tia nhìn hội tụ ----------
def chuot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="34" ry="20" fill="{GR2}"/><circle cx="-30" cy="-8" r="14" fill="{GR2}"/>'
            f'<circle cx="-30" cy="-22" r="8" fill="{GR1}"/><circle cx="-38" cy="-10" r="3" fill="{NAVY}"/><path d="M32 4 C60 0 70 20 92 10" stroke="{GR1}" stroke-width="4" fill="none"{RC}/></g>')


def c_vo_moi(p="vm"):
    sky, stars, moon, trees = dem_nen(p, (440, 260))
    ground = (f'<path d="M0 640 C160 620 380 660 540 630 L540 960 L0 960Z" fill="url(#{p}grass)"/>'
              + "".join(f'<path d="M{x} 700 q-6 -30 4 -54 M{x + 8} 700 q6 -26 -2 -44" stroke="{G2}" stroke-width="5" fill="none"{RC}/>' for x in range(20, 540, 46)))
    branch = f'<path d="M-20 470 C60 450 140 470 220 455" stroke="{BROWN_D}" stroke-width="22" fill="none"{RC}/>'
    owl = cu_than(p, 120, 300, 0.42) + cu_dau(p, 120, 300, 0.42) + cu_mat(p, 120, 300, 0.42)
    m = chuot(390, 700, 1.1)
    lines = (f'<path d="M100 300 L370 690" stroke="{SAND}" stroke-width="5" stroke-dasharray="14 10"{RC}/>'
             f'<path d="M140 300 L370 690" stroke="{SAND}" stroke-width="5" stroke-dasharray="14 10"{RC}/>'
             f'<circle cx="370" cy="690" r="36" fill="none" stroke="{SAND}" stroke-width="5"/>')
    return svg(defs(p), sky, g("stars", stars), moon, trees, ground, branch, owl, g("lines", lines), g("mouse", m))


# ---------- 8. Hai cột cổ: người 7 đốt, cú 14 đốt ----------
def c_hai_cot(p="hc"):
    human = (f'<circle cx="150" cy="270" r="62" fill="{SAND2}" fill-opacity="0.55"/>'
             + "".join(f'<rect x="114" y="{350 + k * 50}" width="72" height="38" rx="10" fill="{W}" fill-opacity="0.85"/>' for k in range(7)))
    owl = (f'<g transform="translate(390 260) scale(0.5)"><circle r="120" fill="url(#{p}head)"/><circle cx="-48" cy="8" r="58" fill="{SAND}" fill-opacity="0.6"/>'
           f'<circle cx="48" cy="8" r="58" fill="{SAND}" fill-opacity="0.6"/><circle cx="-44" cy="4" r="24" fill="{ORG}"/><circle cx="44" cy="4" r="24" fill="{ORG}"/></g>')
    col = "".join(f'<rect x="{360 + 12 * math.sin(k / 13 * 4):.0f}" y="{335 + k * 27}" width="60" height="20" rx="7" fill="{SAND}" fill-opacity="0.9"/>' for k in range(14))
    div = f'<path d="M270 240 L270 720" stroke="{GR1}" stroke-width="3" stroke-dasharray="10 10"/>'
    return svg(defs(p), toi(p), human, owl, div, g("col", col))


# ---------- 9. Ảnh chụp mạch máu cổ cú, 4 vòng đánh dấu ----------
def c_xquang(p="xq"):
    bg = f'<rect width="540" height="960" fill="{NAVY}"/><rect x="60" y="230" width="420" height="520" rx="24" fill="{SEA2}" fill-opacity="0.35"/>'
    pts, col = cot_14(270, 300, 720)
    col = col.replace(f'fill="{GR1}" fill-opacity="0.8"', f'fill="{GR1}" fill-opacity="0.25"')
    vessels = ""
    r = random.Random(5)
    for side in (-1, 1):
        d = f"M{270 + side * 90} 740"
        for k in range(8):
            d += f" L{270 + side * (90 - k * 6) + r.uniform(-8, 8):.0f} {700 - k * 55}"
        vessels += f'<path d="{d}" stroke="{W}" stroke-width="8" fill="none"{RC}/>'
        for k in range(5):
            y = 660 - k * 80
            vessels += f'<path d="M{270 + side * 80} {y} q{side * 40} -20 {side * 70} -50" stroke="{W}" stroke-opacity="0.7" stroke-width="4" fill="none"{RC}/>'
    for y in (420, 560):
        vessels += f'<path d="M190 {y} C230 {y - 20} 310 {y - 20} 350 {y}" stroke="{W}" stroke-opacity="0.8" stroke-width="4" fill="none"{RC}/>'
    marks = ""
    for n, (x, y) in enumerate(((330, 360), (350, 640), (150, 330), (270, 548)), 1):
        marks += (f'<circle cx="{x}" cy="{y}" r="36" fill="{NAVY}" fill-opacity="0.6" stroke="{SAND}" stroke-width="6"/>'
                  f'<text x="{x}" y="{y + 15}" font-family="Be Vietnam Pro, DejaVu Sans, sans-serif" font-size="44" font-weight="800" text-anchor="middle" fill="{SAND}">{n}</text>')
    return svg(defs(p), bg, col, g("vessels", vessels), g("marks", marks))


# ---------- 10. Một đốt sống phóng to: lỗ rộng, động mạch lắc bên trong ----------
def c_dot_song(p="ds"):
    bone = (f'<path d="M143 440 C143 385 343 385 343 440 L350 560 C350 615 136 615 136 560Z" fill="url(#{p}bone)" fill-opacity="0.85"/>'
            f'<circle cx="243" cy="500" r="46" fill="{NAVY}" stroke="{GR2}" stroke-width="6"/>')
    wings = ""
    for side in (-1, 1):
        cx = 243 + side * 140
        wings += f'<circle cx="{cx}" cy="500" r="80" fill="{GR1}" fill-opacity="0.85"/><circle cx="{cx}" cy="500" r="60" fill="{NAVY}"/>'
    art = "".join(f'<circle cx="{243 + side * 140}" cy="500" r="16" fill="{RED}"/><circle cx="{243 + side * 140 - 5}" cy="495" r="5" fill="{W}" fill-opacity="0.6"/>' for side in (-1, 1))
    cord = f'<circle cx="243" cy="500" r="26" fill="{SAND2}" fill-opacity="0.5"/>'
    gap = "".join(f'<path d="M{243 + side * 140 - 50} 610 L{243 + side * 140 + 50} 610" stroke="{SAND}" stroke-width="4"/><path d="M{243 + side * 140 - 50} 600 L{243 + side * 140 - 50} 620 M{243 + side * 140 + 50} 600 L{243 + side * 140 + 50} 620" stroke="{SAND}" stroke-width="4"/>' for side in (-1, 1))
    return svg(defs(p), toi(p), wings, bone, cord, g("gap", gap), g("art", art))


# ---------- 11. Đầu cú nhìn nghiêng, túi chứa máu dưới hàm ----------
def c_tui_mau(p="tm"):
    head = (f'<path d="M140 360 C150 250 330 220 400 300 C450 360 440 460 400 510 C360 560 260 580 200 540 C150 500 130 430 140 360Z" fill="url(#{p}head)"/>'
            f'<ellipse cx="350" cy="380" rx="66" ry="74" fill="url(#{p}disc)"/>'
            f'<circle cx="366" cy="378" r="30" fill="url(#{p}eye)"/><circle cx="372" cy="378" r="15" fill="{NAVY}"/>'
            f'<path d="M418 410 Q450 420 446 452 Q432 446 414 440Z" fill="{GR3}"/>'
            f'<path d="M200 540 C190 620 210 700 230 820" stroke="{BROWN}" stroke-width="90" fill="none" stroke-opacity="0.8"/>')
    jaw = f'<path d="M230 500 C290 520 360 500 410 450" stroke="{GR1}" stroke-width="10" fill="none"{RC}/>'
    vessel = f'<path d="M210 820 C220 700 230 600 300 560 C340 540 360 520 370 470" stroke="{RED}" stroke-width="12" fill="none"{RC}/>'
    pouch = f'<ellipse cx="292" cy="560" rx="44" ry="30" fill="{RED}" fill-opacity="0.85" stroke="{RED_D}" stroke-width="5"/><ellipse cx="280" cy="552" rx="14" ry="8" fill="{W}" fill-opacity="0.45"/>'
    ring = f'<ellipse cx="292" cy="560" rx="66" ry="50" fill="none" stroke="{SAND}" stroke-width="5" stroke-dasharray="12 8"/>'
    return svg(defs(p), toi(p), head, jaw, vessel, g("pouch", pouch), g("ring", ring))


# ---------- 12. Hai mạch có cầu nối; một nhánh bị kẹp, máu đi vòng ----------
def c_mach_noi(p="mn"):
    lx, rx = 190, 350
    ves = (f'<path d="M{lx} 820 L{lx} 300" stroke="{RED}" stroke-width="22"{RC}/><path d="M{rx} 820 L{rx} 300" stroke="{RED_D}" stroke-width="22"{RC}/>'
           f'<path d="M{lx} 640 L{rx} 640 M{lx} 420 L{rx} 420" stroke="{RED_D}" stroke-width="12"{RC}/>')
    clamp = (f'<rect x="{lx - 50}" y="510" width="100" height="22" rx="8" fill="{GR1}"/><rect x="{lx - 50}" y="548" width="100" height="22" rx="8" fill="{GR1}"/>'
             f'<path d="M{lx - 50} 521 L{lx - 70} 540 L{lx - 50} 559" stroke="{GR2}" stroke-width="8" fill="none"{RC}/>')
    d = f"M{lx} 820 L{lx} 640 L{rx} 640 L{rx} 420 L{lx} 420 L{lx} 300"
    brain = f'<ellipse cx="270" cy="260" rx="150" ry="50" fill="{SAND}" fill-opacity="0.25" stroke="{SAND}" stroke-width="4"/>'
    return svg(defs(p), toi(p), brain, ves, g("clamp", clamp), g("blood", flow(d)))


# ---------- 13. Cảnh báo: người đừng vặn cổ mạnh ----------
def c_canh_bao(p="cb"):
    head = nguoi_dau(p, 230, 330, 0.95, art=False)
    arrow = (f'<path d="M300 250 A110 64 0 1 1 270 360" stroke="{W}" stroke-width="10" fill="none"{RC}/><path d="M262 338 L270 366 L298 352" stroke="{W}" stroke-width="10" fill="none"{RC}/>'
             f'<path d="M190 210 L400 400 M400 210 L190 400" stroke="{RED}" stroke-width="14"{RC}/>')
    tri = (f'<path d="M380 520 L470 680 L290 680Z" fill="{SAND}" stroke="{ORG}" stroke-width="12" stroke-linejoin="round"/>'
           f'<path d="M380 570 L380 630" stroke="{NAVY}" stroke-width="14"{RC}/><circle cx="380" cy="656" r="8" fill="{NAVY}"/>')
    return svg(defs(p), toi(p), head, arrow, g("tri", tri))


# ---------- 14. Teaser: khỉ quay lưng, mông đỏ rực, dấu hỏi ----------
def c_khi_dit_do(p="kd"):
    sky = f'<rect width="540" height="960" fill="url(#{p}dusk)"/>'
    hills = (f'<path d="M0 560 C120 500 260 540 380 500 C450 480 500 500 540 490 L540 960 L0 960Z" fill="{G3}"/>'
             + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{G4}"/>' for x, y, r in ((40, 520, 60), (110, 500, 46), (480, 490, 64), (530, 520, 40))))
    rock = f'<path d="M110 790 C130 712 410 704 430 790 L450 860 L100 860Z" fill="{GR2}"/><path d="M140 744 C220 722 330 722 410 744" stroke="{GR1}" stroke-width="8" fill="none"{RC}/>'
    monkey = (f'<path d="M270 420 C350 420 380 500 378 590 C376 660 350 716 270 718 C190 716 164 660 162 590 C160 500 190 420 270 420Z" fill="{BROWN}"/>'
              f'<path d="M270 440 C330 444 352 520 350 600 C348 650 330 690 270 696" stroke="{BROWN_D}" stroke-opacity="0.5" stroke-width="22" fill="none"{RC}/>'
              + "".join(f'<path d="M{x} {y} q8 14 0 26" stroke="{BROWN_D}" stroke-opacity="0.6" stroke-width="4" fill="none"{RC}/>' for x, y in ((220, 480), (260, 470), (300, 480), (210, 560), (250, 550), (300, 556), (330, 600), (200, 630)))
              + f'<circle cx="270" cy="372" r="66" fill="{BROWN}"/><path d="M216 350 C230 310 310 310 324 350" stroke="{BROWN_D}" stroke-opacity="0.6" stroke-width="18" fill="none"{RC}/>'
              f'<ellipse cx="206" cy="372" rx="14" ry="20" fill="{BROWN}"/><ellipse cx="334" cy="372" rx="14" ry="20" fill="{BROWN}"/>'
              f'<path d="M150 720 C150 690 196 680 230 700 L230 724Z M390 720 C390 690 344 680 310 700 L310 724Z" fill="{BROWN}"/>'
              f'<ellipse cx="240" cy="700" rx="36" ry="22" fill="{RED}"/><ellipse cx="300" cy="700" rx="36" ry="22" fill="{RED}"/>'
              f'<path d="M270 690 L270 714" stroke="{RED_D}" stroke-width="6"{RC}/>'
              f'<path d="M270 716 C266 740 278 756 290 764" stroke="{BROWN}" stroke-width="12" fill="none"{RC}/>')
    q = (f'<path d="M380 260 C380 210 460 210 460 260 C460 290 420 296 420 330" stroke="{W}" stroke-width="22" fill="none"{RC}/>'
         f'<circle cx="420" cy="368" r="13" fill="{W}"/>')
    return svg(defs(p), sky, hills, rock, g("monkey", monkey), g("q", q))


S = {"A-CU-DEM": c_cu_dem(), "A-SO-CU": c_so_cu(), "A-CO-NGUOI": c_co_nguoi(), "A-COT-SONG": c_cot_song(), "A-CAN": c_can(),
     "A-ONG-MAT": c_ong_mat(), "A-VO-MOI": c_vo_moi(), "A-HAI-COT": c_hai_cot(), "A-XQUANG": c_xquang(), "A-DOT-SONG": c_dot_song(),
     "A-TUI-MAU": c_tui_mau(), "A-MACH-NOI": c_mach_noi(), "A-CANH-BAO": c_canh_bao(), "A-KHI-DIT-DO": c_khi_dit_do()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_A = lambda l, sp, per, r=9, col=RED: {"layer": l, "recipe": "along", "path": "flow", "spacing": sp, "period_s": per, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": col}
MOTION = {
    "A-CU-DEM": [_B("face", 2, 26, 3.2), _B("head", 0, 8, 3.2), _T("stars", 0.3, 1.6), _B("leaves", 3, 4, 2.4)],
    "A-SO-CU": [_P("ringL", 0.2, 1.0), _P("ringR", 0.2, 1.0)],
    "A-CO-NGUOI": [_T("zap", 0.1, 0.5), _B("arrow", 4, 6, 1.4)],
    "A-COT-SONG": [_A("blood", 50, 0.7, 9, W), _P("mark", 0.2, 0.9)],
    "A-CAN": [_P("hl", 0.2, 0.9), _B("eyes", 6, 0, 1.2)],
    "A-ONG-MAT": [_P("rays", 0.25, 1.0), _T("retina", 0.35, 0.7)],
    "A-VO-MOI": [{"layer": "lines", "recipe": "dashflow", "speed": 60}, _B("mouse", 3, 6, 0.9), _T("stars", 0.3, 1.6)],
    "A-HAI-COT": [_P("col", 0.4, 1.0)],
    "A-XQUANG": [_P("marks", 0.35, 0.8), _T("vessels", 0.6, 1.4)],
    "A-DOT-SONG": [_B("art", 18, 34, 0.9), _P("gap", 0.15, 0.8)],
    "A-TUI-MAU": [_B("pouch", 6, 0, 0.8), _P("ring", 0.2, 0.8)],
    "A-MACH-NOI": [_A("blood", 46, 0.55, 10, W), _B("clamp", 0, 4, 0.6)],
    "A-CANH-BAO": [_P("tri", 0.3, 0.7)],
    "A-KHI-DIT-DO": [_B("q", 14, 0, 1.0), _B("monkey", 3, 2, 2.0)],
}
