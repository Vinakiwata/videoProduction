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

MOTION = {
    "A-DUONG-BANG": [{"layer": "dashes", "recipe": "dashflow", "speed": 240},
                     {"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 6}],
    "A-BAU-TROI": [{"layer": "clouds", "recipe": "bob", "amp": 3, "ax": 10, "period_s": 5},
                   {"layer": "clouds_far", "recipe": "bob", "amp": 1, "ax": 4, "period_s": 7}],
}
LAYERS = {
    "A-DUONG-BANG": ["sky", "clouds", "hills", "grass", "runway", "dashes", "lights"],
    "A-BAU-TROI": ["sky", "clouds_far", "clouds", "ground"],
}
