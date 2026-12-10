#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Có loài ếch đóng băng cả mùa đông rồi sống lại' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình). Cảnh (kind=scene): canh.py.
Chạy: python3 projects/ech-dong-bang/06_animation/_src/ve_hinh.py [thư_mục_ra]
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
svg, g, flow = canh.svg, canh.g, canh.flow
BV = "0 0 600 700"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
A = {}


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a = (x2 + head * math.cos(math.radians(ang + 150)), y2 + head * math.sin(math.radians(ang + 150)))
    b = (x2 + head * math.cos(math.radians(ang - 150)), y2 + head * math.sin(math.radians(ang - 150)))
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'


def brain(cx, cy, s, fill=W, fold=N):
    """Bộ não nhìn nghiêng (cùng hình của kênh, chép từ dap-xe-che-do-hoc)."""
    return (f'<g transform="translate({cx} {cy}) scale({s})">'
            f'<path d="M-150 60 Q-190 -20 -130 -70 Q-110 -140 -30 -130 Q30 -170 80 -120 Q160 -110 150 -30 Q180 40 110 80 Q60 130 -20 110 Q-100 130 -150 60Z" fill="{fill}"/>'
            f'<path d="M-100 -30 Q-60 -50 -30 -20 Q0 10 40 -20 M-110 40 Q-60 20 -20 50 Q30 80 80 40 M-10 -110 Q-20 -70 10 -60 M90 -80 Q70 -40 110 -20" stroke="{fold}" stroke-width="10" fill="none"{RC}/></g>')


def bubble_shape(x, y, w, h, fill=W):
    return (f'<path d="M{x + 20} {y} L{x + w - 20} {y} Q{x + w} {y} {x + w} {y + 20} L{x + w} {y + h - 20} Q{x + w} {y + h} {x + w - 20} {y + h} '
            f'L{x + 70} {y + h} L{x + 36} {y + h + 34} L{x + 44} {y + h} L{x + 20} {y + h} Q{x} {y + h} {x} {y + h - 20} L{x} {y + 20} Q{x} {y} {x + 20} {y}Z" fill="{fill}"/>')



def heart(cx, cy, s, col):
    return f'<path transform="translate({cx} {cy}) scale({s})" d="M0 -20 C-10 -44 -50 -40 -50 -8 C-50 20 -20 40 0 58 C20 40 50 20 50 -8 C50 -40 10 -44 0 -20Z" fill="{col}"/>'


def brain_s(cx, cy, s, col, fold):
    return (f'<g transform="translate({cx} {cy}) scale({s})"><path d="M-60 20 Q-76 -10 -50 -30 Q-40 -58 -10 -52 Q14 -66 34 -46 Q66 -42 60 -10 Q72 18 44 32 Q20 52 -10 44 Q-40 52 -60 20Z" fill="{col}"/>'
            f'<path d="M-40 -10 Q-20 -20 -8 -6 Q4 6 20 -8 M-44 16 Q-20 8 -6 20 Q14 32 34 16" stroke="{fold}" stroke-width="5" fill="none"{RC}/></g>')


def frog_sil(x, y, s, col):
    """Bóng ếch ngồi nghiêng (một màu) cho sơ đồ."""
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 82 C-152 44 -142 -8 -102 -34 C-82 -48 -60 -48 -40 -46 C0 -50 50 -64 92 -72 '
            f'C132 -78 170 -62 184 -38 C188 -28 182 -20 172 -14 C150 0 130 10 112 22 C100 36 88 50 72 60 C54 72 36 86 18 96 L-20 98 C-80 100 -120 96 -130 82Z" fill="{col}"/>'
            f'<path d="M64 40 C58 60 66 80 84 98 L98 96 C86 78 80 60 80 40Z" fill="{col}"/><path d="M-118 96 L60 100 L80 92 L84 104 L-118 106Z" fill="{col}"/>'
            f'<circle cx="116" cy="-66" r="18" fill="{col}"/></g>')


ecg_slow = "M40 420 L160 420 L176 380 L192 460 L208 420 L380 420 L396 380 L412 460 L428 420 L560 420"
A["A-TIM-CHAM"] = svg(BV,
    g("heart", heart(300, 220, 2.2, O)),
    g("ecg", f'<path d="{ecg_slow}" stroke="{W}" stroke-width="10" fill="none"{RC}/>'),
    g("dot", f'<circle cx="208" cy="420" r="20" fill="{Y}"/>'))
cells = ""
for i in range(3):
    for j in range(3):
        cx, cy = 140 + j * 160, 160 + i * 170
        cells += f'<circle cx="{cx}" cy="{cy}" r="62" fill="{W}"/>' + "".join(f'<circle cx="{cx + dx}" cy="{cy + dy}" r="9" fill="{Y}"/>' for dx, dy in ((-22, -18), (18, -24), (0, 6), (-26, 24), (24, 22)))
ice = "".join(f'<path d="M{x} {y} l{14 * math.cos(a):.1f} {14 * math.sin(a):.1f}" stroke="{N}" stroke-width="5"{RC}/>' for x, y in ((220, 245), (380, 245), (220, 415), (380, 415), (220, 160), (380, 160), (220, 500), (380, 500), (140, 245), (460, 245), (140, 415), (460, 415), (300, 245), (300, 415)) for a in [k * math.pi / 3 for k in range(6)])
A["A-TE-BAO"] = svg(BV, g("cells", cells), g("ice", ice))
A["A-TIM-NAO"] = svg(BV,
    g("organs", heart(190, 330, 1.6, W) + brain_s(420, 320, 1.4, W, NV)),
    g("flat", f'<path d="M60 560 L540 560" stroke="{N}" stroke-width="10"{RC}/>'))
A["A-60"] = svg(BV,
    f'<defs><clipPath id="ice60"><rect x="0" y="0" width="600" height="420"/></clipPath></defs>',
    g("frog", frog_sil(280, 380, 1.45, Y)),
    g("ice", f'<g clip-path="url(#ice60)" opacity="0.92">{frog_sil(280, 380, 1.45, W)}</g>'),
    g("line", f'<path d="M30 420 L570 420" stroke="{N}" stroke-width="8" stroke-dasharray="14 12"{RC}/>'))
A["A-BA-BUOC"] = svg(BV,
    g("steps", heart(300, 110, 1.0, O) + brain_s(300, 330, 1.0, W, NV)
      + frog_sil(290, 560, 0.62, Y)),
    g("arrows", arrow(300, 180, 300, 260, W, 12, 24) + arrow(300, 390, 300, 480, W, 12, 24)))
A["A-TIM-HOI"] = svg(BV,
    g("heart", heart(300, 330, 3.0, O)),
    g("q", f'<path d="M260 270 C260 220 340 220 340 270 C340 310 300 310 300 350" stroke="{W}" stroke-width="22" fill="none"{RC}/><circle cx="300" cy="410" r="13" fill="{W}"/>'))
A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble_shape(40, 20, 320, 150)),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-TIM-CHAM": ["heart", "ecg", "dot"], "A-TE-BAO": ["cells", "ice"], "A-TIM-NAO": ["organs", "flat"], "A-60": ["frog", "ice", "line"],
          "A-BA-BUOC": ["steps", "arrows"], "A-TIM-HOI": ["heart", "q"], "A-BINH-LUAN": ["bubble", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-TIM-CHAM": [{"layer": "heart", "recipe": "pulse_opacity", "lo": 0.45, "hi": 1.0, "period_s": 1.8}, BOB("heart", 26, 0, 1.8), TW("ecg", 0.3, 1.8), {"layer": "dot", "recipe": "along", "paths": [ecg_slow], "count": 1, "period_s": 3.0}],
    "A-TE-BAO": [TW("ice", 0.3, 0.8), BOB("cells", 8, 0, 2.0)],
    "A-TIM-NAO": [{"layer": "organs", "recipe": "pulse_opacity", "lo": 0.5, "hi": 0.8, "period_s": 2.4}, BOB("organs", 6, 0, 2.4)],
    "A-60": [TW("ice", 0.75, 1.4), BOB("line", 10, 0, 1.6)],
    "A-BA-BUOC": [TW("arrows", 0.2, 0.7), BOB("steps", 12, 0, 1.6)],
    "A-TIM-HOI": [{"layer": "heart", "recipe": "pulse_opacity", "lo": 0.6, "hi": 1.0, "period_s": 1.0}, BOB("q", 14, 0, 1.6)],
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
    for k in list(A):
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
