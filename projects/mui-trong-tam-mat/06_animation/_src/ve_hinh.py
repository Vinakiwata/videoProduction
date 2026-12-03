#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Mũi bạn luôn trong tầm mắt, nhưng bạn không thấy nó' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình), sơ đồ cao viewBox 600×700. Cảnh (kind=scene): canh.py.
Lớp phủ góc nhìn dùng chung toạ độ 540×960 của canh.py; lớp phủ hai mắt dùng chung viewBox 600×700 của A-HAI-MAT.
Chạy: python3 projects/mui-trong-tam-mat/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


def bubble(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')


# ---------- vòng khoanh chỗ mũi trong góc nhìn hai mắt ----------
A["A-VONG-MUI"] = svg(VB, g("ring", f'<ellipse cx="243" cy="660" rx="140" ry="110" fill="none" stroke="{Y}" stroke-width="9" stroke-dasharray="24 16"{RC}/>'
                                    f'<text x="243" y="690" font-family="{FONT}" font-size="96" font-weight="800" text-anchor="middle" fill="{Y}">?</text>'))


def eye_top(cx, cy, r=44):
    """Mắt nhìn từ trên xuống, nhìn về phía trên."""
    return f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}"/><circle cx="{cx}" cy="{cy - r * 0.45:.0f}" r="{r * 0.45:.0f}" fill="{N}"/><circle cx="{cx}" cy="{cy - r * 0.55:.0f}" r="{r * 0.2:.0f}" fill="{NV}"/>'


# ---------- tầm nhìn một mắt ----------
EC = (300, 560)
def sector(c, r, a0, a1, **kw):
    x0, y0 = pol(*c, r, a0); x1, y1 = pol(*c, r, a1)
    big = 1 if (a1 - a0) % 360 > 180 else 0
    attrs = " ".join(f'{k.replace("_", "-")}="{v}"' for k, v in kw.items())
    return f'<path d="M{c[0]} {c[1]} L{x0:.1f} {y0:.1f} A{r} {r} 0 {big} 1 {x1:.1f} {y1:.1f}Z" {attrs}/>'


A["A-TAM-NHIN"] = svg(BV,
    sector(EC, 360, -175, -5, fill=W, fill_opacity="0.16", stroke=W, stroke_width="4"),
    g("block", sector(EC, 360, -175, -153, fill=O, fill_opacity="0.85")),
    f'<path d="M250 600 L222 566 L248 520 Z" fill="{Y}"/>',
    eye_top(*EC))

# ---------- hai mắt nhìn từ trên ----------
LE, RE, TIP, NL, NR = (210, 540), (390, 540), (300, 400), (280, 560), (320, 560)
NOSE = f'<path d="M{NL[0]} {NL[1]} L{TIP[0]} {TIP[1]} L{NR[0]} {NR[1]}Z" fill="{Y}"/>'


def ray(c, through, length=420):
    dx, dy = through[0] - c[0], through[1] - c[1]
    n = math.hypot(dx, dy)
    return c[0] + dx / n * length, c[1] + dy / n * length


def shadow(eye, near):
    a, b = ray(eye, TIP), ray(eye, near)
    return f'<path d="M{TIP[0]} {TIP[1]} L{a[0]:.0f} {a[1]:.0f} L{b[0]:.0f} {b[1]:.0f} L{near[0]} {near[1]}Z"'


A["A-HAI-MAT"] = svg(BV,
    g("fans", sector(LE, 420, -165, -15, fill=W, fill_opacity="0.12") + sector(RE, 420, -165, -15, fill=W, fill_opacity="0.12")),
    NOSE, eye_top(*LE), eye_top(*RE))
A["A-VUNG-CHE"] = svg(BV,
    g("cheR", shadow(RE, (286, 500)) + f' fill="{O}" fill-opacity="0.6"/>'),
    g("cheL", shadow(LE, (314, 500)) + f' fill="{W}" fill-opacity="0.45"/>'),
    NOSE)

# ---------- ghép hai hình ----------
def frame(x, y, w, h, nose_side, op=1.0, gid="g"):
    clip = f'<clipPath id="{gid}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14"/></clipPath>'
    house = (f'<path d="M{x + w * 0.5 - 40:.0f} {y + h * 0.62:.0f} L{x + w * 0.5:.0f} {y + h * 0.36:.0f} L{x + w * 0.5 + 40:.0f} {y + h * 0.62:.0f}Z" fill="{W}"/>'
             f'<rect x="{x + w * 0.5 - 28:.0f}" y="{y + h * 0.62:.0f}" width="56" height="{h * 0.22:.0f}" fill="{W}"/>')
    noses = ""
    for side in (["L", "R"] if nose_side == "both" else [nose_side]):
        cx = x + 10 if side == "L" else x + w - 10
        noses += f'<ellipse cx="{cx}" cy="{y + h}" rx="{w * 0.28:.0f}" ry="{h * 0.7:.0f}" fill="{O}" fill-opacity="{op}"/>'
    return clip + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{N}"/>' + f'<g clip-path="url(#{gid})">{house}{noses}</g>' + f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="none" stroke="{W}" stroke-width="5"/>'


A["A-GHEP"] = svg(BV,
    g("left", frame(40, 70, 240, 190, "R", 0.9, "fl")), g("right", frame(320, 70, 240, 190, "L", 0.9, "fr")),
    f'<path d="M160 290 Q300 340 300 380 M440 290 Q300 340 300 380 M276 360 L300 390 L324 360" stroke="{Y}" stroke-width="10" fill="none"{RC}/>',
    frame(120, 410, 360, 260, "none", 0, "fm"),
    g("merge", f'<g clip-path="url(#fm)"><ellipse cx="130" cy="670" rx="100" ry="180" fill="{O}" fill-opacity="0.22"/><ellipse cx="470" cy="670" rx="100" ry="180" fill="{O}" fill-opacity="0.22"/></g>'))

# ---------- mặt nghiêng: mũi quá gần ----------
A["A-MAT-NGHIENG"] = svg(BV,
    f'<path d="M140 120 Q60 140 60 330 Q60 560 200 620 L250 620 Q260 560 270 520 Q300 510 300 480 Q300 450 330 440 L360 420 Q372 405 352 392 L300 300 Q300 200 260 150 Q210 110 140 120Z" fill="{W}"/>',
    eye_top(0, 0, 0)[:0] + f'<path d="M262 300 Q280 290 296 300" stroke="{NV}" stroke-width="8" fill="none"{RC}/><circle cx="286" cy="306" r="9" fill="{NV}"/>',
    g("blur", f'<circle cx="345" cy="395" r="44" fill="none" stroke="{O}" stroke-width="8" stroke-dasharray="10 10"/>'),
    g("line", f'<path d="M500 120 L500 640" stroke="{Y}" stroke-width="8" stroke-dasharray="18 14"{RC}/>'),
    f'<path d="M300 306 L480 306 M456 290 L482 306 L456 322" stroke="{Y}" stroke-width="7" fill="none"{RC}/>')

# ---------- não đoán trước ----------
BRAIN = (f'<path d="M190 420 Q160 330 230 300 Q250 240 320 250 Q390 230 420 290 Q480 310 460 380 Q480 450 410 460 Q380 500 310 480 Q240 500 220 460 Q170 460 190 420Z" fill="{W}"/>'
         f'<path d="M250 310 Q270 360 240 420 M320 260 Q300 330 330 400 Q350 440 320 470 M400 300 Q380 350 420 400" stroke="{N}" stroke-width="7" fill="none"{RC}/>')
A["A-NAO-DOAN"] = svg(BV, BRAIN,
    f'<circle cx="470" cy="220" r="12" fill="{W}"/><circle cx="495" cy="185" r="18" fill="{W}"/>'
    + f'<rect x="420" y="70" width="150" height="100" rx="40" fill="{W}"/><path d="M455 125 L478 145 L530 95" stroke="{Y}" stroke-width="12" fill="none"{RC}/>',
    g("ball", f'<circle cx="160" cy="160" r="38" fill="{O}"/>'),
    g("bang", f'<text x="140" y="290" font-family="{FONT}" font-size="110" font-weight="800" fill="{Y}">!</text>'))

# ---------- mặt cắt mắt: mạch máu trước lớp bắt sáng ----------
RAYS = "M150 300 Q350 310 490 340"
A["A-MAT-CAT"] = svg(BV,
    f'<circle cx="320" cy="350" r="230" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="10"/>',
    f'<ellipse cx="130" cy="350" rx="30" ry="80" fill="{N}"/>',
    f'<path d="M470 170 A230 230 0 0 1 470 530" stroke="{Y}" stroke-width="26" fill="none"{RC}/>',
    g("vessels", f'<path d="M440 180 Q470 260 450 330 Q430 410 455 520 M452 260 Q480 300 470 350" stroke="{O}" stroke-width="10" fill="none"{RC}/>'),
    g("light", flow(RAYS)))

# ---------- hai vòng khoanh hai góc dưới ----------
A["A-HAI-GOC"] = svg(VB, g("rings", f'<ellipse cx="80" cy="700" rx="95" ry="130" fill="none" stroke="{Y}" stroke-width="9" stroke-dasharray="22 14"{RC}/>'
                                    f'<ellipse cx="420" cy="700" rx="95" ry="130" fill="none" stroke="{Y}" stroke-width="9" stroke-dasharray="22 14"{RC}/>'))

# ---------- ba lý do ----------
def box(x, y, num, hi=False):
    return (f'<rect x="{x}" y="{y}" width="150" height="150" rx="24" fill="{Y if hi else W}" fill-opacity="{1 if hi else 0.9}"/>'
            f'<text x="{x + 75}" y="{y + 108}" font-family="{FONT}" font-size="96" font-weight="800" text-anchor="middle" fill="{NV}">{num}</text>')


A["A-BA-LY-DO"] = svg(BV, box(40, 120, "1"), box(225, 120, "2"), box(410, 120, "3", True),
    g("q", f'<text x="485" y="470" font-family="{FONT}" font-size="200" font-weight="800" text-anchor="middle" fill="{O}">?</text>'),
    g("spark", star4(560, 110, 22, W) + star4(400, 100, 16, W) + star4(580, 300, 14, W)))

# ---------- bóng mạch máu khi khám mắt ----------
def vessel(x, y, ang, n, ln, w):
    if n == 0 or ln < 18:
        return ""
    x2, y2 = pol(x, y, ln, ang)
    out = f'<path d="M{x:.0f} {y:.0f} L{x2:.0f} {y2:.0f}" stroke="{NV}" stroke-width="{w:.1f}"{RC}/>'
    return out + vessel(x2, y2, ang - 28, n - 1, ln * 0.72, w * 0.7) + vessel(x2, y2, ang + 24, n - 1, ln * 0.7, w * 0.7)


A["A-MACH-BONG"] = svg(BV,
    f'<circle cx="300" cy="370" r="250" fill="{Y}" fill-opacity="0.85"/>',
    g("tree", vessel(380, 370, 200, 5, 110, 12) + vessel(380, 370, 150, 5, 100, 11) + vessel(380, 370, 250, 4, 90, 10)),
    g("lamp", f'<path d="M560 80 L470 200" stroke="{W}" stroke-width="10"{RC}/><circle cx="560" cy="80" r="26" fill="{W}"/>'
              f'<path d="M470 200 L250 330 M470 200 L330 470" stroke="{W}" stroke-width="5" stroke-opacity="0.6" stroke-dasharray="14 12"/>'))

A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-HAI-GOC": ["rings"], "A-BA-LY-DO": ["q", "spark"], "A-MACH-BONG": ["tree", "lamp"], "A-VONG-MUI": ["ring"], "A-TAM-NHIN": ["block"], "A-HAI-MAT": ["fans"], "A-VUNG-CHE": ["cheR", "cheL"], "A-GHEP": ["left", "right", "merge"],
          "A-MAT-NGHIENG": ["blur", "line"], "A-NAO-DOAN": ["ball", "bang"], "A-MAT-CAT": ["vessels", "light"],
          "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-HAI-GOC": [TW("rings", 0.2, 0.9)], "A-BA-LY-DO": [TW("q", 0.2, 0.7), TW("spark", 0.0, 0.6)],
    "A-MACH-BONG": [TW("tree", 0.05, 2.0), BOB("lamp", 10, 14, 1.4)],
    "A-VONG-MUI": [TW("ring", 0.2, 0.9)],
    "A-TAM-NHIN": [TW("block", 0.35, 0.9)],
    "A-HAI-MAT": [TW("fans", 0.5, 1.6)],
    "A-VUNG-CHE": [TW("cheR", 0.2, 1.6), TW("cheL", 0.2, 2.0)],
    "A-GHEP": [BOB("left", 0, 12, 1.2), BOB("right", 0, 12, 1.2), TW("merge", 0.0, 1.6)],
    "A-MAT-NGHIENG": [TW("blur", 0.2, 0.8), TW("line", 0.4, 1.2)],
    "A-NAO-DOAN": [BOB("ball", 40, 60, 1.4), TW("bang", 0.0, 0.7)],
    "A-MAT-CAT": [TW("vessels", 0.1, 2.0), DOT("light", Y, 10, 60, 0.6)],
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
