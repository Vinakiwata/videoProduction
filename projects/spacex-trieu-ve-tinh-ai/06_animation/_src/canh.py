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
