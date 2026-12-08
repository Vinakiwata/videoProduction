"""Cảnh chân thật (asset kind=scene) cho 'Bạch tuộc có 3 trái tim, máu màu xanh'.
Khung dọc 540×960, chỉ màu trong brand.scene_colors (+ trắng). Bạch tuộc hoạt hình phẳng màu cam tự nhiên.
"""
import math

W = "#FFFFFF"
WATER_L, WATER, WATER_D, ABYSS = "#3FA7E0", "#1F7FC4", "#145A9E", "#0A2A66"
SAND, SAND_D = "#F2D49B", "#E3BC78"
ROCK, ROCK_D = "#8C8C94", "#5E5E66"
WEED, WEED_D = "#5AA84C", "#2F7A3A"
OCTO, OCTO_D = "#FF7A2F", "#8A5A2B"
DEEP = ABYSS
VB = "0 0 540 960"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def arm(bx, by, ang, length, r0, curl, col, sucker=None, n=22):
    """Tay bạch tuộc: chuỗi hình tròn nhỏ dần dọc một đường cong cuộn ở đầu (thuôn tự nhiên)."""
    out, sk = [], []
    x, y, a = bx, by, math.radians(ang)
    step = length / n
    for i in range(n + 1):
        t = i / n
        r = r0 * (1 - 0.82 * t)
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r:.1f}" fill="{col}"/>')
        if sucker and 2 <= i <= n - 3 and i % 2 == 0:
            nx, ny = -math.sin(a), math.cos(a)
            side = 1 if curl > 0 else -1
            sk.append(f'<circle cx="{x + side * nx * r * 0.55:.1f}" cy="{y + side * ny * r * 0.55:.1f}" r="{max(r * 0.32, 2):.1f}" fill="{sucker}"/>')
        a += math.radians(curl) * (0.2 + 1.8 * t * t)
        x += step * math.cos(a)
        y += step * math.sin(a)
    return "".join(out) + "".join(sk)


def eye(x, y, r, look=(0.15, 0.1)):
    return (f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}"/>'
            f'<circle cx="{x + r * look[0]:.1f}" cy="{y + r * look[1]:.1f}" r="{r * 0.55:.1f}" fill="{DEEP}"/>'
            f'<circle cx="{x + r * look[0] + r * 0.18:.1f}" cy="{y + r * look[1] - r * 0.2:.1f}" r="{r * 0.18:.1f}" fill="{W}"/>')


def octopus(pose="float"):
    """Bạch tuộc ở toạ độ gốc: tâm thân (0,0), thân cao ~230, tay dài ~260. Trả về (tay sau, tay trước, thân+mắt)."""
    if pose == "crawl":      # tay xoè sát đáy
        specs = [(-70, 172, 240, 8), (-50, 152, 260, 6), (-25, 128, 240, 5), (-8, 106, 200, 4),
                 (8, 74, 200, -4), (25, 52, 240, -5), (50, 28, 260, -6), (70, 8, 240, -8)]
        by = 60
    elif pose == "jet":      # tay khép, kéo dài phía sau
        specs = [(-30, 100, 270, -2), (-18, 96, 280, -1), (-8, 92, 290, 1), (0, 90, 300, 0),
                 (8, 88, 290, -1), (18, 84, 280, 1), (30, 80, 270, 2), (0, 90, 260, 0)]
        by = 70
    else:
        specs = [(-62, 160, 230, 11), (-45, 132, 260, 9), (-22, 112, 270, 7), (-6, 98, 250, 6),
                 (6, 82, 250, -6), (22, 68, 270, -7), (45, 48, 260, -9), (62, 20, 230, -11)]
        by = 62
    back = "".join(arm(bx, by, a, L * 0.92, 24, c, OCTO_D) for bx, a, L, c in specs[::2])
    front = "".join(arm(bx, by + 6, a, L, 26, c, OCTO, sucker=SAND) for bx, a, L, c in specs[1::2])
    body = (f'<path d="M-92 40 C-110 -60 -80 -175 0 -178 C80 -175 110 -60 92 40 C70 85 -70 85 -92 40Z" fill="{OCTO}"/>'
            f'<path d="M-60 -120 C-40 -160 10 -165 30 -150" stroke="{W}" stroke-opacity="0.45" stroke-width="12" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{OCTO_D}" fill-opacity="0.35"/>' for x, y, r in ((-45, -60, 12), (40, -95, 9), (55, -30, 14), (-20, -130, 7), (10, -40, 8)))
            + eye(-40, 30, 24) + eye(40, 30, 24)
            + f'<path d="M-14 62 Q0 72 14 62" stroke="{OCTO_D}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return back, front, body


def place(x, y, s, inner):
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def weed(x, y, h, col, k=0):
    d = f"M{x} {y}" + "".join(f" Q{x + (18 if (i + k) % 2 else -18)} {y - h * (i + 0.5) / 4:.0f} {x} {y - h * (i + 1) / 4:.0f}" for i in range(4))
    return f'<path d="{d}" stroke="{col}" stroke-width="16" fill="none" stroke-linecap="round"/>'


def rock(x, y, w, h, col):
    return f'<path d="M{x - w / 2} {y} Q{x - w / 2} {y - h} {x} {y - h} Q{x + w / 2} {y - h} {x + w / 2} {y}Z" fill="{col}"/>'


def bubbles(seed, n, x0, x1, y0, y1, rmax=12):
    out, s = [], seed
    for _ in range(n):
        s = (s * 9301 + 49297) % 233280
        x = x0 + (x1 - x0) * s / 233280
        s = (s * 9301 + 49297) % 233280
        y = y0 + (y1 - y0) * s / 233280
        s = (s * 9301 + 49297) % 233280
        r = 4 + (rmax - 4) * s / 233280
        out.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{r:.1f}" fill="none" stroke="{W}" stroke-opacity="0.7" stroke-width="3"/>')
    return "".join(out)


def water(top, mid, bot):
    return (f'<rect width="540" height="960" fill="{bot}"/><rect width="540" height="560" fill="{mid}"/><rect width="540" height="250" fill="{top}"/>'
            + "".join(f'<path d="M{x} 0 L{x + 70} 0 L{x - 60} 760 L{x - 130} 760Z" fill="{W}" fill-opacity="0.08"/>' for x in (120, 330, 520)))


def floor(y=800):
    return (f'<path d="M0 {y} Q140 {y - 30} 280 {y - 6} Q420 {y + 16} 540 {y - 20} L540 960 L0 960Z" fill="{SAND}"/>'
            f'<path d="M0 {y + 70} Q200 {y + 40} 540 {y + 80} L540 960 L0 960Z" fill="{SAND_D}"/>')


OX, OY, OS = 245, 400, 0.95     # vị trí bạch tuộc trong cảnh biển (dùng chung cho lớp phủ tim)


def bien():
    bg = water(WATER_L, WATER, WATER_D) + floor(805) + rock(70, 812, 150, 90, ROCK) + rock(470, 820, 130, 70, ROCK_D)
    weeds = weed(40, 820, 260, WEED) + weed(500, 830, 300, WEED_D, 1) + weed(115, 815, 180, WEED_D, 1) + weed(440, 822, 200, WEED)
    back, front, body = octopus("float")
    octo = place(OX, OY, OS, back + front + body)
    shadow = f'<ellipse cx="{OX}" cy="840" rx="150" ry="14" fill="{DEEP}" fill-opacity="0.2"/>'
    return svg(VB, g("bg", bg), shadow, g("weed", weeds), g("octo", octo),
               g("bub", bubbles(7, 14, 20, 520, 0, 960) + bubbles(11, 14, 20, 520, 960, 1920)))


def day_bien():
    bg = water(WATER_L, WATER, WATER_D) + floor(700)      # cát đứng yên, phủ kín bề ngang
    ground = "".join(rock(x, 712 + (k % 3) * 6, 90 + (k % 3) * 20, 50 + (k % 3) * 12, ROCK if k % 3 == 1 else ROCK_D) for k, x in enumerate(range(30, 1170, 210)))
    ground += "".join(weed(x, 720, 150, WEED if k % 3 == 1 else WEED_D, k % 3 % 2) for k, x in enumerate(range(135, 1170, 210)))
    back, front, body = octopus("crawl")
    octo = place(250, 590, 0.9, back + front + body)
    return svg(VB, g("bg", bg), g("ground", ground), g("octo", octo), g("bub", bubbles(5, 10, 20, 520, 0, 960) + bubbles(9, 10, 20, 520, 960, 1920)))


def bien_sau():
    bg = (water(WATER_D, ABYSS, ABYSS)
          + f'<path d="M0 850 Q90 800 170 840 Q260 790 350 835 Q450 800 540 830 L540 960 L0 960Z" fill="{ROCK_D}"/>'
          + rock(90, 860, 160, 80, ROCK_D) + rock(470, 870, 140, 90, ROCK_D))
    back, front, body = octopus("float")
    octo = place(240, 450, 0.85, back + front + body)
    snow = "".join(f'<circle cx="{(k * 137) % 540}" cy="{(k * 211) % 1920 - 960}" r="{2 + k % 3}" fill="{W}" fill-opacity="0.75"/>' for k in range(60))
    return svg(VB, g("bg", bg), g("octo", octo), g("snow", snow))


S = {"A-BIEN": bien(), "A-DAY-BIEN": day_bien(), "A-BIEN-SAU": bien_sau()}
LAYERS = {"A-BIEN": ["bg", "weed", "octo", "bub"], "A-DAY-BIEN": ["bg", "ground", "octo", "bub"], "A-BIEN-SAU": ["bg", "octo", "snow"]}
MOTION = {
    "A-BIEN": [{"layer": "octo", "recipe": "bob", "amp": 12, "ax": 0, "period_s": 2.4},
               {"layer": "weed", "recipe": "bob", "amp": 0, "ax": 8, "period_s": 3.0},
               {"layer": "bub", "recipe": "rise", "dx": 0, "dy": -960, "period_s": 8.0}],
    "A-DAY-BIEN": [{"layer": "ground", "recipe": "rise", "dx": -630, "dy": 0, "period_s": 9.0},
                   {"layer": "octo", "recipe": "bob", "amp": 8, "ax": 6, "period_s": 1.2},
                   {"layer": "bub", "recipe": "rise", "dx": 0, "dy": -960, "period_s": 9.0}],
    "A-BIEN-SAU": [{"layer": "octo", "recipe": "bob", "amp": 12, "ax": 0, "period_s": 3.2},
                   {"layer": "snow", "recipe": "fall", "dx": 0, "dy": 960, "period_s": 12.0}],
}
