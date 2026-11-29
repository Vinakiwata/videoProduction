"""Cảnh chân thật (asset kind=scene) cho 'SpaceX được phép phóng 1 TRIỆU vệ tinh làm trung tâm dữ liệu AI'.
Khung dọc 540×960 (= 1080×1920 chia 2). Bầu trời đêm vũ trụ bằng dải phẳng (không gradient), sao nhấp nháy theo lớp.
"""
W, Y = "#FFFFFF", "#FFC907"
NIGHT, DEEP, BLUE, HAZE = "#0A2A66", "#145A9E", "#1F7FC4", "#5B7DB1"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def rnd(seed):
    while True:
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        yield seed / 0x7FFFFFFF


def stars(n, seed, rmin, rmax, yellow_every=9):
    r = rnd(seed); out = []
    for i in range(n):
        x, y, s = next(r) * 540, next(r) * 960, rmin + next(r) * (rmax - rmin)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{s:.1f}" fill="{Y if i % yellow_every == 0 else W}"/>')
    return out


def cross(x, y, s):
    return (f'<path d="M{x} {y - s} L{x + s * 0.18} {y - s * 0.18} L{x + s} {y} L{x + s * 0.18} {y + s * 0.18} L{x} {y + s} '
            f'L{x - s * 0.18} {y + s * 0.18} L{x - s} {y} L{x - s * 0.18} {y - s * 0.18}Z" fill="{W}"/>')


S = {}
S["A-VU-TRU"] = svg("0 0 540 960",
    g("sky", f'<rect x="0" y="0" width="540" height="960" fill="{NIGHT}"/>',
      f'<path d="M0 0 L220 0 L0 260Z" fill="{DEEP}" fill-opacity="0.6"/>',
      f'<path d="M540 960 L300 960 L540 640Z" fill="{DEEP}" fill-opacity="0.6"/>'),
    g("milky", f'<path d="M-40 760 L580 120 L580 300 L-40 940Z" fill="{BLUE}" fill-opacity="0.18"/>',
      f'<path d="M-40 800 L580 180 L580 240 L-40 870Z" fill="{HAZE}" fill-opacity="0.22"/>'),
    g("stars", *stars(170, 7, 0.6, 1.8)),
    g("twinkle", *stars(40, 99, 1.6, 2.8, 4), cross(90, 140, 9), cross(470, 330, 7), cross(400, 820, 8), cross(60, 600, 6)))

LAYERS = {"A-VU-TRU": ["sky", "milky", "stars", "twinkle"]}
MOTION = {"A-VU-TRU": [{"layer": "twinkle", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 1.6},
                       {"layer": "milky", "recipe": "bob", "amp": 1, "ax": 4, "period_s": 8}]}


# =====================================================================
# Ảnh bìa (29/11/2026, làm lại theo góp ý 'thumbnail quá xấu'): một bức tranh hoàn chỉnh —
# Trái Đất khổng lồ nhìn từ quỹ đạo ở nửa dưới, viền khí quyển sáng, Mặt Trời lóe ở mép;
# những 'dòng sông ánh sáng' vệ tinh uốn theo đường chân trời; một vệ tinh lớn tiền cảnh;
# chữ '1 TRIỆU' khổng lồ viền đậm + 'VỆ TINH AI?!' + nhãn TIN NÓNG (chữ vẽ trong hình, font nhận diện).
# =====================================================================
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
OCEAN, OCEAN_D, SKYB, PALE = "#1F7FC4", "#145A9E", "#3FA7E0", "#8AA6CF"
LAND, LAND_L, SAND_L, ORANGE, TERRA, NAVY = "#3E9B4F", "#5AA84C", "#F2D49B", "#FD8305", "#FF7A2F", "#0B3D91"
EC, ER = (270, 1290), 700          # tâm và bán kính Trái Đất → đỉnh chân trời ở y 590


def swarm(n, rr, spread, a0, a1, seed, rmin, rmax, cols):
    import math
    r = rnd(seed); out = []
    for i in range(n):
        a = a0 + (a1 - a0) * next(r)
        d = rr + (next(r) - 0.5) * spread
        x, y = EC[0] + d * math.sin(a), EC[1] - d * math.cos(a)
        if 0 <= x <= 540 and 0 <= y <= 960:
            out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{rmin + next(r) * (rmax - rmin):.1f}" fill="{cols[i % len(cols)]}"/>')
    return out


def arcpath(rr, a0=-0.62, a1=0.62):
    import math
    pts = [(EC[0] + rr * math.sin(a0 + (a1 - a0) * i / 60), EC[1] - rr * math.cos(a0 + (a1 - a0) * i / 60)) for i in range(61)]
    return "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in pts)


def big_sat(cx, cy, rot, s):
    panel = lambda x: (f'<rect x="{x}" y="-26" width="96" height="52" rx="4" fill="{NAVY}" stroke="{W}" stroke-width="3"/>'
                       + "".join(f'<line x1="{x + 16 * k}" y1="-26" x2="{x + 16 * k}" y2="26" stroke="{SKYB}" stroke-width="2"/>' for k in range(1, 6))
                       + f'<line x1="{x}" y1="0" x2="{x + 96}" y2="0" stroke="{SKYB}" stroke-width="2"/>')
    return (f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s})">'
            + panel(-150) + panel(54) + f'<rect x="-54" y="-4" width="108" height="8" fill="{W}"/>'
            + f'<rect x="-30" y="-44" width="60" height="88" rx="10" fill="{W}" stroke="{NAVY}" stroke-width="4"/>'
            + f'<rect x="-18" y="-30" width="36" height="36" rx="6" fill="{NAVY}"/><circle cx="0" cy="-12" r="11" fill="{Y}"/>'
            + "".join(f'<path d="M{-20 + 10 * k} 44 L{-15 + 10 * k} 68 L{-10 + 10 * k} 44" stroke="{PALE}" stroke-width="3" fill="none"/>' for k in range(4))
            + '</g>')


S["A-ANH-BIA"] = svg("0 0 540 960",
    g("sky", f'<rect x="0" y="0" width="540" height="960" fill="{NIGHT}"/>',
      f'<circle cx="270" cy="{EC[1]}" r="{ER + 160}" fill="{DEEP}" fill-opacity="0.55"/>',
      f'<circle cx="270" cy="{EC[1]}" r="{ER + 70}" fill="{OCEAN}" fill-opacity="0.35"/>'),
    g("stars", *stars(120, 31, 0.6, 1.7)),
    g("earth", f'<circle cx="{EC[0]}" cy="{EC[1]}" r="{ER}" fill="{OCEAN_D}"/>',
      f'<circle cx="{EC[0]}" cy="{EC[1]}" r="{ER - 12}" fill="{OCEAN}"/>',
      # lục địa dẹt dần về phía chân trời (phối cảnh nhìn từ quỹ đạo)
      f'<path d="M0 676 C40 650 110 642 160 652 C200 660 190 684 236 690 C268 694 262 720 220 734 C170 750 90 744 40 760 L0 770Z" fill="{LAND}"/>',
      f'<path d="M30 690 C70 672 120 670 150 680 C130 696 80 702 30 690Z" fill="{LAND_L}"/>',
      f'<path d="M330 650 C370 640 430 644 470 656 C500 664 520 680 540 690 L540 800 C500 790 470 760 430 756 C390 752 360 730 372 708 C380 690 320 676 330 650Z" fill="{LAND}"/>',
      f'<path d="M400 676 C430 670 470 674 490 690 C470 706 420 700 400 676Z" fill="{SAND_L}" fill-opacity="0.85"/>',
      *[f'<path d="M{x} {y} q{w / 2} -{h} {w} 0 q{w / 2} {h} {w} 0" stroke="{W}" stroke-opacity="0.8" stroke-width="{sw}" fill="none" stroke-linecap="round"/>'
        for x, y, w, h, sw in ((150, 612, 40, 6, 6), (250, 606, 46, 6, 6), (60, 630, 36, 6, 6), (380, 622, 40, 6, 6), (230, 700, 60, 9, 9), (120, 820, 80, 12, 12), (300, 860, 90, 12, 12))],
      # bán cầu đêm bên phải cho chiều sâu
      f'<clipPath id="earthclip"><circle cx="{EC[0]}" cy="{EC[1]}" r="{ER}"/></clipPath>',
      f'<ellipse cx="900" cy="{EC[1]}" rx="560" ry="800" fill="{NAVY}" fill-opacity="0.5" clip-path="url(#earthclip)"/>'),
    g("rim", f'<circle cx="{EC[0]}" cy="{EC[1]}" r="{ER + 6}" fill="none" stroke="{SKYB}" stroke-width="16" stroke-opacity="0.85"/>',
      f'<circle cx="{EC[0]}" cy="{EC[1]}" r="{ER + 2}" fill="none" stroke="{W}" stroke-width="4"/>'),
    g("streams", *[f'<path d="{arcpath(ER + d)}" stroke="{Y}" stroke-opacity="{op}" stroke-width="{w}" fill="none"/>'
                   for d, w, op in ((40, 10, 0.16), (95, 12, 0.13), (160, 14, 0.1), (235, 16, 0.08))],
      *swarm(1400, ER + 40, 22, -0.62, 0.62, 3, 0.9, 2.4, [Y, W, Y]), *swarm(1200, ER + 95, 30, -0.62, 0.62, 5, 0.9, 2.2, [W, Y, Y]),
      *swarm(800, ER + 160, 42, -0.62, 0.62, 7, 0.8, 2.0, [Y, W]), *swarm(600, ER + 235, 50, -0.62, 0.62, 9, 0.8, 1.9, [W, Y, Y])),
    g("sun", f'<circle cx="54" cy="606" r="46" fill="{Y}" fill-opacity="0.35"/><circle cx="54" cy="606" r="22" fill="{W}"/>',
      f'<path d="M54 540 L60 600 L120 606 L60 612 L54 672 L48 612 L-12 606 L48 600Z" fill="{W}" fill-opacity="0.9"/>'),
    g("satellite", big_sat(330, 430, -18, 1.0)),
    g("glints", *[f'<path d="M{x} {y - s} L{x + s * 0.2} {y - s * 0.2} L{x + s} {y} L{x + s * 0.2} {y + s * 0.2} L{x} {y + s} L{x - s * 0.2} {y + s * 0.2} L{x - s} {y} L{x - s * 0.2} {y - s * 0.2}Z" fill="{W}"/>'
                  for x, y, s in ((210, 470, 9), (430, 520, 7), (120, 430, 6), (330, 560, 8))]),
    g("title",
      f'<text x="243" y="252" font-family="{FONT}" font-size="86" font-weight="800" text-anchor="middle" fill="{NIGHT}" fill-opacity="0.6" transform="translate(4 5)">1 TRIỆU</text>',
      f'<text x="243" y="252" font-family="{FONT}" font-size="86" font-weight="800" text-anchor="middle" fill="{Y}" stroke="{NIGHT}" stroke-width="9" paint-order="stroke" stroke-linejoin="round">1 TRIỆU</text>',
      f'<text x="243" y="312" font-family="{FONT}" font-size="46" font-weight="800" text-anchor="middle" fill="{W}" stroke="{NIGHT}" stroke-width="7" paint-order="stroke" stroke-linejoin="round">VỆ TINH AI?!</text>'),
    g("badge", f'<rect x="168" y="120" width="150" height="40" rx="20" fill="{ORANGE}" stroke="{W}" stroke-width="3"/>',
      f'<circle cx="192" cy="140" r="7" fill="{W}"/>',
      f'<text x="258" y="149" font-family="{FONT}" font-size="24" font-weight="800" text-anchor="middle" fill="{W}">TIN NÓNG</text>'))
LAYERS["A-ANH-BIA"] = ["sky", "stars", "earth", "rim", "streams", "sun", "satellite", "glints", "title", "badge"]
