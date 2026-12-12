"""Cảnh (asset kind=scene) cho 'Có con cá mập có thể đã sinh ra trước cả vua Quang Trung'. Khung 540×960.
Cá mập theo bản chủ dự án duyệt 12/12/2026 (camap.py)."""
import sys
sys.dont_write_bytecode = True
import math
import random
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from camap import shark, arctic, W, DEEP, NAVY, SEA, ICE, SKIN, SKIN_D, SKIN_L, PARA  # noqa: E402

ORANGE, SAND, SAND_D, WOOD, WOOD_D = "#FF7A2F", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
SKY, SKY_D, GREY = "#8AA6CF", "#4A98D6", "#8C8C94"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


V = "0 0 540 960"


def specks(seed=2, n=40, y0=150, y1=900):
    """Hạt lơ lửng trong nước (lớp chuyển động)."""
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(1.5, 3.5):.1f}" fill="{W}" fill-opacity="{r.uniform(0.15, 0.4):.2f}"/>' for _ in range(n))


def bang(s=0.6, cx=262, cy=470):
    return svg(V, arctic(), g("specks", specks()), g("shark", shark(cx, cy, s)))


def dong_ho():
    """Cá mập nhỏ hơn ở dưới, đồng hồ cát gỗ lớn phía trên-trái."""
    hg = (f'<g transform="translate(150 330)">'
          f'<rect x="-80" y="-150" width="160" height="22" rx="8" fill="{WOOD}"/><rect x="-80" y="128" width="160" height="22" rx="8" fill="{WOOD}"/>'
          f'<path d="M-62 -128 L62 -128 C62 -60 12 -20 6 0 C12 20 62 60 62 128 L-62 128 C-62 60 -12 20 -6 0 C-12 -20 -62 -60 -62 -128Z" fill="{W}" fill-opacity="0.35" stroke="{W}" stroke-width="5"/>'
          f'<path d="M-40 -90 L40 -90 C30 -50 10 -20 0 -6 C-10 -20 -30 -50 -40 -90Z" fill="{SAND}"/>'
          f'<path d="M-56 124 L56 124 C44 90 20 74 0 70 C-20 74 -44 90 -56 124Z" fill="{SAND}"/></g>')
    stream = f'<path d="M150 330 L150 395" stroke="{SAND}" stroke-width="4" stroke-dasharray="6 8"/>'
    return svg(V, arctic(), g("specks", specks(3)), g("hourglass", hg), g("sand", stream), g("shark", shark(262, 650, 0.5)))


def khai_sinh():
    """Tờ giấy khai sinh trống trôi trong nước cạnh cá mập."""
    paper = (f'<g transform="translate(250 290) rotate(-6)">'
             f'<rect x="-130" y="-160" width="260" height="320" rx="10" fill="{W}"/>'
             f'<rect x="-100" y="-130" width="200" height="16" rx="6" fill="{GREY}"/>'
             + "".join(f'<rect x="-100" y="{y}" width="{w}" height="10" rx="5" fill="{ICE}"/>' for y, w in ((-90, 160), (-66, 120), (90, 150), (114, 100)))
             + f'<rect x="-100" y="-40" width="200" height="110" rx="8" fill="none" stroke="{ICE}" stroke-width="4" stroke-dasharray="10 8"/></g>')
    return svg(V, arctic(), g("specks", specks(4)), g("paper", paper), g("shark", shark(262, 640, 0.5)))


def thuoc():
    """Cá mập và cây thước dài đặt dọc thân, vạch đỏ cam nhích rất chậm."""
    ruler = (f'<rect x="40" y="560" width="440" height="44" rx="6" fill="{SAND}"/>'
             + "".join(f'<path d="M{40 + k * 22} 560 l0 {18 if k % 5 else 30}" stroke="{WOOD_D}" stroke-width="3"/>' for k in range(21)))
    mark = f'<rect x="436" y="548" width="10" height="68" rx="4" fill="{ORANGE}"/>'
    return svg(V, arctic(), g("specks", specks(5)), g("shark", shark(262, 440, 0.55)), g("ruler", ruler), g("mark", mark))


def bong():
    """Cá mập mờ dần thành bóng, một chấm sáng trong đầu (gần mắt)."""
    sil = shark(262, 470, 0.6, parasite=False).replace(f'fill="{SKIN}"', f'fill="{DEEP}"').replace(f'fill="{SKIN_D}"', f'fill="{DEEP}"')
    glow = (f'<circle cx="{262 + 0.6 * 314:.0f}" cy="{470 - 0.6 * 24:.0f}" r="26" fill="{W}" fill-opacity="0.25"/>'
            f'<circle cx="{262 + 0.6 * 314:.0f}" cy="{470 - 0.6 * 24:.0f}" r="9" fill="{W}"/>')
    return svg(V, arctic(), g("specks", specks(6)), g("shark", f'<g opacity="0.85">{sil}</g>'), g("glow", glow))


def mat():
    """Cận đầu cá mập: mắt bé xíu, ký sinh vàng nhạt; khung đẩy vào."""
    return svg(V, arctic(), g("specks", specks(7)), g("shark", shark(-60, 480, 1.25)))


def hat_vao_mat():
    """Cá mập bơi trong biển, các hạt sáng (cacbon) từ nước trôi vào con mắt."""
    ex, ey = 262 + 0.6 * 314, 470 - 0.6 * 24
    r = random.Random(9)
    dots = ""
    for _ in range(26):
        a = r.uniform(math.pi * 0.9, math.pi * 1.6)
        d = r.uniform(60, 240)
        dots += f'<circle cx="{ex + d * math.cos(a) * -1:.0f}" cy="{ey + d * math.sin(a):.0f}" r="{r.uniform(4, 7):.1f}" fill="{SAND}"/>'
    ring = f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="18" fill="none" stroke="{SAND}" stroke-width="4"/>'
    return svg(V, arctic(), g("specks", specks(8)), g("shark", shark(262, 470, 0.6)), g("dots", dots), g("ring", ring))


def dan_ca():
    """28 cá mập xếp theo cỡ trong biển sâu; 3 con nhỏ nhất màu cam."""
    o = ""
    k = 0
    rows = [(240, 7), (360, 7), (480, 7), (600, 7)]
    sizes = sorted([0.04 + 0.065 * (i / 27) ** 0.8 for i in range(28)])
    for ry, n in rows:
        for c in range(n):
            s = sizes[k]
            x = 60 + c * 66
            sh = shark(x, ry, s, seed=k, parasite=False)
            if k < 3:
                sh = sh.replace(f'fill="{SKIN}"', f'fill="{ORANGE}"').replace(f'fill="{SKIN_D}"', f'fill="{ORANGE}"')
            o += sh
            k += 1
    small = "".join(shark(60 + c * 66, 240, sizes[c], seed=c, parasite=False).replace(f'fill="{SKIN}"', f'fill="{ORANGE}"').replace(f'fill="{SKIN_D}"', f'fill="{ORANGE}"') for c in range(3))
    return svg(V, arctic(), g("specks", specks(10)), g("sharks", o), g("small", small))


def nam_met():
    """Con lớn nhất với thước 5 mét bên dưới; người lặn nhỏ để so cỡ."""
    ruler = (f'<rect x="30" y="610" width="460" height="30" rx="6" fill="{SAND}"/>'
             + "".join(f'<path d="M{30 + k * 92} 610 l0 30" stroke="{WOOD_D}" stroke-width="4"/>' for k in range(6)))
    diver = (f'<g transform="translate(140 710) scale(1.7)"><ellipse cx="0" cy="0" rx="46" ry="12" fill="{GREY}"/>'
             f'<circle cx="50" cy="-4" r="13" fill="{GREY}"/><rect x="-20" y="-24" width="36" height="12" rx="5" fill="{ORANGE}"/>'
             f'<path d="M-44 0 L-74 -12 L-74 12Z" fill="{GREY}"/></g>')
    return svg(V, arctic(), g("specks", specks(11)), g("shark", shark(262, 470, 0.66)), g("ruler", ruler), g("diver", diver))


def chim():
    """Teaser: chim choắt mỏ dài bay trên biển rộng, vệt đường bay dài."""
    sky = f'<rect width="540" height="960" fill="{SKY}"/><rect y="600" width="540" height="360" fill="{SEA}"/>'
    sky += "".join(f'<path d="M{x} {y} q30 -12 60 0" stroke="{W}" stroke-width="4" fill="none" stroke-opacity="0.6"/>' for x, y in ((40, 680), (250, 760), (400, 660), (120, 860), (360, 900)))
    path = f'<path d="M-20 560 C120 520 220 420 330 380" stroke="{W}" stroke-width="5" stroke-dasharray="14 14" fill="none"/>'
    bird = (f'<g transform="translate(360 360) rotate(-14)">'
            f'<ellipse cx="0" cy="0" rx="46" ry="20" fill="{WOOD}"/><ellipse cx="4" cy="8" rx="38" ry="12" fill="{SAND_D}"/>'
            f'<circle cx="44" cy="-8" r="15" fill="{WOOD}"/><path d="M56 -6 L118 4" stroke="{WOOD_D}" stroke-width="5" stroke-linecap="round"/>'
            f'<circle cx="48" cy="-11" r="3" fill="{DEEP}"/><path d="M-44 -2 L-74 -12 L-70 8Z" fill="{WOOD_D}"/></g>')
    wings = (f'<g transform="translate(360 360) rotate(-14)"><path d="M-10 -6 C-30 -70 -70 -110 -110 -120 C-80 -80 -50 -40 -24 0Z" fill="{WOOD_D}"/>'
             f'<path d="M10 4 C0 60 -30 100 -70 120 C-40 80 -20 40 -4 6Z" fill="{WOOD}"/></g>')
    return svg(V, sky, g("path", path), g("wings", wings), g("bird", bird))


S = {"A-CM-BANG": bang(), "A-CM-DONG-HO": dong_ho(), "A-CM-KHAI-SINH": khai_sinh(), "A-CM-THUOC": thuoc(), "A-CM-BONG": bong(),
     "A-CM-MAT": mat(), "A-CM-HAT": hat_vao_mat(), "A-CM-28": dan_ca(), "A-CM-5M": nam_met(), "A-CHIM": chim()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_R = lambda l, dy, p: {"layer": l, "recipe": "rise", "dx": 0, "dy": dy, "period_s": p}
MOTION = {
    "A-CM-BANG": [_B("shark", 16, 6, 2.4), _T("specks", 0.3, 1.6)],
    "A-CM-DONG-HO": [_B("shark", 14, 6, 2.4), _T("sand", 0.2, 0.6), _B("hourglass", 8, 0, 2.0)],
    "A-CM-KHAI-SINH": [_B("paper", 18, 0, 1.8), _B("shark", 14, 6, 2.4)],
    "A-CM-THUOC": [_B("shark", 12, 6, 2.4), _B("mark", 6, 0, 1.0), _T("mark", 0.3, 0.8)],
    "A-CM-BONG": [_B("shark", 12, 6, 2.6), {"layer": "glow", "recipe": "pulse_opacity", "lo": 0.3, "hi": 1.0, "period_s": 0.9}],
    "A-CM-MAT": [_B("shark", 14, 0, 2.4), _T("specks", 0.2, 1.2)],
    "A-CM-HAT": [_B("shark", 10, 6, 2.4), _B("dots", 24, 0, 1.2), _T("ring", 0.2, 0.7)],
    "A-CM-28": [_B("sharks", 10, 0, 2.2), _T("small", 0.2, 0.7)],
    "A-CM-5M": [_B("shark", 14, 6, 2.4), _B("diver", 10, 0, 1.6)],
    "A-CHIM": [_B("wings", 18, 0, 0.6), _B("bird", 10, 0, 1.2), {"layer": "path", "recipe": "dashflow", "speed": 60}],
}
