#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Bạn chưa bao giờ nhìn thấy Mặt Trời của hiện tại' — phẳng, nét tròn, bóng đổ nhẹ.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene, có người): canh.py.
viewBox theo đúng tỉ lệ ô box của storyboard (khung 1080×1920). Mặt cắt Mặt Trời, sơ đồ là hình minh hoạ, không đúng tỉ lệ thật.
Chạy: python3 projects/mat-troi-cua-qua-khu/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import math
import random
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G, NV = "#FD8305", "#669F2D", "#0B3D91"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
svg, g = canh.svg, canh.g
VB = "0 0 540 960"
SUN_C, EARTH_C = (430, 330), (140, 610)


def flow(d):
    return f'<path data-flow="1" d="{d}" fill="none" stroke="none"/>'


def bubble(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


def random_walk(seed, cx, cy, R, step=16, n=4000):
    rnd = random.Random(seed)
    x, y, pts = cx, cy, [(cx, cy)]
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        nx, ny = x + step * math.cos(a), y + step * math.sin(a)
        if math.hypot(nx - cx, ny - cy) < math.hypot(x - cx, y - cy) - step * 0.6 and rnd.random() < 0.35:
            continue                       # hơi nghiêng ra ngoài để kết thúc gọn
        x, y = nx, ny
        pts.append((x, y))
        if math.hypot(x - cx, y - cy) > R:
            break
    return "M" + " L".join(f"{px:.1f} {py:.1f}" for px, py in pts)


def sun_section(cx, cy, R):
    return (f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="{O}"/>'
            + "".join(f'<path d="M{cx + R * 0.86 * math.cos(a):.1f} {cy + R * 0.86 * math.sin(a):.1f} q8 -10 16 0 t16 0" stroke="{W}" stroke-opacity="0.25" stroke-width="5" fill="none" stroke-linecap="round"/>'
                      for a in [k * math.pi / 9 for k in range(18)])
            + f'<circle cx="{cx}" cy="{cy}" r="{R * 0.71:.1f}" fill="{Y}" fill-opacity="0.45"/>'
            + f'<circle cx="{cx}" cy="{cy}" r="{R}" fill="none" stroke="{W}" stroke-opacity="0.5" stroke-width="4"/>')


A = {}
# --- đồng hồ quay ngược (300×300)
ticks = "".join(f'<circle cx="{150 + 100 * math.sin(k * math.pi / 6):.1f}" cy="{150 - 100 * math.cos(k * math.pi / 6):.1f}" r="7" fill="{NV}"/>' for k in range(12))
A["A-DONG-HO"] = svg("0 0 300 300",
    g("face", f'<circle cx="150" cy="150" r="128" fill="{W}" stroke="{NV}" stroke-width="14"/>', ticks,
      f'<path d="M150 150 L150 86" stroke="{NV}" stroke-width="14" stroke-linecap="round"/>'),
    g("hand", f'<path d="M150 150 L150 48" stroke="{Y}" stroke-width="10" stroke-linecap="round"/><circle cx="150" cy="150" r="12" fill="{Y}"/>'),
    g("arrow", f'<path d="M58 70 A128 128 0 0 1 120 26" stroke="{O}" stroke-width="12" fill="none" stroke-linecap="round"/><path d="M40 92 L46 50 L84 66Z" fill="{O}"/>'))

# --- lớp phủ trùng toạ độ cảnh vũ trụ
sx, sy = SUN_C; ex, ey = EARTH_C
A["A-CHUOI-SANG"] = svg(VB, g("trail", f'<path d="M335 432 L190 572" stroke="{Y}" stroke-width="5" stroke-opacity="0.3" stroke-linecap="round"/>'),
    g("light", flow("M335 432 L190 572")))
nl = [f"M{335 + d} {432 - d * 0.6:.0f} L{190 + d} {572 - d * 0.6:.0f}" for d in (-36, -18, 0, 18, 36)]
A["A-CHUOI-NEUTRINO"] = svg(VB, g("trail", *[f'<path d="{p}" stroke="{W}" stroke-width="2" stroke-opacity="0.3" stroke-dasharray="3 9"/>' for p in nl]),
    g("ghosts", *[flow(p) for p in nl]))
Rq = math.hypot(ex - sx, ey - sy)
def arc_pt(deg): return sx + Rq * math.cos(math.radians(deg)), sy + Rq * math.sin(math.radians(deg))
a0, a1 = 100, 168
(p0x, p0y), (p1x, p1y) = arc_pt(a0), arc_pt(a1)
arc = f"M{p1x:.1f} {p1y:.1f} A{Rq:.1f} {Rq:.1f} 0 0 0 {p0x:.1f} {p0y:.1f}"
A["A-QUY-DAO"] = svg(VB, g("orbit", f'<path d="{arc}" stroke="{W}" stroke-width="5" stroke-opacity="0.7" fill="none" stroke-dasharray="14 12" stroke-linecap="round"/>'),
    g("mover", flow(arc)))
rays = [f"M{sx + 150 * math.cos(math.radians(a)):.0f} {sy + 150 * math.sin(math.radians(a)):.0f} L{sx + 520 * math.cos(math.radians(a)):.0f} {sy + 520 * math.sin(math.radians(a)):.0f}"
        for a in (110, 122, 134, 146, 158, 170)]
A["A-SONG-HAP-DAN"] = svg(VB, g("rings", *[f'<circle cx="{sx}" cy="{sy}" r="{r}" fill="none" stroke="{W}" stroke-opacity="0.18" stroke-width="3"/>' for r in (210, 290, 370, 450)]),
    g("waves", *[flow(p) for p in rays]))

# --- hai tín hiệu 2017 (600×700)
wave_pts = " ".join(f"L{200 + 22 * math.sin(k * 0.5):.1f} {150 + k * 8}" for k in range(1, 58))
A["A-HAI-TIN-HIEU"] = svg("0 0 600 700",
    g("merge", f'<circle cx="270" cy="90" r="34" fill="{W}"/><circle cx="330" cy="90" r="34" fill="{Y}"/>'
      + "".join(f'<path d="M{300 + 50 * math.cos(a):.0f} {90 + 50 * math.sin(a):.0f} L{300 + 80 * math.cos(a):.0f} {90 + 80 * math.sin(a):.0f}" stroke="{Y}" stroke-width="7" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])),
    g("tracks", f'<path d="M200 150 {wave_pts}" stroke="{W}" stroke-width="6" stroke-opacity="0.45" fill="none"/>',
      f'<path d="M400 150 L400 606" stroke="{Y}" stroke-width="6" stroke-opacity="0.45"/>',
      f'<path d="M80 620 L520 620" stroke="{W}" stroke-width="6" stroke-dasharray="18 12"/>',
      f'<circle cx="200" cy="640" r="12" fill="{W}"/><circle cx="400" cy="640" r="12" fill="{Y}"/>'),
    g("gw", flow(f"M200 150 {wave_pts}")), g("light", flow("M400 150 L400 606")),
    g("burst", f'<circle cx="300" cy="90" r="96" fill="{Y}" fill-opacity="0.18"/>'))

# --- mặt cắt Mặt Trời (600×600) và các lớp phủ cùng ô
A["A-LOI-MAT-TROI"] = svg("0 0 600 600", g("body", sun_section(300, 300, 280)),
    g("core", f'<circle cx="300" cy="300" r="100" fill="{W}" fill-opacity="0.35"/><circle cx="300" cy="300" r="78" fill="{Y}"/>'))
walk = random_walk(4, 300, 300, 262, 18)
A["A-ZIC-ZAC"] = svg("0 0 600 600", g("path", f'<path d="{walk}" stroke="{W}" stroke-width="3" stroke-opacity="0.85" fill="none" stroke-linejoin="round"/>'),
    g("dot", flow(walk)))
tn = [f"M300 300 L{300 + 330 * math.cos(a):.0f} {300 + 330 * math.sin(a):.0f}" for a in [math.radians(-75 + k * 60) for k in range(6)]]
A["A-TIA-NEUTRINO"] = svg("0 0 600 600", g("lines", *[f'<path d="{p}" stroke="{W}" stroke-width="3" stroke-opacity="0.55" stroke-dasharray="6 8"/>' for p in tn]),
    g("ghosts", *[flow(p) for p in tn]))

A["A-HAT-MA"] = svg("0 0 200 200",
    g("trail", *[f'<path d="M{40 - k * 6} {160 + k * 10} L{80 - k * 4} {120 + k * 8}" stroke="{Y}" stroke-width="7" stroke-linecap="round" stroke-opacity="{0.8 - k * 0.2}"/>' for k in range(3)]),
    g("ghost", f'<path d="M100 30 Q160 30 160 92 L160 150 Q150 140 140 152 Q130 164 120 150 Q110 138 100 152 Q90 164 80 150 Q70 138 60 152 L60 92 Q60 30 100 30Z" fill="{W}" fill-opacity="0.92"/>'
      f'<ellipse cx="86" cy="88" rx="9" ry="12" fill="{NV}"/><ellipse cx="120" cy="88" rx="9" ry="12" fill="{NV}"/>'
      f'<path d="M92 112 Q103 120 114 112" stroke="{NV}" stroke-width="5" fill="none" stroke-linecap="round"/>'))
A["A-DAU-HOI"] = svg("0 0 200 376",
    g("mark", f'<path d="M50 110 Q50 30 104 30 Q160 30 160 100 Q160 150 112 176 Q100 184 100 214 L100 244" stroke="{W}" stroke-width="56" fill="none" stroke-linecap="round"/>'
      f'<path d="M50 110 Q50 30 104 30 Q160 30 160 100 Q160 150 112 176 Q100 184 100 214 L100 244" stroke="{Y}" stroke-width="38" fill="none" stroke-linecap="round"/>'
      f'<circle cx="100" cy="318" r="32" fill="{W}"/><circle cx="100" cy="318" r="22" fill="{Y}"/>'))

# --- đám đông (600×700)
rnd = random.Random(9)
crowd_path = "M300 320 L330 300 L352 336 L318 372 L340 404 L306 430 L280 410 L262 446 L296 480 L322 470 L338 512 L304 546 L322 580 L298 612 L300 690"
heads = []
for row in range(15):
    for col in range(13):
        x, y = 30 + col * 45 + (row % 2) * 22 + rnd.uniform(-6, 6), 40 + row * 44 + rnd.uniform(-5, 5)
        if abs(x - 300) < 52 and y > 280:
            continue
        heads.append(f'<circle cx="{x:.0f}" cy="{y:.0f}" r="17" fill="{W}" fill-opacity="{rnd.uniform(0.7, 1):.2f}"/>')
A["A-DAM-DONG"] = svg("0 0 600 700", g("crowd", *heads),
    g("path", f'<path d="{crowd_path}" stroke="{Y}" stroke-width="5" stroke-opacity="0.6" fill="none" stroke-dasharray="10 8" stroke-linejoin="round"/>',
      f'<rect x="250" y="676" width="100" height="24" rx="8" fill="{O}"/>'),
    g("walker", flow(crowd_path)))

# --- đi thẳng vs lòng vòng (600×700)
walk2 = random_walk(12, 300, 520, 128, 9, 6000)
A["A-THANG-VS-VONG"] = svg("0 0 600 700",
    g("top", sun_section(300, 180, 130), f'<path d="M300 180 L452 180" stroke="{Y}" stroke-width="12" stroke-linecap="round"/><path d="M448 160 L486 180 L448 200Z" fill="{Y}"/>'),
    g("bottom", sun_section(300, 520, 130), f'<path d="{walk2}" stroke="{W}" stroke-width="2.5" stroke-opacity="0.85" fill="none"/>'),
    g("dot", flow(walk2)))

# --- trục thời gian dọc (600×700)
A["A-TRUC-THOI-GIAN"] = svg("0 0 600 700",
    g("axis", f'<path d="M110 70 L110 660" stroke="{W}" stroke-width="10" stroke-linecap="round"/>'
      + "".join(f'<path d="M96 {y} L124 {y}" stroke="{W}" stroke-width="5" stroke-opacity="0.5"/>' for y in range(120, 640, 52))
      + f'<circle cx="110" cy="56" r="40" fill="{O}"/><circle cx="110" cy="56" r="26" fill="{Y}"/>'
      + f'<circle cx="110" cy="622" r="16" fill="{O}"/><path d="M130 622 L170 622" stroke="{O}" stroke-width="6"/>'
      + f'<circle cx="110" cy="664" r="18" fill="{Y}"/>'),
    g("dot", flow("M110 96 L110 660")))

# --- hai cột năng lượng (600×480)
A["A-COT-NANG-LUONG"] = svg("0 0 600 480",
    g("bars", f'<rect x="60" y="150" width="200" height="300" rx="16" fill="{O}"/><rect x="340" y="150" width="200" height="300" rx="16" fill="{Y}"/>'
      f'<path d="M30 452 L570 452" stroke="{W}" stroke-width="6" stroke-linecap="round"/>'),
    g("equal", f'<path d="M60 130 L540 130" stroke="{W}" stroke-width="5" stroke-dasharray="14 10"/>'
      f'<rect x="276" y="270" width="48" height="12" rx="6" fill="{W}"/><rect x="276" y="300" width="48" height="12" rx="6" fill="{W}"/>'),
    g("icons", f'<circle cx="160" cy="70" r="30" fill="{Y}"/>' + "".join(f'<path d="M{160 + 40 * math.cos(a):.0f} {70 + 40 * math.sin(a):.0f} L{160 + 54 * math.cos(a):.0f} {70 + 54 * math.sin(a):.0f}" stroke="{Y}" stroke-width="6" stroke-linecap="round"/>' for a in [k * math.pi / 4 for k in range(8)])
      + f'<path d="M440 30 Q472 30 472 62 L472 96 Q466 90 460 98 Q454 104 448 96 Q442 90 436 98 Q430 104 424 96 Q418 90 408 98 L408 62 Q408 30 440 30Z" fill="{W}"/>'
      f'<circle cx="430" cy="60" r="5" fill="{NV}"/><circle cx="452" cy="60" r="5" fill="{NV}"/>'))

# --- lớp phủ trùng toạ độ cảnh hoàng hôn
A["A-MT-THAT"] = svg(VB, g("real", f'<circle cx="300" cy="640" r="55" fill="none" stroke="{W}" stroke-width="5" stroke-dasharray="12 10"/>'),
    g("arrow", f'<path d="M300 578 L300 560" stroke="{Y}" stroke-width="8" stroke-linecap="round"/><path d="M286 566 L300 546 L314 566Z" fill="{Y}"/>'
      f'<path d="M372 640 Q420 600 372 520" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="10 8"/><path d="M360 528 L374 506 L386 530Z" fill="{Y}"/>'))

# --- khúc xạ (600×700)
ray = "M440 505 C400 440 300 399 130 468"
A["A-KHUC-XA"] = svg("0 0 600 700",
    g("air", f'<path d="M0 480 Q300 -120 600 480 Z" fill="{N}" fill-opacity="0.3"/><path d="M60 480 Q300 40 540 480 Z" fill="{N}" fill-opacity="0.25"/>'),
    g("ground", f'<rect x="0" y="480" width="600" height="220" fill="{N}"/><path d="M0 480 L600 480" stroke="{W}" stroke-width="5" stroke-dasharray="16 10"/>'),
    g("real", f'<circle cx="470" cy="540" r="58" fill="{O}" fill-opacity="0.35" stroke="{O}" stroke-width="6" stroke-dasharray="12 9"/>'),
    g("apparent", f'<circle cx="470" cy="330" r="58" fill="{Y}" fill-opacity="0.75"/>',
      f'<path d="M130 468 L412 352" stroke="{W}" stroke-width="4" stroke-dasharray="10 10" stroke-opacity="0.8"/>',
      f'<path d="M520 470 L520 400" stroke="{Y}" stroke-width="7" stroke-linecap="round"/><path d="M506 410 L520 386 L534 410Z" fill="{Y}"/>'),
    g("ray", f'<path d="{ray}" stroke="{Y}" stroke-width="7" fill="none" stroke-linecap="round"/>'),
    g("raydot", flow(ray)),
    g("eye", f'<path d="M86 468 Q120 440 154 468 Q120 496 86 468Z" fill="{W}"/><circle cx="122" cy="468" r="11" fill="{O}"/>'))

A["A-MAT-GACH"] = svg("0 0 300 300",
    g("eye", f'<path d="M40 150 Q150 50 260 150 Q150 250 40 150Z" fill="{W}" stroke="{NV}" stroke-width="10"/><circle cx="150" cy="150" r="44" fill="{NV}"/><circle cx="166" cy="134" r="12" fill="{W}"/>'),
    g("slash", f'<circle cx="150" cy="150" r="128" fill="none" stroke="{O}" stroke-width="22"/><path d="M60 60 L240 240" stroke="{O}" stroke-width="22" stroke-linecap="round"/>'))

A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-DONG-HO": ["face", "hand", "arrow"], "A-CHUOI-SANG": ["trail", "light"], "A-CHUOI-NEUTRINO": ["trail", "ghosts"],
    "A-QUY-DAO": ["orbit", "mover"], "A-SONG-HAP-DAN": ["rings", "waves"], "A-HAI-TIN-HIEU": ["merge", "tracks", "gw", "light", "burst"],
    "A-LOI-MAT-TROI": ["body", "core"], "A-ZIC-ZAC": ["path", "dot"], "A-TIA-NEUTRINO": ["lines", "ghosts"], "A-HAT-MA": ["trail", "ghost"],
    "A-DAU-HOI": ["mark"], "A-DAM-DONG": ["crowd", "path", "walker"], "A-THANG-VS-VONG": ["top", "bottom", "dot"],
    "A-TRUC-THOI-GIAN": ["axis", "dot"], "A-COT-NANG-LUONG": ["bars", "equal", "icons"], "A-MT-THAT": ["real", "arrow"],
    "A-KHUC-XA": ["air", "ground", "real", "apparent", "ray", "raydot", "eye"], "A-MAT-GACH": ["eye", "slash"],
    "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"],
}
MOTION = {
    "A-DONG-HO": [{"layer": "hand", "recipe": "rotate", "center": [150, 150], "period_s": -1.6},
                  {"layer": "arrow", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 0.8}],
    "A-CHUOI-SANG": [{"layer": "light", "recipe": "along", "path": "flow", "spacing": 44, "period_s": 0.55, "r": 7, "color": Y, "fade": 0.4}],
    "A-CHUOI-NEUTRINO": [{"layer": "ghosts", "recipe": "along", "path": "flow", "spacing": 34, "period_s": 0.3, "r": 4, "fade": 0.4, "stagger": 0.3}],
    "A-QUY-DAO": [{"layer": "mover", "recipe": "along", "path": "flow", "count": 3, "period_s": 2.4, "r": 9, "color": Y, "fade": 0.2}],
    "A-SONG-HAP-DAN": [{"layer": "waves", "recipe": "along", "path": "flow", "spacing": 80, "period_s": 0.6, "shape": "ripple", "size": 22, "width": 4, "fade": 0.4, "opacity": 0.8}],
    "A-HAI-TIN-HIEU": [{"layer": "gw", "recipe": "along", "path": "flow", "count": 3, "period_s": 1.6, "shape": "ripple", "size": 24, "width": 6, "fade": 0.2},
                       {"layer": "light", "recipe": "along", "path": "flow", "count": 3, "period_s": 1.6, "r": 10, "color": Y, "fade": 0.2},
                       {"layer": "burst", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 0.8}],
    "A-LOI-MAT-TROI": [{"layer": "core", "recipe": "twinkle", "lo": 0.55, "hi": 1, "period_s": 0.9}],
    "A-ZIC-ZAC": [{"layer": "dot", "recipe": "along", "path": "flow", "count": 1, "period_s": 7.0, "r": 9, "color": Y, "fade": 0.02}],
    "A-TIA-NEUTRINO": [{"layer": "ghosts", "recipe": "along", "path": "flow", "spacing": 70, "period_s": 0.3, "r": 6, "fade": 0.3}],
    "A-HAT-MA": [{"layer": "trail", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.5}],
    "A-DAM-DONG": [{"layer": "walker", "recipe": "along", "path": "flow", "count": 1, "period_s": 4.0, "r": 13, "color": Y, "fade": 0.02},
                   {"layer": "crowd", "recipe": "bob", "amp": 2, "ax": 2, "period_s": 0.9}],
    "A-THANG-VS-VONG": [{"layer": "dot", "recipe": "along", "path": "flow", "count": 1, "period_s": 8.0, "r": 8, "color": Y, "fade": 0.02}],
    "A-TRUC-THOI-GIAN": [{"layer": "dot", "recipe": "along", "path": "flow", "count": 1, "period_s": 3.0, "r": 12, "color": Y, "fade": 0.05}],
    "A-COT-NANG-LUONG": [{"layer": "equal", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 1.0},
                         {"layer": "icons", "recipe": "bob", "amp": 6, "ax": 0, "period_s": 1.4}],
    "A-MT-THAT": [{"layer": "arrow", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.9}],
    "A-KHUC-XA": [{"layer": "raydot", "recipe": "along", "path": "flow", "count": 4, "period_s": 1.2, "r": 13, "color": Y, "fade": 0.2},
                  {"layer": "real", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 1.2},
                  {"layer": "apparent", "recipe": "bob", "amp": 14, "ax": 0, "period_s": 1.6},
                  {"layer": "air", "recipe": "twinkle", "lo": 0.55, "hi": 1, "period_s": 2.0}],
    "A-MAT-GACH": [{"layer": "slash", "recipe": "twinkle", "lo": 0.6, "hi": 1, "period_s": 0.8}],
    "A-BINH-LUAN": [{"layer": "heart", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.0}],
}

A.update(canh.S)
LAYERS.update(canh.LAYERS)
MOTION.update(canh.MOTION)

if __name__ == "__main__":
    import re as _re
    import yaml
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    sb = yaml.safe_load((Path(__file__).resolve().parents[2] / "02_design" / "storyboard.yaml").read_text(encoding="utf-8"))
    used = {a["id"] for a in sb["assets"]}
    for f in out.glob("*.svg"):
        if f.stem not in used:
            f.unlink()
    A = {k: v for k, v in A.items() if k in used}
    for k in list(A):                                   # cắt theo viewBox: lớp chuyển động không lộ ra ngoài ô
        v = A[k]
        m = _re.match(r'(<svg[^>]*viewBox="([\d.\- ]+)"[^>]*>\n)', v)
        x0, y0, w0, h0 = m.group(2).split()
        cid = "clip-" + k.lower()
        A[k] = (m.group(1) + f'<defs><clipPath id="{cid}"><rect x="{x0}" y="{y0}" width="{w0}" height="{h0}"/></clipPath></defs>'
                f'<g clip-path="url(#{cid})">\n' + v[m.end():].replace("\n</svg>", "\n</g>\n</svg>"))
    for k, v in A.items():
        (out / f"{k}.svg").write_text(v, encoding="utf-8")
    man_f = out.parent / "assets.yaml"
    if man_f.is_file() and out == OUT:
        man = yaml.safe_load(man_f.read_text(encoding="utf-8"))
        for a in man["assets"]:
            if a["id"] in LAYERS:
                a["layers"] = LAYERS[a["id"]]
            if a["id"] in MOTION:
                a["motion"] = MOTION[a["id"]]
        man_f.write_text(yaml.safe_dump(man, allow_unicode=True, sort_keys=False, width=200), encoding="utf-8")
    missing = used - set(A) - {a["id"] for a in sb["assets"] if a["kind"] == "mascot"}
    print(f"Đã vẽ {len(A)} hình vào {out}" + (f" — THIẾU: {sorted(missing)}" if missing else ""))
