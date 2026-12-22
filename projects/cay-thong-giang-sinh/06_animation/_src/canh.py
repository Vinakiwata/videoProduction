"""Cảnh (kind=scene) cho 'Vì sao cây thông là cây của Giáng Sinh?'. Khung 540×960, chỉ màu scene_colors (+ trắng cho tuyết).
Vật chính trong vùng an toàn chia 2: x 32–454, y 110–730. Tấm chữ ở đỉnh (y ≈ 115–195) nên vật chính đặt từ y ≈ 230 trở xuống.
Cây thông vẽ như thật: nhiều tầng cành rủ, mép tầng răng cưa, nửa trái sáng hơn (ánh sáng từ trái), có tuyết đọng mép tầng."""
import math
import random
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SKY1, SKY2, SKY3, SKY4 = "#4A98D6", "#8AA6CF", "#5B7DB1", "#6F879E"
G1, G2, G3, G4 = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A"
BROWN, BROWN_D = "#8A5A2B", "#6B4A2E"
SEA, SEA2, NAVY = "#1F7FC4", "#145A9E", "#0A2A66"
SAND, SAND2 = "#F2D49B", "#E3BC78"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
ORG, RED, RED_D = "#FF7A2F", "#E0362B", "#A8231B"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    body = "\n".join(parts)
    used = set(_re.findall(r'url\(#([^)]+)\)', body))
    body = _re.sub(r'<(linear|radial)Gradient id="([^"]+)".*?</\1Gradient>', lambda m: m.group(0) if m.group(2) in used else "", body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + body + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def lg(id_, c1, c2, x2=0, y2=1):
    return f'<linearGradient id="{id_}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{c1}"/><stop offset="1" stop-color="{c2}"/></linearGradient>'


def defs(p):
    return ('<defs>' + lg(f"{p}day", SKY1, SKY2) + lg(f"{p}winter", SKY3, SKY2) + lg(f"{p}night", NAVY, SEA2)
            + lg(f"{p}snow", W, GR1) + lg(f"{p}stone", GR1, GR2) + lg(f"{p}sandst", SAND2, BROWN)
            + f'<radialGradient id="{p}glow" cx="0.5" cy="0.5" r="0.5"><stop offset="0" stop-color="{SAND}" stop-opacity="0.9"/><stop offset="1" stop-color="{SAND}" stop-opacity="0"/></radialGradient>'
            + '</defs>')


def pine(x, base, h, w, dark=G4, mid=G3, light=G2, snow=False, tiers=6, seed=0, trunk=True):
    """Cây thông nhiều tầng: mỗi tầng là khối tam giác có mép dưới răng cưa rủ xuống; nửa trái sáng hơn."""
    r = random.Random(seed)
    o = ""
    if trunk:
        o += f'<rect x="{x - w * 0.06:.1f}" y="{base - h * 0.14:.1f}" width="{w * 0.12:.1f}" height="{h * 0.16:.1f}" rx="3" fill="{BROWN_D}"/>'
    for i in range(tiers):
        f = i / (tiers - 1)                       # 0 = tầng đỉnh, 1 = tầng đáy
        top = base - h + h * 0.13 * i
        bot = top + h * (0.2 + 0.08 * f)
        hw = w * (0.13 + 0.37 * f)
        n = 5 + i
        pts = []
        for k in range(n + 1):
            u = k / n
            px = x - hw + 2 * hw * u
            sag = math.sin(u * math.pi) * h * 0.02
            pts.append((px, bot + sag))
        d = f"M{x:.1f} {top:.1f} L{pts[0][0]:.1f} {pts[0][1] - h * 0.02:.1f}"
        for k in range(n):
            (ax, ay), (bx, by) = pts[k], pts[k + 1]
            mx = (ax + bx) / 2
            d += f" Q{mx:.1f} {max(ay, by) + h * 0.035 + r.uniform(0, h * 0.01):.1f} {bx:.1f} {by - (h * 0.02 if k == n - 1 else 0):.1f}"
        d += "Z"
        o += f'<path d="{d}" fill="{dark}"/>'
        # nửa trái sáng
        o += f'<path d="M{x:.1f} {top:.1f} L{x - hw:.1f} {bot - h * 0.02:.1f} Q{x - hw * 0.5:.1f} {bot + h * 0.04:.1f} {x - hw * 0.08:.1f} {bot + h * 0.01:.1f}Z" fill="{mid}"/>'
        o += f'<path d="M{x:.1f} {top + h * 0.03:.1f} L{x - hw * 0.55:.1f} {bot - h * 0.04:.1f} L{x - hw * 0.2:.1f} {bot - h * 0.03:.1f}Z" fill="{light}" fill-opacity="0.8"/>'
        if snow:
            o += f'<path d="M{x - hw * 0.92:.1f} {bot - h * 0.005:.1f} Q{x - hw * 0.4:.1f} {bot + h * 0.03:.1f} {x + hw * 0.1:.1f} {bot - h * 0.01:.1f}" stroke="{W}" stroke-width="{max(3, h * 0.022):.1f}" fill="none"{RC}/>'
            if i == 0:
                o += f'<path d="M{x - hw * 0.3:.1f} {top + h * 0.06:.1f} L{x:.1f} {top:.1f} L{x + hw * 0.2:.1f} {top + h * 0.05:.1f}Z" fill="{W}"/>'
    return o


def bare_tree(x, base, h, seed=3, col=BROWN_D):
    """Cây rụng lá: thân và cành phân nhánh đệ quy, không lá."""
    r = random.Random(seed)
    out = []

    def br(x0, y0, ang, ln, wd, depth):
        x1 = x0 + ln * math.cos(ang)
        y1 = y0 + ln * math.sin(ang)
        out.append(f'<path d="M{x0:.1f} {y0:.1f} L{x1:.1f} {y1:.1f}" stroke="{col}" stroke-width="{wd:.1f}"{RC}/>')
        if depth == 0:
            return
        for s in (-1, 1):
            br(x1, y1, ang + s * r.uniform(0.3, 0.6), ln * r.uniform(0.62, 0.75), wd * 0.62, depth - 1)
        if depth > 2 and r.random() < 0.6:
            br(x1, y1, ang + r.uniform(-0.15, 0.15), ln * 0.7, wd * 0.6, depth - 2)
    br(x, base, -math.pi / 2, h * 0.32, h * 0.055, 5)
    return "".join(out)


def snowflakes(seed=1, n=46, x0=0, x1=540, y0=0, y1=960):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(2.2, 4.6):.1f}" fill="{W}" fill-opacity="{r.uniform(0.55, 0.95):.2f}"/>' for _ in range(n))


def cloud(x, y, s=1.0, col=W, op=0.9):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}" fill-opacity="{op}">'
            '<ellipse cx="0" cy="0" rx="62" ry="26"/><circle cx="-26" cy="-14" r="26"/><circle cx="14" cy="-24" r="32"/><circle cx="44" cy="-8" r="22"/></g>')


def ground_snow(p, y=760):
    return (f'<path d="M0 {y} C120 {y - 26} 260 {y + 18} 380 {y - 8} C450 {y - 22} 500 {y - 6} 540 {y - 14} L540 960 L0 960Z" fill="url(#{p}snow)"/>'
            f'<path d="M40 {y + 70} C140 {y + 56} 220 {y + 84} 330 {y + 66}" stroke="{GR1}" stroke-width="6" fill="none" stroke-opacity="0.7"{RC}/>')


# ---------- 1. Rừng mùa đông: cây rụng lá bên trái, thông xanh bên phải ----------
def c_rung_dong(p="rd"):
    sky = f'<rect width="540" height="960" fill="url(#{p}winter)"/>'
    hills = (f'<path d="M0 600 C90 540 180 560 260 520 C340 480 440 540 540 500 L540 780 L0 780Z" fill="{SKY4}"/>'
             f'<path d="M0 660 C120 620 230 650 330 610 C420 580 480 610 540 600 L540 800 L0 800Z" fill="{GR1}"/>')
    far = "".join(pine(x, 680, hh, hh * 0.5, dark=SKY4, mid=SKY3, light=SKY2, trunk=False, tiers=4, seed=x) for x, hh in ((40, 120), (90, 90), (470, 110), (510, 80)))
    bare = bare_tree(150, 800, 560, seed=5) + bare_tree(60, 790, 300, seed=9)
    snow_on_bare = "".join(f'<ellipse cx="{x}" cy="{y}" rx="12" ry="4" fill="{W}"/>' for x, y in ((150, 620), (118, 560), (190, 540), (86, 470), (215, 460)))
    big = pine(360, 810, 560, 300, snow=True, seed=11)
    fallen = "".join(f'<ellipse cx="{x}" cy="{y}" rx="9" ry="4" fill="{BROWN}" transform="rotate({a} {x} {y})"/>' for x, y, a in ((110, 828, 20), (170, 846, -30), (210, 822, 45), (80, 860, 10)))
    return svg(defs(p), sky, hills, far, ground_snow(p, 790), g("bare", bare, snow_on_bare, fallen), g("pine", big), g("snow", snowflakes(1)))


# ---------- 2. Quảng trường thị trấn Bắc Đức, cây xanh giữa quảng trường ----------
def house(x, y, w, h, roof=RED_D, wall=SAND, beam=BROWN_D, flag=None):
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{wall}"/>'
         f'<path d="M{x - 8} {y} L{x + w / 2} {y - w * 0.75} L{x + w + 8} {y}Z" fill="{roof}"/>'
         f'<path d="M{x + w / 2} {y - w * 0.75} L{x + w + 8} {y} L{x + w / 2} {y}Z" fill="{BROWN_D}" fill-opacity="0.25"/>')
    # khung gỗ (fachwerk)
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="none" stroke="{beam}" stroke-width="6"/>'
    o += f'<path d="M{x} {y + h * 0.5} L{x + w} {y + h * 0.5} M{x + w / 2} {y} L{x + w / 2} {y + h} M{x} {y} L{x + w / 2} {y + h * 0.5} M{x + w} {y} L{x + w / 2} {y + h * 0.5}" stroke="{beam}" stroke-width="5"/>'
    for wx in (x + w * 0.18, x + w * 0.62):
        o += f'<rect x="{wx:.0f}" y="{y + h * 0.62:.0f}" width="{w * 0.2:.0f}" height="{h * 0.22:.0f}" fill="{GR3}"/>'
    o += f'<rect x="{x + w * 0.4:.0f}" y="{y + h * 0.66:.0f}" width="{w * 0.2:.0f}" height="{h * 0.34:.0f}" rx="4" fill="{BROWN}"/>'
    return o


def c_hoi_nghe(p="hn"):
    sky = f'<rect width="540" height="960" fill="url(#{p}winter)"/>'
    houses = (house(-10, 430, 150, 240, roof=RED_D) + house(150, 470, 120, 200, roof=RED) + house(300, 450, 130, 220, roof=RED_D, wall=SAND2)
              + house(440, 420, 140, 250, roof=RED))
    chimney = f'<rect x="210" y="360" width="22" height="60" fill="{GR3}"/><rect x="500" y="330" width="22" height="60" fill="{GR3}"/>'
    square = (f'<path d="M0 670 L540 670 L540 960 L0 960Z" fill="url(#{p}stone)"/>'
              + "".join(f'<path d="M0 {y} L540 {y}" stroke="{GR3}" stroke-opacity="0.35" stroke-width="3"/>' for y in range(700, 960, 34))
              + "".join(f'<path d="M{x} 670 L{x + (x - 270) * 0.6:.0f} 960" stroke="{GR3}" stroke-opacity="0.25" stroke-width="3"/>' for x in range(30, 540, 60))
              + f'<path d="M0 670 L540 670" stroke="{W}" stroke-width="8"/>')
    tree = pine(270, 790, 440, 230, snow=True, seed=21)
    deco = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{RED}"/><circle cx="{x - 3}" cy="{y - 3}" r="3" fill="{W}" fill-opacity="0.7"/>' for x, y in
                   ((240, 460), (300, 500), (220, 560), (320, 580), (260, 620), (190, 680), (350, 690), (280, 720)))
    ribbons = (f'<path d="M210 520 C250 540 300 530 330 510" stroke="{SAND}" stroke-width="7" fill="none"{RC}/>'
               f'<path d="M180 640 C240 670 320 660 370 630" stroke="{SAND}" stroke-width="7" fill="none"{RC}/>')
    base = f'<rect x="236" y="780" width="68" height="40" rx="6" fill="{BROWN}"/><path d="M236 792 L304 792" stroke="{BROWN_D}" stroke-width="5"/>'
    flags = (f'<path d="M66 340 L66 270" stroke="{BROWN_D}" stroke-width="5"/><path d="M66 272 L112 286 L66 300Z" fill="{RED}"/>'
             f'<path d="M370 340 L370 280" stroke="{BROWN_D}" stroke-width="5"/><path d="M370 282 L416 296 L370 310Z" fill="{SAND}"/>')
    smoke = "".join(f'<circle cx="{221 + k * 6}" cy="{340 - k * 34}" r="{12 + k * 3}" fill="{GR1}" fill-opacity="{0.6 - k * 0.12:.2f}"/>' for k in range(4)) + \
        "".join(f'<circle cx="{511 + k * 6}" cy="{310 - k * 34}" r="{12 + k * 3}" fill="{GR1}" fill-opacity="{0.6 - k * 0.12:.2f}"/>' for k in range(4))
    return svg(defs(p), sky, g("smoke", smoke), chimney, houses, square, g("flags", flags), g("tree", tree, ribbons), base, g("deco", deco), g("snow", snowflakes(2, 34)))


# ---------- 3. Nhà thờ Strasbourg: sa thạch hồng nâu, một tháp nhọn bên trái, cửa vòm, cửa sổ hoa hồng ----------
def c_strasbourg(p="sb"):
    sky = f'<rect width="540" height="960" fill="url(#{p}day)"/>'
    clouds = cloud(430, 260, 0.9) + cloud(120, 330, 0.7, op=0.75)
    body = f'<rect x="80" y="330" width="380" height="460" fill="url(#{p}sandst)"/>'
    # tháp bắc (trái) với chóp nhọn cao — đặc trưng của nhà thờ Strasbourg
    tower = (f'<rect x="80" y="180" width="130" height="160" fill="url(#{p}sandst)"/>'
             f'<path d="M92 180 L145 20 L198 180Z" fill="{BROWN}"/>'
             + "".join(f'<path d="M{100 + k * 10} {180 - k * 26} L{190 - k * 10} {180 - k * 26}" stroke="{SAND2}" stroke-width="3"/>' for k in range(1, 6))
             + f'<path d="M145 20 L145 4" stroke="{BROWN_D}" stroke-width="4"/>'
             + "".join(f'<path d="M{x} 330 L{x} 220 Q{x + 12} 200 {x + 24} 220 L{x + 24} 330" fill="{SEA2}" fill-opacity="0.75"/>' for x in (100, 166)))
    right = f'<path d="M340 330 L340 250 L460 250 L460 330Z" fill="url(#{p}sandst)"/>' + "".join(f'<rect x="{x}" y="236" width="14" height="18" fill="{SAND2}"/>' for x in range(342, 460, 24))
    rose = (f'<circle cx="270" cy="430" r="66" fill="{SEA2}"/><circle cx="270" cy="430" r="66" fill="none" stroke="{SAND2}" stroke-width="8"/>'
            + "".join(f'<path d="M270 430 L{270 + 62 * math.cos(k * math.pi / 8):.0f} {430 + 62 * math.sin(k * math.pi / 8):.0f}" stroke="{SAND2}" stroke-width="4"/>' for k in range(16))
            + f'<circle cx="270" cy="430" r="16" fill="{ORG}"/>')
    tracery = "".join(f'<path d="M{x} 790 L{x} 330" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="5"/>' for x in (210, 330))
    gables = "".join(f'<path d="M{x - 40} 560 L{x} 500 L{x + 40} 560" stroke="{BROWN_D}" stroke-width="6" fill="none"{RC}/>' for x in (140, 270, 400))
    portal = (f'<path d="M220 790 L220 650 Q270 560 320 650 L320 790Z" fill="{BROWN_D}"/>'
              f'<path d="M232 790 L232 656 Q270 588 308 656 L308 790Z" fill="{NAVY}" fill-opacity="0.75"/>'
              + "".join(f'<path d="M{x} 790 L{x} 680 Q{x + 22} 640 {x + 44} 680 L{x + 44} 790Z" fill="{BROWN_D}" fill-opacity="0.85"/>' for x in (110, 386)))
    plaza = f'<rect x="0" y="790" width="540" height="170" fill="url(#{p}stone)"/><path d="M0 790 L540 790" stroke="{GR3}" stroke-width="6"/>'
    tree = pine(170, 880, 320, 170, seed=31)
    return svg(defs(p), sky, g("clouds", clouds), tower, right, body, tracery, gables, rose, portal, plaza, g("tree", tree))


# ---------- 4. Freiburg: rừng thông dày, đường mòn, gốc cây bị chặt ----------
def stump(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-22 0 L-18 -34 L18 -34 L22 0Z" fill="{BROWN}"/>'
            f'<ellipse cx="0" cy="-34" rx="18" ry="7" fill="{SAND2}"/><ellipse cx="0" cy="-34" rx="9" ry="3.5" fill="none" stroke="{BROWN}" stroke-width="2"/></g>')


def c_freiburg(p="fb"):
    sky = f'<rect width="540" height="960" fill="url(#{p}day)"/>'
    mts = (f'<path d="M0 470 L90 360 L170 430 L270 320 L380 430 L460 370 L540 430 L540 620 L0 620Z" fill="{SKY4}"/>'
           f'<path d="M250 340 L270 320 L292 342 L280 350 L266 338Z" fill="{W}"/>')
    rows = ""
    for row, (base, hh, cols, step) in enumerate(((560, 150, (SKY3, SKY4, SKY2), 52), (640, 210, (G4, G3, G2), 68))):
        for k, x in enumerate(range(-10, 560, step)):
            rows += pine(x + (row * 30), base + (k % 2) * 12, hh, hh * 0.5, *cols, trunk=False, tiers=5, seed=row * 100 + k)
    ground = (f'<path d="M0 640 L540 640 L540 960 L0 960Z" fill="{G3}"/>'
              f'<path d="M210 960 C240 850 300 760 285 640 L305 640 C330 760 300 860 340 960Z" fill="{SAND2}"/>'
              f'<path d="M0 700 L540 700" stroke="{G4}" stroke-opacity="0.4" stroke-width="10"/>')
    front = pine(80, 900, 420, 220, seed=41) + pine(470, 920, 380, 200, seed=42)
    stumps = stump(150, 820, 1.2) + stump(380, 800, 1.0) + stump(420, 870, 1.3)
    birds = "".join(f'<path d="M{x - 12} {y} Q{x - 6} {y - 8} {x} {y} Q{x + 6} {y - 8} {x + 12} {y}" stroke="{GR3}" stroke-width="3" fill="none"{RC}/>' for x, y in ((140, 250), (175, 270), (380, 230)))
    return svg(defs(p), sky, g("clouds", cloud(420, 240, 0.8)), g("birds", birds), mts, rows, ground, stumps, g("front", front))


# ---------- 5. Rừng đêm tuyết, một cây thông có nến (không vẽ người) ----------
def c_dem_tuyet(p="dt"):
    sky = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    r = random.Random(7)
    stars = "".join(f'<circle cx="{r.uniform(20, 520):.0f}" cy="{r.uniform(220, 560):.0f}" r="{r.uniform(1.5, 3.2):.1f}" fill="{W}"/>' for _ in range(30))
    moon = f'<circle cx="420" cy="280" r="42" fill="{SAND}"/><circle cx="438" cy="268" r="38" fill="{SEA2}" fill-opacity="0.0"/>'
    far = "".join(pine(x, 720 + (k % 2) * 14, 170 + (k % 3) * 30, 90, dark=NAVY, mid=SEA2, light=SEA2, trunk=False, tiers=5, seed=k) for k, x in enumerate(range(0, 560, 60)))
    ground = (f'<path d="M0 730 C140 700 300 750 540 712 L540 960 L0 960Z" fill="{GR1}"/>'
              f'<path d="M0 760 C160 740 330 780 540 748 L540 960 L0 960Z" fill="url(#{p}snow)" fill-opacity="0.85"/>')
    tree = pine(270, 830, 470, 260, snow=True, seed=51)
    glow = f'<circle cx="270" cy="560" r="230" fill="url(#{p}glow)" fill-opacity="0.35"/>'
    candles = ""
    for x, y in ((250, 440), (300, 480), (220, 540), (320, 560), (270, 600), (190, 660), (350, 670), (240, 720), (310, 730)):
        candles += (f'<rect x="{x - 4}" y="{y - 16}" width="8" height="18" rx="2" fill="{W}"/>'
                    f'<ellipse cx="{x}" cy="{y - 26}" rx="6" ry="10" fill="{ORG}"/><ellipse cx="{x}" cy="{y - 24}" rx="3" ry="6" fill="{SAND}"/>')
    return svg(defs(p), sky, g("stars", stars), moon, far, ground, g("glow", glow), g("tree", tree), g("candles", candles), g("snow", snowflakes(5, 40)))


# ---------- 6. Lâu đài Windsor: đá xám, Tháp Tròn trên gò, tường răng cưa, cửa sổ sáng có cây thông nhỏ ----------
def battlement(x, y, w, col):
    return "".join(f'<rect x="{x + k}" y="{y - 14}" width="14" height="16" fill="{col}"/>' for k in range(0, int(w) - 6, 24))


def c_windsor(p="wd"):
    sky = f'<rect width="540" height="960" fill="url(#{p}day)"/>'
    clouds = cloud(110, 260, 0.8) + cloud(440, 330, 0.65, op=0.75)
    mound = f'<path d="M150 520 C190 450 350 450 390 520Z" fill="{G3}"/>'
    rnd = (f'<rect x="190" y="320" width="160" height="180" fill="url(#{p}stone)"/>' + battlement(190, 322, 166, GR1)
           + f'<path d="M270 322 L270 230" stroke="{GR3}" stroke-width="5"/>')
    flag = f'<path d="M270 234 C300 222 320 250 350 238 L350 278 C320 290 300 262 270 274Z" fill="{RED}"/>'
    wall = (f'<rect x="20" y="520" width="500" height="250" fill="url(#{p}stone)"/>' + battlement(20, 522, 506, GR1)
            + f'<rect x="20" y="440" width="100" height="330" fill="{GR2}"/>' + battlement(20, 442, 106, GR2)
            + f'<rect x="420" y="450" width="100" height="320" fill="{GR2}"/>' + battlement(420, 452, 106, GR2)
            + "".join(f'<path d="M{x} 560 L{x} 600" stroke="{GR3}" stroke-width="8"{RC}/>' for x in (50, 90, 450, 490))
            + "".join(f'<path d="M20 {y} L520 {y}" stroke="{GR2}" stroke-opacity="0.5" stroke-width="3"/>' for y in range(560, 770, 40)))
    gate = f'<path d="M370 770 L370 690 Q395 650 420 690 L420 770Z" fill="{GR3}"/>'
    win = (f'<path d="M150 720 L150 610 Q205 560 260 610 L260 720Z" fill="{SAND}"/>'
           f'<path d="M150 720 L150 610 Q205 560 260 610 L260 720Z" fill="none" stroke="{GR3}" stroke-width="10"/>'
           f'<path d="M205 580 L205 720 M150 660 L260 660" stroke="{GR3}" stroke-width="5"/>')
    small = pine(205, 712, 120, 74, seed=61) + "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{ORG}"/>' for x, y in ((195, 640), (216, 660), (190, 684), (222, 690)))
    lawn = f'<path d="M0 770 L540 770 L540 960 L0 960Z" fill="{G2}"/><path d="M0 800 C180 790 360 820 540 796 L540 960 L0 960Z" fill="{G3}"/>'
    hedge = pine(470, 860, 200, 110, seed=62) + pine(60, 870, 230, 120, seed=63)
    return svg(defs(p), sky, g("clouds", clouds), mound, rnd, g("flag", flag), wall, gate, win, g("window", small), lawn, g("trees", hedge))


S = {"A-RUNG-DONG": c_rung_dong(), "A-HOI-NGHE": c_hoi_nghe(), "A-STRASBOURG": c_strasbourg(), "A-FREIBURG": c_freiburg(),
     "A-DEM-TUYET": c_dem_tuyet(), "A-WINDSOR": c_windsor()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_F = lambda l, dy, p: {"layer": l, "recipe": "fall", "dx": 0, "dy": dy, "period_s": p}
_U = lambda l, dy, p: {"layer": l, "recipe": "rise", "dx": 0, "dy": dy, "period_s": p}
MOTION = {
    "A-RUNG-DONG": [_F("snow", 960, 9.0), _B("pine", 2, 5, 3.0), _B("bare", 1, 3, 2.6)],
    "A-HOI-NGHE": [_F("snow", 960, 10.0), _B("flags", 3, 4, 1.4), _B("tree", 2, 3, 3.2), _T("deco", 0.6, 1.2), _B("smoke", 10, 6, 2.4)],
    "A-STRASBOURG": [_B("clouds", 4, 24, 6.0), _B("tree", 2, 4, 3.0)],
    "A-FREIBURG": [_B("clouds", 4, 22, 6.0), _B("birds", 14, 30, 3.0), _B("front", 2, 5, 3.2)],
    "A-DEM-TUYET": [_F("snow", 960, 11.0), _T("stars", 0.3, 1.6), _T("candles", 0.55, 0.5), _P("glow", 0.5, 1.4), _B("tree", 1, 3, 3.4)],
    "A-WINDSOR": [_B("clouds", 4, 22, 6.0), _B("flag", 6, 3, 1.2), _P("window", 0.75, 1.6), _B("trees", 2, 4, 3.0)],
}
