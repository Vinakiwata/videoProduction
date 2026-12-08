#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Bạch tuộc có 3 trái tim, máu màu xanh' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình), sơ đồ cao viewBox 600×700. Cảnh (kind=scene): canh.py.
Lớp phủ trên cảnh dùng chung toạ độ 540×960 của canh.py.
Chạy: python3 projects/bach-tuoc-ba-trai-tim/06_animation/_src/ve_hinh.py [thư_mục_ra]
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
svg, g, flow = canh.svg, canh.g, canh.flow
VB, BV = "0 0 540 960", "0 0 600 700"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
A = {}


def pol(cx, cy, r, deg):
    return cx + r * math.cos(math.radians(deg)), cy + r * math.sin(math.radians(deg))


def star4(x, y, r, col):
    return f'<path d="M{x} {y - r} Q{x} {y} {x + r} {y} Q{x} {y} {x} {y + r} Q{x} {y} {x - r} {y} Q{x} {y} {x} {y - r}Z" fill="{col}"/>'


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a, b = pol(x2, y2, head, ang + 150), pol(x2, y2, head, ang - 150)
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'


def heart(cx, cy, s, fill, stroke=None, sw=0, op=1):
    """Trái tim (cao ≈ 46·s), tâm ở giữa."""
    st = f' stroke="{stroke}" stroke-width="{sw}" stroke-linejoin="round"' if stroke else ""
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M0 -12 C-12 -28 -32 -20 -30 -2 C-28 14 -6 24 0 34 C6 24 28 14 30 -2 C32 -20 12 -28 0 -12Z" '
            f'fill="{fill}" fill-opacity="{op}"{st} vector-effect="non-scaling-stroke"/></g>')


def qmark(cx, cy, s, col):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-12 -12 Q-12 -26 0 -26 Q12 -26 12 -14 Q12 -6 2 -1 Q0 1 0 8" stroke="{col}" stroke-width="7" fill="none"{RC}/>'
            f'<circle cx="0" cy="19" r="4.5" fill="{col}"/></g>')


# ---------- lớp phủ trên cảnh A-BIEN: ba trái tim trên thân bạch tuộc ----------
HX, HY = canh.OX, canh.OY - 75 * canh.OS
BIG, SM1, SM2 = (HX, HY - 35), (HX - 52, HY + 12), (HX + 52, HY + 12)
A["A-BA-TIM"] = svg(VB,
    g("glow", f'<circle cx="{BIG[0]}" cy="{BIG[1]}" r="62" fill="none" stroke="{W}" stroke-width="6" stroke-dasharray="12 10"/>'),
    g("hearts", heart(*BIG, 1.9, Y, NV, 5) + heart(*SM1, 1.15, Y, NV, 5) + heart(*SM2, 1.15, Y, NV, 5)))
A["A-TIM-HOI"] = svg(VB,
    g("small", heart(*SM1, 1.15, Y, NV, 5) + heart(*SM2, 1.15, Y, NV, 5)),
    g("big", heart(*BIG, 1.9, W, NV, 5, op=0.55) + qmark(BIG[0], BIG[1] + 2, 1.15, NV)))


# ---------- sơ đồ thân: hai tim mang ----------
MANTLE = "M300 40 C420 40 470 160 460 300 C452 420 400 500 300 520 C200 500 148 420 140 300 C130 160 180 40 300 40Z"


def gill(cx, cy, flip=1):
    leaves = "".join(f'<ellipse cx="{cx + flip * 16 * (k % 2)}" cy="{cy - 80 + k * 22}" rx="34" ry="10" fill="{W}" transform="rotate({flip * -20} {cx} {cy - 80 + k * 22})"/>' for k in range(8))
    return f'<path d="M{cx} {cy - 95} L{cx} {cy + 90}" stroke="{W}" stroke-width="8"{RC}/>' + leaves


IN_L = "M300 650 C240 640 205 600 205 540 C205 500 200 470 200 430 C200 380 190 330 190 240"
IN_R = "M300 650 C360 640 395 600 395 540 C395 500 400 470 400 430 C400 380 410 330 410 240"
OUT_L = "M190 240 C200 200 250 190 300 220"
OUT_R = "M410 240 C400 200 350 190 300 220"
A["A-HAI-TIM"] = svg(BV,
    f'<path d="{MANTLE}" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-opacity="0.5" stroke-width="6"/>',
    f'<path d="{IN_L}" stroke="{W}" stroke-opacity="0.25" stroke-width="22" fill="none"{RC}/><path d="{IN_R}" stroke="{W}" stroke-opacity="0.25" stroke-width="22" fill="none"{RC}/>'
    f'<path d="{OUT_L}" stroke="{N}" stroke-opacity="0.6" stroke-width="22" fill="none"{RC}/><path d="{OUT_R}" stroke="{N}" stroke-opacity="0.6" stroke-width="22" fill="none"{RC}/>',
    g("gills", gill(190, 320, 1) + gill(410, 320, -1)),
    g("hearts", heart(205, 470, 1.6, O) + heart(395, 470, 1.6, O)),
    g("vein", flow(IN_L) + flow(IN_R)),
    g("art", flow(OUT_L) + flow(OUT_R)))

# ---------- tim lớn bơm máu ra tám tay ----------
ARMS = [f"M{300 + dx * 0.25:.0f} 360 C{300 + dx * 0.55:.0f} 450 {300 + dx * 1.0:.0f} 520 {300 + dx * 1.05:.0f} 600 "
        f"C{300 + dx * 1.08:.0f} 650 {300 + dx * 0.9:.0f} 670 {300 + dx * 0.85:.0f} 640" for dx in (-250, -175, -100, -35, 35, 100, 175, 250)]
A["A-TIM-LON"] = svg(BV,
    "".join(f'<path d="{d}" stroke="{W}" stroke-opacity="0.3" stroke-width="22" fill="none"{RC}/>' for d in ARMS),
    f'<path d="M300 40 C415 40 455 150 445 260 C438 330 390 370 300 372 C210 370 162 330 155 260 C145 150 185 40 300 40Z" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-opacity="0.5" stroke-width="6"/>',
    "".join(f'<circle cx="{x}" cy="330" r="22" fill="{W}"/><circle cx="{x + 4}" cy="334" r="12" fill="{NV}"/>' for x in (245, 355)),
    g("heart", heart(300, 190, 3.2, Y)),
    g("blood", "".join(flow(d) for d in ARMS)))

# ---------- người 4 ngăn / bạch tuộc 3 tim ----------
A["A-SO-SANH-TIM"] = svg(BV,
    g("human", heart(300, 170, 3.6, O) + f'<path d="M300 140 L300 270 M215 185 L385 185" stroke="{W}" stroke-width="10"{RC}/>'),
    f'<path d="M60 350 L540 350" stroke="{W}" stroke-width="5" stroke-dasharray="14 12"/>',
    g("h1", heart(150, 540, 1.8, Y)), g("h2", heart(300, 510, 3.0, Y)), g("h3", heart(450, 540, 1.8, Y)))

# ---------- phun nước: áp lực tăng ----------
def octo_icon(cx, cy, s):
    arms = "".join(f'<path d="M{dx} 60 C{dx * 1.1} 140 {dx * 0.6} 200 {dx * 0.3} 260" stroke="{O}" stroke-width="{26 - abs(dx) * 0.08:.0f}" fill="none"{RC}/>' for dx in (-60, -36, -12, 12, 36, 60))
    body = (f'<path d="M-80 40 C-95 -60 -70 -150 0 -152 C70 -150 95 -60 80 40 C60 75 -60 75 -80 40Z" fill="{O}"/>'
            + "".join(f'<circle cx="{x}" cy="40" r="20" fill="{W}"/><circle cx="{x + 4}" cy="44" r="11" fill="{NV}"/>' for x in (-34, 34)))
    return f'<g transform="translate({cx} {cy}) scale({s})">{arms}{body}</g>'


A["A-PHUN-NUOC"] = svg(BV,
    g("octo", octo_icon(300, 250, 1.15)),
    g("jet", "".join(f'<path d="M{x} 470 L{x + (x - 300) * 0.4:.0f} 690" stroke="{W}" stroke-width="10" stroke-dasharray="26 22" stroke-opacity="0.85"{RC}/>' for x in (250, 300, 350))),
    g("press", arrow(80, 200, 165, 200, Y, 14, 28) + arrow(520, 200, 435, 200, Y, 14, 28) + arrow(95, 90, 175, 120, Y, 12, 24) + arrow(505, 90, 425, 120, Y, 12, 24)))

# ---------- nhịp tim ngừng rồi đập lại ----------
def beat(x0, y):
    return f"L{x0 + 20} {y} L{x0 + 34} {y - 90} L{x0 + 50} {y + 60} L{x0 + 64} {y} L{x0 + 90} {y}"


ECG = "M30 400 " + beat(30, 400) + beat(120, 400) + " L420 400 " + beat(420, 400) + " L570 400"
A["A-NHIP-TIM"] = svg(BV,
    f'<path d="M210 250 L420 250 L420 560 L210 560Z" fill="{W}" fill-opacity="0.08"/>',
    f'<path d="{ECG}" stroke="{W}" stroke-width="10" fill="none"{RC}/>',
    g("heart", heart(300, 150, 2.4, Y)),
    g("dot", flow(ECG)))

# ---------- máu xanh nhờ đồng ----------
DROP = "M300 90 C300 90 470 300 470 420 C470 530 395 600 300 600 C205 600 130 530 130 420 C130 300 300 90 300 90Z"
A["A-GIOT-DONG"] = svg(BV,
    g("drop", f'<path d="{DROP}" fill="{N}" stroke="{W}" stroke-width="10" stroke-linejoin="round"/>'
              f'<path d="M210 380 C210 330 240 280 260 250" stroke="{W}" stroke-opacity="0.6" stroke-width="16" fill="none"{RC}/>'),
    g("bub", "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="5"/>' for x, y, r in ((520, 170, 16), (90, 230, 12), (540, 560, 12), (70, 520, 18)))))

# ---------- hồng cầu chứa sắt ----------
def rbc(cx, cy, s):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><ellipse cx="0" cy="0" rx="150" ry="120" fill="{O}"/>'
            f'<ellipse cx="0" cy="0" rx="80" ry="62" fill="{D}" fill-opacity="0.3"/></g>')


A["A-HONG-CAU"] = svg(BV, g("cell", rbc(300, 360, 1.25)),
    g("o2", "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{W}"/><circle cx="{x + 30}" cy="{y}" r="22" fill="{W}"/>' for x, y in ((90, 150), (470, 170), (80, 560), (460, 570)))))

# ---------- hai ống nghiệm ----------
def tube(cx, top, liquid, op):
    return (f'<path d="M{cx - 60} {top} L{cx - 60} {top + 380} Q{cx - 60} {top + 450} {cx} {top + 450} Q{cx + 60} {top + 450} {cx + 60} {top + 380} L{cx + 60} {top}" '
            f'fill="{W}" fill-opacity="0.1" stroke="{W}" stroke-width="10"{RC}/>'
            f'<path d="M{cx - 52} {top + 120} L{cx - 52} {top + 380} Q{cx - 52} {top + 442} {cx} {top + 442} Q{cx + 52} {top + 442} {cx + 52} {top + 380} L{cx + 52} {top + 120}Z" fill="{liquid}" fill-opacity="{op}"/>'
            f'<path d="M{cx - 80} {top} L{cx + 80} {top}" stroke="{W}" stroke-width="12"{RC}/>')


A["A-ONG-NGHIEM"] = svg(BV,
    g("tubes", tube(170, 110, N, 1) + tube(430, 110, W, 0.12)
               + f'<rect x="60" y="600" width="480" height="30" rx="12" fill="{Y}"/>'),
    f'<clipPath id="liq"><path d="M118 230 L118 490 Q118 552 170 552 Q222 552 222 490 L222 230Z"/></clipPath>',
    f'<g clip-path="url(#liq)">' + g("bub", "".join(f'<circle cx="{145 + (k * 37) % 50}" cy="{230 + (k * 53) % 700}" r="{6 + k % 3 * 2}" fill="{W}"/>' for k in range(16))) + '</g>')

# ---------- nhiệt kế lạnh (lớp phủ trên A-BIEN-SAU) ----------
A["A-NHIET-KE"] = svg(VB, g("thermo",
    f'<rect x="420" y="170" width="44" height="190" rx="22" fill="{W}"/><circle cx="442" cy="380" r="38" fill="{W}"/>'
    f'<rect x="432" y="300" width="20" height="80" rx="10" fill="{N}"/><circle cx="442" cy="380" r="26" fill="{N}"/>'
    + "".join(f'<path d="M470 {y} L486 {y}" stroke="{W}" stroke-width="6"{RC}/>' for y in (200, 240, 280, 320))))

# ---------- kết ----------
def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-BA-TIM": ["glow", "hearts"], "A-TIM-HOI": ["small", "big"], "A-HAI-TIM": ["gills", "hearts", "vein", "art"],
          "A-TIM-LON": ["heart", "blood"], "A-SO-SANH-TIM": ["human", "h1", "h2", "h3"], "A-PHUN-NUOC": ["octo", "jet", "press"],
          "A-NHIP-TIM": ["heart", "dot"], "A-GIOT-DONG": ["drop", "bub"], "A-HONG-CAU": ["cell", "o2"],
          "A-ONG-NGHIEM": ["tubes", "bub"], "A-NHIET-KE": ["thermo"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-BA-TIM": [BOB("hearts", 12, 0, 0.8), TW("glow", 0.2, 0.8)],
    "A-TIM-HOI": [BOB("small", 12, 0, 0.8), TW("big", 0.35, 1.2)],
    "A-HAI-TIM": [BOB("hearts", 12, 0, 0.7), BOB("gills", 0, 6, 1.6), DOT("vein", W, 12, 60, 0.6), DOT("art", N, 14, 50, 0.5)],
    "A-TIM-LON": [BOB("heart", 14, 0, 0.6), DOT("blood", N, 12, 60, 0.5)],
    "A-SO-SANH-TIM": [BOB("human", 12, 0, 1.0), BOB("h1", 10, 0, 0.7), BOB("h2", 12, 0, 0.9), BOB("h3", 10, 0, 0.8)],
    "A-PHUN-NUOC": [BOB("octo", 16, 0, 0.9), {"layer": "jet", "recipe": "dashflow", "speed": 160}, BOB("press", 0, 12, 0.6)],
    "A-NHIP-TIM": [BOB("heart", 12, 0, 1.0), DOT("dot", Y, 18, 2000, 3.0)],
    "A-GIOT-DONG": [BOB("drop", 12, 0, 1.6), TW("bub", 0.2, 1.0)],
    "A-HONG-CAU": [BOB("cell", 12, 0, 1.6), BOB("o2", 0, 10, 1.2)],
    "A-ONG-NGHIEM": [BOB("tubes", 10, 0, 1.8), {"layer": "bub", "recipe": "rise", "dx": 0, "dy": -700, "period_s": 4.0}],
    "A-NHIET-KE": [BOB("thermo", 10, 0, 1.6)],
    "A-BINH-LUAN": [TW("heart", 0.5, 1.0)],
}

A.update(canh.S)
LAYERS.update(canh.LAYERS)
MOTION.update(canh.MOTION)
if __name__ == "__main__":
    import re as _re
    import yaml
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else OUT
    out.mkdir(parents=True, exist_ok=True)
    sbf = Path(__file__).resolve().parents[2] / "02_design" / "storyboard.yaml"
    used = {a["id"] for a in yaml.safe_load(sbf.read_text(encoding="utf-8"))["assets"]} if sbf.is_file() and out == OUT else set(A)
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
    print(f"Đã vẽ {len(A)} hình vào {out}")
