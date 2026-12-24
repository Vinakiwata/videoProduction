"""Cảnh (kind=scene) cho 'Wi-Fi là ánh sáng mà mắt bạn không nhìn thấy'. Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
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



# ---------- Sóng ----------
def sin_d(x0, y0, x1, amp, wl, decay=0.0, vertical=False):
    """Đường sin từ x0 tới x1 quanh y0 (hoặc dọc nếu vertical). decay: biên độ giảm tuyến tính tới (1-decay)."""
    n = max(12, int(abs(x1 - x0) / (wl / 8)))
    pts = []
    for k in range(n + 1):
        u = k / n
        x = x0 + (x1 - x0) * u
        a = amp * (1 - decay * u)
        y = y0 + a * math.sin(2 * math.pi * (x - x0) / wl)
        pts.append((y, x) if vertical else (x, y))
    return "M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in pts)


def cung(cx, cy, r, a0=-38, a1=38, col=ORG, w=14, op=1.0):
    x0, y0 = cx + r * math.cos(math.radians(a0)), cy + r * math.sin(math.radians(a0))
    x1, y1 = cx + r * math.cos(math.radians(a1)), cy + r * math.sin(math.radians(a1))
    return f'<path d="M{x0:.0f} {y0:.0f} A{r} {r} 0 0 1 {x1:.0f} {y1:.0f}" stroke="{col}" stroke-width="{w}" stroke-opacity="{op}" fill="none"{RC}/>'


def bo_phat(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-60" y="-24" width="120" height="48" rx="12" fill="{W}"/>'
            f'<rect x="-44" y="2" width="10" height="7" rx="3" fill="{G1}"/><rect x="-28" y="2" width="10" height="7" rx="3" fill="{G1}"/>'
            f'<path d="M-44 -24 L-54 -86 M44 -24 L54 -86" stroke="{GR3}" stroke-width="8"{RC}/></g>')


def tuong_gach(x, y, w, h, seed=1):
    r = random.Random(seed)
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{RED_D}"/>'
    for rr, yy in enumerate(range(y, y + h, 26)):
        off = (rr % 2) * 24
        for xx in range(x - off, x + w, 48):
            o += f'<rect x="{max(xx, x) + 2}" y="{yy + 2}" width="{min(44, x + w - max(xx, x) - 4)}" height="22" rx="3" fill="{r.choice((BROWN, RED_D, BROWN_D))}" fill-opacity="0.9"/>'
    return o


def phong(p, col1=SL2, col2=SKY1, floor=800):
    return (f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
            + f'<rect x="0" y="0" width="540" height="40" fill="{W}" fill-opacity="0.25"/>'
            + ban_go(p, floor))


def den_ban(x, y):
    return (f'<rect x="{x - 40}" y="{y + 70}" width="80" height="12" rx="5" fill="{GR3}"/><path d="M{x} {y + 70} L{x} {y}" stroke="{GR3}" stroke-width="8"/>'
            f'<path d="M{x - 30} {y} L{x + 30} {y} L{x + 44} {y - 46} L{x - 16} {y - 46}Z" fill="{SAND2}"/>')


def bep(p, r):
    o = f'<rect width="540" height="960" fill="{SL2}"/>'
    o += "".join(f'<rect x="{x}" y="{y}" width="58" height="58" rx="4" fill="{W}" fill-opacity="0.55"/>' for y in range(180, 640, 62) for x in range(-20, 560, 62))
    o += f'<rect x="0" y="0" width="540" height="170" fill="{BROWN}"/>' + "".join(f'<rect x="{x}" y="10" width="120" height="150" rx="8" fill="{BROWN_D}" fill-opacity="0.5"/><circle cx="{x + 100}" cy="140" r="6" fill="{SAND}"/>' for x in (10, 140, 270, 400))
    o += f'<rect x="0" y="640" width="540" height="26" fill="{SAND2}"/><rect x="0" y="666" width="540" height="294" fill="{BROWN}"/>'
    o += "".join(f'<rect x="{x}" y="690" width="120" height="200" rx="8" fill="{BROWN_D}" fill-opacity="0.5"/><circle cx="{x + 100}" cy="720" r="6" fill="{SAND}"/>' for x in (10, 140, 270, 400))
    # vân gỗ trên tủ, móc treo đồ dưới tủ trên, sàn gạch dải dưới (luật kín khung: hai dải trên/dưới không phẳng)
    o += "".join(f'<path d="M{x} {y} q30 {r.uniform(-6, 6):.0f} 70 0" stroke="{SAND2}" stroke-opacity="0.35" stroke-width="3" fill="none"/>' for x in range(0, 540, 45) for y in (40, 95, 720, 820))
    o += "".join(f'<path d="M{x} 170 L{x} 200" stroke="{GR3}" stroke-width="3"/><circle cx="{x}" cy="{212 + (k % 2) * 10}" r="{12 + (k % 3) * 4}" fill="{(GR1, ORG, SAND2)[k % 3]}"/>' for k, x in enumerate(range(40, 540, 90)))
    o += f'<rect x="0" y="890" width="540" height="70" fill="{SAND2}"/>' + "".join(f'<rect x="{x}" y="{y}" width="58" height="30" fill="{SAND if (x // 60 + y // 32) % 2 else BROWN}" fill-opacity="0.55"/>' for x in range(0, 540, 60) for y in (894, 928))
    return o


def lo_vs(x, y, w=220, h=170, glow=False):
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{GR2}"/><rect x="{x + 14}" y="{y + 16}" width="{w * 0.66:.0f}" height="{h - 32}" rx="8" fill="{SAND if glow else GR3}" fill-opacity="{0.8 if glow else 1}"/>'
         + "".join(f'<circle cx="{x + 24 + i * 14}" cy="{y + 26 + j * 14}" r="3" fill="{NAVY}" fill-opacity="0.45"/>' for i in range(int(w * 0.66 / 14) - 1) for j in range(int((h - 32) / 14) - 1))
         + f'<rect x="{x + w * 0.74:.0f}" y="{y + 20}" width="{w * 0.2:.0f}" height="40" rx="5" fill="{NAVY}"/><circle cx="{x + w * 0.84:.0f}" cy="{y + 100}" r="14" fill="{GR1}"/>')
    return o


# ---------- 1. Nhà cắt đôi: đèn dừng ở tường, Wi-Fi xuyên qua ----------
def c_nha_cat(p="nc"):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect x="0" y="0" width="250" height="800" fill="{SAND}" fill-opacity="0.18"/>'
    o += ke_sach(-10, 100, (300,), random.Random(1), (SAND2, BROWN_D, GR3, SAND))
    o += ban_go(p, 800)
    o += tuong_gach(250, 0, 54, 800)
    o += f'<rect x="10" y="380" width="200" height="14" fill="{BROWN}"/>' + bo_phat(110, 354)
    o += f'<rect x="10" y="600" width="170" height="200" fill="{BROWN}"/><rect x="10" y="600" width="170" height="14" fill="{BROWN_D}"/>' + den_ban(80, 520)
    beam = f'<path d="M110 500 L250 430 L250 700 L130 570Z" fill="{SAND}" fill-opacity="0.45"/>'
    sofa = (f'<rect x="330" y="660" width="230" height="140" rx="26" fill="{SL3 if False else SKY1}"/><rect x="320" y="620" width="240" height="70" rx="24" fill="{SL2}"/>'
            + dien_thoai(p, 420, 560, 70, 130))
    waves = [cung(110, 330, r, -20, 42, ORG, 14) for r in (90, 170, 250, 330, 410)]
    return svg(defs(p), o, g("beam", beam), sofa, *[g(f"w{k}", w) for k, w in enumerate(waves)])


# ---------- 2. Hai con sóng chạy song song ----------
def c_hai_song(p="hs"):
    o = phong(p, floor=780)
    o += "".join(f'<rect x="{x}" y="250" width="90" height="70" rx="6" fill="{W}" stroke="{BROWN}" stroke-width="8"/>' for x in (-20, 220, 470))
    o += bo_phat(70, 420, 0.8) + f'<circle cx="60" cy="620" r="34" fill="{SAND}"/><rect x="48" y="652" width="24" height="22" rx="4" fill="{GR2}"/>'
    flag = "".join(f'<rect x="{470 + (i % 2) * 18}" y="{330 + j * 18}" width="18" height="18" fill="{W if (i + j) % 2 else NAVY}"/>' for j in range(22) for i in range(2))
    d1 = sin_d(120, 420, 465, 46, 170)
    d2 = sin_d(100, 620, 465, 14, 26)
    l1 = f'<path d="{d1}" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>'
    l2 = f'<path d="{d2}" stroke="{SAND}" stroke-width="6" fill="none"{RC}/>'
    return svg(defs(p), o, flag, l1, l2, g("run1", flow(d1)), g("run2", flow(d2)))


# ---------- 3. Tường gạch: ánh sáng dừng, Wi-Fi đi qua ----------
def c_tuong(p="tg"):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + ban_go(p, 820)
    o += f'<rect x="0" y="0" width="220" height="820" fill="{SAND}" fill-opacity="0.15"/>'
    o += tuong_gach(220, 0, 100, 820, 3)
    beam = f'<path d="M0 360 L220 300 L220 620 L0 560Z" fill="{SAND}" fill-opacity="0.5"/>' + "".join(f'<path d="M216 {y} L{150} {y + 30}" stroke="{SAND}" stroke-width="6"{RC}/>' for y in (360, 440, 520))
    waves = [cung(-60, 460, r, -28, 28, ORG, 14) for r in (180, 280, 380, 480)]
    ruler = (f'<rect x="60" y="720" width="420" height="56" rx="8" fill="{SAND2}"/>' + "".join(f'<path d="M{80 + k * 20} 720 L{80 + k * 20} {742 if k % 5 else 756}" stroke="{BROWN_D}" stroke-width="3"/>' for k in range(20)))
    return svg(defs(p), o, g("beam", beam), *[g(f"w{k}", w) for k, w in enumerate(waves)], g("ruler", ruler))


# ---------- 4–5. Bàn gỗ: kính lúp soi sóng ánh sáng; sóng Wi-Fi dài bằng bút chì ----------
def tuong_ban(p, seed):
    r = random.Random(seed)
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + ke_sach(-10, 120, (330,), r) + ke_sach(420, 560, (330,), r)
    o += f'<rect x="170" y="250" width="200" height="150" rx="8" fill="{SL2}" stroke="{BROWN}" stroke-width="10"/><path d="M270 250 L270 400" stroke="{BROWN}" stroke-width="6"/>'
    o += f'<rect x="0" y="0" width="540" height="30" fill="{W}" fill-opacity="0.5"/><path d="M270 30 L270 70" stroke="{GR3}" stroke-width="4"/><path d="M240 70 L300 70 L320 104 L220 104Z" fill="{SAND2}"/>'
    o += "".join(f'<rect x="{x}" y="40" width="{r.choice((50, 70))}" height="{r.choice((50, 64))}" rx="4" fill="{W}" stroke="{BROWN}" stroke-width="6"/>' for x in (20, 120, 380, 470))
    return o + ban_go(p, 520)


def thuoc(y, x0=0, x1=540, step=18):
    return (f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="64" fill="{SAND2}"/>'
            + "".join(f'<path d="M{x} {y} L{x} {y + (30 if (x // step) % 5 == 0 else 16)}" stroke="{BROWN_D}" stroke-width="3"/>' for x in range(x0 + 6, x1, step)))


def c_kinh_lup(p="kl"):
    o = tuong_ban(p, 4) + thuoc(640)
    cx, cy, R = 250, 640, 160
    lens = f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{SAND2}"/>' + "".join(f'<path d="M{x} {cy - 160} L{x} {cy - 40}" stroke="{BROWN_D}" stroke-width="8"/>' for x in (130, 370))
    wave = f'<path d="{sin_d(cx - 140, cy + 40, cx + 140, 10, 9)}" stroke="{ORG}" stroke-width="3" fill="none"/>'
    rim = (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{GR3}" stroke-width="22"/><path d="M{cx + 115} {cy + 115} L{cx + 210} {cy + 240}" stroke="{BROWN_D}" stroke-width="40"{RC}/>'
           f'<path d="M{cx - 100} {cy - 100} A140 140 0 0 1 {cx + 30} {cy - 140}" stroke="{W}" stroke-opacity="0.5" stroke-width="12" fill="none"{RC}/>')
    return svg(defs(p), o, lens, g("wave", wave), rim)


def but_chi(x0, x1, y):
    return (f'<rect x="{x0 + 30}" y="{y - 20}" width="{x1 - x0 - 90}" height="40" fill="{SAND2}"/><rect x="{x0 + 30}" y="{y - 20}" width="{x1 - x0 - 90}" height="12" fill="{W}" fill-opacity="0.4"/>'
            f'<rect x="{x0}" y="{y - 20}" width="34" height="40" rx="8" fill="{RED}"/><rect x="{x0 + 28}" y="{y - 20}" width="12" height="40" fill="{GR1}"/>'
            f'<path d="M{x1 - 60} {y - 20} L{x1} {y} L{x1 - 60} {y + 20}Z" fill="{SAND}"/><path d="M{x1 - 18} {y - 6} L{x1} {y} L{x1 - 18} {y + 6}Z" fill="{GR3}"/>')


def c_but_chi(p="bc"):
    o = tuong_ban(p, 5) + thuoc(820, 0, 540, 20)
    pen = but_chi(90, 450, 700)
    d = sin_d(90, 600, 450, 60, 360)
    wave = f'<path d="{d}" stroke="{ORG}" stroke-width="14" fill="none"{RC}/>' + f'<path d="M90 560 L90 740 M450 560 L450 740" stroke="{W}" stroke-width="5" stroke-dasharray="10 8"/>'
    return svg(defs(p), o, pen, g("wave", wave), g("run", flow(d)))


# ---------- 6. Tường gạch và cửa gỗ: sóng ngắn dội, sóng dài đi qua nhỏ dần ----------
def c_vat_lieu(p="vl"):
    o = phong(p, floor=820) + tuong_gach(160, 240, 56, 580, 6)
    door = (f'<rect x="340" y="240" width="60" height="580" fill="{BROWN}"/>' + "".join(f'<rect x="346" y="{y}" width="48" height="160" rx="6" fill="{BROWN_D}" fill-opacity="0.6"/>' for y in (270, 460, 640))
            + f'<circle cx="388" cy="540" r="7" fill="{SAND}"/>')
    d = sin_d(20, 520, 530, 70, 200, decay=0.55)
    long = f'<path d="{d}" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>'
    short = (f'<path d="{sin_d(20, 380, 158, 10, 18)}" stroke="{SAND}" stroke-width="5" fill="none"/>'
             + f'<path d="{sin_d(20, 680, 158, 10, 18)}" stroke="{SAND}" stroke-width="5" fill="none"/>'
             + "".join(f'<path d="M156 {y} L110 {y + 26}" stroke="{SAND}" stroke-width="5"{RC}/>' for y in (370, 670)))
    return svg(defs(p), o, door, long, g("short", short), g("run", flow(d)))


# ---------- 7. Tấm kim loại: sóng dội ngược ----------
def c_kim_loai(p="kl2"):
    o = phong(p, floor=820) + bo_phat(80, 520, 0.9)
    sheet = (f'<rect x="300" y="240" width="56" height="580" rx="6" fill="{GR1}"/><rect x="306" y="250" width="14" height="560" fill="{W}" fill-opacity="0.6"/>'
             f'<rect x="300" y="240" width="56" height="580" rx="6" fill="none" stroke="{GR3}" stroke-width="6"/>')
    inc = [cung(80, 500, r, -30, 30, ORG, 14) for r in (80, 150, 210)]
    back = [cung(520, 500, r, 150, 210, ORG, 10, 0.6) for r in (180, 240)]
    ph = dien_thoai(p, 420, 600, 70, 130) + f'<path d="M440 640 L472 672 M472 640 L440 672" stroke="{RED}" stroke-width="6"{RC}/>'
    return svg(defs(p), o, sheet, ph, *[g(f"w{k}", w) for k, w in enumerate(inc)], g("back", *back))


# ---------- 8. Bê tông cốt thép, tủ sắt, gương: sóng nhỏ dần ----------
def c_be_tong(p="bt"):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + ban_go(p, 840)
    conc = f'<rect x="0" y="270" width="540" height="140" fill="{GR1}"/>' + "".join(f'<path d="M0 {y} L540 {y}" stroke="{GR3}" stroke-width="6"/>' for y in (300, 340, 380)) + "".join(f'<path d="M{x} 270 L{x} 410" stroke="{GR3}" stroke-width="6"/>' for x in range(30, 540, 60))
    cab = f'<rect x="0" y="460" width="540" height="160" fill="{GR2}"/>' + "".join(f'<rect x="{x}" y="470" width="120" height="140" rx="6" fill="{GR1}" fill-opacity="0.5"/><rect x="{x + 96}" y="520" width="10" height="40" rx="3" fill="{GR3}"/>' for x in (10, 140, 270, 400))
    mir = f'<rect x="0" y="670" width="540" height="150" fill="{BROWN}"/><rect x="16" y="680" width="508" height="130" fill="{SL2}"/><path d="M60 800 L160 690 M120 800 L220 690" stroke="{W}" stroke-width="14" stroke-opacity="0.6"/>'
    d = sin_d(250, 270, 920, 80, 120, decay=0.9, vertical=True)
    wave = f'<path d="{d}" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>'
    return svg(defs(p), o, conc, cab, mir, wave, g("run", flow(d)))


# ---------- 9. Bếp: lò vi sóng và bộ phát cùng toả sóng ----------
def c_bep(p="bp"):
    o = bep(p, random.Random(9)) + lo_vs(40, 470) + f'<rect x="360" y="440" width="170" height="14" fill="{BROWN}"/>' + bo_phat(445, 414, 0.8)
    m = [cung(150, 555, r, -70, -20, ORG, 12) for r in (130, 190)]
    rr = [cung(445, 400, r, 200, 250, ORG, 12) for r in (110, 170)]
    return svg(defs(p), o, g("m", *m), g("r", *rr))


# ---------- 10. Mặt cắt lò vi sóng: sóng dội trong vỏ kim loại ----------
def c_lo_cat(p="lc"):
    o = bep(p, random.Random(10))
    box = (f'<rect x="50" y="300" width="440" height="340" rx="24" fill="{GR2}"/><rect x="74" y="324" width="300" height="292" rx="12" fill="{GR3}"/>'
           f'<rect x="392" y="330" width="80" height="80" rx="8" fill="{NAVY}"/><circle cx="432" cy="470" r="22" fill="{GR1}"/>'
           + "".join(f'<circle cx="{392 + i * 16}" cy="{540 + j * 16}" r="4" fill="{NAVY}" fill-opacity="0.6"/>' for i in range(5) for j in range(5)))
    d = "M90 340 L360 420 L90 500 L360 580 L90 600"
    zig = f'<path d="{d}" stroke="{ORG}" stroke-width="6" stroke-dasharray="14 10" fill="none"{RC}/>'
    bowl = f'<ellipse cx="224" cy="600" rx="110" ry="14" fill="{GR1}"/><path d="M164 556 Q224 610 284 556Z" fill="{W}"/><ellipse cx="224" cy="556" rx="60" ry="10" fill="{SAND2}"/>'
    steam = "".join(f'<path d="M{x} 540 q14 -20 0 -40 q-14 -20 0 -40" stroke="{W}" stroke-opacity="0.8" stroke-width="6" fill="none"{RC}/>' for x in (200, 224, 248))
    return svg(defs(p), o, box, zig, bowl, g("steam", steam), g("run", flow(d)))


# ---------- 11. Lò đang chạy, Wi-Fi điện thoại chập chờn ----------
def c_chap_chon(p="cc"):
    o = bep(p, random.Random(11)) + lo_vs(30, 470, glow=True)
    glow = f'<rect x="44" y="486" width="145" height="138" rx="8" fill="{SAND}" fill-opacity="0.6"/>'
    ph = dien_thoai(p, 330, 380, 150, 270)
    wifi = "".join(cung(405, 520, r, 225, 315, W, 10) for r in (24, 46, 68)) + f'<circle cx="405" cy="520" r="7" fill="{W}"/>'
    spin = f'<circle cx="405" cy="590" r="22" fill="none" stroke="{W}" stroke-opacity="0.35" stroke-width="7"/><path d="M405 568 A22 22 0 0 1 427 590" stroke="{W}" stroke-width="7" fill="none"{RC}/>'
    return svg(defs(p), o, g("glow", glow), ph, g("wifi", wifi), g("spin", spin))


# ---------- 12. Teaser: lướt video trong phòng tối ----------
def c_luot(p="lu"):
    r = random.Random(12)
    o = f'<rect width="540" height="960" fill="url(#{p}room)"/>'
    o += f'<rect x="-10" y="220" width="190" height="240" rx="8" fill="{SEA2}" stroke="{BROWN}" stroke-width="12"/><circle cx="120" cy="280" r="22" fill="{SAND}"/>'
    o += "".join(f'<circle cx="{r.uniform(0, 170):.0f}" cy="{r.uniform(240, 440):.0f}" r="2.4" fill="{W}"/>' for _ in range(10))
    o += f'<path d="M-20 760 L560 740 L560 960 L-20 960Z" fill="{SEA}"/><path d="M-20 760 C120 700 300 700 560 740" fill="{W}" fill-opacity="0.8"/>'
    hand = tay_dt(p, 150, 300, 240, 470, screen=NAVY)
    cards = "".join(f'<rect x="172" y="{330 + k * 140}" width="196" height="124" rx="12" fill="{c}"/><path d="M256 {372 + k * 140} L256 {412 + k * 140} L290 {392 + k * 140}Z" fill="{W}"/>' for k, c in enumerate((ORG, SKY1, G2)))
    clip = f'<clipPath id="{p}scr"><rect x="164" y="314" width="212" height="442" rx="24"/></clipPath>'
    return svg(defs(p), o, hand, f'<defs>{clip}</defs><g clip-path="url(#{p}scr)">' + g("cards", cards) + "</g>")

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





S = {"A-NHA-CAT": c_nha_cat(), "A-HAI-SONG": c_hai_song(), "A-TUONG": c_tuong(), "A-KINH-LUP": c_kinh_lup(), "A-BUT-CHI": c_but_chi(),
     "A-VAT-LIEU": c_vat_lieu(), "A-KIM-LOAI": c_kim_loai(), "A-BE-TONG": c_be_tong(), "A-BEP": c_bep(), "A-LO-CAT": c_lo_cat(),
     "A-CHAP-CHON": c_chap_chon(), "A-LUOT": c_luot(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_A = lambda l, sp, per, r=9, col=W: {"layer": l, "recipe": "along", "path": "flow", "spacing": sp, "period_s": per, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": col}
_W = lambda n, base=0.9: [_P(f"w{k}", 0.15, base + 0.15 * k) for k in range(n)]
MOTION = {
    "A-NHA-CAT": _W(5) + [_P("beam", 0.6, 1.6)],
    "A-HAI-SONG": [_A("run1", 120, 0.9, 11), _A("run2", 60, 0.9, 8)],
    "A-TUONG": _W(4) + [_T("beam", 0.5, 0.7), _P("ruler", 0.5, 1.0)],
    "A-KINH-LUP": [_T("wave", 0.3, 0.5)],
    "A-BUT-CHI": [_P("wave", 0.5, 1.2), _A("run", 90, 1.0, 10)],
    "A-VAT-LIEU": [_A("run", 80, 1.2, 10), _T("short", 0.2, 0.5)],
    "A-KIM-LOAI": _W(3) + [_P("back", 0.1, 0.9)],
    "A-BE-TONG": [_A("run", 70, 1.0, 10)],
    "A-BEP": [_P("m", 0.15, 0.9), _P("r", 0.15, 1.1)],
    "A-LO-CAT": [_A("run", 60, 0.8, 9, "#FF7A2F"), _B("steam", 10, 0, 1.0)],
    "A-CHAP-CHON": [_T("wifi", 0.1, 0.6), _P("glow", 0.5, 0.8), {"layer": "spin", "recipe": "rotate", "center": [405, 590], "period_s": 1.0}],
    "A-LUOT": [_B("cards", 40, 0, 1.2)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
