"""Cảnh (kind=scene) cho 'Ảnh đêm bạn vừa chụp không phải là một tấm ảnh'. Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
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




# ---------- Phố đêm dùng chung ----------
def pho_dem(p, seed=1, x0=0, y0=0, sx=1.0, sy=1.0, lit=0.5, lamp_glow=True):
    """Phố đêm kín ô (540×960 tại x0,y0, co theo sx, sy): trời, trăng, nhà hai bên có cửa sổ, đèn đường, đường, xe."""
    r = random.Random(seed)
    o = f'<g transform="translate({x0} {y0}) scale({sx} {sy})">'
    o += f'<rect width="540" height="960" fill="url(#{p}room)"/>'
    o += f'<circle cx="470" cy="300" r="30" fill="{SAND}"/><circle cx="470" cy="300" r="54" fill="{SAND}" fill-opacity="0.15"/>'
    win = ""
    for side, xs in ((0, (-20, 70)), (1, (440, 500)), (2, (170, 300))):
        for x in xs:
            w = 90 if side < 2 else 120
            h = r.choice((380, 460, 540)) if side < 2 else r.choice((220, 280))
            top = 760 - h
            o += f'<rect x="{x}" y="{top}" width="{w}" height="{h}" fill="{SEA2 if side < 2 else SL3}"/>'
            o += f'<rect x="{x}" y="{top}" width="{w}" height="10" fill="{NAVY}" fill-opacity="0.5"/>'
            for yy in range(top + 20, 740, 40):
                for xx in range(x + 12, x + w - 18, 28):
                    if r.random() < lit:
                        win += f'<rect x="{xx}" y="{yy}" width="16" height="22" rx="2" fill="{SAND}"/>'
                    else:
                        o += f'<rect x="{xx}" y="{yy}" width="16" height="22" rx="2" fill="{NAVY}" fill-opacity="0.6"/>'
    o += win
    for x in (150, 400):
        o += f'<rect x="{x - 5}" y="470" width="10" height="290" fill="{GR3}"/><path d="M{x} 474 Q{x + 30} 450 {x + 50} 470" stroke="{GR3}" stroke-width="8" fill="none"/><ellipse cx="{x + 50}" cy="476" rx="18" ry="8" fill="{SAND}"/>'
        if lamp_glow:
            o += f'<path d="M{x + 36} 480 L{x + 64} 480 L{x + 120} 760 L{x - 20} 760Z" fill="{SAND}" fill-opacity="0.12"/>'
    o += (f'<rect x="0" y="760" width="540" height="40" fill="{GR2}"/><rect x="0" y="800" width="540" height="160" fill="{GR3}"/>'
          + "".join(f'<rect x="{x}" y="872" width="56" height="10" rx="4" fill="{W}" fill-opacity="0.8"/>' for x in range(10, 540, 110)))
    o += xe(320, 836, ORG) + xe(60, 900, SL2, -1)
    return o + "</g>"


def xe(x, y, col, d=1):
    return (f'<g transform="translate({x} {y}) scale({d} 1)"><rect x="-70" y="-26" width="140" height="40" rx="12" fill="{col}"/>'
            f'<path d="M-40 -26 L-26 -52 L34 -52 L50 -26Z" fill="{col}"/><path d="M-30 -28 L-20 -46 L2 -46 L2 -28Z M8 -28 L8 -46 L30 -46 L42 -28Z" fill="{SL2}"/>'
            f'<circle cx="-40" cy="16" r="14" fill="{NAVY}"/><circle cx="40" cy="16" r="14" fill="{NAVY}"/><rect x="62" y="-18" width="10" height="10" rx="3" fill="{SAND}"/></g>')


def anh(p, x, y, w, h, rot=0, bright=True, op=1.0, seed=3):
    """Một tấm ảnh: khung trắng bo góc chứa phố đêm thu nhỏ (sáng hoặc tối)."""
    o = f'<g transform="rotate({rot} {x + w / 2:.0f} {y + h / 2:.0f})" opacity="{op}">'
    o += f'<rect x="{x + 6}" y="{y + 8}" width="{w}" height="{h}" rx="10" fill="{NAVY}" fill-opacity="0.4"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="10" fill="{W}"/>'
    iw, ih = w - 16, h - 16
    o += f'<svg x="{x + 8}" y="{y + 8}" width="{iw}" height="{ih}" viewBox="0 0 540 960" preserveAspectRatio="xMidYMid slice">'
    o += pho_dem(p, seed, lit=0.6 if bright else 0.15)
    if not bright:
        o += f'<rect width="540" height="960" fill="{NAVY}" fill-opacity="0.55"/>'
    else:
        o += f'<rect width="540" height="960" fill="{SAND}" fill-opacity="0.12"/>'
    return o + "</svg></g>"


def goc_ngam():
    return "".join(f'<path d="M{x} {y + dy * 60} L{x} {y} L{x + dx * 60} {y}" stroke="{W}" stroke-width="8" fill="none"{RC}/>'
                   for x, y, dx, dy in ((40, 270, 1, 1), (500, 270, -1, 1), (40, 900, 1, -1), (500, 900, -1, -1)))


def tay_dt(p, x, y, w=240, h=470, screen=None, s=1.0):
    """Bàn tay cầm điện thoại dọc: điện thoại góc trên trái (x,y), ngón cái trái, bốn ngón phải."""
    o = dien_thoai(p, x, y, w, h, screen)
    o += (f'<path d="M{x - 30} {y + h + 200} C{x - 40} {y + h - 40} {x - 20} {y + h * 0.62:.0f} {x + 10} {y + h * 0.6:.0f} C{x + 40} {y + h * 0.6:.0f} {x + 44} {y + h * 0.72:.0f} {x + 30} {y + h * 0.8:.0f} '
          f'L{x + w * 0.5:.0f} {y + h + 30} L{x + w + 40} {y + h + 200}Z" fill="{SAND2}"/>')
    for k in range(4):
        yy = y + h * 0.52 + k * 46
        o += f'<rect x="{x + w - 22}" y="{yy:.0f}" width="54" height="38" rx="19" fill="{SAND2}"/><path d="M{x + w + 6} {yy + 8:.0f} q10 10 0 22" stroke="{BROWN}" stroke-opacity="0.35" stroke-width="4" fill="none"/>'
    o += f'<path d="M{x - 8} {y + h * 0.64:.0f} C{x + 30} {y + h * 0.56:.0f} {x + 60} {y + h * 0.6:.0f} {x + 70} {y + h * 0.7:.0f}" stroke="{BROWN}" stroke-opacity="0.3" stroke-width="5" fill="none"{RC}/>'
    return o


def man_hinh_sang(p, x, y, w, h, seed=3):
    return (f'<svg x="{x + w * 0.06:.0f}" y="{y + w * 0.06:.0f}" width="{w * 0.88:.0f}" height="{h - w * 0.12:.0f}" viewBox="0 0 540 960" preserveAspectRatio="xMidYMid slice">'
            + pho_dem(p, seed, lit=0.7) + f'<rect width="540" height="960" fill="{SAND}" fill-opacity="0.15"/></svg>')


def toi_lop(op=0.35):
    return f'<rect width="540" height="960" fill="{NAVY}" fill-opacity="{op}"/>'


def ban_cua_so(p, seed=5):
    """Bàn gỗ trước cửa sổ đêm: cửa sổ lớn chiếm nửa trên (khung gỗ tràn mép), bàn gỗ nửa dưới."""
    o = f'<svg x="0" y="0" width="540" height="540" viewBox="0 0 540 960" preserveAspectRatio="xMidYMid slice">' + pho_dem(p, seed, lit=0.45) + "</svg>"
    o += (f'<rect x="0" y="0" width="540" height="24" fill="{BROWN}"/><rect x="0" y="0" width="26" height="540" fill="{BROWN}"/><rect x="514" y="0" width="26" height="540" fill="{BROWN}"/>'
          f'<rect x="262" y="0" width="16" height="540" fill="{BROWN}"/><rect x="0" y="262" width="540" height="14" fill="{BROWN}"/>'
          f'<path d="M26 24 C80 200 60 380 90 540 L26 540Z" fill="{SEA2}" fill-opacity="0.85"/><path d="M514 24 C460 200 480 380 450 540 L514 540Z" fill="{SEA2}" fill-opacity="0.85"/>')
    o += ban_go(p, 540)
    o += f'<path d="M0 540 L540 540" stroke="{BROWN_D}" stroke-width="6"/>'
    return o


def nhieu_hat(seed, n=260, cols=(ORG, CYAN, G1, RED, W)):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, 960):.0f}" r="{r.uniform(2, 4.5):.1f}" fill="{r.choice(cols)}" fill-opacity="{r.uniform(0.5, 0.9):.2f}"/>' for _ in range(n))


# ---------- 1. Khung đầu và chốt: tay cầm điện thoại hiện ảnh sáng, chồng ảnh tối phía sau ----------
def c_chup_dem(p="cd"):
    bg = pho_dem(p, 1, lit=0.4) + toi_lop(0.35)
    stack = "".join(anh(p, x, y, 200, 300, rot, False, 0.95, seed=k + 3) for k, (x, y, rot) in enumerate(((250, 250, 16), (280, 300, 8), (230, 340, 22))))
    phone = tay_dt(p, 120, 330, 250, 480, screen=GR3) + man_hinh_sang(p, 120, 330, 250, 480)
    return svg(defs(p), bg, g("stack", stack), phone)


# ---------- 2. 15 tấm tối dồn thành một ảnh sáng ----------
def c_15_tam(p="mt"):
    bg = pho_dem(p, 2, lit=0.35) + toi_lop(0.55)
    cols = ["", "", ""]
    for rr in range(5):
        for c in range(3):
            cols[c] += anh(p, 92 + c * 122, 250 + rr * 82, 108, 72, 0, False, 1.0, seed=rr * 3 + c)
    arrow = f'<path d="M270 670 L270 716" stroke="{W}" stroke-width="12"{RC}/><path d="M248 700 L270 724 L292 700" stroke="{W}" stroke-width="12" fill="none"{RC}/>'
    final = anh(p, 175, 730, 190, 130, 0, True, seed=9)
    return svg(defs(p), bg, g("c0", cols[0]), g("c1", cols[1]), g("c2", cols[2]), g("arrow", arrow), g("final", final))


# ---------- 3. Bàn tay run ----------
def c_tay_run(p="tr"):
    bg = pho_dem(p, 3, lit=0.45) + toi_lop(0.4)
    hand = tay_dt(p, 140, 300, 260, 500, screen=GR3) + man_hinh_sang(p, 140, 300, 260, 500, 4)
    marks = "".join(f'<path d="M{x} {y} q{d * 18} 30 0 60 q{-d * 18} 30 0 60" stroke="{W}" stroke-width="8" fill="none"{RC}/>' for x, y, d in ((90, 420, -1), (60, 450, -1), (450, 420, 1), (480, 450, 1)))
    return svg(defs(p), bg, g("marks", marks), g("hand", hand))


# ---------- 4. Mặt cắt camera trên bàn: tia sáng đèn đường vào ống kính, xuống lưới cảm biến ----------
def c_cam_bien(p="cb"):
    bg = ban_cua_so(p, 4)
    lamp = (90, 200)
    body = (f'<rect x="150" y="300" width="260" height="440" rx="40" fill="url(#{p}phone)"/><rect x="170" y="320" width="220" height="400" rx="28" fill="{NAVY}" fill-opacity="0.85"/>')
    lens = "".join(f'<ellipse cx="280" cy="{y}" rx="{rx}" ry="18" fill="{c}" fill-opacity="0.85" stroke="{W}" stroke-width="3"/>' for y, rx, c in ((380, 70, SL2), (440, 60, CYAN), (500, 52, SL2)))
    grid = ""
    for rr in range(4):
        for c in range(6):
            grid += f'<rect x="{196 + c * 28}" y="{580 + rr * 28}" width="24" height="24" rx="4" fill="{SAND}" fill-opacity="{0.25 + 0.15 * ((rr + c) % 3):.2f}" stroke="{GR1}" stroke-width="2"/>'
    rays = "".join(flow(f"M{lamp[0]} {lamp[1]} L{280 + dx} 380 L{280 + dx * 0.4:.0f} 500 L{280 + dx * 0.2:.0f} 600") for dx in (-50, -20, 20, 50))
    ray_lines = "".join(f'<path d="M{lamp[0]} {lamp[1]} L{280 + dx} 380 L{280 + dx * 0.4:.0f} 500 L{280 + dx * 0.2:.0f} 600" stroke="{SAND}" stroke-opacity="0.45" stroke-width="4" fill="none"/>' for dx in (-50, -20, 20, 50))
    glow = f'<circle cx="{lamp[0]}" cy="{lamp[1]}" r="40" fill="{SAND}" fill-opacity="0.35"/>'
    return svg(defs(p), bg, glow, body, ray_lines, lens, g("cells", grid), g("rays", rays), coc(470, 830, 0.9))


# ---------- 5–6. Ảnh nhoè (lâu) và ảnh tối nhiễu (nhanh) ----------
def c_anh_nhoe(p="an"):
    base = pho_dem(p, 6, lit=0.7)
    ghost = f'<g opacity="0.5" transform="translate(22 8)">' + pho_dem(p + "g", 6, lit=0.7) + "</g>"
    streak = "".join(f'<path d="M{x} {y} l60 14" stroke="{SAND}" stroke-width="10" stroke-opacity="0.7"{RC}/>' for x, y in ((190, 476), (440, 476), (390, 820)))
    return svg(defs(p), defs(p + "g"), base, g("ghost", ghost), streak, goc_ngam())


def c_anh_toi(p="at"):
    base = pho_dem(p, 6, lit=0.7) + toi_lop(0.72)
    return svg(defs(p), base, g("noise", nhieu_hat(7, 320)), goc_ngam())


# ---------- 7–8. Bàn gỗ: nhiều tấm tối nhưng nét, rồi xếp khớp và cộng sáng ----------
def c_nhieu_tam(p="nt"):
    bg = ban_cua_so(p, 8)
    photos = "".join(anh(p, 30 + k * 92, 600 + (k % 2) * 30, 150, 210, -14 + k * 7, False, seed=8) for k in range(5))
    return svg(defs(p), bg, g("photos", photos), coc(470, 900, 0.7))


def c_xep_khop(p="xk"):
    bg = ban_cua_so(p, 8)
    pile = anh(p, 175, 600, 190, 270, 3, False, seed=8) + anh(p, 175, 600, 190, 270, -2, False, seed=8) + anh(p, 175, 596, 190, 270, 0, True, seed=8)
    slide_l = anh(p, 20, 640, 150, 210, -10, False, seed=8)
    slide_r = anh(p, 380, 560, 150, 210, 10, False, seed=8)
    frag = (f'<rect x="384" y="790" width="130" height="90" rx="8" fill="{W}"/><rect x="392" y="798" width="114" height="74" rx="5" fill="{NAVY}"/>' + xe(450, 846, ORG).replace("translate(450 846) scale(1 1)", "translate(450 846) scale(0.55 0.55)"))
    cross = f'<path d="M384 790 L514 880 M514 790 L384 880" stroke="{RED}" stroke-width="12"{RC}/>'
    return svg(defs(p), bg, g("slideL", slide_l), g("slideR", slide_r), pile, frag, g("x", cross))


# ---------- 9. Nhiễu mờ đi trên ảnh đã sáng ----------
def c_nhieu_mo(p="nm"):
    base = pho_dem(p, 6, lit=0.7) + f'<rect width="540" height="960" fill="{SAND}" fill-opacity="0.08"/>'
    car = xe(150, 836, ORG)
    return svg(defs(p), base, g("car", car), g("noise", nhieu_hat(7, 320)), goc_ngam())


# ---------- 10. Máy đo tay run: màn hình hiện đường rung ----------
def c_do_run(p="dr"):
    bg = pho_dem(p, 10, lit=0.45) + toi_lop(0.45)
    hand = tay_dt(p, 140, 300, 260, 500, screen=f"url(#{p}screen)")
    d = "M170 560 " + " ".join(f"Q{180 + k * 25 + 12} {560 + (-50 if k % 2 == 0 else 50)} {180 + (k + 1) * 25} 560" for k in range(8))
    wave = f'<path d="{d}" stroke="{G1}" stroke-width="7" fill="none"{RC}/>' + flow(d)
    bars = "".join(f'<rect x="{190 + k * 34}" y="{680 - hh}" width="22" height="{hh}" rx="4" fill="{ORG if hh > 50 else G1}"/>' for k, hh in enumerate((30, 60, 40, 70, 35, 50)))
    return svg(defs(p), bg, hand, g("wave", wave), g("bars", bars))


# ---------- 11. Cầm tay (thanh ngắn) và đặt trên đá (thanh dài) ----------
def da(x, y, w, h):
    return (f'<path d="M{x} {y + h} C{x + 10} {y + 10} {x + w * 0.3:.0f} {y} {x + w * 0.5:.0f} {y} C{x + w * 0.8:.0f} {y} {x + w - 10} {y + 20} {x + w} {y + h}Z" fill="{GR2}"/>'
            f'<path d="M{x + w * 0.2:.0f} {y + h * 0.3:.0f} C{x + w * 0.4:.0f} {y + h * 0.15:.0f} {x + w * 0.6:.0f} {y + h * 0.15:.0f} {x + w * 0.8:.0f} {y + h * 0.3:.0f}" stroke="{GR1}" stroke-width="6" fill="none"{RC}/>')


def doi_dem(p, seed, y0=0, h=960):
    r = random.Random(seed)
    o = f'<rect x="0" y="{y0}" width="540" height="{h}" fill="url(#{p}room)"/>'
    stars = "".join(f'<circle cx="{r.uniform(5, 535):.0f}" cy="{r.uniform(y0 + 10, y0 + h * 0.6):.0f}" r="{r.uniform(1.2, 3.2):.1f}" fill="{W}"/>' for _ in range(int(h / 6)))
    hills = (f'<path d="M0 {y0 + h * 0.62:.0f} C140 {y0 + h * 0.52:.0f} 300 {y0 + h * 0.66:.0f} 540 {y0 + h * 0.56:.0f} L540 {y0 + h} L0 {y0 + h}Z" fill="{G4}"/>'
             f'<path d="M0 {y0 + h * 0.76:.0f} C180 {y0 + h * 0.7:.0f} 360 {y0 + h * 0.8:.0f} 540 {y0 + h * 0.72:.0f} L540 {y0 + h} L0 {y0 + h}Z" fill="{G3}"/>')
    trees = "".join(f'<path d="M{x} {y0 + h * yy:.0f} l-{w} {w * 2.6:.0f} l{w * 2} 0Z" fill="{NAVY}" fill-opacity="0.85"/>' for x, yy, w in ((30, 0.42, 34), (80, 0.5, 26), (500, 0.4, 36), (450, 0.5, 24)))
    return o, stars, hills + trees


def c_vung_lau(p="vl"):
    top = f'<svg x="0" y="0" width="540" height="480" viewBox="0 0 540 960" preserveAspectRatio="xMidYMid slice">' + pho_dem(p, 11, lit=0.4) + toi_lop(0.45) + "</svg>"
    hand = tay_dt(p, 200, 250, 110, 210, screen=GR3)
    bar1 = f'<rect x="60" y="410" width="400" height="26" rx="13" fill="{NAVY}" fill-opacity="0.6" stroke="{W}" stroke-width="4"/><rect x="64" y="414" width="70" height="18" rx="9" fill="{ORG}"/>'
    o2, stars, land = doi_dem(p, 12, 480, 480)
    rock = da(170, 800, 220, 120)
    phone2 = f'<g transform="rotate(-20 280 770)"><rect x="220" y="740" width="120" height="56" rx="12" fill="{GR3}"/><rect x="226" y="746" width="108" height="44" rx="8" fill="url(#{p}screen)"/></g>'
    bar2 = f'<rect x="60" y="900" width="400" height="26" rx="13" fill="{NAVY}" fill-opacity="0.6" stroke="{W}" stroke-width="4"/><rect x="64" y="904" width="360" height="18" rx="9" fill="{G1}"/>'
    div = f'<rect x="0" y="474" width="540" height="12" fill="{W}"/>'
    return svg(defs(p), top, g("hand", hand), bar1, o2, g("stars", stars), land, rock, phone2, g("bar2", bar2), div)


# ---------- 12. Đồi sao: điện thoại trên đá, vòng tiến trình ----------
def c_sao_troi(p="st"):
    o, stars, land = doi_dem(p, 13)
    milky = f'<path d="M-40 520 C120 300 320 260 600 80" stroke="{SL2}" stroke-opacity="0.22" stroke-width="120" fill="none"{RC}/>'
    rock = da(150, 690, 260, 150)
    phone = f'<g transform="rotate(-16 280 660)"><rect x="210" y="630" width="150" height="64" rx="14" fill="{GR3}"/><rect x="217" y="637" width="136" height="50" rx="9" fill="url(#{p}screen)"/><circle cx="345" cy="662" r="8" fill="{NAVY}"/></g>'
    ring = (f'<circle cx="280" cy="520" r="70" fill="none" stroke="{W}" stroke-opacity="0.35" stroke-width="12"/>'
            f'<path d="M280 450 A70 70 0 1 1 210 520" stroke="{ORG}" stroke-width="12" fill="none"{RC}/><circle cx="280" cy="520" r="10" fill="{ORG}"/><path d="M280 520 L280 474 M280 520 L312 520" stroke="{W}" stroke-width="7"{RC}/>')
    meteor = f'<path d="M120 200 L230 250" stroke="{W}" stroke-width="5"{RC}/><circle cx="230" cy="250" r="6" fill="{W}"/>'
    return svg(defs(p), o, milky, g("stars", stars), g("meteor", meteor), land, rock, phone, g("ring", ring))


# ---------- 13. Teaser Wi-Fi: sóng toả xuyên tường ----------
def c_wifi(p="wf"):
    r = random.Random(14)
    wall = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    wall += "".join(f'<rect x="{x}" y="{y}" width="56" height="24" rx="3" fill="{SL2}" fill-opacity="0.35"/>' for y in range(40, 760, 32) for x in range(((y // 32) % 2) * 30 - 20, 560, 62))
    part = f'<rect x="318" y="0" width="40" height="760" fill="{BROWN}"/><rect x="318" y="0" width="12" height="760" fill="{BROWN_D}"/>'
    shelf = f'<rect x="30" y="560" width="220" height="16" fill="{BROWN}"/>' + ke_sach(380, 560, (360,), r, (SAND2, GR3, BROWN_D, SAND))
    router = (f'<rect x="80" y="500" width="130" height="60" rx="14" fill="{W}"/><rect x="96" y="534" width="12" height="8" rx="3" fill="{G1}"/><rect x="116" y="534" width="12" height="8" rx="3" fill="{G1}"/>'
              f'<path d="M100 500 L88 430 M190 500 L202 430" stroke="{GR3}" stroke-width="8"{RC}/>')
    waves = ["", "", ""]
    for k, rad in enumerate((110, 200, 290)):
        waves[k] = f'<path d="M{145 + rad * math.cos(math.radians(-60)):.0f} {500 + rad * math.sin(math.radians(-60)):.0f} A{rad} {rad} 0 0 1 {145 + rad * math.cos(math.radians(40)):.0f} {500 + rad * math.sin(math.radians(40)):.0f}" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>'
    floor = ban_go(p, 760)
    sofa = f'<rect x="380" y="640" width="180" height="120" rx="24" fill="{SL2}"/><rect x="380" y="600" width="180" height="60" rx="20" fill="{SKY1}"/>'
    return svg(defs(p), wall, part, shelf, router, sofa, floor, g("w0", waves[0]), g("w1", waves[1]), g("w2", waves[2]))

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




S = {"A-CHUP-DEM": c_chup_dem(), "A-15-TAM": c_15_tam(), "A-TAY-RUN": c_tay_run(), "A-CAM-BIEN": c_cam_bien(), "A-ANH-NHOE": c_anh_nhoe(),
     "A-ANH-TOI": c_anh_toi(), "A-NHIEU-TAM": c_nhieu_tam(), "A-XEP-KHOP": c_xep_khop(), "A-NHIEU-MO": c_nhieu_mo(), "A-DO-RUN": c_do_run(),
     "A-VUNG-LAU": c_vung_lau(), "A-SAO-TROI": c_sao_troi(), "A-WIFI": c_wifi(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_A = lambda l, sp, per, r=9, col=ORG: {"layer": l, "recipe": "along", "path": "flow", "spacing": sp, "period_s": per, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": col}
MOTION = {
    "A-CHUP-DEM": [_B("stack", 8, 6, 1.6)],
    "A-15-TAM": [_T("c0", 0.35, 0.5), _T("c1", 0.35, 0.6), _T("c2", 0.35, 0.7), _B("arrow", 8, 0, 0.6), _P("final", 0.6, 1.0)],
    "A-TAY-RUN": [_B("hand", 6, 8, 0.25), _T("marks", 0.2, 0.5)],
    "A-CAM-BIEN": [_A("rays", 60, 0.8, 9, "#F2D49B"), _P("cells", 0.4, 1.2)],
    "A-ANH-NHOE": [_B("ghost", 3, 10, 0.8)],
    "A-ANH-TOI": [_T("noise", 0.3, 0.25)],
    "A-NHIEU-TAM": [_B("photos", 4, 6, 0.7)],
    "A-XEP-KHOP": [_B("slideL", 0, 30, 1.2), _B("slideR", 0, 30, 1.2), _P("x", 0.3, 0.7)],
    "A-NHIEU-MO": [_P("noise", 0.05, 1.2), _B("car", 0, 60, 2.4)],
    "A-DO-RUN": [_A("wave", 70, 0.6, 9, "#FFFFFF"), _T("bars", 0.3, 0.4)],
    "A-VUNG-LAU": [_B("hand", 4, 6, 0.25), _T("stars", 0.3, 1.4), _P("bar2", 0.5, 1.2)],
    "A-SAO-TROI": [_T("stars", 0.2, 0.9), _P("ring", 0.2, 1.0), _B("meteor", 40, 90, 1.8)],
    "A-WIFI": [_P("w0", 0.15, 0.9), _P("w1", 0.15, 1.1), _P("w2", 0.15, 1.3)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
