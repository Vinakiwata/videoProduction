"""Cảnh (kind=scene) cho 'Kẹo bạc hà không lạnh, nó lừa não bạn'. Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
Luật kín khung (22/12/2026): mọi cảnh tràn bốn mép, có chi tiết ở hai mép và dải dưới (kệ, bàn, cây, gai lưỡi),
không để mảng một màu quanh nội dung. Vật chính trong vùng an toàn chia 2 (x 32–454, y 230–730); tấm chữ ở đỉnh (y 115–200).
Người vẽ phẳng nhưng đúng tỉ lệ (đầu ≈ 1/7,5 chiều cao, khớp gối khớp khuỷu đúng chỗ) — bài học tập lướt video 26/12/2026.
Hồng (lưỡi, má) = nền SAND phủ RED trong suốt. Kẹo, gel không nhãn hiệu; huy chương vẽ chung."""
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
SKY1, SL2, SL3, SLG = "#4A98D6", "#8AA6CF", "#5B7DB1", "#6F879E"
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


def rg(i, a, b, r=0.6, op1=1, op2=0):
    return f'<radialGradient id="{i}" cx="0.5" cy="0.5" r="{r}"><stop offset="0" stop-color="{a}" stop-opacity="{op1}"/><stop offset="1" stop-color="{b}" stop-opacity="{op2}"/></radialGradient>'


def defs(p):
    return ("<defs>" + lg(f"{p}day", SKY1, SL2) + lg(f"{p}wood", BROWN, BROWN_D) + lg(f"{p}wall", SAND, SAND2) + lg(f"{p}cold", CYAN, SEA)
            + lg(f"{p}deep", SEA2, NAVY) + lg(f"{p}grass", G2, G4) + lg(f"{p}leaf", G1, G3) + lg(f"{p}gold", YB, ORG) + lg(f"{p}warm", ORG, RED)
            + lg(f"{p}path", SAND, SAND2) + rg(f"{p}glowc", CYAN, CYAN, 0.5, 0.8, 0) + rg(f"{p}glowy", YB, ORG, 0.5, 0.9, 0) + "</defs>")


def E(cx, cy, rx, ry, fill, extra=""):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{extra}/>'


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def ln(pts, col, wd, extra=""):
    d = "M" + " L".join(f"{x:.0f} {y:.0f}" for x, y in pts)
    return f'<path d="{d}" stroke="{col}" stroke-width="{wd}" fill="none"{RC}{extra}/>'


# ---------- vật dùng chung ----------
def keo(cx, cy, r):
    """Viên kẹo bạc hà tròn trắng, sọc chong chóng xanh, không chữ."""
    o = E(cx + 4, cy + r * 0.25, r, r * 0.35, BROWN_D, ' fill-opacity="0.25"') + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}"/>'
    for k in range(6):
        a0 = k * 60
        a1 = a0 + 30
        x0, y0 = cx + r * 0.95 * math.cos(math.radians(a0)), cy + r * 0.95 * math.sin(math.radians(a0))
        x1, y1 = cx + r * 0.95 * math.cos(math.radians(a1)), cy + r * 0.95 * math.sin(math.radians(a1))
        o += f'<path d="M{cx} {cy} Q{cx + r * 0.6 * math.cos(math.radians(a0 + 25)):.0f} {cy + r * 0.6 * math.sin(math.radians(a0 + 25)):.0f} {x0:.0f} {y0:.0f} A{r * 0.95:.0f} {r * 0.95:.0f} 0 0 1 {x1:.0f} {y1:.0f}Z" fill="{CYAN}"/>'
    o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GR1}" stroke-width="3"/>'
    o += f'<path d="M{cx - r * 0.6:.0f} {cy - r * 0.55:.0f} A{r * 0.8:.0f} {r * 0.8:.0f} 0 0 1 {cx + r * 0.2:.0f} {cy - r * 0.85:.0f}" stroke="{W}" stroke-width="{r * 0.12:.0f}" stroke-opacity="0.9" fill="none"{RC}/>'
    return o


def nhiet_ke(x, y, h, level, col=RED):
    """Nhiệt kế đứng: gốc bầu ở (x, y); level 0..1 chiều cao cột."""
    o = (f'<rect x="{x - 14}" y="{y - h}" width="28" height="{h}" rx="14" fill="{W}" stroke="{GR2}" stroke-width="4"/>'
         + f'<circle cx="{x}" cy="{y + 6}" r="24" fill="{W}" stroke="{GR2}" stroke-width="4"/><circle cx="{x}" cy="{y + 6}" r="17" fill="{col}"/>'
         + f'<rect x="{x - 6}" y="{y - h * level:.0f}" width="12" height="{h * level + 6:.0f}" rx="6" fill="{col}"/>'
         + "".join(f'<path d="M{x + 14} {y - 20 - k * (h - 40) / 6:.0f} l10 0" stroke="{GR3}" stroke-width="3"/>' for k in range(7)))
    return o


def tuyet(cx, cy, r, col=W, op=1.0):
    o = ""
    for a in (0, 60, 120):
        dx, dy = r * math.cos(math.radians(a)), r * math.sin(math.radians(a))
        o += f'<path d="M{cx - dx:.1f} {cy - dy:.1f} L{cx + dx:.1f} {cy + dy:.1f}" stroke="{col}" stroke-opacity="{op}" stroke-width="{max(2, r / 4):.1f}"{RC}/>'
    return o


def hoi_lanh(x, y, s=1.0, n=3):
    """Làn hơi lạnh xanh nhạt uốn lượn bay lên."""
    return "".join(f'<path d="M{x + (k - 1) * 26 * s:.0f} {y} q{-14 * s:.0f} {-30 * s:.0f} 0 {-60 * s:.0f} q{14 * s:.0f} {-30 * s:.0f} 0 {-60 * s:.0f}" stroke="{CYAN}" stroke-opacity="0.7" stroke-width="{9 * s:.0f}" fill="none"{RC}/>' for k in range(n))


def huy_chuong(cx, cy, r, p):
    o = (f'<path d="M{cx - r * 0.6:.0f} {cy - r * 0.6:.0f} L{cx - r * 0.95:.0f} {cy - r * 2.1:.0f} L{cx - r * 0.25:.0f} {cy - r * 2.1:.0f} L{cx + r * 0.1:.0f} {cy - r * 0.9:.0f}Z" fill="{SEA}"/>'
         f'<path d="M{cx + r * 0.6:.0f} {cy - r * 0.6:.0f} L{cx + r * 0.95:.0f} {cy - r * 2.1:.0f} L{cx + r * 0.25:.0f} {cy - r * 2.1:.0f} L{cx - r * 0.1:.0f} {cy - r * 0.9:.0f}Z" fill="{RED}"/>'
         + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#{p}gold)"/><circle cx="{cx}" cy="{cy}" r="{r * 0.78:.0f}" fill="none" stroke="{W}" stroke-opacity="0.6" stroke-width="4"/>')
    for sgn in (-1, 1):
        for k in range(5):
            a = math.radians(110 + k * 22) if sgn < 0 else math.radians(70 - k * 22)
            lx, ly = cx + r * 0.55 * math.cos(a), cy + r * 0.55 * math.sin(a)
            o += f'<ellipse cx="{lx:.0f}" cy="{ly:.0f}" rx="{r * 0.1:.0f}" ry="{r * 0.2:.0f}" fill="{BROWN}" fill-opacity="0.55" transform="rotate({math.degrees(a) + 90:.0f} {lx:.0f} {ly:.0f})"/>'
    o += f'<path d="M{cx - r * 0.45:.0f} {cy - r * 0.55:.0f} A{r * 0.7:.0f} {r * 0.7:.0f} 0 0 1 {cx + r * 0.2:.0f} {cy - r * 0.72:.0f}" stroke="{W}" stroke-width="6" stroke-opacity="0.8" fill="none"{RC}/>'
    return o


# ---------- người (phẳng, đúng tỉ lệ) ----------
def dau_nghieng(x, y, s, open_mouth=True):
    """Đầu và vai người nhìn nghiêng sang phải; (x,y) ở cằm. Tỉ lệ đầu cân (cao ≈ rộng), cổ ngắn, vai rộng; mặt không chi tiết nhận dạng."""
    o = (f'<path d="M-96 170 C-92 96 -52 70 -18 64 L30 64 C62 70 96 92 100 170Z" fill="{SEA}"/>'
         f'<path d="M-18 64 C-4 80 18 80 30 64" stroke="{NAVY}" stroke-opacity="0.5" stroke-width="6" fill="none"/>'
         f'<path d="M-20 14 L-18 70 L28 70 L26 20Z" fill="{SAND2}"/><path d="M-18 40 L26 46" stroke="{BROWN}" stroke-opacity="0.25" stroke-width="6"/>'
         # đầu: sọ tròn phía sau, trán, mũi, môi, cằm gọn
         f'<path d="M-58 -46 C-62 -100 -14 -126 24 -110 C44 -102 54 -86 56 -68 L58 -50 L70 -30 C72 -25 68 -22 60 -22 L60 -14 '
         f'C62 -10 60 -6 56 -4 C60 0 58 6 54 8 C58 12 56 18 50 22 C44 30 30 34 16 34 C-6 34 -18 28 -26 18 C-46 10 -60 -14 -58 -46Z" fill="{SAND2}"/>'
         f'<path d="M-62 -44 C-70 -104 -6 -138 40 -108 C24 -104 10 -96 0 -82 C-8 -70 -14 -60 -18 -46 C-26 -40 -40 -36 -50 -30 C-58 -32 -62 -38 -62 -44Z" fill="{BROWN_D}"/>'
         + E(-22, -30, 11, 15, SAND2) + f'<path d="M-24 -38 q6 8 0 16" stroke="{BROWN}" stroke-opacity="0.45" stroke-width="3" fill="none"{RC}/>'
         + E(30, -52, 5, 6, NAVY) + f'<path d="M20 -66 q12 -6 22 0" stroke="{BROWN_D}" stroke-width="4" fill="none"{RC}/>'
         + E(34, -8, 10, 6, RED, ' fill-opacity="0.22"'))
    if open_mouth:
        o += E(54, 4, 6, 4.5, BROWN_D)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def chi(pts, col, wd):
    return ln(pts, col, wd)


def giay(x, y, a, col=NAVY):
    return f'<g transform="translate({x} {y}) rotate({a})"><path d="M-10 -8 C-10 -14 14 -14 22 -6 C30 0 30 8 22 8 L-10 8Z" fill="{col}"/><path d="M-10 8 L26 8" stroke="{W}" stroke-width="3"/></g>'


def nguoi_chay(x, y, s, gel=False):
    """Người chạy bộ nhìn nghiêng sang phải, thân hơi đổ tới; (x, y) là mặt đất.
    Tỉ lệ: cao ≈ 270, đầu r 20 (≈ 1/7), đùi = cẳng chân, cánh tay trên = cẳng tay; khớp gối, khuỷu đúng chỗ."""
    hip, shl = (0, -128), (18, -210)
    o = ""
    # tay sau: vung ra sau, khuỷu gập
    o += chi([shl, (-8, -184), (-24, -160)], SAND2, 13) + E(-26, -157, 7, 7, SAND2)
    # chân sau: đạp ra sau, mũi giày chạm đất
    o += chi([hip, (-14, -68), (-46, -26)], SAND2, 18) + chi([hip, (-12, -84)], NAVY, 26) + giay(-48, -16, 32)
    # thân: áo ba lỗ, vai tròn
    o += f'<path d="M-14 -124 C-18 -160 -6 -206 10 -218 C22 -224 36 -220 40 -206 C42 -180 36 -150 30 -124Z" fill="{RED}"/>'
    o += f'<path d="M-16 -126 C0 -118 18 -118 32 -124 L34 -108 C18 -102 0 -102 -18 -110Z" fill="{NAVY}"/>'
    # chân trước: đùi nâng lên, cẳng chân thả xuống
    o += chi([hip, (40, -96), (34, -44)], SAND2, 18) + chi([(2, -124), (30, -104)], NAVY, 26) + giay(40, -36, 10)
    # cổ, đầu
    o += f'<path d="M18 -228 L32 -228 L34 -212 L18 -210Z" fill="{SAND2}"/>'
    o += f'<circle cx="30" cy="-246" r="20" fill="{SAND2}"/><path d="M10 -248 C8 -272 40 -276 50 -258 C38 -262 24 -258 16 -242Z" fill="{BROWN_D}"/>'
    o += E(20, -246, 4.5, 6.5, SAND2) + E(42, -250, 3, 3.5, NAVY)
    # tay trước: khuỷu gập 90°, nắm tay đưa ra trước
    o += chi([(26, -204), (46, -176), (70, -188)], SAND2, 13) + E(72, -189, 8, 8, SAND2)
    if gel:
        o += ln([(48, -178), (66, -187)], CYAN, 9, ' stroke-opacity="0.85"')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def nguoi_ngoi_uong(x, y, s):
    """Người ngồi trên cỏ, lưng hơi ngả, ngửa cổ uống chai nước kề miệng; nhìn nghiêng sang phải; (x,y) ở hông."""
    o = ""
    # chân duỗi (phía sau) và chân co (phía trước)
    o += chi([(0, -8), (70, -6), (118, -4)], NAVY, 24) + giay(126, -8, 0)
    o += chi([(4, -14), (54, -54), (86, -8)], NAVY, 24) + giay(94, -10, 0)
    # thân áo, ngả nhẹ ra sau
    o += f'<path d="M-24 -6 C-30 -40 -28 -80 -18 -104 C-8 -116 14 -116 22 -104 C30 -80 30 -40 26 -6Z" fill="{G3}"/>'
    # tay chống ra sau
    o += chi([(-14, -96), (-34, -54), (-40, -10)], SAND2, 12)
    # cổ, đầu ngửa nhẹ
    o += f'<path d="M-4 -116 L12 -116 L14 -100 L-2 -100Z" fill="{SAND2}"/>'
    o += f'<g transform="rotate(-18 6 -132)"><circle cx="6" cy="-134" r="20" fill="{SAND2}"/><path d="M-14 -136 C-16 -160 16 -164 26 -146 C14 -150 0 -146 -8 -130Z" fill="{BROWN_D}"/>'
    o += E(-4, -134, 4.5, 6.5, SAND2) + E(18, -138, 3, 3.5, NAVY) + "</g>"
    # tay đưa chai nước: khuỷu ra trước, chai nghiêng kề miệng
    o += chi([(12, -100), (44, -110), (34, -132)], SAND2, 12)
    o += (f'<g transform="rotate(-60 34 -136)"><rect x="26" y="-150" width="18" height="50" rx="7" fill="{CYAN}" fill-opacity="0.9"/>'
          f'<rect x="30" y="-160" width="10" height="12" rx="3" fill="{SEA}"/><rect x="26" y="-130" width="18" height="10" fill="{W}" fill-opacity="0.6"/></g>')
    o += E(36, -128, 7, 7, SAND2)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


# ---------- bối cảnh ----------
def bep(p, r, desk=640):
    """Bếp ban ngày: tường kem gạch ốp, cửa sổ nắng, kệ gia vị hai mép, mặt bàn gỗ."""
    o = f'<rect width="540" height="960" fill="url(#{p}wall)"/>'
    o += "".join(f'<rect x="{x}" y="{y}" width="58" height="28" rx="3" fill="{W}" fill-opacity="0.35"/>' for y in range(330, desk, 32) for x in range(-20 + (y // 32 % 2) * 30, 560, 62))
    o += (f'<rect x="150" y="40" width="240" height="190" rx="8" fill="url(#{p}day)" stroke="{W}" stroke-width="12"/>'
          f'<path d="M270 40 L270 230 M150 135 L390 135" stroke="{W}" stroke-width="8"/>'
          f'<circle cx="340" cy="90" r="26" fill="{YB}"/>'
          f'<g id="may" fill="{W}" fill-opacity="0.9"><circle cx="200" cy="180" r="16"/><circle cx="220" cy="172" r="20"/><circle cx="242" cy="182" r="14"/></g>')
    for x0, x1 in ((-10, 110), (430, 560)):
        for yy in (300, 450):
            o += f'<rect x="{x0}" y="{yy}" width="{x1 - x0}" height="12" fill="{BROWN}"/>'
            for k in range(4):
                jx = x0 + 12 + k * 28
                c = r.choice((G2, ORG, RED, SAND2))
                o += f'<rect x="{jx}" y="{yy - 52}" width="22" height="52" rx="6" fill="{W}" fill-opacity="0.55"/><rect x="{jx}" y="{yy - 30}" width="22" height="30" rx="6" fill="{c}"/><rect x="{jx + 2}" y="{yy - 60}" width="18" height="10" rx="3" fill="{BROWN_D}"/>'
    o += f'<rect x="0" y="{desk}" width="540" height="{960 - desk}" fill="url(#{p}wood)"/><rect x="0" y="{desk}" width="540" height="16" fill="{SAND2}" fill-opacity="0.6"/>'
    for k in range(6):
        yy = desk + 50 + k * (960 - desk - 50) / 6
        o += f'<path d="M-10 {yy:.0f} C140 {yy + r.uniform(-10, 10):.0f} 380 {yy + r.uniform(-10, 10):.0f} 560 {yy:.0f}" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="3" fill="none"/>'
    return o


def luoi(p, r, haze=False):
    """Bề mặt lưỡi phóng to kín khung: hồng, gai vị giác tròn khắp nơi, gợn sâu ở dưới."""
    o = f'<rect width="540" height="960" fill="{SAND}"/><rect width="540" height="960" fill="{RED}" fill-opacity="0.38"/>'
    for _ in range(70):
        cx, cy, rr = r.uniform(-10, 550), r.uniform(-10, 970), r.uniform(10, 24)
        o += E(cx, cy + 4, rr, rr * 0.8, RED_D, ' fill-opacity="0.18"') + E(cx, cy, rr, rr * 0.8, SAND, ' fill-opacity="0.55"') + E(cx - rr * 0.3, cy - rr * 0.3, rr * 0.3, rr * 0.2, W, ' fill-opacity="0.45"')
    o += f'<path d="M-10 880 C120 840 420 900 560 860 L560 970 L-10 970Z" fill="{RED_D}" fill-opacity="0.35"/>'
    if haze:
        o += f'<rect width="540" height="960" fill="{SAND}" fill-opacity="0.25"/>'
    return o


def cong(cx, cy, mo, col=CYAN, col_d=SEA, h=90, w=70):
    """Cổng trên màng dây thần kinh: hai trụ, hai cánh; mo=True thì cánh mở sang hai bên, khe giữa sáng."""
    o = f'<rect x="{cx - w / 2 - 14:.0f}" y="{cy - h / 2:.0f}" width="14" height="{h}" rx="6" fill="{col_d}"/><rect x="{cx + w / 2:.0f}" y="{cy - h / 2:.0f}" width="14" height="{h}" rx="6" fill="{col_d}"/>'
    if mo:
        o += f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2 + 6:.0f}" width="12" height="{h - 12}" rx="4" fill="{col}"/><rect x="{cx + w / 2 - 12:.0f}" y="{cy - h / 2 + 6:.0f}" width="12" height="{h - 12}" rx="4" fill="{col}"/>'
        o += f'<rect x="{cx - w / 2 + 14:.0f}" y="{cy - h / 2 + 4:.0f}" width="{w - 28}" height="{h - 8}" rx="6" fill="{W}" fill-opacity="0.75"/>'
    else:
        o += f'<rect x="{cx - w / 2:.0f}" y="{cy - h / 2 + 6:.0f}" width="{w / 2 - 2:.0f}" height="{h - 12}" rx="4" fill="{col}"/><rect x="{cx + 2:.0f}" y="{cy - h / 2 + 6:.0f}" width="{w / 2 - 2:.0f}" height="{h - 12}" rx="4" fill="{col}"/>'
    return o


def mang(y0, y1):
    """Màng dây thần kinh vàng chạy ngang (mặt cắt), có vân."""
    return (f'<rect x="-10" y="{y0}" width="560" height="{y1 - y0}" fill="{YB}" fill-opacity="0.9"/>'
            + f'<rect x="-10" y="{y0}" width="560" height="10" fill="{ORG}" fill-opacity="0.5"/><rect x="-10" y="{y1 - 10}" width="560" height="10" fill="{ORG}" fill-opacity="0.5"/>'
            + "".join(f'<circle cx="{x}" cy="{(y0 + y1) / 2:.0f}" r="7" fill="{ORG}" fill-opacity="0.35"/>' for x in range(20, 540, 46)))


def menthol(cx, cy, s=1.0):
    """Phân tử menthol: vòng sáu cạnh xanh lá có nhánh OH đỏ và hai nhánh ngắn."""
    pts = " ".join(f"{cx + 22 * s * math.cos(math.radians(30 + 60 * k)):.1f},{cy + 22 * s * math.sin(math.radians(30 + 60 * k)):.1f}" for k in range(6))
    o = f'<polygon points="{pts}" fill="{G1}" stroke="{G4}" stroke-width="{4 * s:.1f}"/>'
    o += ln([(cx + 19 * s, cy - 11 * s), (cx + 38 * s, cy - 22 * s)], G4, 5 * s) + E(cx + 42 * s, cy - 25 * s, 8 * s, 8 * s, RED)
    o += ln([(cx - 19 * s, cy + 11 * s), (cx - 36 * s, cy + 22 * s)], G4, 5 * s) + E(cx - 38 * s, cy + 24 * s, 6 * s, 6 * s, G3)
    o += ln([(cx, cy - 22 * s), (cx - 6 * s, cy - 40 * s)], G4, 5 * s) + E(cx - 7 * s, cy - 43 * s, 6 * s, 6 * s, G3)
    return o


def nao(cx, cy, s, khan=False):
    o = (f'<path transform="translate({cx} {cy}) scale({s})" d="M-150 30 C-170 -40 -120 -110 -40 -120 C20 -150 110 -120 140 -60 C175 -20 165 40 130 60 '
         f'C110 90 60 90 30 80 L20 120 L-10 120 L-6 80 C-60 90 -130 80 -150 30Z" fill="{SAND}"/>'
         f'<path transform="translate({cx} {cy}) scale({s})" d="M-150 30 C-170 -40 -120 -110 -40 -120 C20 -150 110 -120 140 -60 C175 -20 165 40 130 60 '
         f'C110 90 60 90 30 80 L20 120 L-10 120 L-6 80 C-60 90 -130 80 -150 30Z" fill="{RED}" fill-opacity="0.3"/>')
    for d in ("M-120 -40 C-90 -70 -60 -40 -30 -70", "M-60 -100 C-30 -80 10 -110 40 -90", "M60 -90 C90 -70 110 -60 130 -30",
              "M-130 20 C-100 0 -70 30 -40 10", "M40 -20 C70 -40 90 0 120 10", "M-40 -10 C-10 -30 10 0 30 -20"):
        o += f'<path transform="translate({cx} {cy}) scale({s})" d="{d}" fill="none" stroke="{RED_D}" stroke-opacity="0.45" stroke-width="{6 / s:.1f}"{RC}/>'
    if khan:
        o += (f'<path transform="translate({cx} {cy}) scale({s})" d="M-60 70 C-20 96 40 96 80 70 L84 96 C40 120 -20 120 -64 96Z" fill="{RED}"/>'
              f'<path transform="translate({cx} {cy}) scale({s})" d="M60 90 L76 150 L50 154 L40 96Z" fill="{RED}"/>'
              + "".join(f'<path transform="translate({cx} {cy}) scale({s})" d="M{x} 80 L{x + 4} 108" stroke="{W}" stroke-opacity="0.6" stroke-width="{5 / s:.1f}"/>' for x in (-40, -10, 20, 50)))
    return o


def la_bac_ha(cx, cy, s, a=0, col=G2):
    """Lá bạc hà răng cưa có gân."""
    pts = []
    for k in range(-6, 7):
        t = k / 6
        yy = -60 * t
        half = 34 * (1 - t * t)
        pts.append((half + (4 if k % 2 else 0), yy))
    left = [(-x, y) for x, y in reversed(pts)]
    d = "M0 64 " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in pts) + " L0 -64 " + " ".join(f"L{x:.0f} {y:.0f}" for x, y in left) + "Z"
    o = f'<path d="{d}" fill="{col}" stroke="{G4}" stroke-width="3" stroke-linejoin="round"/><path d="M0 60 L0 -58" stroke="{G4}" stroke-width="3"/>'
    o += "".join(f'<path d="M0 {y} L{sg * 22} {y - 14}" stroke="{G4}" stroke-width="2"/>' for y in (30, 0, -30) for sg in (-1, 1))
    return f'<g transform="translate({cx} {cy}) rotate({a}) scale({s})">{o}</g>'


def vuon(p, r, ground=640):
    o = f'<rect width="540" height="960" fill="url(#{p}day)"/><circle cx="440" cy="110" r="46" fill="{YB}"/>'
    o += "".join(f'<g fill="{W}" fill-opacity="0.8"><circle cx="{cx}" cy="{cy}" r="20"/><circle cx="{cx + 24}" cy="{cy - 8}" r="26"/><circle cx="{cx + 50}" cy="{cy}" r="18"/></g>' for cx, cy in ((90, 90), (260, 150)))
    o += f'<path d="M-10 {ground - 60} C120 {ground - 110} 300 {ground - 70} 560 {ground - 120} L560 {ground} L-10 {ground}Z" fill="{G3}"/>'
    o += "".join(f'<rect x="{x}" y="{ground - 110}" width="14" height="110" fill="{BROWN}"/>' for x in range(-6, 560, 44)) + f'<rect x="-10" y="{ground - 96}" width="570" height="12" fill="{BROWN}"/><rect x="-10" y="{ground - 50}" width="570" height="12" fill="{BROWN}"/>'
    o += f'<rect x="0" y="{ground}" width="540" height="{960 - ground}" fill="url(#{p}grass)"/>'
    for row, yy in enumerate((ground + 30, ground + 130, ground + 240)):
        for x in range(-20, 580, 70):
            o += "".join(la_bac_ha(x + r.uniform(-14, 14), yy + r.uniform(-10, 10), 0.32 + row * 0.07, r.uniform(-40, 40), r.choice((G1, G2))) for _ in range(3))
    return o


def cong_vien(p, r, nang=True):
    """Công viên nắng: trời, mặt trời to, cây hai mép, đường chạy ở dải dưới."""
    o = f'<rect width="540" height="960" fill="url(#{p}day)"/>'
    if nang:
        o += f'<circle cx="420" cy="230" r="110" fill="{YB}" fill-opacity="0.35"/><circle cx="420" cy="230" r="66" fill="{YB}"/>'
    o += f'<path d="M-10 620 C140 580 400 610 560 570 L560 960 L-10 960Z" fill="url(#{p}grass)"/>'
    o += f'<path d="M-10 800 C160 770 380 800 560 770 L560 900 C380 930 160 900 -10 930Z" fill="url(#{p}path)"/>'
    for x, yy, rad in ((-10, 300, 90), (550, 360, 80)):
        o += f'<rect x="{x - 14}" y="{yy}" width="28" height="{640 - yy}" fill="{BROWN_D}"/>'
        o += "".join(f'<circle cx="{x + r.uniform(-rad, rad):.0f}" cy="{yy + r.uniform(-rad * 0.6, rad * 0.4):.0f}" r="{r.uniform(rad * 0.45, rad * 0.7):.0f}" fill="{r.choice((G2, G3, G4))}"/>' for _ in range(7))
    o += "".join(f'<path d="M{gx:.0f} {gy:.0f} l-4 -16 M{gx:.0f} {gy:.0f} l5 -18" stroke="{G1}" stroke-width="4"{RC}/>' for gx, gy in ((r.uniform(0, 540), r.uniform(640, 780)) for _ in range(20)))
    return o


# ---------- 1. Bàn bếp: kẹo, nhiệt kế ấm, hơi lạnh ----------
def c_ban_keo(p="bk"):
    r = random.Random(1)
    o = bep(p, r, 640)
    candy = keo(250, 560, 92)
    th = nhiet_ke(410, 610, 260, 0.62)
    steam = g("hoi", hoi_lanh(250, 440, 1.0, 3))
    flakes = g("tuyet", "".join(tuyet(x, y, rr) for x, y, rr in ((180, 330, 12), (320, 300, 14), (250, 260, 10), (150, 420, 9), (350, 400, 11))))
    wrap = f'<path d="M80 760 L150 740 L170 790 L100 812Z" fill="{W}" fill-opacity="0.8"/><path d="M100 770 L150 756" stroke="{CYAN}" stroke-width="6"/>'
    return svg(defs(p), o, wrap, candy, th, steam, flakes)


# ---------- 2. Người ngậm kẹo ----------
def c_ngam_keo(p="nk"):
    r = random.Random(2)
    o = bep(p, r, 700)
    head = dau_nghieng(190, 560, 1.6)
    wind = g("gio", "".join(f'<path d="M{290 + k * 10} {556 + k * 22} c40 -20 80 20 120 0" stroke="{CYAN}" stroke-width="8" stroke-opacity="0.75" fill="none"{RC}/>' for k in range(3)))
    flakes = g("tuyet", "".join(tuyet(x, y, rr) for x, y, rr in ((380, 450, 12), (430, 520, 10), (360, 590, 9), (440, 430, 8))))
    th = nhiet_ke(440, 660, 160, 0.62)
    return svg(defs(p), o, head, th, wind, flakes)


# ---------- 3. Chuông báo lạnh trên lưỡi + huy chương ----------
def c_huy_chuong(p="hc"):
    r = random.Random(3)
    o = luoi(p, r)
    nerve = f'<path d="M150 980 C150 860 190 760 200 640" stroke="{YB}" stroke-width="22" fill="none"{RC}/><path d="M150 980 C150 860 190 760 200 640" stroke="{ORG}" stroke-width="6" stroke-opacity="0.5" fill="none"{RC}/>'
    bell = (f'<path d="M150 600 C150 520 170 480 200 470 C230 480 250 520 250 600 L262 616 L138 616Z" fill="url(#{p}cold)"/>'
            f'<circle cx="200" cy="470" r="10" fill="{SEA2}"/>' + E(200, 624, 16, 12, SEA2)
            + f'<path d="M168 520 C170 500 180 490 190 486" stroke="{W}" stroke-width="7" stroke-opacity="0.7" fill="none"{RC}/>')
    waves = g("rung", f'<path d="M110 520 q-16 30 0 60 M90 505 q-24 45 0 90 M290 520 q16 30 0 60 M310 505 q24 45 0 90" stroke="{CYAN}" stroke-width="7" fill="none"{RC}/>')
    medal = g("sang", f'<circle cx="390" cy="470" r="110" fill="url(#{p}glowy)"/>') + huy_chuong(390, 470, 62, p)
    leaf = la_bac_ha(90, 330, 0.7, -30, G1) + la_bac_ha(450, 760, 0.6, 40, G2)
    return svg(defs(p), o, leaf, nerve, g("chuong", bell), waves, medal)


# ---------- 4–5. Cổng báo lạnh trên màng dây thần kinh ----------
def mat_cat(p, r, cong_mo):
    o = luoi(p, r, haze=True)
    o += mang(470, 560)
    gates = "".join(cong(x, 515, cong_mo) for x in (110, 270, 430))
    return o, gates


def c_cong_lanh(p="cl"):
    r = random.Random(4)
    o, _ = mat_cat(p, r, False)
    closed = "".join(cong(x, 515, False) for x in (110, 430))
    opened = cong(270, 515, True)
    wind = g("gio", "".join(f'<path d="M{150 + k * 40} {330 + k * 30} c30 -20 60 20 90 0" stroke="{CYAN}" stroke-width="9" stroke-opacity="0.8" fill="none"{RC}/>' for k in range(3))
             + "".join(tuyet(x, y, 10) for x, y in ((160, 300), (380, 280), (300, 380))))
    sig = flow("M270 560 L270 960")
    return svg(defs(p), o, closed, opened, wind, g("tin", sig))


def c_menthol(p="mt"):
    r = random.Random(4)
    o, gates = mat_cat(p, r, True)
    mols = g("phan_tu", menthol(110, 420, 1.0) + menthol(270, 420, 1.0) + menthol(430, 420, 1.0))
    floaters = g("troi", menthol(180, 300, 0.7) + menthol(360, 280, 0.7) + menthol(470, 340, 0.6))
    sig = flow("M270 560 L270 980")
    sig2 = flow("M110 560 L110 980")
    return svg(defs(p), o, gates, mols, floaters, g("tin", sig), g("tin2", sig2))


# ---------- 6. Tín hiệu lên não, não quàng khăn ----------
def c_nao_lanh(p="nl"):
    r = random.Random(6)
    o = f'<rect width="540" height="960" fill="url(#{p}deep)"/>'
    o += "".join(tuyet(r.uniform(0, 540), r.uniform(0, 960), r.uniform(6, 12), W, 0.6) for _ in range(26))
    o += f'<path d="M-10 860 C120 820 420 880 560 830 L560 970 L-10 970Z" fill="{SAND}"/><path d="M-10 860 C120 820 420 880 560 830 L560 970 L-10 970Z" fill="{RED}" fill-opacity="0.38"/>'
    o += "".join(E(x, 900 + (x % 3) * 12, 14, 10, SAND, ' fill-opacity="0.6"') for x in range(20, 540, 50))
    nerve_d = "M270 860 C250 760 300 660 270 560"
    nerve = f'<path d="{nerve_d}" stroke="{YB}" stroke-width="18" fill="none"{RC}/>'
    brain = g("run", nao(270, 420, 1.0, khan=True))
    return svg(defs(p), o, nerve, brain, g("tin", flow("M270 860 C250 760 300 660 270 560")))


# ---------- 7. Hai cổng: nóng (ớt) và lạnh (bạc hà) ----------
def ot(cx, cy, s):
    return (f'<g transform="translate({cx} {cy}) rotate(-20) scale({s})"><path d="M-10 -40 C20 -40 30 0 20 40 C12 70 -4 90 -14 96 C-8 70 -30 20 -28 -10 C-26 -30 -20 -40 -10 -40Z" fill="{RED}"/>'
            f'<path d="M-16 -42 C-12 -56 0 -60 4 -70" stroke="{G3}" stroke-width="8" fill="none"{RC}/><path d="M-22 -44 C-10 -50 4 -48 10 -40" stroke="{G3}" stroke-width="10" fill="none"{RC}/>'
            f'<path d="M-6 -24 C2 -10 4 10 0 30" stroke="{W}" stroke-opacity="0.6" stroke-width="6" fill="none"{RC}/></g>')


def c_hai_cong(p="hg"):
    r = random.Random(7)
    o = f'<rect x="0" y="0" width="270" height="960" fill="url(#{p}warm)"/><rect x="270" y="0" width="270" height="960" fill="url(#{p}cold)"/>'
    flames = g("lua", "".join(f'<path d="M{x} 960 C{x - 30} 900 {x - 10} 860 {x} {820 - (x % 3) * 20} C{x + 10} 860 {x + 30} 900 {x} 960Z" fill="{YB}" fill-opacity="0.8"/>' for x in range(10, 260, 44)))
    ice = "".join(f'<path d="M{x} 960 L{x + 22} {860 - (x % 4) * 18} L{x + 44} 960Z" fill="{W}" fill-opacity="0.75"/>' for x in range(280, 540, 46))
    flakes = g("tuyet", "".join(tuyet(r.uniform(300, 530), r.uniform(240, 760), r.uniform(7, 12), W, 0.85) for _ in range(12)))
    o += f'<rect x="-10" y="470" width="560" height="80" fill="{YB}" fill-opacity="0.9"/>'
    gates = cong(150, 510, True, RED, RED_D, 150, 110) + cong(390, 510, True, CYAN, SEA, 150, 110)
    chili = ot(150, 330, 1.2)
    leaf = la_bac_ha(390, 340, 0.9, 15, G1)
    return svg(defs(p), o, flames, ice, flakes, gates, g("ot", chili), g("la", leaf))


# ---------- 8. Vườn bạc hà, con sâu ----------
def sau(x, y, s, mat_nhan=False, flip=False):
    segs = "".join(E(-k * 22, -12 + (6 if k % 2 else 0), 16, 15, G1 if k % 2 else G2) for k in range(5, 0, -1))
    head = E(0, -16, 20, 19, G2) + E(6, -22, 4.5, 5, NAVY) + f'<path d="M-4 -40 l-6 -14 M6 -38 l6 -14" stroke="{G4}" stroke-width="3"{RC}/>'
    if mat_nhan:
        head += f'<path d="M2 -6 q6 -6 12 0" stroke="{NAVY}" stroke-width="3" fill="none"{RC}/><path d="M0 -30 l8 4 M14 -30 l-6 4" stroke="{NAVY}" stroke-width="3"{RC}/>'
    else:
        head += f'<path d="M4 -8 q6 5 12 0" stroke="{NAVY}" stroke-width="3" fill="none"{RC}/>'
    feet = "".join(E(-k * 22, 2, 5, 4, G4) for k in range(5))
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{feet}{segs}{head}</g>'


def c_vuon(p="vu"):
    r = random.Random(8)
    o = vuon(p, r, 620)
    big = la_bac_ha(300, 520, 1.9, 10, G1)
    bug = g("sau", sau(150, 600, 1.0))
    return svg(defs(p), o, big, bug)


# ---------- 9–10. Lá phóng to: túi dầu, sâu bỏ chạy ----------
def la_to(p, r):
    o = f'<rect width="540" height="960" fill="url(#{p}grass)"/>'
    o += f'<path d="M270 -40 C620 120 640 760 270 1000 C-100 760 -80 120 270 -40Z" fill="url(#{p}leaf)"/>'
    o += f'<path d="M270 -40 L270 1000" stroke="{G4}" stroke-width="14"/>'
    for k in range(7):
        y = 60 + k * 130
        o += f'<path d="M270 {y + 40} C340 {y} 420 {y - 10} 500 {y - 40}" stroke="{G4}" stroke-width="7" fill="none"/><path d="M270 {y + 40} C200 {y} 120 {y - 10} 40 {y - 40}" stroke="{G4}" stroke-width="7" fill="none"/>'
    o += "".join(f'<path d="M{x} 0 l0 {r.uniform(10, 20):.0f}" stroke="{W}" stroke-opacity="0.4" stroke-width="3"/>' for x in range(0, 540, 36))
    return o


def tui_dau(cx, cy, rr):
    return (E(cx + 3, cy + 5, rr, rr * 0.9, G4, ' fill-opacity="0.45"') + E(cx, cy, rr, rr * 0.9, YB, ' fill-opacity="0.55"')
            + E(cx, cy, rr * 0.75, rr * 0.68, W, ' fill-opacity="0.25"') + E(cx - rr * 0.35, cy - rr * 0.35, rr * 0.28, rr * 0.2, W, ' fill-opacity="0.9"'))


def c_la_dau(p="ld"):
    r = random.Random(9)
    o = la_to(p, r)
    pts = [(r.uniform(80, 460), r.uniform(260, 760)) for _ in range(14)]
    glands = "".join(tui_dau(x, y, r.uniform(20, 32)) for x, y in pts)
    sparkle = g("lap", "".join(f'<path d="M{x - 26:.0f} {y - 26:.0f} l8 0 m-4 -4 l0 8" stroke="{W}" stroke-width="4"{RC}/>' for x, y in pts[::2]))
    return svg(defs(p), o, glands, sparkle)


def kien(x, y, s=1.0):
    return f'<g transform="translate({x} {y}) scale({s})" fill="{NAVY}">' + E(-14, 0, 8, 6, NAVY) + E(0, -2, 6, 5, NAVY) + E(12, -4, 6, 6, NAVY) + f'<path d="M-8 2 l-6 10 M0 2 l0 11 M6 0 l6 10 M14 -8 l6 -8" stroke="{NAVY}" stroke-width="2.5"{RC}/></g>'


def c_sau_chay(p="sc"):
    r = random.Random(9)
    o = la_to(p, r)
    pts = [(r.uniform(80, 460), r.uniform(260, 760)) for _ in range(14)]
    glands = "".join(tui_dau(x, y, r.uniform(20, 32)) for x, y in pts)
    bug = g("sau", sau(300, 560, 1.3, mat_nhan=True, flip=True), f'<path d="M210 520 l-20 -14 M214 540 l-26 -2 M210 560 l-20 12" stroke="{W}" stroke-width="5"{RC}/>')
    ants_path = "M120 900 C160 800 90 720 60 640"
    ants = g("kien", "".join(kien(130 - k * 22, 880 - k * 60, 1.2) for k in range(4)))
    trail = f'<path d="{ants_path}" stroke="{W}" stroke-width="4" stroke-dasharray="4 12" fill="none"{RC}/>'
    return svg(defs(p), o, glands, trail, ants, bug)


# ---------- 11. Thang mát → buốt ----------
def c_thang(p="th"):
    r = random.Random(11)
    o = bep(p, r, 700)
    board = f'<rect x="80" y="260" width="380" height="380" rx="20" fill="{W}" stroke="{GR2}" stroke-width="6"/>'
    bar = (f'<defs><linearGradient id="{p}scale" x1="0" y1="1" x2="0" y2="0"><stop offset="0" stop-color="{SL2}"/><stop offset="0.5" stop-color="{CYAN}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient></defs>'
           f'<rect x="230" y="290" width="80" height="320" rx="40" fill="url(#{p}scale)"/>')
    icons = (f'<g transform="translate(150 560)">' + tuyet(0, 0, 14, CYAN) + '</g>'
             + f'<g transform="translate(150 340)">' + tuyet(0, 0, 22, NAVY) + tuyet(26, 18, 12, NAVY) + '</g>'
             + f'<path d="M370 330 l16 -16 m-16 16 l16 16 M392 330 l16 -16 m-16 16 l16 16" stroke="{RED}" stroke-width="6"{RC}/>'
             + f'<path d="M372 560 q12 10 24 0" stroke="{G3}" stroke-width="6" fill="none"{RC}/><circle cx="378" cy="548" r="4" fill="{G3}"/><circle cx="392" cy="548" r="4" fill="{G3}"/>')
    pointer = g("kim", f'<path d="M210 540 L180 524 L180 556Z" fill="{RED}"/><rect x="150" y="534" width="40" height="12" rx="6" fill="{RED}"/>')
    candy = g("keo", keo(420, 800, 60))
    cool = g("hoi", hoi_lanh(420, 730, 0.7, 3))
    glow = g("vung", f'<rect x="236" y="500" width="68" height="104" rx="30" fill="{W}" fill-opacity="0.35"/>')
    return svg(defs(p), o, board, bar, glow, icons, pointer, candy, cool)


# ---------- 12. Cốc nước buốt hơn ----------
def c_coc_nuoc(p="cn"):
    r = random.Random(12)
    o = bep(p, r, 640)
    glass = (f'<path d="M190 380 L350 380 L330 720 L210 720Z" fill="{W}" fill-opacity="0.45" stroke="{GR1}" stroke-width="5"/>'
             f'<path d="M198 460 L342 460 L330 716 L210 716Z" fill="{CYAN}" fill-opacity="0.55"/>'
             f'<path d="M212 400 L226 700" stroke="{W}" stroke-width="10" stroke-opacity="0.7"{RC}/>')
    burst = g("bung", f'<circle cx="270" cy="550" r="210" fill="url(#{p}glowc)"/>'
              + "".join(tuyet(270 + 190 * math.cos(math.radians(a)), 550 + 190 * math.sin(math.radians(a)), 16, W) for a in range(0, 360, 45))
              + "".join(f'<path d="M{270 + 130 * math.cos(math.radians(a)):.0f} {550 + 130 * math.sin(math.radians(a)):.0f} L{270 + 165 * math.cos(math.radians(a)):.0f} {550 + 165 * math.sin(math.radians(a)):.0f}" stroke="{W}" stroke-width="7"{RC}/>' for a in range(22, 360, 45)))
    wrapper = f'<path d="M380 760 L460 744 L470 790 L392 806Z" fill="{W}" fill-opacity="0.85"/><path d="M396 768 L452 758" stroke="{CYAN}" stroke-width="6"/>'
    return svg(defs(p), o, burst, glass, wrapper)


# ---------- 13–14. Người chạy dưới nắng ----------
def c_chay_mat(p="cm"):
    r = random.Random(13)
    o = cong_vien(p, r)
    aura = g("mat", f'<ellipse cx="250" cy="600" rx="150" ry="210" fill="url(#{p}glowc)"/>' + "".join(tuyet(x, y, 10) for x, y in ((150, 470), (360, 520), (170, 700), (340, 690))))
    runner = g("nguoi", nguoi_chay(240, 840, 1.5, gel=True))
    rays = g("nang", "".join(f'<path d="M{420 + 90 * math.cos(math.radians(a)):.0f} {230 + 90 * math.sin(math.radians(a)):.0f} L{420 + 125 * math.cos(math.radians(a)):.0f} {230 + 125 * math.sin(math.radians(a)):.0f}" stroke="{YB}" stroke-width="8"{RC}/>' for a in range(0, 360, 30)))
    return svg(defs(p), o, rays, aura, runner)


def c_than_nhiet(p="tn"):
    r = random.Random(13)
    o = cong_vien(p, r)
    runner = g("nguoi", nguoi_chay(200, 840, 1.5, gel=True))
    th = nhiet_ke(410, 700, 380, 0.55)
    rise = g("dang", f'<rect x="404" y="{700 - 380 * 0.85:.0f}" width="12" height="{380 * 0.3:.0f}" rx="6" fill="{RED}"/>'
             + f'<path d="M450 420 l0 -60 m-14 14 l14 -14 l14 14" stroke="{RED}" stroke-width="8" fill="none"{RC}/>')
    drops = "".join(f'<path d="M{x} {y} q-8 14 0 20 q8 -6 0 -20Z" fill="{CYAN}"/>' for x, y in ((250, 520), (176, 560)))
    return svg(defs(p), o, runner, drops, th, rise)


# ---------- 15. Nắng gắt: kẹo bị gạch ----------
def c_nang_keo(p="nn"):
    r = random.Random(15)
    o = cong_vien(p, r)
    rays = g("nang", "".join(f'<path d="M{420 + 90 * math.cos(math.radians(a)):.0f} {230 + 90 * math.sin(math.radians(a)):.0f} L{420 + 125 * math.cos(math.radians(a)):.0f} {230 + 125 * math.sin(math.radians(a)):.0f}" stroke="{YB}" stroke-width="8"{RC}/>' for a in range(0, 360, 30)))
    bench = (f'<rect x="80" y="600" width="360" height="34" rx="8" fill="{BROWN}"/><rect x="100" y="634" width="22" height="90" fill="{BROWN_D}"/><rect x="398" y="634" width="22" height="90" fill="{BROWN_D}"/>'
             f'<rect x="80" y="540" width="360" height="26" rx="8" fill="{BROWN}"/>')
    candy = keo(260, 520, 80)
    cross = g("gach", f'<path d="M180 440 L340 600 M340 440 L180 600" stroke="{RED}" stroke-width="18"{RC}/>')
    heat = g("hoi", "".join(f'<path d="M{x} 760 q-12 -20 0 -40 q12 -20 0 -40" stroke="{ORG}" stroke-width="6" stroke-opacity="0.6" fill="none"{RC}/>' for x in (150, 250, 350, 450)))
    return svg(defs(p), o, rays, bench, candy, cross, heat)


# ---------- 16. Bóng râm: uống nước ----------
def c_bong_ram(p="br"):
    r = random.Random(16)
    o = cong_vien(p, r, nang=False)
    tree = (f'<rect x="96" y="300" width="44" height="420" fill="{BROWN_D}"/>'
            + "".join(f'<circle cx="{118 + r.uniform(-170, 220):.0f}" cy="{250 + r.uniform(-90, 90):.0f}" r="{r.uniform(60, 100):.0f}" fill="{r.choice((G2, G3, G4))}"/>' for _ in range(10))
            + f'<ellipse cx="260" cy="740" rx="250" ry="50" fill="{G4}" fill-opacity="0.45"/>')
    person = nguoi_ngoi_uong(230, 730, 1.6)
    breeze = g("gio", "".join(f'<path d="M{330 + k * 20} {520 + k * 40} c30 -16 60 16 90 0" stroke="{W}" stroke-width="7" stroke-opacity="0.8" fill="none"{RC}/>' for k in range(3)))
    candy = keo(440, 770, 30)
    return svg(defs(p), o, tree, person, candy, breeze)


# ---------- 17. Teaser: hồng xanh, chén trà ----------
def c_hong_tra(p="ht"):
    r = random.Random(17)
    o = bep(p, r, 620)
    pers = (E(190, 640, 96, 84, G1) + E(190, 640, 96, 84, G3, ' fill-opacity="0.35"') + E(160, 600, 26, 18, W, ' fill-opacity="0.45"')
            + "".join(f'<path d="M190 560 L{190 + 46 * math.cos(math.radians(a)):.0f} {560 + 24 * math.sin(math.radians(a)):.0f}" stroke="{G4}" stroke-width="16"{RC}/>' for a in (200, 250, 290, 340))
            + f'<path d="M190 556 L196 524" stroke="{BROWN_D}" stroke-width="8"{RC}/>')
    pot = (f'<path d="M330 560 C330 500 460 500 460 560 L452 640 C440 664 350 664 338 640Z" fill="{SEA}"/><path d="M458 570 C500 560 500 620 456 620" stroke="{SEA}" stroke-width="12" fill="none"/>'
           f'<path d="M332 580 L300 556" stroke="{SEA}" stroke-width="14"{RC}/><rect x="380" y="488" width="30" height="16" rx="6" fill="{SEA2}"/>')
    cup = f'<path d="M300 700 L400 700 L390 760 C386 772 314 772 310 760Z" fill="{W}"/><ellipse cx="350" cy="702" rx="48" ry="10" fill="{BROWN}"/>'
    steam = g("hoi", "".join(f'<path d="M{x} 690 q-10 -20 0 -40 q10 -20 0 -40" stroke="{W}" stroke-width="6" stroke-opacity="0.8" fill="none"{RC}/>' for x in (334, 352, 370)))
    return svg(defs(p), o, g("qua", pers), pot, cup, steam)


# ---------- 18. Màn kết ----------
def ke_sach(x0, x1, ys, r, cols):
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


def c_nen_ket(p="kt"):
    r = random.Random(11)
    wall = f'<rect width="540" height="960" fill="url(#{p}day)"/>'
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


S = {"A-BAN-KEO": c_ban_keo(), "A-NGAM-KEO": c_ngam_keo(), "A-HUY-CHUONG": c_huy_chuong(), "A-CONG-LANH": c_cong_lanh(), "A-MENTHOL": c_menthol(),
     "A-NAO-LANH": c_nao_lanh(), "A-HAI-CONG": c_hai_cong(), "A-VUON": c_vuon(), "A-LA-DAU": c_la_dau(), "A-SAU-CHAY": c_sau_chay(), "A-THANG": c_thang(),
     "A-COC-NUOC": c_coc_nuoc(), "A-CHAY-MAT": c_chay_mat(), "A-THAN-NHIET": c_than_nhiet(), "A-NANG-KEO": c_nang_keo(), "A-BONG-RAM": c_bong_ram(),
     "A-HONG-TRA": c_hong_tra(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_A = lambda l, sp, per, r=9, col=W: {"layer": l, "recipe": "along", "path": "flow", "spacing": sp, "period_s": per, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": col}
MOTION = {
    "A-BAN-KEO": [_B("hoi", 14, 4, 1.6), _T("tuyet", 0.3, 0.9)],
    "A-NGAM-KEO": [_B("gio", 8, 14, 1.2), _T("tuyet", 0.3, 0.8)],
    "A-HUY-CHUONG": [_B("chuong", 3, 8, 0.3), _P("rung", 0.1, 0.6), _P("sang", 0.4, 1.4)],
    "A-CONG-LANH": [_B("gio", 10, 18, 1.4), _A("tin", 60, 0.9, 9, "#FFC907")],
    "A-MENTHOL": [_B("phan_tu", 6, 0, 0.9), _B("troi", 14, 10, 1.8), _A("tin", 50, 0.7, 10, "#FFC907"), _A("tin2", 60, 0.8, 9, "#FFC907")],
    "A-NAO-LANH": [_B("run", 2, 6, 0.18), _A("tin", 50, 0.7, 11, "#FFC907")],
    "A-HAI-CONG": [_B("lua", 10, 0, 0.8), _T("tuyet", 0.3, 1.0), _B("ot", 6, 0, 1.4), _B("la", 6, 0, 1.6)],
    "A-VUON": [_B("sau", 4, 16, 1.2)],
    "A-LA-DAU": [_T("lap", 0.0, 0.8)],
    "A-SAU-CHAY": [_B("sau", 6, 14, 0.5), _B("kien", 10, 8, 0.6)],
    "A-THANG": [{"layer": "keo", "recipe": "rotate", "center": [420, 800], "period_s": 3.0}, _B("may", 0, 40, 2.4), _B("kim", 18, 0, 1.4), _B("hoi", 14, 4, 1.6), _P("vung", 0.1, 1.2)],
    "A-COC-NUOC": [_P("bung", 0.2, 0.9)],
    "A-CHAY-MAT": [_B("nguoi", 10, 0, 0.4), _P("mat", 0.4, 1.0), _T("nang", 0.4, 1.2)],
    "A-THAN-NHIET": [_B("nguoi", 10, 0, 0.4), _P("dang", 0.2, 0.9)],
    "A-NANG-KEO": [_T("nang", 0.4, 1.2), _P("gach", 0.5, 0.9), _B("hoi", 10, 0, 1.4)],
    "A-BONG-RAM": [_B("gio", 6, 18, 1.6)],
    "A-HONG-TRA": [_B("hoi", 22, 6, 1.2), _B("may", 0, 40, 2.4), _B("qua", 8, 0, 1.6)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
