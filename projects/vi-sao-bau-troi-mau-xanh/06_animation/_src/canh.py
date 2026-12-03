"""Cảnh chân thật, màu tự nhiên (asset kind=scene) cho 'Vì sao bầu trời màu xanh?'.
Khung dọc 540×960 (= 1080×1920 chia 2): toạ độ khớp storyboard theo %.
Vùng an toàn trên khung này: x 32–454, y 110–730. Vật chính nằm trong đó; dải dưới chỉ là đồng cỏ / bãi cát.
Chỉ dùng màu brand.colors + brand.scene_colors. Không dùng gradient: trời chuyển sắc bằng các dải phẳng chồng nhau.
"""
import math
import random

W, Y, D, O = "#FFFFFF", "#FFC907", "#5E270E", "#FD8305"   # màu kênh dùng được trong cảnh
SKY_TOP, SKY, SKY_L = "#1F7FC4", "#3FA7E0", "#4A98D6"
SKY_PALE = "#8AA6CF"
MTN_FAR, MTN = "#8AA6CF", "#5B7DB1"
HILL_L, HILL = "#7CC36A", "#5AA84C"
TREE, TREE_D, TRUNK = "#3E9B4F", "#2F7A3A", "#8A5A2B"
SEA_MID, SEA_DEEP, NIGHT = "#145A9E", "#0A2A66", "#0A2A66"
SAND, SAND_WET, LAVA = "#F2D49B", "#E3BC78", "#FF7A2F"
SHADOW = f'fill="{D}" fill-opacity="0.22"'


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def cloud(cx, cy, s, op=1.0):
    """Mây phẳng mỏng: 3 khối tròn, đáy phẳng tại cy."""
    cid = f"cl{int(cx)}_{int(cy)}"
    c = lambda dx, dy, r: f'<circle cx="{cx + dx * s:.1f}" cy="{cy + dy * s:.1f}" r="{r * s:.1f}" fill="{W}" fill-opacity="{op}"/>'
    return (f'<clipPath id="{cid}"><rect x="{cx - 80 * s:.1f}" y="{cy - 80 * s:.1f}" width="{160 * s:.1f}" height="{80 * s:.1f}"/></clipPath>'
            f'<g clip-path="url(#{cid})">' + c(-40, -14, 22) + c(0, -26, 32) + c(40, -15, 24) +
            f'<rect x="{cx - 62 * s:.1f}" y="{cy - 18 * s:.1f}" width="{124 * s:.1f}" height="{18 * s:.1f}" fill="{W}" fill-opacity="{op}"/></g>')


def round_tree(x, y, s=1.0):
    """Cây tán tròn hai sắc (nửa phải tối), thân nâu; (x, y) là gốc."""
    r = 34 * s
    return (f'<ellipse cx="{x:.1f}" cy="{y:.1f}" rx="{r * 0.9:.1f}" ry="{5 * s:.1f}" {SHADOW}/>'
            f'<rect x="{x - 5 * s:.1f}" y="{y - 40 * s:.1f}" width="{10 * s:.1f}" height="{40 * s:.1f}" rx="{3 * s:.1f}" fill="{TRUNK}"/>'
            f'<circle cx="{x:.1f}" cy="{y - 62 * s:.1f}" r="{r:.1f}" fill="{TREE}"/>'
            f'<path d="M{x:.1f} {y - 62 * s - r:.1f} A{r:.1f} {r:.1f} 0 0 1 {x:.1f} {y - 62 * s + r:.1f}Z" fill="{TREE_D}"/>'
            f'<circle cx="{x - 12 * s:.1f}" cy="{y - 74 * s:.1f}" r="{8 * s:.1f}" fill="{HILL_L}" fill-opacity="0.6"/>')


def bush(x, y, s=1.0):
    return (f'<circle cx="{x - 10 * s:.1f}" cy="{y - 8 * s:.1f}" r="{11 * s:.1f}" fill="{TREE}"/>'
            f'<circle cx="{x + 8 * s:.1f}" cy="{y - 10 * s:.1f}" r="{13 * s:.1f}" fill="{TREE_D}"/>'
            f'<circle cx="{x:.1f}" cy="{y - 14 * s:.1f}" r="{12 * s:.1f}" fill="{TREE}"/>')


def bands(colors, y0, y1, wavy=0):
    """Trời chuyển sắc bằng các dải phẳng nối tiếp từ y0 tới y1 (không gradient)."""
    n = len(colors)
    out = []
    for i, c in enumerate(colors):
        a = y0 + (y1 - y0) * i / n
        out.append(f'<rect x="0" y="{a:.1f}" width="540" height="{(y1 - y0) / n + 2:.1f}" fill="{c}"/>')
    return "".join(out)


S = {}

# ---------- A-TROI-DONG-CO: trưa nắng, trời trong, chân trời ở 62 % (y 595) ----------
HZ = 595
random.seed(3)
grass = "".join(f'<path d="M{x} {y} q2 -10 5 -14 M{x + 4} {y} q1 -8 -2 -12" stroke="{HILL}" stroke-width="3" fill="none" stroke-linecap="round"/>'
                for x, y in ((random.randint(20, 520), random.randint(690, 940)) for _ in range(26)))
S["A-TROI-DONG-CO"] = svg("0 0 540 960",
    g("sky", bands([SKY_TOP, "#1F7FC4", SKY, SKY, SKY_L, SKY_PALE], 0, HZ + 10)),
    g("clouds", cloud(420, 150, 0.75, 0.9), cloud(470, 235, 0.5, 0.75), cloud(360, 300, 0.4, 0.6)),
    g("hills",
      f'<path d="M0 {HZ} C70 {HZ - 40} 140 {HZ - 46} 210 {HZ - 18} C280 {HZ - 52} 380 {HZ - 58} 460 {HZ - 22} C500 {HZ - 34} 530 {HZ - 30} 540 {HZ - 24} L540 {HZ + 30} L0 {HZ + 30}Z" fill="{MTN_FAR}"/>',
      f'<path d="M0 {HZ + 8} C90 {HZ - 22} 180 {HZ - 10} 260 {HZ + 6} C350 {HZ - 20} 450 {HZ - 16} 540 {HZ + 4} L540 {HZ + 40} L0 {HZ + 40}Z" fill="{MTN}"/>'),
    g("meadow",
      f'<path d="M0 {HZ + 18} C120 {HZ + 2} 260 {HZ + 10} 380 {HZ + 22} C450 {HZ + 28} 500 {HZ + 18} 540 {HZ + 14} L540 960 L0 960Z" fill="{HILL_L}"/>',
      f'<path d="M0 780 C140 740 300 760 540 730 L540 960 L0 960Z" fill="{HILL}"/>', grass),
    g("trees", round_tree(70, 700, 1.15), round_tree(150, 668, 0.8), bush(300, 650, 0.9), bush(430, 690, 1.1),
      bush(500, 640, 0.7), bush(250, 840, 1.3)))

# ---------- A-HOANG-HON: hoàng hôn trên biển, chân trời ở 55 % (y 528), bãi cát 12 % dưới cùng ----------
HZ2 = 528
sun_r = 84
S["A-HOANG-HON"] = svg("0 0 540 960",
    g("sky", bands([NIGHT, SEA_MID, "#5B7DB1", "#8AA6CF", LAVA, O, Y, SAND], 0, HZ2 + 4)),
    g("clouds", cloud(110, 210, 0.7, 0.35), cloud(430, 300, 0.55, 0.3)),
    g("sun", f'<clipPath id="sunclip"><rect x="0" y="0" width="540" height="{HZ2}"/></clipPath>'
             f'<circle cx="300" cy="{HZ2}" r="{sun_r}" fill="{SAND}" clip-path="url(#sunclip)"/>'
             f'<circle cx="300" cy="{HZ2}" r="{sun_r - 22}" fill="{W}" fill-opacity="0.55" clip-path="url(#sunclip)"/>'),
    g("sea", f'<rect x="0" y="{HZ2}" width="540" height="{845 - HZ2}" fill="{SEA_MID}"/>',
      f'<rect x="0" y="{HZ2 + 120}" width="540" height="{845 - HZ2 - 120}" fill="{SEA_DEEP}"/>',
      f'<path d="M0 {HZ2} L540 {HZ2}" stroke="{O}" stroke-width="3"/>'),
    g("glint", *[f'<rect x="{300 - w / 2:.0f}" y="{y}" width="{w:.0f}" height="7" rx="3.5" fill="{c}" fill-opacity="{op}"/>'
                 for y, w, c, op in ((HZ2 + 10, 150, Y, 0.95), (HZ2 + 28, 120, O, 0.9), (HZ2 + 48, 96, O, 0.85),
                                     (HZ2 + 72, 130, LAVA, 0.75), (HZ2 + 100, 80, O, 0.7), (HZ2 + 132, 110, LAVA, 0.6),
                                     (HZ2 + 170, 70, O, 0.55), (HZ2 + 214, 96, LAVA, 0.45), (HZ2 + 262, 60, O, 0.4))]),
    g("beach", f'<path d="M0 860 C120 838 260 850 380 842 C450 838 510 846 540 840 L540 960 L0 960Z" fill="{SAND_WET}"/>',
      f'<path d="M0 878 C140 860 300 872 540 858 L540 960 L0 960Z" fill="{SAND}"/>',
      f'<path d="M20 850 C120 832 260 846 380 836" stroke="{W}" stroke-width="5" stroke-linecap="round" fill="none" stroke-opacity="0.8"/>'))

MOTION = {
    "A-TROI-DONG-CO": [{"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 6}],
    "A-HOANG-HON": [{"layer": "glint", "recipe": "twinkle", "lo": 0.6, "hi": 1, "period_s": 1.6}],
}
LAYERS = {
    "A-TROI-DONG-CO": ["sky", "clouds", "hills", "meadow", "trees"],
    "A-HOANG-HON": ["sky", "clouds", "sun", "sea", "glint", "beach"],
}
