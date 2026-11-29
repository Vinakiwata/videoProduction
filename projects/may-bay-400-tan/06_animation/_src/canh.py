"""Cảnh chân thật, màu tự nhiên (asset kind=scene) cho 'Máy bay nặng 400 tấn sao bay được?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Vùng an toàn: x 32–454, y 110–730.
Chỉ dùng brand.colors + brand.scene_colors; trời chuyển sắc bằng dải phẳng (không gradient).
Đường băng ở 66–72 % chiều cao (y 634–691): bánh máy bay A-MAY-BAY (ô y 51–66,5 %) chạm mặt đường băng.
"""
W, Y, D = "#FFFFFF", "#FFC907", "#5E270E"
SKY_TOP, SKY, SKY_L, SKY_PALE = "#1F7FC4", "#3FA7E0", "#4A98D6", "#8AA6CF"
MTN = "#5B7DB1"
HILL_L, HILL = "#7CC36A", "#5AA84C"
ASPH, ASPH_D = "#8C8C94", "#5E5E66"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def cloud(cx, cy, s, op=1.0):
    cid = f"cl{int(cx)}_{int(cy)}"
    c = lambda dx, dy, r: f'<circle cx="{cx + dx * s:.1f}" cy="{cy + dy * s:.1f}" r="{r * s:.1f}" fill="{W}" fill-opacity="{op}"/>'
    return (f'<clipPath id="{cid}"><rect x="{cx - 80 * s:.1f}" y="{cy - 80 * s:.1f}" width="{160 * s:.1f}" height="{80 * s:.1f}"/></clipPath>'
            f'<g clip-path="url(#{cid})">' + c(-40, -14, 22) + c(0, -26, 32) + c(40, -15, 24) +
            f'<rect x="{cx - 62 * s:.1f}" y="{cy - 18 * s:.1f}" width="{124 * s:.1f}" height="{18 * s:.1f}" fill="{W}" fill-opacity="{op}"/></g>')


def bands(colors, y0, y1):
    n = len(colors)
    return "".join(f'<rect x="0" y="{y0 + (y1 - y0) * i / n:.1f}" width="540" height="{(y1 - y0) / n + 2:.1f}" fill="{c}"/>'
                   for i, c in enumerate(colors))


S = {}
HZ = 614   # chân trời 64 %
RW0, RW1 = 634, 691
S["A-DUONG-BANG"] = svg("0 0 540 960",
    g("sky", bands([SKY_TOP, SKY_TOP, SKY, SKY, SKY_L, SKY_PALE], 0, HZ + 6)),
    g("clouds", cloud(110, 150, 0.6, 0.85), cloud(430, 230, 0.75, 0.9), cloud(250, 330, 0.4, 0.6)),
    g("hills", f'<path d="M0 {HZ} C80 {HZ - 34} 170 {HZ - 40} 250 {HZ - 14} C330 {HZ - 44} 430 {HZ - 46} 540 {HZ - 16} L540 {HZ + 12} L0 {HZ + 12}Z" fill="{MTN}"/>'),
    g("terminal", f'<rect x="300" y="{HZ - 46}" width="200" height="46" fill="#B4B4BC"/>',
      f'<rect x="300" y="{HZ - 40}" width="200" height="14" fill="#145A9E"/>',
      f'<rect x="300" y="{HZ - 50}" width="200" height="6" fill="#8C8C94"/>',
      f'<rect x="250" y="{HZ - 120}" width="16" height="120" fill="#B4B4BC"/>',
      f'<path d="M234 {HZ - 120} L282 {HZ - 120} L276 {HZ - 146} L240 {HZ - 146}Z" fill="#145A9E"/>',
      f'<rect x="238" y="{HZ - 152}" width="40" height="6" fill="#8C8C94"/>'),
    g("grass", f'<rect x="0" y="{HZ + 4}" width="540" height="{RW0 - HZ}" fill="{HILL_L}"/>',
      f'<rect x="0" y="{RW1}" width="540" height="{960 - RW1}" fill="{HILL}"/>',
      f'<rect x="0" y="{RW1 + 70}" width="540" height="{960 - RW1 - 70}" fill="{HILL_L}" fill-opacity="0.35"/>'),
    g("runway", f'<rect x="0" y="{RW0}" width="540" height="{RW1 - RW0}" fill="{ASPH}"/>',
      f'<rect x="0" y="{RW1 - 8}" width="540" height="8" fill="{ASPH_D}"/>',
      f'<rect x="0" y="{RW0}" width="540" height="4" fill="{W}" fill-opacity="0.8"/>'),
    # vạch giữa đường băng: một đường nét đứt vẽ từ phải sang trái → dashflow làm vạch trôi sang trái (máy bay đang chạy sang phải)
    g("dashes", f'<path d="M560 {(RW0 + RW1) / 2:.0f} L-40 {(RW0 + RW1) / 2:.0f}" stroke="{W}" stroke-width="7" stroke-dasharray="44 36" stroke-linecap="round"/>'),
    g("lights", *[f'<circle cx="{x}" cy="{RW1 + 6}" r="4" fill="{Y}"/>' for x in range(20, 540, 60)]))

S["A-BAU-TROI"] = svg("0 0 540 960",
    g("sky", bands([SKY_TOP, SKY_TOP, SKY_TOP, SKY, SKY, SKY_L, SKY_L, SKY_PALE], 0, 960)),
    g("clouds_far", cloud(90, 300, 0.35, 0.55), cloud(460, 420, 0.3, 0.5), cloud(300, 180, 0.3, 0.45)),
    g("clouds", cloud(420, 140, 0.8, 0.95), cloud(80, 560, 0.9, 0.95), cloud(480, 700, 0.7, 0.9)),
    g("ground", f'<path d="M0 900 C120 884 240 892 360 886 C440 882 500 888 540 884 L540 960 L0 960Z" fill="{MTN}" fill-opacity="0.8"/>',
      cloud(140, 905, 1.1, 0.95), cloud(400, 912, 1.2, 0.95)))

# ---------- A-DUONG-PHO: đường ngoại ô, mặt đường 60–74 % (y 576–710) ----------
R0, R1 = 576, 710


def tree(x, y, s, c1="#3E9B4F", c2="#2F7A3A"):
    return (f'<rect x="{x - 5 * s:.1f}" y="{y - 46 * s:.1f}" width="{10 * s:.1f}" height="{46 * s:.1f}" rx="{3 * s:.1f}" fill="#8A5A2B"/>'
            f'<circle cx="{x:.1f}" cy="{y - 64 * s:.1f}" r="{30 * s:.1f}" fill="{c1}"/>'
            f'<path d="M{x:.1f} {y - 94 * s:.1f} A{30 * s:.1f} {30 * s:.1f} 0 0 1 {x:.1f} {y - 34 * s:.1f}Z" fill="{c2}"/>')


S["A-DUONG-PHO"] = svg("0 0 540 960",
    g("sky", bands([SKY_TOP, SKY_TOP, SKY, SKY, SKY_L, SKY_PALE], 0, 560)),
    g("clouds", cloud(120, 170, 0.6, 0.85), cloud(420, 260, 0.7, 0.9)),
    g("town", *[f'<rect x="{x}" y="{y}" width="{w}" height="{560 - y}" fill="{c}"/>' + "".join(
        f'<rect x="{x + 10 + 22 * i}" y="{y + 14 + 26 * j}" width="12" height="14" fill="#8AA6CF"/>' for i in range(max(1, (w - 14) // 22)) for j in range((560 - y - 20) // 26))
        for x, y, w, c in ((10, 430, 90, "#B4B4BC"), (110, 470, 70, "#E3BC78"), (330, 450, 100, "#B4B4BC"), (440, 490, 90, "#E3BC78"))]),
    g("trees", tree(205, 560, 1.2), tree(280, 560, 0.9), tree(60, 560, 0.8), tree(470, 560, 1.0)),
    g("sidewalk", f'<rect x="0" y="550" width="540" height="{R0 - 550}" fill="#B4B4BC"/>', f'<rect x="0" y="{R0 - 6}" width="540" height="6" fill="#8C8C94"/>'),
    g("road", f'<rect x="0" y="{R0}" width="540" height="{R1 - R0}" fill="#5E5E66"/>', f'<rect x="0" y="{R1 - 6}" width="540" height="6" fill="#8C8C94"/>'),
    g("dashes", f'<path d="M580 {(R0 + R1) // 2 + 30} L-60 {(R0 + R1) // 2 + 30}" stroke="#FFFFFF" stroke-width="7" stroke-dasharray="52 40" stroke-linecap="round"/>'),
    g("verge", f'<rect x="0" y="{R1}" width="540" height="{960 - R1}" fill="#5AA84C"/>', f'<rect x="0" y="{R1 + 60}" width="540" height="{960 - R1 - 60}" fill="#7CC36A" fill-opacity="0.5"/>',
      *[f'<rect x="{x}" y="{R1 + 18}" width="8" height="40" fill="#8A5A2B"/>' for x in range(14, 540, 52)],
      f'<rect x="0" y="{R1 + 26}" width="540" height="7" fill="#8A5A2B"/>'))

# ---------- A-SONG-NUOC: hồ nước, mặt nước từ 50 % (y 480); thuyền nổi ở y ≈ 500 ----------
WL = 480
S["A-SONG-NUOC"] = svg("0 0 540 960",
    g("sky", bands([SKY_TOP, SKY_TOP, SKY, SKY, SKY_L, SKY_PALE], 0, WL)),
    g("clouds", cloud(110, 160, 0.6, 0.85), cloud(440, 240, 0.7, 0.9)),
    g("bank", f'<path d="M0 {WL - 40} C90 {WL - 80} 180 {WL - 70} 270 {WL - 44} C360 {WL - 76} 460 {WL - 72} 540 {WL - 48} L540 {WL} L0 {WL}Z" fill="#5B7DB1"/>',
      f'<rect x="0" y="{WL - 18}" width="540" height="18" fill="#5AA84C"/>', *[tree(x, WL - 14, sc) for x, sc in ((40, 0.6), (120, 0.7), (380, 0.65), (470, 0.75))]),
    g("water", f'<rect x="0" y="{WL}" width="540" height="{960 - WL}" fill="#3FA7E0"/>', f'<rect x="0" y="{WL + 160}" width="540" height="{960 - WL - 160}" fill="#1F7FC4"/>',
      f'<rect x="0" y="{WL + 340}" width="540" height="{960 - WL - 340}" fill="#145A9E"/>'),
    g("ripples", *[f'<path d="M560 {y} L-40 {y}" stroke="#FFFFFF" stroke-opacity="{op}" stroke-width="4" stroke-dasharray="{d} {gp}" stroke-linecap="round"/>'
                   for y, op, d, gp in ((WL + 40, 0.5, 40, 70), (WL + 110, 0.45, 60, 90), (WL + 200, 0.4, 50, 110), (WL + 300, 0.35, 70, 120), (WL + 410, 0.3, 60, 140))]),
    g("reeds", *[f'<path d="M{x} 960 Q{x + 6} {900 - h // 2} {x + dx} {960 - h}" stroke="#3E9B4F" stroke-width="7" fill="none" stroke-linecap="round"/>'
                 for x, h, dx in ((10, 150, 18), (30, 120, -6), (48, 170, 14), (500, 140, -10), (520, 110, 6))]))

MOTION = {
    "A-DUONG-BANG": [{"layer": "dashes", "recipe": "dashflow", "speed": 240},
                     {"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 6}],
    "A-DUONG-PHO": [{"layer": "dashes", "recipe": "dashflow", "speed": 300},
                    {"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 6}],
    "A-SONG-NUOC": [{"layer": "ripples", "recipe": "dashflow", "speed": 40},
                    {"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 6}],
    "A-BAU-TROI": [{"layer": "clouds", "recipe": "bob", "amp": 3, "ax": 10, "period_s": 5},
                   {"layer": "clouds_far", "recipe": "bob", "amp": 1, "ax": 4, "period_s": 7}],
}
LAYERS = {
    "A-DUONG-BANG": ["sky", "clouds", "hills", "terminal", "grass", "runway", "dashes", "lights"],
    "A-DUONG-PHO": ["sky", "clouds", "town", "trees", "sidewalk", "road", "dashes", "verge"],
    "A-SONG-NUOC": ["sky", "clouds", "bank", "water", "ripples", "reeds"],
    "A-BAU-TROI": ["sky", "clouds_far", "clouds", "ground"],
}
