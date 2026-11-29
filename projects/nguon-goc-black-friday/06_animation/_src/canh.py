"""Cảnh chân thật, màu tự nhiên (asset kind=scene) cho 'Vì sao Black Friday lại là Thứ Sáu Đen?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Vùng an toàn: x 32–454, y 110–730.
Chỉ dùng brand.colors + brand.scene_colors; trời chuyển sắc bằng dải phẳng (không gradient).
A-PHO-1960: làn xe trên ở y 560–640 (58–66,5 %) để hàng ô tô A-DOAN-XE (ô y 55–66 %) đứng trên mặt đường;
vỉa hè trước y 640–770 cho đám đông A-DAM-DONG (ô y 66–79 %).
"""
W, Y, D, K, R = "#FFFFFF", "#FFC907", "#5E270E", "#1B1B1F", "#D32F2F"
SKY_TOP, SKY, SKY_L, SKY_PALE = "#1F7FC4", "#3FA7E0", "#4A98D6", "#8AA6CF"
SAND, CREAM, BRICK, BRICK_D = "#E3BC78", "#F2D49B", "#8A5A2B", "#6B4A2E"
GREY_L, GREY, GREY_D = "#B4B4BC", "#8C8C94", "#5E5E66"
LEAF, LEAF_D, TERRA, NIGHT = "#7CC36A", "#3E9B4F", "#FF7A2F", "#0A2A66"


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


def bands(colors, y0, y1, w=540):
    n = len(colors)
    return "".join(f'<rect x="0" y="{y0 + (y1 - y0) * i / n:.1f}" width="{w}" height="{(y1 - y0) / n + 2:.1f}" fill="{c}"/>'
                   for i, c in enumerate(colors))


def pct(cx, cy, s, col):
    """Dấu phần trăm vẽ bằng hình (hai vòng tròn + gạch chéo), không dùng chữ."""
    return (f'<circle cx="{cx - 9 * s:.1f}" cy="{cy - 9 * s:.1f}" r="{5 * s:.1f}" fill="none" stroke="{col}" stroke-width="{3 * s:.1f}"/>'
            f'<circle cx="{cx + 9 * s:.1f}" cy="{cy + 9 * s:.1f}" r="{5 * s:.1f}" fill="none" stroke="{col}" stroke-width="{3 * s:.1f}"/>'
            f'<line x1="{cx + 12 * s:.1f}" y1="{cy - 14 * s:.1f}" x2="{cx - 12 * s:.1f}" y2="{cy + 14 * s:.1f}" stroke="{col}" stroke-width="{3.4 * s:.1f}" stroke-linecap="round"/>')


def plant(x, y, s):
    return (f'<path d="M{x - 16 * s:.1f} {y - 30 * s:.1f} L{x + 16 * s:.1f} {y - 30 * s:.1f} L{x + 12 * s:.1f} {y:.1f} L{x - 12 * s:.1f} {y:.1f}Z" fill="{TERRA}"/>'
            f'<circle cx="{x:.1f}" cy="{y - 52 * s:.1f}" r="{24 * s:.1f}" fill="{LEAF_D}"/>'
            f'<circle cx="{x - 12 * s:.1f}" cy="{y - 44 * s:.1f}" r="{14 * s:.1f}" fill="{LEAF}"/>')


S = {}

# ---------- A-PHO-MUA-SAM: phố mua sắm hiện đại ----------
SH0, SH1 = 290, 620           # dãy cửa hàng
SW1 = 760                     # vỉa hè 620–760, đường dưới
shops = []
for i, (x, wall, aw) in enumerate(((0, CREAM, R), (180, SAND, SKY_TOP), (360, CREAM, TERRA))):
    shops.append(
        f'<rect x="{x}" y="{SH0 + (0, 30, 10)[i]}" width="180" height="{SH1 - SH0 - (0, 30, 10)[i]}" fill="{wall}"/>'
        f'<rect x="{x}" y="{SH0 + (0, 30, 10)[i]}" width="180" height="10" fill="{BRICK}" fill-opacity="0.5"/>'
        + "".join(f'<rect x="{x + 22 + 50 * k}" y="{SH0 + (0, 30, 10)[i] + 30}" width="34" height="40" rx="4" fill="{SKY_PALE}"/>'
                  f'<rect x="{x + 22 + 50 * k}" y="{SH0 + (0, 30, 10)[i] + 30}" width="34" height="8" fill="{W}" fill-opacity="0.6"/>' for k in range(3))
        # mái hiên sọc
        + "".join(f'<path d="M{x + 6 + 21 * k} 452 L{x + 27 + 21 * k} 452 L{x + 27 + 21 * k} 486 Q{x + 16.5 + 21 * k} 498 {x + 6 + 21 * k} 486Z" fill="{aw if k % 2 == 0 else W}"/>' for k in range(8))
        # cửa kính lớn + cửa ra vào
        + f'<rect x="{x + 14}" y="500" width="100" height="112" rx="4" fill="{SKY_PALE}"/>'
        f'<path d="M{x + 24} 512 L{x + 54} 512 L{x + 30} 600 L{x + 24} 600Z" fill="{W}" fill-opacity="0.45"/>'
        f'<rect x="{x + 124}" y="514" width="42" height="98" rx="3" fill="{BRICK_D}"/>'
        f'<circle cx="{x + 158}" cy="566" r="3" fill="{Y}"/>'
        # biển treo hình nhãn % trên tường
        f'<rect x="{x + 40}" y="412" width="60" height="32" rx="6" fill="{aw}"/>' + pct(x + 70, 428, 0.75, W))
S["A-PHO-MUA-SAM"] = svg("0 0 540 960",
    g("sky", bands([SKY_TOP, SKY_TOP, SKY, SKY, SKY_L, SKY_PALE], 0, SH0 + 40)),
    g("clouds", cloud(110, 140, 0.6, 0.9), cloud(430, 210, 0.7, 0.9), cloud(270, 90, 0.4, 0.7)),
    g("shops", *shops),
    # dây cờ đuôi nheo vắt ngang phố
    g("bunting", f'<path d="M-10 360 Q270 410 550 360" stroke="{GREY_D}" stroke-width="3" fill="none"/>',
      *[f'<path d="M{x - 13:.1f} {360 + 50 * (1 - ((x - 270) / 280) ** 2) - 2:.1f} L{x + 13:.1f} {360 + 50 * (1 - ((x - 270) / 280) ** 2) - 2:.1f} L{x:.1f} {360 + 50 * (1 - ((x - 270) / 280) ** 2) + 30:.1f}Z" fill="{c}"/>'
        for x, c in zip(range(20, 540, 40), [Y, R, SKY_TOP, LEAF, TERRA, W] * 3)]),
    g("sidewalk", f'<rect x="0" y="{SH1}" width="540" height="{SW1 - SH1}" fill="{GREY_L}"/>',
      *[f'<line x1="{x}" y1="{SH1}" x2="{x - 40}" y2="{SW1}" stroke="{GREY}" stroke-width="2"/>' for x in range(30, 600, 60)],
      f'<rect x="0" y="{SW1 - 10}" width="540" height="10" fill="{GREY}"/>',
      plant(40, 700, 1.0), plant(300, 708, 0.9), plant(510, 700, 1.0)),
    g("road", f'<rect x="0" y="{SW1}" width="540" height="{960 - SW1}" fill="{GREY_D}"/>',
      f'<path d="M560 860 L-40 860" stroke="{W}" stroke-width="7" stroke-dasharray="44 36" stroke-linecap="round"/>'))

# ---------- A-PHO-1960: trung tâm thành phố thập niên 1960 ----------
L0, L1, SWB = 560, 640, 770


def tower(x, y, w, col, win_on, win_off, seed):
    out = f'<rect x="{x}" y="{y}" width="{w}" height="{L0 - y}" fill="{col}"/>' \
          f'<rect x="{x - 4}" y="{y - 8}" width="{w + 8}" height="10" fill="{BRICK_D}"/>'
    cols = max(2, (w - 16) // 26)
    for j in range((L0 - y - 70) // 34):
        for i in range(cols):
            on = (i * 7 + j * 3 + seed) % 5 == 0
            out += f'<rect x="{x + 12 + i * 26}" y="{y + 16 + j * 34}" width="14" height="20" fill="{win_on if on else win_off}"/>'
    # bảng hiệu trống và mái hiên tầng trệt
    out += f'<rect x="{x + 8}" y="{L0 - 56}" width="{w - 16}" height="16" fill="{CREAM}"/>'
    out += f'<rect x="{x + 6}" y="{L0 - 34}" width="{w - 12}" height="34" fill="{NIGHT}" fill-opacity="0.75"/>'
    return out


S["A-PHO-1960"] = svg("0 0 540 960",
    g("sky", bands([SKY_L, SKY_L, SKY_PALE, SKY_PALE], 0, 360)),
    g("clouds", cloud(140, 110, 0.5, 0.8), cloud(400, 160, 0.6, 0.85)),
    g("far", f'<rect x="180" y="200" width="180" height="{L0 - 200}" fill="{GREY}"/>',
      *[f'<rect x="{196 + 30 * i}" y="{220 + 36 * j}" width="16" height="20" fill="{GREY_L}"/>' for i in range(5) for j in range(8)]),
    g("towers", tower(-10, 150, 200, BRICK, SAND, NIGHT, 1), tower(350, 120, 200, BRICK_D, SAND, NIGHT, 3)),
    g("lamps", *[f'<rect x="{x - 3}" y="430" width="6" height="{L0 - 430}" fill="{GREY_D}"/>'
                 f'<path d="M{x} 430 Q{x + s * 26} 412 {x + s * 40} 428" stroke="{GREY_D}" stroke-width="5" fill="none"/>'
                 f'<circle cx="{x + s * 40}" cy="434" r="8" fill="{CREAM}"/>' for x, s in ((40, 1), (500, -1))]),
    # dây treo và đèn giao thông ở giữa phố
    g("signal", f'<path d="M-10 238 Q270 262 550 238" stroke="{GREY_D}" stroke-width="3" fill="none"/>',
      f'<rect x="254" y="250" width="32" height="84" rx="8" fill="{GREY_D}"/>',
      f'<circle cx="270" cy="296" r="10" fill="{GREY}"/>', f'<circle cx="270" cy="320" r="10" fill="{GREY}"/>'),
    g("redlight", f'<circle cx="270" cy="272" r="10" fill="{R}"/>'),
    g("street", f'<rect x="0" y="{L0}" width="540" height="{L1 - L0}" fill="{GREY_D}"/>',
      f'<rect x="0" y="{L1}" width="540" height="{SWB - L1}" fill="{GREY_L}"/>',
      *[f'<line x1="{x}" y1="{L1}" x2="{x}" y2="{SWB}" stroke="{GREY}" stroke-width="2"/>' for x in range(0, 540, 54)],
      f'<rect x="0" y="{SWB}" width="540" height="10" fill="{GREY}"/>',
      f'<rect x="0" y="{SWB + 10}" width="540" height="{960 - SWB - 10}" fill="{GREY_D}"/>',
      *[f'<rect x="{x}" y="{SWB + 40}" width="36" height="120" fill="{W}" fill-opacity="0.85"/>' for x in range(20, 540, 64)]))

LAYERS = {
    "A-PHO-MUA-SAM": ["sky", "clouds", "shops", "bunting", "sidewalk", "road"],
    "A-PHO-1960": ["sky", "clouds", "far", "towers", "lamps", "signal", "redlight", "street"],
}
MOTION = {
    # phố mua sắm: mây trôi, dây cờ lay nhẹ
    "A-PHO-MUA-SAM": [{"layer": "clouds", "recipe": "bob", "amp": 6, "ax": "x", "period_s": 6},
                      {"layer": "bunting", "recipe": "bob", "amp": 3, "period_s": 1.8}],
    # phố 1960: mây trôi, đèn đỏ nhấp nháy
    "A-PHO-1960": [{"layer": "clouds", "recipe": "bob", "amp": 6, "ax": "x", "period_s": 7},
                   {"layer": "redlight", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 1.0}],
}
