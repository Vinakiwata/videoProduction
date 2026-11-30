"""Cảnh chân thật (asset kind=scene) cho 'Vì sao kiến không bao giờ tắc đường, nhưng chúng ta thì có?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng, không gradient.
"""
import math

W, Y, NAVY, ORANGE_B = "#FFFFFF", "#FFC907", "#0B3D91", "#FD8305"
SKY, B1, B2, B3, PAVE = "#8AA6CF", "#6F879E", "#8C8C94", "#5E5E66", "#B4B4BC"
WIN, SAND, SAND_D, SOIL, SOIL_D = "#F2D49B", "#E3BC78", "#F2D49B", "#8A5A2B", "#6B4A2E"
LEAF, LEAF_D, LEAF_L, TREE_D = "#5AA84C", "#3E9B4F", "#7CC36A", "#2F7A3A"
CAR_B, BRAKE = "#4A98D6", "#FF7A2F"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def rnd(seed):
    while True:
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        yield seed / 0x7FFFFFFF


# ---------- phố kẹt xe nhìn từ trên cao phía sau đoàn xe ----------
VP = (270, 190)


def road_half(y):
    s = (y - VP[1]) / (960 - VP[1])
    return 26 + 250 * s, s


def street():
    r = rnd(41)
    sky = [f'<rect x="0" y="0" width="540" height="300" fill="{SKY}"/>']
    blds = []
    for side in (0, 1):
        x = 0 if side == 0 else 540
        for k in range(6):
            w = 46 + next(r) * 40
            top = 40 + next(r) * 170
            bx = (x + k * 0) if side == 0 else x - w
            col = (B1, B2, B3)[k % 3]
            depth = k * 34
            x0 = (depth if side == 0 else 540 - depth - w)
            blds.append(f'<rect x="{x0:.0f}" y="{top + depth * 0.4:.0f}" width="{w:.0f}" height="{900:.0f}" fill="{col}"/>')
            for wy in range(int(top + depth * 0.4 + 16), 700, 34):
                for wx in range(int(x0 + 8), int(x0 + w - 14), 18):
                    if next(r) < 0.7:
                        blds.append(f'<rect x="{wx}" y="{wy}" width="9" height="14" rx="2" fill="{WIN}" fill-opacity="0.85"/>')
    hb, _ = road_half(960)
    pave = [f'<path d="M{VP[0] - 26 - 10} {VP[1]} L{VP[0] + 36} {VP[1]} L{540 + 80} 960 L{-80} 960Z" fill="{PAVE}"/>',
            f'<path d="M{VP[0] - 26} {VP[1]} L{VP[0] + 26} {VP[1]} L{VP[0] + hb} 960 L{VP[0] - hb} 960Z" fill="{B3}"/>']
    for side in (-1, 1):
        for k in range(5):
            y = 300 + k * 140
            hw, s = road_half(y)
            pave.append(f'<circle cx="{VP[0] + side * (hw + 24 * s + 18):.0f}" cy="{y - 60 * s:.0f}" r="{18 + 40 * s:.0f}" fill="{LEAF_D if k % 2 else TREE_D}"/>')
    lines = []
    for f in (-1 / 3, 1 / 3):
        for k in range(12):
            y0, y1 = 220 + k * 64, 220 + k * 64 + 30
            h0, _ = road_half(y0); h1, _ = road_half(y1)
            lines.append(f'<path d="M{VP[0] + f * 2 * h0:.1f} {y0} L{VP[0] + f * 2 * h1:.1f} {y1}" stroke="{PAVE}" stroke-width="{2 + 4 * (y0 - 190) / 770:.1f}"/>')
    cars, brakes = [], []
    rows = [920, 820, 730, 650, 580, 520, 470, 430]
    for i, y in enumerate(rows):
        hw, s = road_half(y)
        lane_w = 2 * hw / 3
        for ln in range(3):
            cx = VP[0] - hw + lane_w * (ln + 0.5) + (next(r) - 0.5) * lane_w * 0.15
            if (i + ln) % 4 == 3:                      # xe máy chen giữa
                cars.append(f'<g transform="translate({cx:.1f} {y:.1f}) scale({s * 1.6:.3f})"><rect x="-9" y="-26" width="18" height="30" rx="7" fill="{TREE_D}"/>'
                            f'<circle cx="0" cy="-34" r="9" fill="{CAR_B}"/></g>')
                brakes.append(f'<circle cx="{cx:.1f}" cy="{y + 2 * s:.1f}" r="{5 * s * 1.6:.1f}" fill="{BRAKE}"/>')
                continue
            w, h = lane_w * 0.72, lane_w * 0.5
            col = (CAR_B, PAVE, B1, WIN)[(i * 3 + ln) % 4]
            cars.append(f'<rect x="{cx - w / 2:.1f}" y="{y - h:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{8 * s + 2:.1f}" fill="{col}"/>'
                        f'<rect x="{cx - w * 0.36:.1f}" y="{y - h * 0.98:.1f}" width="{w * 0.72:.1f}" height="{h * 0.36:.1f}" rx="{4 * s + 1:.1f}" fill="{B3}"/>')
            brakes.append(f'<rect x="{cx - w * 0.46:.1f}" y="{y - h * 0.42:.1f}" width="{w * 0.2:.1f}" height="{h * 0.14:.1f}" rx="2" fill="{BRAKE}"/>'
                          f'<rect x="{cx + w * 0.26:.1f}" y="{y - h * 0.42:.1f}" width="{w * 0.2:.1f}" height="{h * 0.14:.1f}" rx="2" fill="{BRAKE}"/>')
    return sky, blds, pave, lines, cars, brakes


sky, blds, pave, lines, cars, brakes = street()
S = {}
S["A-PHO-KET-XE"] = svg("0 0 540 960", g("sky", *sky), g("buildings", *blds), g("street", *pave, *lines), g("cars", *cars), g("brakes", *brakes))


# ---------- mặt đất rừng nhìn từ trên ----------
def leaf(x, y, ang, s, col):
    return (f'<g transform="translate({x:.0f} {y:.0f}) rotate({ang:.0f}) scale({s:.2f})"><path d="M0 -30 C18 -16 18 16 0 30 C-18 16 -18 -16 0 -30Z" fill="{col}"/>'
            f'<path d="M0 -26 L0 26" stroke="{SOIL_D}" stroke-opacity="0.35" stroke-width="2"/></g>')


def ground(seed=5, n_leaf=26):
    r = rnd(seed)
    base = [f'<rect x="0" y="0" width="540" height="960" fill="{SAND}"/>']
    base += [f'<ellipse cx="{next(r) * 540:.0f}" cy="{next(r) * 960:.0f}" rx="{40 + next(r) * 90:.0f}" ry="{20 + next(r) * 50:.0f}" fill="{SAND_D}" fill-opacity="0.7"/>' for _ in range(16)]
    base += [f'<circle cx="{next(r) * 540:.0f}" cy="{next(r) * 960:.0f}" r="{2 + next(r) * 4:.1f}" fill="{SOIL}" fill-opacity="0.5"/>' for _ in range(120)]
    roots = [f'<path d="M{-20} {120 + k * 300} C{140} {80 + k * 300} {260} {200 + k * 300} {560} {150 + k * 300}" stroke="{SOIL_D}" stroke-width="{10 - k * 2}" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>' for k in range(3)]
    stones = [f'<ellipse cx="{next(r) * 540:.0f}" cy="{next(r) * 960:.0f}" rx="{8 + next(r) * 14:.0f}" ry="{6 + next(r) * 9:.0f}" fill="{(B2, PAVE)[k % 2]}"/>' for k in range(22)]
    leaves = [leaf(next(r) * 540, next(r) * 960, next(r) * 360, 0.7 + next(r) * 1.2, (LEAF, LEAF_D, LEAF_L, SOIL, SOIL_D)[k % 5]) for k in range(n_leaf)]
    grass = [f'<path d="M{x:.0f} {y:.0f} q-6 -24 -2 -40 M{x:.0f} {y:.0f} q4 -22 12 -34 M{x:.0f} {y:.0f} q-14 -14 -22 -22" stroke="{LEAF_D}" stroke-width="4" fill="none" stroke-linecap="round"/>'
             for x, y in ((40, 300), (500, 120), (480, 700), (70, 880), (300, 940), (520, 420))]
    sun = [f'<ellipse cx="{x}" cy="{y}" rx="{rx}" ry="{ry}" fill="{SAND_D}" fill-opacity="0.45"/>' for x, y, rx, ry in ((120, 220, 90, 50), (420, 520, 110, 60), (200, 800, 100, 46))]
    return base, roots, stones, leaves, grass, sun


base, roots, stones, leaves, grass, sun = ground()
S["A-MAT-DAT"] = svg("0 0 540 960", g("soil", *base), g("roots", *roots), g("stones", *stones), g("leaves", *leaves, *grass), g("sun", *sun))


# ---------- ảnh bìa: trên đường kiến, giữa chữ, dưới phố kẹt ----------
def ant(x, y, ang, s, col=SOIL_D, prey=None):
    legs = "".join(f'<path d="M{sx * 3} -6 L{sx * 10} -12 L{sx * 13} -18 M{sx * 4} -3 L{sx * 12} -3 L{sx * 16} -6 M{sx * 3} 0 L{sx * 10} 6 L{sx * 13} 14" '
                   f'stroke="{col}" stroke-width="2.4" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for sx in (1, -1))
    p = f'<circle cx="0" cy="-27" r="6" fill="{prey}"/>' if prey else ""
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.1f}) scale({s})">{legs}'
            f'<path d="M2 -17 L6 -24 L9 -27 M-2 -17 L-6 -24 L-9 -27" stroke="{col}" stroke-width="2" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="-14" r="5" fill="{col}"/><ellipse cx="0" cy="-4" rx="4" ry="5.5" fill="{col}"/><ellipse cx="0" cy="10" rx="6.5" ry="9" fill="{col}"/>{p}</g>')


def cover():
    gb, groots, gstones, gleaves, ggrass, _ = ground(seed=77, n_leaf=12)
    top = (f'<defs><clipPath id="ctop"><rect x="0" y="0" width="540" height="330"/></clipPath>'
           f'<clipPath id="cbot"><rect x="0" y="560" width="540" height="400"/></clipPath></defs>'
           f'<g clip-path="url(#ctop)">{"".join(gb + groots + gstones + gleaves + ggrass)}'
           f'<path d="M-20 300 C120 250 220 170 300 120 C380 70 460 40 560 20 L560 90 C470 110 400 140 330 190 C250 240 150 320 -20 370Z" fill="{SAND_D}"/>')
    pts = []
    for k in range(8):
        t = k / 7
        x = -10 + 580 * t
        y = 335 - 290 * t + 40 * math.sin(t * math.pi)
        a = math.degrees(math.atan2(-290 + 40 * math.pi * math.cos(t * math.pi), 580)) + 90
        pts.append(ant(x - 20, y - 24, a, 1.7, SOIL_D, ORANGE_B if k % 2 == 0 else None))
        pts.append(ant(x + 22, y + 26, a + 180, 1.7, SOIL_D))
    top += "".join(pts) + "</g>"
    sky, blds, pave, lines, cars_, brakes_ = street()
    bot = f'<g clip-path="url(#cbot)"><g transform="translate(0 40)">{"".join(sky + blds + pave + lines + cars_ + brakes_)}</g></g>'
    band = (f'<rect x="0" y="330" width="540" height="230" fill="{NAVY}" fill-opacity="0.92"/>'
            f'<rect x="0" y="330" width="540" height="6" fill="{Y}"/><rect x="0" y="554" width="540" height="6" fill="{Y}"/>')
    tx = 243
    text = "".join(f'<text x="{tx}" y="{y}" font-family="{FONT}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{col}" '
                   f'stroke="{NAVY}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
                   for s, y, fs, col, sw in (("VÌ SAO", 392, 48, W, 8), ("KIẾN KHÔNG", 462, 62, Y, 10), ("KẸT XE?!", 538, 74, Y, 12)))
    return svg("0 0 540 960", g("picture", top, bot, band), g("title", text))


# ảnh bìa ≤ 16 màu (ANI-A03): gộp lá non vào lá, cây đậm vào lá đậm, mồi cam vào màu đèn phanh
S["A-ANH-BIA"] = cover().replace(LEAF_L, LEAF).replace(TREE_D, LEAF_D).replace(ORANGE_B, BRAKE)

LAYERS = {"A-PHO-KET-XE": ["sky", "buildings", "street", "cars", "brakes"],
          "A-MAT-DAT": ["soil", "roots", "stones", "leaves", "sun"],
          "A-ANH-BIA": ["picture", "title"]}
MOTION = {"A-PHO-KET-XE": [{"layer": "brakes", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 0.9}],
          "A-MAT-DAT": [{"layer": "sun", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 3.2},
                        {"layer": "leaves", "recipe": "bob", "amp": 1.5, "ax": 1.5, "period_s": 4}]}
