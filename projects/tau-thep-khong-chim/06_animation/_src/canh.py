"""Cảnh chân thật (asset kind=scene) cho 'Con tàu nặng 200.000 tấn bằng thép, sao không chìm?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng, không gradient.
Mực nước chung: A-BIEN / A-CUA-SONG mặt biển y 504 (56 %); A-BIEN-MAT-CAT mặt nước y 326 (34 %), đáy cát y 787 (82 %).
"""
import math

W, Y, NAVY = "#FFFFFF", "#FFC907", "#0B3D91"
SKY, SKY_L, SEA_L, SEA, SEA_M, SEA_D, SEA_DD = "#8AA6CF", "#4A98D6", "#3FA7E0", "#1F7FC4", "#145A9E", "#0A2A66", "#5B7DB1"
CLOUD, SAND, SAND_D, STONE, STONE_D = "#B4B4BC", "#F2D49B", "#E3BC78", "#8C8C94", "#5E5E66"
LEAF_L, LEAF, LEAF_D, TREE_D, ORANGE = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A", "#FF7A2F"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def rnd(seed):
    while True:
        seed = (seed * 1103515245 + 12345) & 0x7FFFFFFF
        yield seed / 0x7FFFFFFF


def cloud(x, y, s, col=W, op=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})" fill="{col}" fill-opacity="{op}">'
            '<ellipse cx="0" cy="0" rx="46" ry="20"/><ellipse cx="-30" cy="6" rx="30" ry="15"/>'
            '<ellipse cx="32" cy="6" rx="34" ry="16"/><ellipse cx="4" cy="-14" rx="28" ry="18"/></g>')


def wave_path(y, amp, wl, x0=-60, x1=600, phase=0.0):
    pts = [f"M{x0} {y + 200}", f"L{x0} {y}"]
    x = x0
    while x <= x1:
        pts.append(f"Q{x + wl / 4:.1f} {y - amp:.1f} {x + wl / 2:.1f} {y:.1f} T{x + wl:.1f} {y:.1f}")
        x += wl
    pts.append(f"L{x1} {y + 200}Z")
    return " ".join(pts)


def ripples(y0, y1, n, seed, col=W, op=0.55):
    r = rnd(seed)
    out = []
    for _ in range(n):
        x = next(r) * 540
        y = y0 + next(r) * (y1 - y0)
        w = 14 + next(r) * 26 * (0.6 + (y - y0) / max(1, y1 - y0))
        out.append(f'<path d="M{x:.0f} {y:.0f} q{w / 2:.0f} -5 {w:.0f} 0" stroke="{col}" stroke-opacity="{op}" stroke-width="3" fill="none" stroke-linecap="round"/>')
    return out


def ship_side(x0, wl, L, hull, box_a, box_b, white, win, scale=1.0):
    """Tàu hàng nhìn ngang, mũi bên phải. x0 = đuôi, wl = đường nước, L = chiều dài (đơn vị viewBox)."""
    k = L / 750
    deck = wl - 60 * k
    keel = wl + 45 * k
    hull_p = (f'<path d="M{x0} {deck} L{x0 + L - 40 * k} {deck} L{x0 + L} {deck - 12 * k} L{x0 + L - 70 * k} {keel} '
              f'L{x0 + 30 * k} {keel} Q{x0 + 6 * k} {keel - 10 * k} {x0} {deck + 30 * k}Z" fill="{hull}"/>')
    stacks = []
    bw, bh = 25 * k, 13 * k
    i = 0
    xs = x0 + 140 * k
    while xs < x0 + L - 110 * k:
        rows = 5 if (i % 3) else 6
        for r_ in range(rows):
            col = box_a if (i + r_) % 2 == 0 else box_b
            stacks.append(f'<rect x="{xs:.1f}" y="{deck - (r_ + 1) * (bh + 1.5 * k):.1f}" width="{bw * 2:.1f}" height="{bh:.1f}" rx="{1.5 * k:.1f}" fill="{col}"/>')
        xs += bw * 2 + 3 * k
        i += 1
    bridge = (f'<rect x="{x0 + 40 * k:.1f}" y="{deck - 110 * k:.1f}" width="{70 * k:.1f}" height="{110 * k:.1f}" rx="{4 * k:.1f}" fill="{white}"/>'
              f'<rect x="{x0 + 30 * k:.1f}" y="{deck - 118 * k:.1f}" width="{90 * k:.1f}" height="{14 * k:.1f}" rx="{4 * k:.1f}" fill="{white}"/>'
              + "".join(f'<rect x="{x0 + (48 + 16 * j) * k:.1f}" y="{deck - 100 * k:.1f}" width="{10 * k:.1f}" height="{8 * k:.1f}" fill="{win}"/>' for j in range(4)))
    line = f'<path d="M{x0 + 12 * k:.1f} {wl - 2} L{x0 + L - 36 * k:.1f} {wl - 2}" stroke="{white}" stroke-width="{2.5 * k:.1f}" stroke-opacity="0.7"/>'
    return hull_p + "".join(stacks) + bridge + line


S = {}

# ---------- biển khơi nhìn ngang (mặt biển y 504) ----------
def sea_scene(seed=3):
    r = rnd(seed)
    sky = [f'<rect x="0" y="0" width="540" height="520" fill="{SKY}"/>',
           f'<rect x="0" y="380" width="540" height="140" fill="{SKY_L}" fill-opacity="0.35"/>']
    clouds = [cloud(90, 150, 1.1), cloud(400, 90, 0.9), cloud(300, 300, 0.7, W, 0.9), cloud(500, 380, 0.6, CLOUD), cloud(40, 400, 0.55, CLOUD)]
    sea = [f'<rect x="0" y="504" width="540" height="456" fill="{SEA}"/>',
           f'<rect x="0" y="504" width="540" height="40" fill="{SEA_L}"/>',
           f'<rect x="0" y="700" width="540" height="260" fill="{SEA_M}"/>',
           f'<rect x="0" y="860" width="540" height="100" fill="{SEA_D}" fill-opacity="0.55"/>',
           f'<path d="M0 504 L540 504" stroke="{W}" stroke-opacity="0.6" stroke-width="2"/>']
    sun = [f'<ellipse cx="380" cy="{560 + k * 34}" rx="{60 - k * 6}" ry="4" fill="{W}" fill-opacity="{0.5 - k * 0.06}"/>' for k in range(7)]
    waves = ripples(540, 950, 46, seed + 9)
    return svg("0 0 540 960", g("sky", *sky), g("clouds", *clouds), g("sea", *sea), g("glint", *sun), g("waves", *waves))


S["A-BIEN"] = sea_scene()

# ---------- mặt cắt biển nhìn ngang (mặt nước y 326, đáy y 787) ----------
def under_scene():
    r = rnd(17)
    sky = [f'<rect x="0" y="0" width="540" height="340" fill="{SKY}"/>', cloud(110, 110, 0.9), cloud(430, 170, 0.7, W, 0.9)]
    water = [f'<path d="{wave_path(326, 7, 90)}" fill="{SEA_L}"/>',
             f'<rect x="0" y="420" width="540" height="560" fill="{SEA}"/>',
             f'<rect x="0" y="560" width="540" height="420" fill="{SEA_M}"/>',
             f'<rect x="0" y="690" width="540" height="300" fill="{SEA_D}" fill-opacity="0.6"/>']
    rays = [f'<path d="M{x} 330 L{x + 40} 330 L{x + 140} 780 L{x + 70} 780Z" fill="{W}" fill-opacity="0.08"/>' for x in (40, 230, 400)]
    sand = [f'<path d="M0 800 Q120 776 260 792 T540 782 L540 960 L0 960Z" fill="{SAND_D}"/>',
            f'<path d="M0 840 Q140 822 300 836 T540 828 L540 960 L0 960Z" fill="{SAND}"/>']
    rocks = [f'<ellipse cx="70" cy="806" rx="44" ry="20" fill="{STONE}"/><ellipse cx="96" cy="812" rx="24" ry="12" fill="{STONE_D}"/>',
             f'<ellipse cx="470" cy="800" rx="36" ry="16" fill="{STONE}"/>']
    weeds = []
    for x, h, c in ((40, 120, LEAF), (150, 90, LEAF_D), (310, 70, TREE_D), (500, 110, LEAF)):
        weeds.append(f'<path d="M{x} 812 Q{x - 18} {812 - h * 0.5} {x + 4} {812 - h} M{x + 12} 812 Q{x + 30} {812 - h * 0.45} {x + 14} {812 - h * 0.85}" '
                     f'stroke="{c}" stroke-width="8" fill="none" stroke-linecap="round"/>')
    bub = []
    for _ in range(14):
        x = 20 + next(r) * 500
        y = 380 + next(r) * 380
        rr = 3 + next(r) * 5
        bub.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{rr:.1f}" fill="none" stroke="{W}" stroke-opacity="0.7" stroke-width="2"/>')
    surf = ripples(332, 410, 16, 23, W, 0.4)
    return svg("0 0 540 960", g("sky", *sky), g("water", *water), g("rays", *rays), g("bottom", *sand, *rocks, *weeds), g("surf", *surf), g("bubbles", *bub))


S["A-BIEN-MAT-CAT"] = under_scene()

# ---------- cửa sông (mặt nước y 504) ----------
def river_scene():
    sky = [f'<rect x="0" y="0" width="540" height="520" fill="{SKY}"/>', cloud(120, 130, 1.0), cloud(420, 220, 0.8, W, 0.9)]
    hills = [f'<path d="M-20 470 Q90 330 220 420 Q300 350 380 400 Q460 330 560 420 L560 520 L-20 520Z" fill="{LEAF_D}"/>',
             f'<path d="M-20 500 Q120 420 260 480 Q380 430 560 490 L560 520 L-20 520Z" fill="{LEAF}"/>']
    trees = "".join(f'<circle cx="{x}" cy="{y}" r="{rr}" fill="{TREE_D}"/>' for x, y, rr in ((40, 470, 18), (70, 476, 14), (470, 470, 16), (500, 478, 20), (520, 466, 12)))
    banks = [f'<path d="M-20 504 L560 504 L560 560 Q460 540 380 560 L160 560 Q80 540 -20 556Z" fill="{LEAF_L}"/>']
    water = [f'<rect x="0" y="504" width="540" height="456" fill="{SEA}"/>',
             f'<path d="M0 504 L300 504 Q240 700 120 960 L0 960Z" fill="{SEA_L}"/>',
             f'<rect x="0" y="504" width="540" height="22" fill="{SEA_L}"/>',
             f'<path d="M300 504 Q240 700 120 960" stroke="{W}" stroke-opacity="0.35" stroke-width="4" fill="none" stroke-dasharray="14 12"/>',
             f'<rect x="0" y="880" width="540" height="80" fill="{SEA_M}" fill-opacity="0.6"/>',
             f'<path d="M0 504 L540 504" stroke="{W}" stroke-opacity="0.6" stroke-width="2"/>']
    sandbar = [f'<ellipse cx="460" cy="540" rx="70" ry="9" fill="{SAND}"/>']
    waves = ripples(560, 950, 36, 31)
    return svg("0 0 540 960", g("sky", *sky), g("hills", *hills, trees), g("water", *water, *banks, *sandbar), g("waves", *waves))


S["A-CUA-SONG"] = river_scene()

# ---------- ảnh bìa ----------
def cover():
    sky = [f'<rect x="0" y="0" width="540" height="500" fill="{SKY}"/>', cloud(80, 360, 0.8), cloud(460, 400, 0.7, W, 0.9)]
    water = [f'<path d="{wave_path(500, 6, 80)}" fill="{SEA_L}"/>',
             f'<rect x="0" y="560" width="540" height="420" fill="{SEA}"/>',
             f'<rect x="0" y="700" width="540" height="300" fill="{SEA_M}"/>',
             f'<path d="M0 880 Q140 862 300 876 T540 868 L540 960 L0 960Z" fill="{SAND_D}"/>']
    ship = ship_side(40, 500, 470, SEA_D, ORANGE, Y, W, SEA_D)
    nail_x, nail_y = 230, 760
    nail = (f'<g transform="rotate(12 {nail_x} {nail_y})"><rect x="{nail_x - 4}" y="{nail_y - 40}" width="8" height="70" fill="{CLOUD}"/>'
            f'<path d="M{nail_x - 4} {nail_y + 30} L{nail_x + 4} {nail_y + 30} L{nail_x} {nail_y + 44}Z" fill="{CLOUD}"/>'
            f'<rect x="{nail_x - 14}" y="{nail_y - 46}" width="28" height="8" rx="3" fill="{STONE}"/></g>')
    bub = "".join(f'<circle cx="{nail_x - 6 + 6 * (k % 2)}" cy="{nail_y - 70 - 34 * k}" r="{4 + k}" fill="none" stroke="{W}" stroke-width="2" stroke-opacity="0.8"/>' for k in range(4))
    arrow = f'<path d="M{nail_x + 40} 650 L{nail_x + 40} 820 M{nail_x + 26} 802 L{nail_x + 40} 822 L{nail_x + 54} 802" stroke="{Y}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    band = (f'<rect x="0" y="118" width="540" height="196" fill="{NAVY}" fill-opacity="0.92"/>'
            f'<rect x="0" y="118" width="540" height="6" fill="{Y}"/><rect x="0" y="308" width="540" height="6" fill="{Y}"/>')
    tx = 243
    text = "".join(f'<text x="{tx}" y="{y}" font-family="{FONT}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{col}" '
                   f'stroke="{NAVY}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
                   for s, y, fs, col, sw in (("TÀU 200.000 TẤN", 188, 46, W, 8), ("SAO KHÔNG", 248, 54, Y, 10), ("CHÌM?!", 300, 50, Y, 10)))
    return svg("0 0 540 960", g("picture", *sky, *water, ship, nail, bub, arrow, band), g("title", text))


S["A-ANH-BIA"] = cover()

# ---------- góc bếp (mặt bàn y 518 = 54 %) ----------
WOOD, WOOD_D = "#8A5A2B", "#6B4A2E"


def kitchen():
    wall = [f'<rect x="0" y="0" width="540" height="540" fill="{SAND}"/>']
    tiles = [f'<path d="M0 {y} L540 {y}" stroke="{SAND_D}" stroke-width="3"/>' for y in range(40, 520, 60)]
    tiles += [f'<path d="M{x + (30 if (y // 60) % 2 else 0)} {y} L{x + (30 if (y // 60) % 2 else 0)} {y + 60}" stroke="{SAND_D}" stroke-width="3"/>'
              for y in range(40, 480, 60) for x in range(0, 560, 60)]
    window = [f'<rect x="300" y="70" width="190" height="170" rx="10" fill="{SKY}"/>', cloud(380, 130, 0.5),
              f'<rect x="300" y="70" width="190" height="170" rx="10" fill="none" stroke="{W}" stroke-width="12"/>',
              f'<path d="M395 70 L395 240 M300 155 L490 155" stroke="{W}" stroke-width="8"/>']
    shelf = [f'<rect x="20" y="230" width="200" height="14" rx="4" fill="{WOOD}"/>',
             f'<rect x="40" y="186" width="34" height="44" rx="8" fill="{LEAF}"/>', f'<rect x="90" y="196" width="30" height="34" rx="8" fill="{ORANGE}"/>',
             f'<rect x="136" y="180" width="36" height="50" rx="8" fill="{SKY_L}"/>']
    table = [f'<rect x="0" y="518" width="540" height="442" fill="{WOOD}"/>', f'<rect x="0" y="518" width="540" height="18" fill="{WOOD_D}"/>',
             *[f'<path d="M{x} 560 Q{x + 60} 556 {x + 120} 562" stroke="{WOOD_D}" stroke-width="4" fill="none" stroke-opacity="0.6"/>' for x in (30, 220, 380)],
             *[f'<path d="M{x} 700 Q{x + 70} 694 {x + 140} 702" stroke="{WOOD_D}" stroke-width="4" fill="none" stroke-opacity="0.6"/>' for x in (90, 300)]]
    sun = [f'<path d="M300 240 L490 240 L540 518 L230 518Z" fill="{W}" fill-opacity="0.12"/>']
    return svg("0 0 540 960", g("room", *wall, *tiles, *window, *shelf), g("table", *table), g("sun", *sun))


S["A-BAN-BEP"] = kitchen()

LAYERS = {"A-BIEN": ["sky", "clouds", "sea", "glint", "waves"],
          "A-BIEN-MAT-CAT": ["sky", "water", "rays", "bottom", "surf", "bubbles"],
          "A-CUA-SONG": ["sky", "hills", "water", "waves"],
          "A-ANH-BIA": ["picture", "title"],
          "A-BAN-BEP": ["room", "table", "sun"]}
MOTION = {"A-BIEN": [{"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 14, "period_s": 6},
                     {"layer": "waves", "recipe": "bob", "amp": 3, "ax": 8, "period_s": 2.2},
                     {"layer": "glint", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 1.8}],
          "A-BIEN-MAT-CAT": [{"layer": "bubbles", "recipe": "bob", "amp": 10, "ax": 3, "period_s": 2.6},
                             {"layer": "rays", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 3},
                             {"layer": "surf", "recipe": "bob", "amp": 2, "ax": 10, "period_s": 2.2}],
          "A-CUA-SONG": [{"layer": "waves", "recipe": "bob", "amp": 3, "ax": 8, "period_s": 2.2}]}
