"""Cảnh (kind=scene) cho 'Hải sâm phun ruột để thoát thân'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Hải sâm vẽ như con thật: thân dài hình xúc xích, lưng nâu sẫm có gai thịt hình nón, bụng nhạt có ba hàng chân ống,
đầu có vòng xúc tu phân nhánh quanh miệng, đuôi có lỗ hậu môn. Cách dẫn hình tập này: góc nhìn của con cua."""
import math
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
GRASS, GRASS2, GRASS3 = "#5AA84C", "#2F7A3A", "#7CC36A"
BLUE, SEA, SEA2 = "#3FA7E0", "#1F7FC4", "#145A9E"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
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
    return (f'<defs><linearGradient id="{p}sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="0.55" stop-color="{SEA}"/><stop offset="1" stop-color="{SEA2}"/></linearGradient>'
            f'<linearGradient id="{p}sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<linearGradient id="{p}body" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN_D}"/><stop offset="0.6" stop-color="{BROWN}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<linearGradient id="{p}in" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND2}"/><stop offset="1" stop-color="{SAND}"/></linearGradient>'
            f'<radialGradient id="{p}crab" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="{ORG}"/><stop offset="0.6" stop-color="{RED}"/><stop offset="1" stop-color="{RED_D}"/></radialGradient>'
            f'<linearGradient id="{p}liz" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GRASS3}"/><stop offset="1" stop-color="{GRASS2}"/></linearGradient>'
            '</defs>')


def bien(p, bed=700):
    """Đáy biển cát: nước xanh, tia nắng, cát gợn, vài cụm cỏ biển."""
    o = f'<rect width="540" height="960" fill="url(#{p}sea)"/>'
    o += "".join(f'<path d="M{x} 0 L{x + 50} 0 L{x + 140} {bed} L{x + 80} {bed}Z" fill="{W}" fill-opacity="0.08"/>' for x in (40, 250, 410))
    o += f'<path d="M0 {bed} C160 {bed - 30} 340 {bed + 20} 540 {bed - 10} L540 960 L0 960Z" fill="url(#{p}sand)"/>'
    o += "".join(f'<path d="M{x} {bed + 60 + (x % 3) * 30} q30 -12 60 0" stroke="{SAND2}" stroke-width="5" fill="none"{RC}/>' for x in (40, 180, 320, 430))
    for x, h in ((30, 80), (60, 120), (500, 100), (520, 70)):
        o += f'<path d="M{x} {bed + 10} C{x - 16} {bed - h * 0.5:.0f} {x + 16} {bed - h * 0.8:.0f} {x} {bed - h}" stroke="{GRASS2}" stroke-width="9" fill="none"{RC}/>'
    return o


def bong(n=6, seed=1):
    return "".join(f'<circle cx="{(i * 97 + seed * 53) % 500 + 20}" cy="{(i * 151 + seed * 31) % 500 + 260}" r="{4 + (i + seed) % 5}" fill="{W}" fill-opacity="0.35"/>' for i in range(n))


def hs(p, x, y, s=1.0, flip=False, squeeze=0.0, tent=True):
    """Hải sâm nhìn nghiêng, đầu bên trái, đuôi bên phải (flip: ngược). squeeze 0..1: co ngắn, phồng cao, vòng cơ hằn rõ.
    Gốc toạ độ: giữa bụng. Thân dài 340, cao 110."""
    L = 380 * (1 - 0.18 * squeeze)
    H = 96 * (1 + 0.3 * squeeze)
    x0, x1 = -L / 2, L / 2
    top = (f"M{x0:.0f} {-H * 0.15:.0f} C{x0 + 4:.0f} {-H * 0.55:.0f} {x0 + L * 0.12:.0f} {-H * 0.8:.0f} {x0 + L * 0.3:.0f} {-H * 0.92:.0f} "
           f"C{x0 + L * 0.45:.0f} {-H * 1.02:.0f} {x1 - L * 0.3:.0f} {-H * 1.02:.0f} {x1 - L * 0.12:.0f} {-H * 0.86:.0f} C{x1 + 6:.0f} {-H * 0.7:.0f} {x1 + 8:.0f} {-H * 0.35:.0f} {x1:.0f} {-H * 0.15:.0f}")
    body = f'<path d="{top} C{x1 - 4:.0f} 8 {x1 - 26:.0f} 14 {x1 - 50:.0f} 14 L{x0 + 40:.0f} 14 C{x0 + 14:.0f} 14 {x0 + 2:.0f} 6 {x0:.0f} {-H * 0.15:.0f}Z" fill="url(#{p}body)"/>'
    # mặt bụng nhạt + ba hàng chân ống
    belly = f'<path d="M{x0 + 26:.0f} 2 C{x0 + 60:.0f} 16 {x1 - 60:.0f} 16 {x1 - 34:.0f} 2" stroke="{SAND}" stroke-width="10" fill="none"{RC}/>'
    feet = "".join(f'<path d="M{x0 + 40 + k * (L - 80) / 13:.0f} 12 l{(k % 2) * 2 - 1} 12" stroke="{SAND}" stroke-width="6"{RC}/>' for k in range(14))
    # gai thịt hình nón trên lưng, hai hàng so le, có đốm sẫm ở đỉnh
    pap = ""
    for k in range(13):
        t = (k + 0.5) / 13
        px = x0 + L * 0.08 + t * L * 0.84
        py = -H * (0.97 - 1.1 * (t - 0.5) ** 2) + (2 if k % 2 else 22)
        h = 18 - abs(t - 0.5) * 10
        pap += f'<path d="M{px - 9:.0f} {py + 6:.0f} L{px:.0f} {py - h:.0f} L{px + 9:.0f} {py + 6:.0f}Z" fill="{BROWN}"/><circle cx="{px:.0f}" cy="{py - h + 2:.0f}" r="3.5" fill="{SAND2}"/>'
    # đốm sần dọc sườn
    spots = "".join(f'<circle cx="{x0 + 40 + k * (L - 80) / 11:.0f}" cy="{-H * 0.45 + (k % 3) * 12:.0f}" r="5" fill="{BROWN_D}" fill-opacity="0.55"/>' for k in range(12))
    rings = ""
    if squeeze > 0:
        rings = "".join(f'<path d="M{x0 + L * k / 6:.0f} {-H * 0.95:.0f} C{x0 + L * k / 6 - 8:.0f} {-H * 0.5:.0f} {x0 + L * k / 6 - 8:.0f} {-H * 0.2:.0f} {x0 + L * k / 6:.0f} 10" stroke="{BROWN_D}" stroke-opacity="{0.5 * squeeze + 0.2:.2f}" stroke-width="6" fill="none"{RC}/>' for k in range(1, 6))
    hl = f'<path d="M{x0 + 40:.0f} {-H * 0.78:.0f} C{x0 + L * 0.3:.0f} {-H * 0.95:.0f} {x1 - L * 0.3:.0f} {-H * 0.95:.0f} {x1 - 40:.0f} {-H * 0.75:.0f}" stroke="{SAND2}" stroke-opacity="0.35" stroke-width="8" fill="none"{RC}/>'
    # đầu: vòng xúc tu phân nhánh (dạng chổi) quanh miệng
    te = ""
    if tent:
        for k in range(6):
            a = math.radians(150 + k * 14)
            bx, by = x0 + 6, -H * 0.4
            ex, ey = bx + 46 * math.cos(a), by + 46 * math.sin(a) * 1.2
            te += f'<path d="M{bx:.0f} {by:.0f} L{ex:.0f} {ey:.0f}" stroke="{SAND2}" stroke-width="7"{RC}/>'
            te += "".join(f'<circle cx="{ex + dx:.0f}" cy="{ey + dy:.0f}" r="5" fill="{SAND}"/>' for dx, dy in ((-6, -4), (4, -7), (0, 5)))
    anus = f'<ellipse cx="{x1 - 4:.0f}" cy="{-H * 0.38:.0f}" rx="7" ry="11" fill="{BROWN_D}"/>'
    sh = f'<ellipse cx="0" cy="24" rx="{L * 0.5:.0f}" ry="12" fill="{NAVY}" fill-opacity="0.25"/>'
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{sh}{te}{body}{spots}{rings}{hl}{pap}{belly}{feet}{anus}</g>'


def hau_mon(p, x, y, s=1.0, flip=False, squeeze=0.0):
    """Toạ độ lỗ hậu môn của hs() cùng tham số."""
    L = 380 * (1 - 0.18 * squeeze)
    H = 96 * (1 + 0.3 * squeeze)
    ax = (L / 2 - 4) * s
    return (x - ax if flip else x + ax), y - H * 0.38 * s


def ruot(x, y, s=1.0, n=4, dirx=1, seed=0):
    """Chùm ruột bị phun ra: ống mềm màu kem cuộn vòng, nếp hằn, vài đoạn cam nhạt."""
    o = ""
    for k in range(n):
        r = 26 + (k * 7 + seed * 5) % 18
        cx_ = dirx * (40 + k * 34)
        cy_ = (k % 2) * 30 - 10 + seed * 4
        o += f'<path d="M{cx_ - dirx * 34:.0f} {cy_ - 10:.0f} C{cx_:.0f} {cy_ - r * 1.6:.0f} {cx_ + dirx * r * 1.4:.0f} {cy_ + r * 0.4:.0f} {cx_:.0f} {cy_ + r:.0f} C{cx_ - dirx * r:.0f} {cy_ + r:.0f} {cx_ - dirx * r * 0.6:.0f} {cy_ - r * 0.6:.0f} {cx_ + dirx * 12:.0f} {cy_ - 4:.0f}" stroke="{SAND2}" stroke-width="22" fill="none"{RC}/>'
        o += f'<path d="M{cx_ - dirx * 34:.0f} {cy_ - 10:.0f} C{cx_:.0f} {cy_ - r * 1.6:.0f} {cx_ + dirx * r * 1.4:.0f} {cy_ + r * 0.4:.0f} {cx_:.0f} {cy_ + r:.0f}" stroke="{SAND}" stroke-width="10" fill="none"{RC}/>'
        o += f'<circle cx="{cx_ + dirx * r * 0.7:.0f}" cy="{cy_ + 2:.0f}" r="6" fill="{ORG}" fill-opacity="0.55"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def soi(x, y, length=1.0, dirx=1, n=9, spread=150):
    """Sợi trắng dính (ống Cuvier) bung ra thành chùm, dài theo length 0..1."""
    o = ""
    for k in range(n):
        ang = math.radians(-spread / 2 + k * spread / (n - 1))
        ln = (80 + 260 * length) * (0.8 + 0.25 * ((k * 37) % 5) / 4)
        ex, ey = x + dirx * ln * math.cos(ang), y + ln * math.sin(ang) * 0.7
        mx, my = x + dirx * ln * 0.5 * math.cos(ang) + (k % 2) * 16 - 8, y + ln * 0.5 * math.sin(ang) * 0.7 - 14
        o += f'<path d="M{x:.0f} {y:.0f} Q{mx:.0f} {my:.0f} {ex:.0f} {ey:.0f}" stroke="{W}" stroke-width="7" fill="none"{RC}/>'
        o += f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="5" fill="{W}"/>'
    return o


def cua(p, x, y, s=1.0, flip=False, claw_up=0.0):
    """Cua đỏ nhìn chếch trước: mai rộng có gai mép, hai càng to, bốn cặp chân đốt, mắt cuống."""
    o = ""
    for side in (-1, 1):
        for k in range(4):
            bx, by = side * 70, 4 + k * 12
            o += f'<path d="M{bx} {by} L{side * (110 + k * 6)} {by - 16 + k * 4} L{side * (128 + k * 8)} {by + 34 + k * 6}" stroke="{RED_D}" stroke-width="11" fill="none"{RC}/>'
    lift = 40 * claw_up
    for side in (-1, 1):
        o += (f'<path d="M{side * 60} -10 C{side * 100} {-30 - lift:.0f} {side * 120} {-60 - lift:.0f} {side * 100} {-84 - lift:.0f}" stroke="{RED}" stroke-width="20" fill="none"{RC}/>'
              f'<path d="M{side * 100} {-84 - lift:.0f} C{side * 70} {-120 - lift:.0f} {side * 120} {-150 - lift:.0f} {side * 140} {-110 - lift:.0f} C{side * 150} {-90 - lift:.0f} {side * 124} {-76 - lift:.0f} {side * 100} {-84 - lift:.0f}Z" fill="url(#{p}crab)"/>'
              f'<path d="M{side * 112} {-112 - lift:.0f} L{side * 130} {-102 - lift:.0f}" stroke="{RED_D}" stroke-width="5"{RC}/>')
    o += f'<path d="M-86 0 C-90 -50 -40 -66 0 -66 C40 -66 90 -50 86 0 C80 34 40 44 0 44 C-40 44 -80 34 -86 0Z" fill="url(#{p}crab)"/>'
    o += "".join(f'<circle cx="{sx * (70 + k * 6)}" cy="{-30 + k * 14}" r="4" fill="{RED_D}"/>' for sx in (-1, 1) for k in range(3))
    o += f'<path d="M-50 -30 C-20 -44 20 -44 50 -30" stroke="{ORG}" stroke-opacity="0.7" stroke-width="7" fill="none"{RC}/>'
    for side in (-1, 1):
        o += f'<path d="M{side * 16} -60 L{side * 20} -86" stroke="{RED_D}" stroke-width="7"{RC}/><circle cx="{side * 20}" cy="-90" r="9" fill="{NAVY}"/><circle cx="{side * 22}" cy="-93" r="3" fill="{W}"/>'
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{o}</g>'


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def mat_cat(p, x, y, s=1.0, gut=1.0, tree=False, mesent=False, newgut=0.0, out=0.0, dots=False):
    """Mặt cắt dọc thân hải sâm (đầu trái, đuôi phải): vỏ thân nâu, khoang trong nhạt; ruột cuộn (gut 0..1 còn lại),
    hai cây hô hấp phân nhánh gần đuôi, dải màng treo, ruột mới mọc (newgut 0..1), ruột trượt ra (out 0..1)."""
    L, H = 400, 150
    x0, x1 = -L / 2, L / 2
    top = (f"M{x0} {-H * 0.15:.0f} C{x0 + 4} {-H * 0.55:.0f} {x0 + L * 0.12:.0f} {-H * 0.8:.0f} {x0 + L * 0.3:.0f} {-H * 0.92:.0f} "
           f"C{x0 + L * 0.45:.0f} {-H * 1.02:.0f} {x1 - L * 0.3:.0f} {-H * 1.02:.0f} {x1 - L * 0.12:.0f} {-H * 0.86:.0f} C{x1 + 6} {-H * 0.7:.0f} {x1 + 8} {-H * 0.35:.0f} {x1} {-H * 0.15:.0f} "
           f"C{x1 - 4} 14 {x1 - 26} 22 {x1 - 50} 22 L{x0 + 40} 22 C{x0 + 14} 22 {x0 + 2} 10 {x0} {-H * 0.15:.0f}Z")
    outer = hs(p, 0, -H * 0.15 + 14 * H / 96 * 0.0, 1.0).replace('translate(0', 'translate(0', 1)
    outer = f'<g transform="scale({L / 380:.3f} {H / 96:.3f}) translate(0 {-0.15 * 96 + 8:.1f})">' + hs(p, 0, 0, 1.0) + '</g>'
    wall = (outer + f'<path d="{top}" transform="translate({L * 0.035:.1f} {-H * 0.05:.1f}) scale(0.93 0.8)" fill="{BROWN_D}"/>')
    o = wall
    if mesent:
        o += f'<path d="M{x0 + 40} {-H * 0.45:.0f} C{x0 + 140} {-H * 0.62:.0f} {x1 - 140} {-H * 0.62:.0f} {x1 - 50} {-H * 0.4:.0f}" stroke="{GR1}" stroke-width="10" stroke-opacity="0.9" fill="none"{RC}/>'
    if newgut > 0:
        ln = 300 * newgut
        o += f'<path d="M{x0 + 40} {-H * 0.4:.0f} L{x0 + 40 + ln:.0f} {-H * 0.34:.0f}" stroke="{ORG}" stroke-width="14"{RC}/>'
    if gut > 0:
        k_n = max(1, round(5 * gut))
        for k in range(k_n):
            cx_ = x0 + 70 + k * 60
            o += f'<path d="M{cx_ - 30} {-H * 0.3:.0f} C{cx_ - 30} {-H * 0.75:.0f} {cx_ + 30} {-H * 0.75:.0f} {cx_ + 30} {-H * 0.3:.0f} C{cx_ + 30} {-H * 0.05:.0f} {cx_ - 20} {-H * 0.05:.0f} {cx_ + 30} {-H * 0.4:.0f}" stroke="{SAND2}" stroke-width="18" fill="none"{RC}/>'
            o += f'<path d="M{cx_ - 30} {-H * 0.3:.0f} C{cx_ - 30} {-H * 0.75:.0f} {cx_ + 30} {-H * 0.75:.0f} {cx_ + 30} {-H * 0.3:.0f}" stroke="{ORG}" stroke-opacity="0.45" stroke-width="6" fill="none"{RC}/>'
    if tree:
        bx, by = x1 - 30, -H * 0.3
        for ex, ey in ((x1 - 190, -H * 0.72), (x1 - 200, -H * 0.12)):
            o += f'<path d="M{bx} {by:.0f} Q{(bx + ex) / 2:.0f} {(by + ey) / 2 - 10:.0f} {ex} {ey:.0f}" stroke="{GR1}" stroke-width="11" fill="none"{RC}/>'
            for k in range(5):
                t = 0.25 + k * 0.17
                mx, my = bx + (ex - bx) * t, by + (ey - by) * t
                sd = 1 if k % 2 else -1
                tx, ty = mx - 18, my + sd * 26
                o += f'<path d="M{mx:.0f} {my:.0f} L{tx:.0f} {ty:.0f}" stroke="{GR1}" stroke-width="6"{RC}/>'
                o += "".join(f'<circle cx="{tx + dx:.0f}" cy="{ty + dy:.0f}" r="6" fill="{GR1}"/>' for dx, dy in ((0, 0), (-9, sd * 6), (7, sd * 8)))
    if out > 0:
        o += f'<g transform="translate({x1 - 10} {-H * 0.3:.0f}) scale({0.5 + out * 0.6:.2f})">' + ruot(0, 0, 0.9, 3, 1) + '</g>'
    o += f'<ellipse cx="{x1 - 6}" cy="{-H * 0.3:.0f}" rx="8" ry="13" fill="{BROWN_D}"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def lich(x, y, s=1.0, n="6", label=True):
    """Tờ lịch xé: gáy xoắn xám, trang trắng, số to màu cam đỏ (vẽ bằng nét, không dùng phông)."""
    digits = {"6": "M30 -40 C0 -40 -24 -10 -24 24 C-24 54 -2 66 18 66 C40 66 54 50 54 30 C54 10 40 -2 20 -2 C4 -2 -14 8 -22 22",
              "1": "M-6 -26 L14 -40 L14 66"}
    o = (f'<rect x="-80" y="-90" width="160" height="190" rx="18" fill="{W}"/><rect x="-80" y="-90" width="160" height="44" rx="18" fill="{RED}"/>'
         f'<rect x="-80" y="-60" width="160" height="14" fill="{RED}"/>'
         + "".join(f'<circle cx="{-50 + k * 33}" cy="-90" r="8" fill="{GR2}"/>' for k in range(4))
         + f'<g transform="translate(-14 10) scale(0.9)"><path d="{digits[n]}" stroke="{RED_D}" stroke-width="16" fill="none"{RC}/></g>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def tay(x, y, s=1.0, rot=0):
    """Bàn tay người hoạt hình (màu cát) với bốn ngón và ngón cái."""
    o = (f'<path d="M-60 40 C-70 -10 -60 -40 -40 -40 L50 -40 C70 -40 76 -20 70 0 L60 50 C50 80 -40 80 -60 40Z" fill="{SAND2}"/>'
         + "".join(f'<rect x="{-44 + k * 26}" y="-110" width="22" height="80" rx="11" fill="{SAND2}"/>' for k in range(4))
         + f'<path d="M-60 10 C-100 0 -110 -40 -94 -50 C-80 -60 -66 -30 -50 -14" fill="{SAND2}"/>'
         + "".join(f'<path d="M{-40 + k * 26} -60 l14 0" stroke="{BROWN}" stroke-opacity="0.5" stroke-width="3"{RC}/>' for k in range(4)))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def ca_ngoc(x, y, s=1.0, rot=0):
    """Cá ngọc trai: thân mảnh như lươn, trong mờ màu bạc, vây lưng và vây hậu môn chạy dọc thân, đầu tròn mắt to."""
    o = (f'<path d="M0 0 C30 -18 120 -14 220 -2 C120 10 30 16 0 0Z" fill="{GR1}" fill-opacity="0.85"/>'
         f'<path d="M30 -12 C100 -20 170 -10 216 -3 M30 10 C100 16 170 8 216 1" stroke="{W}" stroke-opacity="0.8" stroke-width="3" fill="none"/>'
         f'<path d="M40 -4 L200 -1" stroke="{GR2}" stroke-width="3"/>'
         f'<circle cx="14" cy="-3" r="6" fill="{NAVY}"/><circle cx="15" cy="-5" r="2" fill="{W}"/>')
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def coc(x, y, s=1.0):
    o = (f'<path d="M-40 -60 L40 -60 L32 60 C30 70 -30 70 -32 60Z" fill="{W}" fill-opacity="0.55"/>'
         f'<path d="M-36 -20 L36 -20 L32 60 C30 70 -30 70 -32 60Z" fill="{BLUE}"/>'
         f'<path d="M-40 -60 L40 -60" stroke="{W}" stroke-width="6"{RC}/><path d="M-26 -10 L-22 50" stroke="{W}" stroke-opacity="0.6" stroke-width="6"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def than_lan(p, x, y, s=1.0, tail_off=0.0):
    """Thằn lằn xanh nhìn từ trên: đầu, bốn chân xoè, đuôi đứt rời cách một khoảng tail_off."""
    o = (f'<path d="M0 -120 C26 -120 30 -90 24 -70 C40 -40 40 40 22 70 C14 90 -14 90 -22 70 C-40 40 -40 -40 -24 -70 C-30 -90 -26 -120 0 -120Z" fill="url(#{p}liz)"/>'
         + "".join(f'<path d="M{sx * 24} {yy} L{sx * 70} {yy - 20} L{sx * 82} {yy - 40}" stroke="{GRASS2}" stroke-width="14" fill="none"{RC}/>' for sx in (-1, 1) for yy in (-40, 50))
         + f'<circle cx="-12" cy="-100" r="5" fill="{NAVY}"/><circle cx="12" cy="-100" r="5" fill="{NAVY}"/>'
         + f'<path d="M0 -60 L0 60" stroke="{GRASS3}" stroke-width="8" stroke-dasharray="2 14"{RC}/>')
    ty = 86 + 40 * tail_off
    o += f'<path d="M-12 {ty:.0f} C-14 {ty + 60:.0f} 30 {ty + 110:.0f} 10 {ty + 170:.0f} C30 {ty + 110:.0f} 12 {ty + 60:.0f} 12 {ty:.0f}Z" fill="url(#{p}liz)"/>'
    o += f'<path d="M-6 {ty - 6:.0f} L6 {ty + 4:.0f} M6 {ty - 6:.0f} L-6 {ty + 4:.0f}" stroke="{ORG}" stroke-width="4"{RC}/>' if tail_off > 0 else ""
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def ech(p, x, y, s=1.0, eyes_down=0.0):
    """Ếch xanh nhìn nghiêng, ngồi, miệng ngậm con dế; eyes_down 0..1 ấn mắt xuống."""
    ed = 26 * eyes_down
    o = (f'<path d="M-110 40 C-120 -20 -60 -70 20 -66 C90 -62 120 -20 116 30 C110 70 -100 80 -110 40Z" fill="url(#{p}liz)"/>'
         f'<path d="M-100 30 C-60 60 60 60 110 26" stroke="{SAND}" stroke-width="18" fill="none"{RC}/>'
         f'<path d="M-90 40 C-130 50 -150 80 -110 90 L-40 90" stroke="{GRASS2}" stroke-width="22" fill="none"{RC}/>'
         f'<path d="M60 40 L70 90 L100 94" stroke="{GRASS2}" stroke-width="16" fill="none"{RC}/>'
         f'<circle cx="40" cy="{-62 + ed:.0f}" r="24" fill="{GRASS3}"/><circle cx="44" cy="{-64 + ed:.0f}" r="13" fill="{NAVY}"/><circle cx="48" cy="{-68 + ed:.0f}" r="4" fill="{W}"/>'
         f'<path d="M80 -6 C100 -10 120 -6 124 4" stroke="{GRASS2}" stroke-width="5" fill="none"{RC}/>'
         + "".join(f'<circle cx="{-70 + k * 30}" cy="{-30 + (k % 2) * 16}" r="6" fill="{GRASS2}" fill-opacity="0.6"/>' for k in range(5)))
    cri = (f'<g transform="translate(140 0) rotate(-10)"><ellipse cx="0" cy="0" rx="34" ry="12" fill="{BROWN_D}"/><circle cx="-34" cy="-2" r="9" fill="{BROWN}"/>'
           f'<path d="M-30 -8 C-60 -40 -90 -40 -110 -30 M10 8 L30 30 L50 22 M-6 8 L-16 30" stroke="{BROWN}" stroke-width="4" fill="none"{RC}/></g>')
    return f'<g transform="translate({x} {y}) scale({s})">{cri}{o}</g>'


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    """Khung 0: hải sâm trên cát, đuôi quay về con cua; chùm ruột kem phun ra từ hậu môn về phía cua."""
    ax, ay = hau_mon(p, 200, 690, 0.9)
    return svg(defs(p), bien(p), g("bubbles", bong(8, 1)), g("crab", cua(p, 440, 610, 0.8, claw_up=0.6)),
               g("body", hs(p, 200, 690, 0.9, squeeze=0.4)), g("guts", ruot(ax - 6, ay, 1.05, 4, 1)))


def c_khung(p="kg"):
    """Cua khựng lại trước đống ruột; hải sâm bò về bên trái."""
    return svg(defs(p), bien(p), g("guts", ruot(260, 670, 0.9, 4, 1, 1)), g("crab", cua(p, 440, 620, 0.75, claw_up=0.2)),
               g("body", hs(p, 150, 690, 0.7)))


def c_hoi(p="hc"):
    """Mặt cắt thân hải sâm gần rỗng, dấu hỏi cam."""
    return svg(defs(p), bien(p, 700), g("cut", mat_cat(p, 270, 670, 1.0, gut=0.0, mesent=True)), g("q", hoi(400, 380, 1.1)))


def c_lich6(p="l6"):
    """Lịch sáu tuần và mặt cắt hải sâm với ruột mới đang vẽ dần."""
    return svg(defs(p), bien(p, 700), g("cal", lich(150, 400, 1.0, "6")), g("cut", mat_cat(p, 280, 670, 0.8, gut=0.0, mesent=True, newgut=0.8)))


def c_cham(p="ch"):
    """Hải sâm bò chậm để lại vệt cát; cua chạy ngang phía trên, vạch tốc độ."""
    trail = "".join(f'<ellipse cx="{390 + k * 26}" cy="{676 + (k % 2) * 4}" rx="10" ry="4" fill="{SAND2}"/>' for k in range(6))
    speed = "".join(f'<path d="M{60 + k * 10} {380 + k * 26} l-60 0" stroke="{W}" stroke-opacity="0.7" stroke-width="6"{RC}/>' for k in range(3))
    return svg(defs(p), bien(p), g("trail", trail), g("body", hs(p, 250, 690, 0.85)), g("crab", cua(p, 200, 430, 0.6), speed))


def c_da(p="dc"):
    """Càng cua chạm vào da hải sâm, da co sần lại; vạch đo độ cứng ×10 bằng mười thanh."""
    bars = "".join(f'<rect x="{80 + k * 34}" y="{340 - k * 10}" width="24" height="{30 + k * 10}" rx="6" fill="{ORG if k > 0 else W}"/>' for k in range(10))
    return svg(defs(p), bien(p), g("body", hs(p, 240, 690, 1.05, squeeze=0.8)), g("crab", cua(p, 450, 600, 0.7, flip=True, claw_up=0.0)), g("bars", bars))


def c_kep(p="kp"):
    """Cua kẹp chặt đuôi hải sâm; hải sâm co rút."""
    return svg(defs(p), bien(p), g("body", hs(p, 220, 690, 0.95, squeeze=0.6)), g("crab", cua(p, 430, 630, 0.8, claw_up=0.1)), g("bubbles", bong(6, 4)))


def c_quay(p="qu"):
    """Hải sâm quay đuôi về cua, vòng cơ siết, mũi tên ép vào trong."""
    arr = ""
    for xx in (120, 220, 320):
        arr += f'<path d="M{xx} 480 L{xx} 540 M{xx - 16} 524 L{xx} 542 L{xx + 16} 524" stroke="{W}" stroke-width="9" fill="none"{RC}/>'
        arr += f'<path d="M{xx} 770 L{xx} 715 M{xx - 16} 731 L{xx} 713 L{xx + 16} 731" stroke="{W}" stroke-width="9" fill="none"{RC}/>'
    return svg(defs(p), bien(p), g("crab", cua(p, 470, 500, 0.55)), g("body", hs(p, 220, 690, 1.0, squeeze=1.0)), g("arrows", arr))


def c_rach(p="ra"):
    """Kính lúp đặt lên đuôi hải sâm: bên trong là bó sợi mô dai, giữa bó bung lỏng và khe rách mở ra."""
    bg = hs(p, 200, 690, 0.9, squeeze=0.6)
    lens = f'<circle cx="290" cy="440" r="190" fill="url(#{p}in)"/>'
    fib = ""
    for k in range(9):
        yy = 300 + k * 35
        loose = 3 <= k <= 6
        fib += (f'<path d="M{130 + abs(k - 4) * 10} {yy} C220 {yy - 10} 360 {yy + 10} {450 - abs(k - 4) * 10} {yy}" stroke="{BROWN}" stroke-width="10" fill="none"{RC}/>' if not loose else
                f'<path d="M110 {yy} C170 {yy - 30} 200 {yy + 30} 255 {yy} M325 {yy} C380 {yy + 30} 410 {yy - 30} 470 {yy}" stroke="{BROWN}" stroke-opacity="0.6" stroke-width="7" fill="none"{RC}/>')
    tear = f'<path d="M290 380 C270 420 310 450 282 490 C310 520 270 550 290 580 L300 580 C320 540 280 520 312 490 C282 450 320 410 300 380Z" fill="{BROWN_D}"/>'
    ring = (f'<circle cx="290" cy="440" r="190" fill="none" stroke="{GR3}" stroke-width="22"/>'
            f'<path d="M440 590 L480 630" stroke="{BROWN_D}" stroke-width="34"{RC}/>')
    hl, hy = hau_mon(p, 200, 690, 0.9, squeeze=0.6)
    pointer = f'<circle cx="{hl:.0f}" cy="{hy:.0f}" r="18" fill="none" stroke="{W}" stroke-width="5"/>'
    return svg(defs(p), bien(p), g("body", bg), pointer, lens, g("fibers", fib), g("tear", tear), ring)


def c_day(p="dy"):
    """Mặt cắt: ruột cuộn trượt ra qua lỗ sau, thân xẹp bớt."""
    return svg(defs(p), bien(p, 700), g("cut", mat_cat(p, 220, 670, 0.95, gut=0.5)), g("guts", ruot(445, 640, 0.7, 3, 1)))


def kim(p, x, y, s=1.0, side=1):
    """Càng cua nhìn từ sau (tiền cảnh): cẳng to, ngón cố định và ngón động có răng cưa, mở hé."""
    o = (f'<path d="M0 300 C-10 200 -6 120 10 60" stroke="{RED_D}" stroke-width="70" fill="none"{RC}/>'
         f'<path d="M0 300 C-10 200 -6 120 10 60" stroke="{RED}" stroke-width="54" fill="none"{RC}/>'
         f'<path d="M-50 80 C-70 0 -40 -60 10 -70 C60 -76 90 -30 70 40 C60 90 -30 110 -50 80Z" fill="url(#{p}crab)"/>'
         f'<path d="M-20 -40 C-40 -120 -10 -200 30 -230 C40 -180 30 -110 20 -50Z" fill="{RED}"/>'
         f'<path d="M30 -40 C60 -110 110 -150 140 -150 C130 -110 90 -70 50 -30Z" fill="{RED_D}"/>'
         + "".join(f'<path d="M{8 + k * 4} {-70 - k * 30} l12 6" stroke="{SAND}" stroke-width="5"{RC}/>' for k in range(4))
         + f'<path d="M-30 20 C-10 40 30 40 50 10" stroke="{ORG}" stroke-opacity="0.6" stroke-width="10" fill="none"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({side * s} {s})">{o}</g>'


def c_goccua(p="gc"):
    """Góc nhìn của con cua: hai càng đỏ to ở tiền cảnh hai góc dưới, hải sâm nhỏ ở xa trên cát."""
    claws = kim(p, 90, 760, 0.95, 1) + kim(p, 450, 760, 0.95, -1)
    return svg(defs(p), bien(p, 560), g("body", hs(p, 270, 545, 0.45)), g("bubbles", bong(6, 2)), g("claws", claws))


def c_soi(p="so"):
    """Chùm sợi trắng bung từ đuôi hải sâm, kéo dài về phía cua; bên trên một ống ngắn và một sợi dài gấp hai mươi."""
    ax, ay = hau_mon(p, 150, 690, 0.75)
    cmp_ = (f'<rect x="70" y="372" width="18" height="18" rx="9" fill="{W}"/>'
            f'<path d="M70 420 L440 420" stroke="{W}" stroke-width="18"{RC}/>')
    return svg(defs(p), bien(p), g("crab", cua(p, 450, 630, 0.6, claw_up=0.4)), g("body", hs(p, 150, 690, 0.75)),
               g("threads", soi(ax, ay, 0.8, 1, 9, 120)), g("ruler", cmp_))


def c_quan(p="qn"):
    """Sợi trắng quấn quanh càng và chân cua; cua giãy."""
    wrap = "".join(f'<path d="M{300 + k * 18} {470 + (k % 3) * 40} C{360 + k * 20} {420 + k * 10} {460 - k * 6} {520 + k * 16} {380 + k * 12} {640 + (k % 2) * 30}" stroke="{W}" stroke-width="6" fill="none"{RC}/>' for k in range(8))
    ax, ay = hau_mon(p, 120, 690, 0.6)
    return svg(defs(p), bien(p), g("body", hs(p, 120, 690, 0.6)), g("threads", soi(ax, ay, 0.55, 1, 6, 80)), g("crab", cua(p, 390, 600, 0.8, claw_up=0.7)), g("wrap", wrap))


def c_bodi(p="bd"):
    """Cua vướng sợi ở bên phải; hải sâm bò đi về trái, để lại sợi đứt."""
    wrap = "".join(f'<path d="M{380 + k * 14} {500 + (k % 3) * 30} C{430 + k * 10} {470 + k * 10} {500 - k * 6} {560 + k * 12} {420 + k * 10} {640}" stroke="{W}" stroke-width="6" fill="none"{RC}/>' for k in range(7))
    loose = "".join(f'<path d="M{250 + k * 20} 700 q20 -20 40 0" stroke="{W}" stroke-width="5" fill="none"{RC}/>' for k in range(4))
    return svg(defs(p), bien(p), g("crab", cua(p, 440, 620, 0.6, claw_up=0.7), wrap), g("loose", loose), g("body", hs(p, 120, 690, 0.6)))


def c_thanlan(p="tl"):
    """Trên: thằn lằn bỏ đuôi; dưới: hải sâm bỏ ruột; dấu bằng ở giữa."""
    ax, ay = hau_mon(p, 170, 690, 0.6)
    eq = f'<rect x="380" y="470" width="70" height="14" rx="7" fill="{W}"/><rect x="380" y="500" width="70" height="14" rx="7" fill="{W}"/>'
    return svg(defs(p), bien(p, 700), g("lizard", than_lan(p, 200, 360, 1.0, 1.0)), g("eq", eq),
               g("body", hs(p, 170, 690, 0.6)), g("guts", ruot(ax, ay, 0.6, 3, 1)))


def c_mang(p="mg"):
    """Mặt cắt: dải màng mỏng dọc thân, ống ruột mới mọc dài dần từ mép dải."""
    return svg(defs(p), bien(p, 700), g("cut", mat_cat(p, 270, 660, 1.1, gut=0.0, mesent=True)), g("newgut", mat_cat(p, 270, 660, 1.1, gut=0.0, newgut=1.0).replace(f'fill="url(#{p}body)"', 'fill="none"').replace(f'fill="url(#{p}in)"', 'fill="none"')))


def c_lanh(p="lh"):
    """Hải sâm lành lặn, xúc tu quanh miệng xúc cát; lịch ở góc dừng ở 6."""
    sandpuff = "".join(f'<circle cx="{70 + k * 12}" cy="{650 - k * 10}" r="{6 + k}" fill="{SAND2}" fill-opacity="0.7"/>' for k in range(5))
    return svg(defs(p), bien(p), g("cal", lich(400, 380, 0.7, "6")), g("body", hs(p, 260, 690, 1.0)), g("puff", sandpuff))


def c_tho(p="to"):
    """Đuôi hải sâm phóng to: lỗ hậu môn mở, dòng chấm nước đi vào."""
    big = hs(p, 120, 690, 1.6, tent=False)
    ax, ay = hau_mon(p, 120, 690, 1.6)
    dots = "".join(f'<circle cx="{ax + 40 + k * 34:.0f}" cy="{ay + (k % 2) * 14 - 7:.0f}" r="8" fill="{W}"/>' for k in range(5))
    return svg(defs(p), bien(p), g("body", big), g("dots", dots))


def c_cay(p="cy"):
    """Mặt cắt: dòng chấm nước chảy vào hai cây hô hấp phân nhánh."""
    dots = "".join(f'<circle cx="{540 - k * 34}" cy="{623 - k * 6}" r="7" fill="{W}"/>' for k in range(6))
    return svg(defs(p), bien(p, 700), g("cut", mat_cat(p, 260, 670, 1.05, gut=0.6, tree=True)), g("dots", dots))


def c_coc(p="cc"):
    """Bốn cốc nước xếp hàng phía trên, hải sâm bên dưới, dòng chấm chảy vào đuôi."""
    cups = "".join(coc(110 + k * 100, 400, 0.8) for k in range(4))
    ax, ay = hau_mon(p, 230, 690, 0.8)
    dots = "".join(f'<circle cx="{ax + 30 + k * 24:.0f}" cy="{ay - k * 6:.0f}" r="6" fill="{W}"/>' for k in range(4))
    return svg(defs(p), bien(p), g("cups", cups), g("body", hs(p, 230, 690, 0.8)), g("dots", dots))


def c_ca(p="ca"):
    """Cá ngọc trai mảnh trong mờ bơi đuôi trước vào lỗ sau của hải sâm."""
    ax, ay = hau_mon(p, 170, 690, 1.0)
    return svg(defs(p), bien(p), g("body", hs(p, 170, 690, 1.0)), g("fish", ca_ngoc(ax + 8, ay - 4, 1.0, -14)), g("bubbles", bong(5, 6)))


def c_dungbop(p="db"):
    """Bàn tay mở phía trên, rụt lên khỏi con hải sâm đang nằm yên; dấu cấm trắng bên trái."""
    no = f'<circle cx="130" cy="420" r="70" fill="none" stroke="{W}" stroke-width="14"/><path d="M82 468 L178 372" stroke="{W}" stroke-width="14"{RC}/>'
    return svg(defs(p), bien(p), g("hand", tay(340, 440, 0.9, 0)), g("no", no), g("body", hs(p, 250, 690, 0.9)))


def c_ngat(p="ng"):
    return svg(defs(p), bien(p, 780), g("body", hs(p, 270, 740, 0.5)), g("bubbles", bong(10, 3)))


def c_ech(p="ec"):
    """Teaser tập sau: bờ ao — trời xanh, nước ao, bờ cỏ; ếch xanh ngồi ngậm con dế, hai mắt ấn xuống; dấu hỏi trắng."""
    bg = (f'<rect width="540" height="960" fill="{BLUE}"/><path d="M0 560 L540 560 L540 960 L0 960Z" fill="{SEA2}"/>'
          f'<path d="M0 700 C140 660 400 670 540 700 L540 960 L0 960Z" fill="{GRASS}"/>'
          + "".join(f'<path d="M{x} 700 l-8 -40 M{x + 10} 700 l6 -46" stroke="{GRASS2}" stroke-width="6"{RC}/>' for x in (30, 120, 440, 500)))
    return svg(defs(p), bg, g("frog", ech(p, 240, 640, 1.1, 0.6)), g("q", hoi(110, 360, 0.9, W)))


S = {"A-MO": c_mo(), "A-KHUNG": c_khung(), "A-HOI": c_hoi(), "A-LICH": c_lich6(), "A-CHAM": c_cham(), "A-DA-CUNG": c_da(),
     "A-KEP": c_kep(), "A-QUAY": c_quay(), "A-RACH": c_rach(), "A-DAY-RA": c_day(), "A-GOC-CUA": c_goccua(), "A-SOI": c_soi(),
     "A-QUAN": c_quan(), "A-BO-DI": c_bodi(), "A-THAN-LAN": c_thanlan(), "A-MANG": c_mang(), "A-LANH": c_lanh(), "A-THO": c_tho(),
     "A-CAY-HH": c_cay(), "A-BON-COC": c_coc(), "A-CA": c_ca(), "A-DUNG-BOP": c_dungbop(), "A-NGAT": c_ngat(), "A-ECH": c_ech()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
# bob: amp = px dọc, ax = px NGANG (không phải góc) — giữ ax nhỏ để hình không trôi
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-MO": [_B("guts", 14, 16, 0.7), _B("crab", 10, 8, 0.9), _B("body", 4, 0, 1.4), _T("bubbles", 0.3, 0.8)],
    "A-KHUNG": [_B("body", 4, 22, 1.6), _B("crab", 6, 6, 1.2), _B("guts", 6, 0, 1.0)],
    "A-HOI": [_B("q", 22, 0, 0.9), _B("cut", 4, 0, 1.6)],
    "A-LICH": [_B("cal", 14, 0, 0.6), _P("cut", 0.7, 1.0)],
    "A-CHAM": [_B("crab", 6, 40, 0.6), _B("body", 3, 6, 2.0), _P("trail", 0.4, 1.2)],
    "A-DA-CUNG": [_P("bars", 0.35, 0.6), _B("crab", 8, 10, 0.7), _B("body", 6, 0, 0.5)],
    "A-KEP": [_B("crab", 12, 8, 0.5), _B("body", 8, 0, 0.6), _T("bubbles", 0.3, 0.7)],
    "A-QUAY": [_P("arrows", 0.3, 0.5), _B("body", 8, 0, 0.5), _B("crab", 6, 6, 1.0)],
    "A-RACH": [_P("tear", 0.4, 0.6), _B("fibers", 8, 0, 0.8)],
    "A-DAY-RA": [_B("guts", 16, 20, 0.8), _B("cut", 4, 0, 1.4)],
    "A-GOC-CUA": [_B("claws", 18, 8, 1.0), _B("body", 4, 10, 1.8), _T("bubbles", 0.3, 0.8)],
    "A-SOI": [_B("threads", 12, 18, 0.6), _P("ruler", 0.5, 0.8), _B("crab", 8, 8, 0.8)],
    "A-QUAN": [_B("crab", 14, 14, 0.4), _B("wrap", 10, 10, 0.4), _B("threads", 6, 0, 0.9)],
    "A-BO-DI": [_B("body", 4, 24, 1.6), _B("crab", 10, 8, 0.5), _P("loose", 0.4, 1.0)],
    "A-THAN-LAN": [_B("lizard", 10, 6, 1.0), _B("guts", 10, 10, 0.8), _P("eq", 0.5, 0.8)],
    "A-MANG": [_P("newgut", 0.3, 0.9), _B("cut", 4, 0, 1.6)],
    "A-LANH": [_B("puff", 16, 0, 0.7), _B("body", 4, 6, 1.6), _B("cal", 6, 0, 1.2)],
    "A-THO": [_B("dots", 6, 30, 0.8), _B("body", 4, 0, 1.6)],
    "A-CAY-HH": [_B("dots", 6, 30, 0.8), _P("cut", 0.75, 1.2)],
    "A-BON-COC": [_B("cups", 10, 0, 1.0), _B("dots", 4, 20, 0.7), _B("body", 3, 0, 1.6)],
    "A-CA": [_B("fish", 8, 24, 0.9), _B("body", 3, 0, 1.6), _T("bubbles", 0.3, 0.8)],
    "A-DUNG-BOP": [_B("hand", 18, 0, 1.0), _P("no", 0.4, 0.8), _B("body", 3, 0, 1.6)],
    "A-NGAT": [_T("bubbles", 0.3, 0.9), _B("body", 3, 0, 1.6)],
    "A-ECH": [_B("frog", 8, 0, 0.8), _B("q", 20, 0, 0.9)],
}
