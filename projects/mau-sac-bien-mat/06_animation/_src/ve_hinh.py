#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Nhìn chằm chằm 20 giây, màu sắc sẽ biến mất' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình), sơ đồ cao viewBox 600×700. Cảnh (kind=scene): canh.py.
Lớp phủ hình thử dùng chung toạ độ 540×960 và chấm nhìn canh.FIX.
Chạy: python3 projects/mau-sac-bien-mat/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


# ---------- lớp phủ hình thử ----------
fx, fy = canh.FIX
KR = 92                                  # bán kính kim đếm giây (đủ lớn để khung không bị coi là đứng hình)
_w0, _w1 = pol(fx, fy, KR, -90), pol(fx, fy, KR, -60)
_i0, _i1 = pol(fx, fy, 22, -90), pol(fx, fy, 22, -60)
A["A-KIM-GIAY"] = svg(VB,
    f'<circle cx="{fx}" cy="{fy}" r="{KR}" fill="none" stroke="{W}" stroke-width="5" stroke-opacity="0.55"/>',
    g("hand", f'<path d="M{_i0[0]:.1f} {_i0[1]:.1f} L{_w0[0]:.1f} {_w0[1]:.1f} A{KR} {KR} 0 0 1 {_w1[0]:.1f} {_w1[1]:.1f} L{_i1[0]:.1f} {_i1[1]:.1f} A22 22 0 0 0 {_i0[0]:.1f} {_i0[1]:.1f}Z" fill="{NV}" fill-opacity="0.35"/>'
              f'<path d="M{fx} {fy - 22} L{fx} {fy - KR}" stroke="{NV}" stroke-width="16"{RC}/>'
              f'<path d="M{fx} {fy - 22} L{fx} {fy - KR}" stroke="{W}" stroke-width="7"{RC}/>'))
A["A-MUI-TEN-CHAM"] = svg(VB,
    g("arrow", f'<path d="M{fx + 170} {fy - 150} Q{fx + 120} {fy - 70} {fx + 40} {fy - 30}" stroke="{Y}" stroke-width="14" fill="none"{RC}/>'
               f'<path d="M{fx + 46} {fy - 64} L{fx + 34} {fy - 27} L{fx + 74} {fy - 22}" stroke="{Y}" stroke-width="14" fill="none"{RC}/>'))

# ---------- sách cổ 1804 ----------
def eye(cx, cy, rx, ry, iris_r, pupil=NV, iris=N):
    return (f'<path d="M{cx - rx} {cy} Q{cx} {cy - ry * 1.9:.0f} {cx + rx} {cy} Q{cx} {cy + ry * 1.9:.0f} {cx - rx} {cy}Z" fill="{W}" stroke="{pupil}" stroke-width="8"/>'
            + g("iris", f'<circle cx="{cx}" cy="{cy}" r="{iris_r}" fill="{iris}"/><circle cx="{cx}" cy="{cy}" r="{iris_r * 0.45:.0f}" fill="{pupil}"/>'
                f'<circle cx="{cx + iris_r * 0.35:.0f}" cy="{cy - iris_r * 0.35:.0f}" r="{iris_r * 0.18:.0f}" fill="{W}"/>'))


A["A-SACH-CO"] = svg(BV,
    f'<path d="M40 250 L300 220 L560 250 L560 590 L300 560 L40 590Z" fill="{D}"/>',
    f'<path d="M60 240 Q180 210 296 236 L296 548 Q180 524 60 552Z" fill="{W}"/><path d="M304 236 Q420 210 540 240 L540 552 Q420 524 304 548Z" fill="{W}"/>',
    eye(178, 380, 90, 44, 30, pupil=D),
    "".join(f'<path d="M340 {300 + k * 38} L{500 - (k % 2) * 40} {300 + k * 38}" stroke="{N}" stroke-width="8" stroke-opacity="0.5"{RC}/>' for k in range(6)),
    g("spark", star4(80, 170, 22, Y) + star4(520, 150, 18, Y) + star4(300, 120, 26, Y)))

# ---------- tế bào thần kinh thích thay đổi ----------
CELL = (250, 380)
AXON = "M290 380 Q380 360 430 400 T560 400"
def neuron(cx, cy, col=Y):
    den = "".join(f'<path d="M{cx} {cy} L{pol(cx, cy, 90, a)[0]:.0f} {pol(cx, cy, 90, a)[1]:.0f}" stroke="{col}" stroke-width="12"{RC}/>'
                  f'<path d="M{pol(cx, cy, 70, a)[0]:.0f} {pol(cx, cy, 70, a)[1]:.0f} L{pol(cx, cy, 110, a + 18)[0]:.0f} {pol(cx, cy, 110, a + 18)[1]:.0f}" stroke="{col}" stroke-width="8"{RC}/>'
                  for a in (120, 170, 220, 270))
    return den + f'<circle cx="{cx}" cy="{cy}" r="46" fill="{col}"/><circle cx="{cx}" cy="{cy}" r="18" fill="{O}"/>'


A["A-TE-BAO"] = svg(BV,
    f'<path d="{AXON}" stroke="{Y}" stroke-width="14" fill="none"{RC}/>', neuron(*CELL),
    g("zap", f'<path d="M90 180 L60 250 L95 250 L70 320" stroke="{W}" stroke-width="12" fill="none"{RC}/><circle cx="250" cy="380" r="70" fill="none" stroke="{W}" stroke-width="6"/>'),
    g("pulse", flow(AXON)))

# ---------- tế bào thôi báo lên não ----------
WIRE = "M190 500 Q190 360 310 320 T470 180"
A["A-TIN-HIEU"] = svg(BV,
    f'<path d="{WIRE}" stroke="{W}" stroke-width="10" stroke-opacity="0.45" fill="none" stroke-dasharray="4 14"{RC}/>',
    f'<g transform="translate(-80 150) scale(1)">{neuron(250, 380)}</g>',
    g("brain", f'<path d="M420 170 Q400 90 470 80 Q520 50 560 100 Q600 140 570 190 Q560 240 500 230 Q440 240 420 170Z" fill="{W}"/>'
               f'<path d="M470 90 Q480 140 450 170 M520 80 Q510 130 540 170 M500 120 Q495 170 510 225" stroke="{N}" stroke-width="6" fill="none"{RC}/>'),
    g("sig", flow(WIRE)))

# ---------- mắt luôn rung nhẹ ----------
TRACE = "M300 525 l42 -24 l-18 54 l60 12 l-84 30 l24 -72 l-60 -18 l48 78 l30 -60 l-66 18 l54 42 l-30 -60 Z"
A["A-MAT-RUNG"] = svg(BV,
    eye(300, 200, 190, 90, 62),
    f'<rect x="150" y="380" width="300" height="290" rx="24" fill="{W}" fill-opacity="0.1" stroke="{W}" stroke-width="5"/>',
    f'<circle cx="300" cy="525" r="12" fill="{Y}"/>',
    f'<path d="{TRACE}" stroke="{Y}" stroke-width="5" fill="none" stroke-opacity="0.8"{RC}/>',
    g("trace", flow(TRACE)))

# ---------- cạnh sắc xê dịch đánh thức tế bào ----------
def edge_panel(y0, h, sharp, gid):
    grad = (f'<defs><linearGradient id="{gid}" x1="0" x2="1"><stop offset="0.2" stop-color="{W}"/><stop offset="0.8" stop-color="{N}"/></linearGradient></defs>'
            f'<rect x="-300" y="{y0}" width="1200" height="{h}" fill="url(#{gid})"/>' if not sharp else
            f'<rect x="-300" y="{y0}" width="600" height="{h}" fill="{W}"/><rect x="300" y="{y0}" width="600" height="{h}" fill="{N}"/>')
    return grad


A["A-CANH-SAC"] = svg(BV,
    f'<rect x="40" y="140" width="520" height="420" rx="24" fill="{W}"/>',
    f'<clipPath id="pc"><rect x="40" y="140" width="520" height="420" rx="24"/></clipPath>',
    f'<g clip-path="url(#pc)">' + g("edge", edge_panel(140, 420, True, "")) + "</g>",
    g("flash", f'<circle cx="300" cy="350" r="70" fill="{Y}" fill-opacity="0.55"/>'),
    f'<circle cx="300" cy="350" r="34" fill="none" stroke="{O}" stroke-width="10"/>')
A["A-SAC-MO"] = svg(BV,
    f'<clipPath id="p1"><rect x="40" y="60" width="520" height="260" rx="24"/></clipPath><clipPath id="p2"><rect x="40" y="380" width="520" height="260" rx="24"/></clipPath>',
    f'<g clip-path="url(#p1)">' + g("edge1", edge_panel(60, 260, True, "")) + "</g>",
    f'<g clip-path="url(#p2)">' + g("edge2", edge_panel(380, 260, False, "mo")) + "</g>",
    g("flash1", f'<circle cx="300" cy="190" r="62" fill="{Y}" fill-opacity="0.6"/>'),
    g("flash2", f'<circle cx="300" cy="510" r="62" fill="{Y}" fill-opacity="0.6"/>'),
    f'<circle cx="300" cy="190" r="30" fill="none" stroke="{O}" stroke-width="9"/><circle cx="300" cy="510" r="30" fill="none" stroke="{O}" stroke-width="9"/>')

# ---------- não lấp bằng màu xung quanh ----------
A["A-TAN-NEN"] = svg(BV,
    f'<defs><radialGradient id="mm"><stop offset="0" stop-color="{O}"/><stop offset="0.5" stop-color="{O}" stop-opacity="0.7"/><stop offset="1" stop-color="{O}" stop-opacity="0"/></radialGradient></defs>',
    f'<rect x="40" y="80" width="520" height="540" rx="28" fill="{W}" fill-opacity="0.3"/>',
    g("blob", f'<circle cx="300" cy="350" r="190" fill="url(#mm)"/>'),
    g("fill", "".join(f'<path d="M{pol(300, 350, 250, a)[0]:.0f} {pol(300, 350, 250, a)[1]:.0f} L{pol(300, 350, 175, a)[0]:.0f} {pol(300, 350, 175, a)[1]:.0f}" stroke="{W}" stroke-width="12"{RC}/>'
                      f'<path d="M{pol(300, 350, 194, a - 10)[0]:.0f} {pol(300, 350, 194, a - 10)[1]:.0f} L{pol(300, 350, 175, a)[0]:.0f} {pol(300, 350, 175, a)[1]:.0f} L{pol(300, 350, 194, a + 10)[0]:.0f} {pol(300, 350, 194, a + 10)[1]:.0f}" stroke="{W}" stroke-width="12" fill="none"{RC}/>'
                      for a in range(0, 360, 60))),
    f'<circle cx="300" cy="350" r="12" fill="{Y}"/>')

# ---------- giữ hình đứng yên trên mắt ----------
A["A-THAU-KINH"] = svg(BV, g("eye",
    f'<circle cx="330" cy="360" r="180" fill="{W}"/>',
    f'<path d="M160 280 Q120 360 160 440" stroke="{N}" stroke-width="40" fill="none"{RC}/>',
    f'<path d="M140 250 Q90 360 140 470" stroke="{Y}" stroke-width="10" fill="none"{RC}/>',
    f'<rect x="40" y="335" width="80" height="50" rx="10" fill="{O}"/><path d="M120 360 L140 360" stroke="{O}" stroke-width="10"/>',
    f'<path d="M150 360 L500 300 M150 360 L500 420" stroke="{Y}" stroke-width="4" stroke-dasharray="10 10"/>',
    g("pic", f'<rect x="470" y="300" width="36" height="120" rx="8" fill="{O}"/>')))

A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-KIM-GIAY": ["hand"], "A-MUI-TEN-CHAM": ["arrow"], "A-SACH-CO": ["iris", "spark"], "A-TE-BAO": ["zap", "pulse"], "A-TIN-HIEU": ["brain", "sig"],
          "A-MAT-RUNG": ["iris", "trace"], "A-CANH-SAC": ["edge", "flash"], "A-SAC-MO": ["edge1", "edge2", "flash1", "flash2"], "A-TAN-NEN": ["blob", "fill"],
          "A-THAU-KINH": ["eye", "pic"], "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-KIM-GIAY": [{"layer": "hand", "recipe": "rotate", "center": [fx, fy], "period_s": 2.5}],
    "A-MUI-TEN-CHAM": [BOB("arrow", 12, 12, 0.9)],
    "A-SACH-CO": [BOB("iris", 0, 14, 1.6), TW("spark", 0.1, 0.7)],
    "A-TE-BAO": [TW("zap", 0.0, 0.9), DOT("pulse", W, 12, 70, 0.5)],
    "A-TIN-HIEU": [TW("brain", 0.35, 2.4), DOT("sig", Y, 12, 140, 1.6)],
    "A-MAT-RUNG": [BOB("iris", 4, 5, 0.35), DOT("trace", W, 10, 400, 3.0)],
    "A-CANH-SAC": [BOB("edge", 0, 26, 1.2), TW("flash", 0.0, 0.6)],
    "A-SAC-MO": [BOB("edge1", 0, 26, 1.2), BOB("edge2", 0, 26, 1.2), TW("flash1", 0.0, 0.6), TW("flash2", 0.0, 0.6, 0.18)],
    "A-TAN-NEN": [TW("blob", 0.05, 3.0), TW("fill", 0.25, 1.0)],
    "A-THAU-KINH": [BOB("eye", 10, 14, 0.5), TW("pic", 0.0, 3.0)],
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
