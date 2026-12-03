#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Hành tinh chạy 24 km/giây, sao tên lửa vẫn bắn trúng?' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene, có người): canh.py.
Lớp phủ dùng chung toạ độ sơ đồ quỹ đạo 540×960 của canh.py (Mặt Trời 270,470; r 140 và 215). Sơ đồ minh hoạ, không đúng tỉ lệ thật.
Chạy: python3 projects/ban-trung-sao-hoa/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import math
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G, NV = "#FD8305", "#669F2D", "#0B3D91"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
svg, g, pol = canh.svg, canh.g, canh.pol
SX, SY, RE, RM = canh.SX, canh.SY, canh.RE, canh.RM
VB = "0 0 540 960"
EX, EY = pol(RE, 180)               # Trái Đất lúc phóng (130, 470)
ML = pol(RM, 224)                   # Sao Hỏa lúc phóng: đi trước 44–45°
MA = pol(RM, 0)                     # chỗ hẹn (485, 470)
A_, C_ = (RE + RM) / 2, (RM - RE) / 2
B_ = math.sqrt(A_ ** 2 - C_ ** 2)
ELIP = f"M{EX:.1f} {EY:.1f} A{A_:.1f} {B_:.1f} 0 0 0 {MA[0]:.1f} {MA[1]:.1f}"   # nửa elip phía dưới, ngược chiều kim đồng hồ


def elip_pt(f):
    """Điểm trên nửa elip, f = 0 ở Trái Đất, 1 ở chỗ hẹn."""
    th = math.pi * (1 - f)              # góc tham số từ trái (π) về phải (0), đi phía dưới
    cx = SX + C_
    return cx + A_ * math.cos(th), SY + B_ * math.sin(th)


def flow(d):
    return f'<path data-flow="1" d="{d}" fill="none" stroke="none"/>'


def craft(x, y, s=1.0, ang=0):
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang:.0f}) scale({s})">'
            f'<rect x="-12" y="-8" width="24" height="16" rx="4" fill="{W}"/><rect x="-34" y="-5" width="18" height="10" fill="{N}"/>'
            f'<rect x="16" y="-5" width="18" height="10" fill="{N}"/></g>')


def mars_o(x, y, r, op=1.0, dash=False):
    if dash:
        return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{O}" fill-opacity="0.25" stroke="{O}" stroke-width="4" stroke-dasharray="8 7"/>'
    return f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{O}" fill-opacity="{op}"/><path d="M{x - r * 0.4:.1f} {y - r * 0.85:.1f} Q{x:.1f} {y - r * 1.02:.1f} {x + r * 0.4:.1f} {y - r * 0.85:.1f}" stroke="{W}" stroke-width="3" fill="none"/>'


def bubble(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


def badge(n):
    return svg("0 0 200 200", g("badge", f'<circle cx="100" cy="100" r="88" fill="{Y}" stroke="{W}" stroke-width="10"/>'
               f'<text x="100" y="136" font-family="{FONT}" font-size="112" font-weight="800" text-anchor="middle" fill="{NV}">{n}</text>'))


A = {}
# --- so sánh 9 phút (600×700)
A["A-SO-SANH-9-PHUT"] = svg("0 0 600 700",
    g("earth", f'<circle cx="300" cy="380" r="230" fill="{N}"/>'
      f'<path d="M150 300 Q240 220 300 290 Q330 360 240 380 Q170 390 150 300Z" fill="{W}" fill-opacity="0.35"/>'
      f'<path d="M330 450 Q420 420 440 480 Q400 540 340 520Z" fill="{W}" fill-opacity="0.35"/>'
      f'<path d="M100 400 Q220 460 330 430" stroke="{W}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'),
    g("mars", "".join(f'<g transform="translate({k * 600} 0)"><path d="M-10 370 L80 370" stroke="{W}" stroke-width="6" stroke-linecap="round" stroke-opacity="0.7"/>'
                      f'<path d="M0 390 L90 390" stroke="{W}" stroke-width="4" stroke-linecap="round" stroke-opacity="0.5"/>'
                      f'<circle cx="130" cy="380" r="40" fill="{O}" stroke="{W}" stroke-width="4"/></g>' for k in range(2))),
    g("clock", f'<circle cx="520" cy="80" r="56" fill="{Y}"/><circle cx="520" cy="80" r="44" fill="{W}"/>'
      f'<path d="M520 80 L520 46 M520 80 L548 92" stroke="{O}" stroke-width="7" stroke-linecap="round"/>'))
for n in (1, 2, 3):
    A[f"A-SO-{n}"] = badge(n)

# --- thanh tốc độ (600×400)
A["A-THANH-TOC-DO"] = svg("0 0 600 700",
    g("earth", f'<circle cx="120" cy="150" r="90" fill="{N}"/><path d="M60 130 Q110 90 140 130 Q150 170 100 175Z" fill="{W}" fill-opacity="0.4"/>'
      f'<path d="M230 150 L330 150" stroke="{W}" stroke-width="10" stroke-linecap="round"/><path d="M320 128 L352 150 L320 172Z" fill="{W}"/>'),
    g("bar", f'<rect x="20" y="320" width="470" height="120" rx="24" fill="{N}"/>'
      f'<path d="M60 380 L420 380" stroke="{W}" stroke-width="8" stroke-linecap="round" stroke-dasharray="2 22"/>'),
    g("extra", f'<rect x="478" y="320" width="100" height="120" rx="24" fill="{O}"/>'),
    g("rocket", f'<path d="M470 250 L540 250 Q575 250 592 265 Q575 280 540 280 L470 280Z" fill="{W}"/><path d="M470 250 L452 236 L470 265Z" fill="{O}"/>'
      f'<path d="M470 280 L452 294 L470 265Z" fill="{O}"/><path d="M466 258 Q430 265 466 272Z" fill="{Y}"/><circle cx="545" cy="265" r="7" fill="{N}"/>'))

# --- lớp phủ sơ đồ quỹ đạo
A["A-DUONG-ELIP"] = svg(VB, g("path", f'<path d="{ELIP}" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round"/>'),
    g("craft", flow(ELIP)))
mid = ((EX + MA[0]) / 2, (EY + MA[1]) / 2)
A["A-DUONG-THANG-GACH"] = svg(VB, g("line", f'<path d="M{EX + 26:.0f} {EY} L{MA[0] - 22:.0f} {MA[1]}" stroke="{W}" stroke-width="5" stroke-dasharray="14 10"/>'),
    g("cross", f'<path d="M{mid[0] - 30:.0f} {mid[1] - 30:.0f} L{mid[0] + 30:.0f} {mid[1] + 30:.0f} M{mid[0] + 30:.0f} {mid[1] - 30:.0f} L{mid[0] - 30:.0f} {mid[1] + 30:.0f}" stroke="{O}" stroke-width="12" stroke-linecap="round"/>'))
A["A-SAO-HOA-NAY"] = svg(VB, g("mars", mars_o(ML[0], ML[1], 18)),
    g("ring", f'<circle cx="{ML[0]:.1f}" cy="{ML[1]:.1f}" r="28" fill="none" stroke="{Y}" stroke-width="4"/>'))
A["A-DAU-X"] = svg(VB, g("x", f'<path d="M{ML[0] - 34:.0f} {ML[1] - 34:.0f} L{ML[0] + 34:.0f} {ML[1] + 34:.0f} M{ML[0] + 34:.0f} {ML[1] - 34:.0f} L{ML[0] - 34:.0f} {ML[1] + 34:.0f}" stroke="{O}" stroke-width="13" stroke-linecap="round"/>'))
mars_run = f"M{ML[0]:.1f} {ML[1]:.1f} A{RM} {RM} 0 0 0 {MA[0] - 4:.1f} {MA[1] + 30:.1f}"
A["A-NGAM-TRUOC"] = svg(VB, g("ghost", mars_o(MA[0], MA[1], 18, dash=True)),
    g("target", f'<circle cx="{MA[0]:.1f}" cy="{MA[1]:.1f}" r="32" fill="none" stroke="{Y}" stroke-width="5"/><circle cx="{MA[0]:.1f}" cy="{MA[1]:.1f}" r="46" fill="none" stroke="{Y}" stroke-width="3" stroke-opacity="0.6"/>'),
    g("run", f'<path d="{mars_run}" stroke="{W}" stroke-width="4" fill="none" stroke-dasharray="6 10" stroke-linecap="round"/>'),
    g("runner", flow(mars_run)))
arrows = []
for f in (0.2, 0.42, 0.64, 0.86):
    x, y = elip_pt(f)
    dx, dy = SX - x, SY - y
    L = math.hypot(dx, dy)
    ux, uy = dx / L, dy / L
    x2, y2 = x + ux * 56, y + uy * 56
    arrows.append(f'<path d="M{x:.1f} {y:.1f} L{x2:.1f} {y2:.1f}" stroke="{W}" stroke-width="5" stroke-linecap="round"/>'
                  f'<path d="M{x2 + ux * 12:.1f} {y2 + uy * 12:.1f} L{x2 - uy * 9:.1f} {y2 + ux * 9:.1f} L{x2 + uy * 9:.1f} {y2 - ux * 9:.1f}Z" fill="{W}"/>')
A["A-LUC-HUT"] = svg(VB, g("arrows", *arrows))
A["A-GOC-45"] = svg(VB, g("rays", f'<path d="M{SX} {SY} L{EX + 22:.0f} {EY}" stroke="{W}" stroke-width="4"/>'
                         f'<path d="M{SX} {SY} L{ML[0] + 12:.0f} {ML[1] - 12:.0f}" stroke="{W}" stroke-width="4"/>'),
    g("arc", f'<path d="M{pol(70, 180)[0]:.1f} {pol(70, 180)[1]:.1f} A70 70 0 0 0 {pol(70, 224)[0]:.1f} {pol(70, 224)[1]:.1f}" stroke="{Y}" stroke-width="7" fill="none" stroke-linecap="round"/>'))
cx_, cy_ = elip_pt(0.5)
sig = f"M{cx_ - 10:.1f} {cy_ - 10:.1f} L{EX + 20:.1f} {EY + 14:.1f}"
A["A-TIN-HIEU"] = svg(VB, g("craft", craft(cx_, cy_, 1.2, -5)),
    g("line", f'<path d="{sig}" stroke="{W}" stroke-width="2" stroke-opacity="0.4" stroke-dasharray="4 8"/>'),
    g("signal", flow(sig)))
dev = []
for k in range(61):
    f = k / 60
    x, y = elip_pt(f)
    off = 14 * math.sin(f * math.pi * 3) * (1 - f)       # lệch ra rồi được nắn dần về
    nx, ny = x - SX - C_, y - SY
    L = math.hypot(nx, ny) or 1
    dev.append((x + nx / L * off, y + ny / L * off))
devp = "M" + " L".join(f"{x:.1f} {y:.1f}" for x, y in dev)
burns = "".join(f'<circle cx="{elip_pt(f)[0]:.1f}" cy="{elip_pt(f)[1]:.1f}" r="{r}" fill="{O}"/>' for f, r in ((1 / 6, 13), (1 / 2, 12), (5 / 6, 11)))
A["A-NAN-DUONG"] = svg(VB, g("ideal", f'<path d="{ELIP}" stroke="{Y}" stroke-width="5" fill="none" stroke-dasharray="12 10" stroke-opacity="0.8"/>'),
    g("path", f'<path d="{devp}" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round"/>'),
    g("burns", burns), g("craft", flow(devp)))
behind = pol(RM, -24)
chase = f"M{pol(RM, -40)[0]:.1f} {pol(RM, -40)[1]:.1f} A{RM} {RM} 0 0 0 {pol(RM, -6)[0]:.1f} {pol(RM, -6)[1]:.1f}"
A["A-DUOI-KIP"] = svg(VB, g("craft", craft(MA[0] - 6, MA[1] - 4, 1.1, -80)),
    g("streak", "".join(f'<path d="M{pol(RM - d, -44)[0]:.1f} {pol(RM - d, -44)[1]:.1f} L{pol(RM - d, -32)[0]:.1f} {pol(RM - d, -32)[1]:.1f}" stroke="{W}" stroke-width="5" stroke-linecap="round" stroke-opacity="0.7"/>' for d in (-12, 0, 12))),
    g("mars", mars_o(behind[0], behind[1], 22)),
    g("arrow", f'<path d="{chase}" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round" stroke-dasharray="10 8"/>'),
    g("pulse", flow(chase)))

# --- vùng hạ cánh trên cảnh bề mặt Sao Hỏa
A["A-VUNG-HA-CANH"] = svg(VB, g("ellipse", f'<ellipse cx="250" cy="618" rx="78" ry="26" fill="{Y}" fill-opacity="0.18" stroke="{Y}" stroke-width="5" stroke-dasharray="12 8"/>'),
    g("dot", f'<circle cx="250" cy="618" r="8" fill="{W}"/><circle cx="250" cy="618" r="16" fill="none" stroke="{W}" stroke-width="3"/>'))

# --- ba thẻ (600×700)
def card(y, n, icon):
    return (f'<rect x="20" y="{y}" width="560" height="180" rx="30" fill="{N}"/>'
            f'<circle cx="110" cy="{y + 90}" r="58" fill="{Y}"/><text x="110" y="{y + 122}" font-family="{FONT}" font-size="86" font-weight="800" text-anchor="middle" fill="{NV}">{n}</text>' + icon)
ic1 = f'<circle cx="520" cy="80" r="14" fill="{W}"/><circle cx="545" cy="105" r="10" fill="{W}"/><path d="M495 120 Q520 140 560 128" stroke="{W}" stroke-width="5" fill="none"/>'
ic2 = "".join(f'<circle cx="530" cy="350" r="{r}" fill="none" stroke="{W}" stroke-width="6"/>' for r in (14, 32)) + f'<circle cx="530" cy="350" r="5" fill="{W}"/>'
ic3 = f'<path d="M500 600 L556 544" stroke="{W}" stroke-width="12" stroke-linecap="round"/><circle cx="562" cy="538" r="16" fill="none" stroke="{W}" stroke-width="8"/>'
A["A-BA-THE"] = svg("0 0 600 700", g("cards", card(40, 1, ic1), card(260, 2, ic2), card(480, 3, ic3)))

A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {
    "A-SO-SANH-9-PHUT": ["earth", "mars", "clock"], "A-SO-1": ["badge"], "A-SO-2": ["badge"], "A-SO-3": ["badge"],
    "A-THANH-TOC-DO": ["earth", "bar", "extra", "rocket"], "A-DUONG-ELIP": ["path", "craft"], "A-DUONG-THANG-GACH": ["line", "cross"],
    "A-SAO-HOA-NAY": ["mars", "ring"], "A-DAU-X": ["x"], "A-NGAM-TRUOC": ["ghost", "target", "run", "runner"],
    "A-LUC-HUT": ["arrows"], "A-GOC-45": ["rays", "arc"], "A-TIN-HIEU": ["craft", "line", "signal"],
    "A-NAN-DUONG": ["ideal", "path", "burns", "craft"], "A-DUOI-KIP": ["craft", "streak", "mars", "arrow", "pulse"],
    "A-VUNG-HA-CANH": ["ellipse", "dot"], "A-BA-THE": ["cards"], "A-BINH-LUAN": ["bubble", "dots", "heart"],
    "A-NUT-THEO-DOI": ["button", "label"],
}
MOTION = {
    "A-SO-SANH-9-PHUT": [{"layer": "mars", "recipe": "rise", "dx": 600, "dy": 0.01, "period_s": 2.4},
                         {"layer": "clock", "recipe": "twinkle", "lo": 0.6, "hi": 1, "period_s": 1.0}],
    "A-THANH-TOC-DO": [{"layer": "extra", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 0.8},
                       {"layer": "rocket", "recipe": "bob", "amp": 6, "ax": 26, "period_s": 0.9}],
    "A-DUONG-ELIP": [{"layer": "craft", "recipe": "along", "path": "flow", "count": 3, "period_s": 2.4, "r": 12, "color": W, "fade": 0.1}],
    "A-DUONG-THANG-GACH": [{"layer": "cross", "recipe": "twinkle", "lo": 0.25, "hi": 1, "period_s": 0.8}],
    "A-SAO-HOA-NAY": [{"layer": "ring", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.9}],
    "A-NGAM-TRUOC": [{"layer": "target", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 0.9},
                     {"layer": "runner", "recipe": "along", "path": "flow", "count": 1, "period_s": 2.2, "r": 12, "color": O, "fade": 0.1}],
    "A-LUC-HUT": [{"layer": "arrows", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 0.9}],
    "A-GOC-45": [{"layer": "arc", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 0.9}],
    "A-TIN-HIEU": [{"layer": "signal", "recipe": "along", "path": "flow", "spacing": 60, "period_s": 0.7, "shape": "ripple", "size": 18, "width": 4, "fade": 0.4},
                   {"layer": "craft", "recipe": "bob", "amp": 4, "ax": 3, "period_s": 1.4}],
    "A-NAN-DUONG": [{"layer": "craft", "recipe": "along", "path": "flow", "count": 2, "period_s": 3.0, "r": 9, "color": W, "fade": 0.1},
                    {"layer": "burns", "recipe": "twinkle", "lo": 0.15, "hi": 1, "period_s": 0.6}],
    "A-DUOI-KIP": [{"layer": "mars", "recipe": "bob", "amp": 10, "ax": 12, "period_s": 1.4},
                   {"layer": "pulse", "recipe": "along", "path": "flow", "count": 3, "period_s": 1.0, "r": 8, "color": Y, "fade": 0.2},
                   {"layer": "streak", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.5}],
    "A-VUNG-HA-CANH": [{"layer": "dot", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.8}],
    "A-BA-THE": [{"layer": "cards", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 1.6}],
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
