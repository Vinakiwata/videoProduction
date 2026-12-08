#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Cửa sổ máy bay có một lỗ thủng, và nó giúp bạn an toàn' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình), sơ đồ cao viewBox 600×700. Cảnh (kind=scene): canh.py.
Lớp phủ cửa sổ dùng chung toạ độ 540×960 của canh.py; các lớp phủ mặt cắt ba lớp dùng chung viewBox 600×700 của A-BA-LOP.
Chạy: python3 projects/lo-cua-so-may-bay/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


def arrow(x1, y1, x2, y2, col, w=12, head=22):
    ang = math.degrees(math.atan2(y2 - y1, x2 - x1))
    a, b = pol(x2, y2, head, ang + 150), pol(x2, y2, head, ang - 150)
    return f'<path d="M{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f} M{a[0]:.0f} {a[1]:.0f} L{x2:.0f} {y2:.0f} L{b[0]:.0f} {b[1]:.0f}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/>'


# ---------- vòng khoanh lỗ trên cửa sổ cận ----------
HX, HY = canh.HOLE_GAN
A["A-VONG-LO"] = svg(VB, g("ring", f'<circle cx="{HX}" cy="{HY:.0f}" r="34" fill="none" stroke="{Y}" stroke-width="7" stroke-dasharray="14 10"{RC}/>'
                                    + arrow(HX + 120, HY - 110, HX + 40, HY - 30, Y, 9, 18)))

# ---------- mặt cắt thân máy bay: trong đẩy ra mạnh hơn ngoài đẩy vào ----------
FC, FR = (300, 350), 200
A["A-THAN-MAY-BAY"] = svg(BV,
    f'<circle cx="{FC[0]}" cy="{FC[1]}" r="{FR}" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="14"/>',
    f'<rect x="150" y="430" width="300" height="12" rx="6" fill="{W}" fill-opacity="0.5"/>',
    g("out", "".join(arrow(*pol(*FC, 70, a), *pol(*FC, 170, a), O, 16, 26) for a in range(0, 360, 45))),
    g("in", "".join(arrow(*pol(*FC, 280, a), *pol(*FC, 228, a), W, 7, 12) for a in range(22, 360, 45))))

# ---------- tờ A4 và khối nặng ----------
A["A-TO-A4"] = svg(BV,
    f'<rect x="190" y="400" width="220" height="280" rx="6" fill="{W}"/>' + "".join(f'<path d="M220 {450 + k * 34} L{380 - (k % 2) * 40} {450 + k * 34}" stroke="{N}" stroke-opacity="0.35" stroke-width="8"{RC}/>' for k in range(6)),
    g("weight", f'<path d="M200 160 L400 160 L430 330 L170 330Z" fill="{N}"/><rect x="265" y="110" width="70" height="60" rx="20" fill="none" stroke="{N}" stroke-width="16"/>'
                + arrow(300, 340, 300, 390, O, 14, 22) + arrow(220, 340, 220, 390, O, 10, 16) + arrow(380, 340, 380, 390, O, 10, 16)))

# ---------- lặp lại mỗi chuyến ----------
CYC = "M40 600 Q90 600 120 330 L200 330 Q230 600 280 600 Q330 600 360 330 L440 330 Q470 600 520 600 Q550 600 570 450"
A["A-CHU-KY"] = svg(BV,
    f'<path d="{CYC}" stroke="{W}" stroke-width="8" stroke-opacity="0.5" stroke-dasharray="16 14" fill="none"{RC}/>',
    f'<rect x="20" y="610" width="560" height="10" rx="5" fill="{W}" fill-opacity="0.4"/>',
    g("dot", flow(CYC)),
    g("pulse", f'<circle cx="300" cy="170" r="70" fill="{W}" fill-opacity="0.15" stroke="{O}" stroke-width="12"/><path d="M240 205 L360 205" stroke="{W}" stroke-width="8"{RC}/>'
     + "".join(f'<path d="M{x} 203 L{x} 172 Q{x} 166 {x + 6} 166 L{x + 8} 166 L{x + 8} 190 L{x + 22} 190 L{x + 22} 203" fill="{W}"/>' for x in (262, 300))+ "".join(arrow(*pol(300, 170, 80, a), *pol(300, 170, 120, a), O, 8, 12) for a in range(0, 360, 60))))

# ---------- ô cửa vuông nứt từ góc ----------
def crack(x, y, dx, dy):
    pts = [(x, y)]
    for k in range(1, 5):
        pts.append((x + dx * k * 22 + (8 if k % 2 else -8) * (1 if dy > 0 else -1), y + dy * k * 22 + (8 if k % 2 else -8)))
    return "M" + " L".join(f"{a:.0f} {b:.0f}" for a, b in pts)


A["A-CUA-VUONG"] = svg(BV,
    f'<rect x="60" y="80" width="480" height="560" rx="30" fill="{W}" fill-opacity="0.15"/>',
    f'<rect x="180" y="220" width="240" height="280" fill="{N}" stroke="{W}" stroke-width="14"/>',
    g("cracks", "".join(f'<path d="{crack(x, y, dx, dy)}" stroke="{O}" stroke-width="7" fill="none"{RC}/>'
                        for x, y, dx, dy in ((180, 220, -1, -1), (420, 220, 1, -1), (180, 500, -1, 1), (420, 500, 1, 1)))
               + "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="none" stroke="{Y}" stroke-width="6"/>' for x, y in ((180, 220), (420, 220), (180, 500), (420, 500)))))

# ---------- bo tròn + hai cột dự phòng ----------
A["A-BO-TRON"] = svg(BV,
    f'<rect x="200" y="60" width="200" height="260" rx="84" fill="{N}" stroke="{W}" stroke-width="14"/>',
    f'<path d="M350 110 L372 132 L410 90" stroke="{Y}" stroke-width="12" fill="none"{RC}/>',
    f'<rect x="120" y="400" width="360" height="40" rx="10" fill="{W}"/>',
    g("crackp", f'<rect x="170" y="440" width="50" height="200" fill="{W}" fill-opacity="0.5"/><path d="M180 480 L205 520 L185 560 L210 600" stroke="{O}" stroke-width="8" fill="none"{RC}/>'),
    g("hold", f'<rect x="380" y="440" width="50" height="200" fill="{W}"/><rect x="368" y="430" width="74" height="220" rx="12" fill="none" stroke="{Y}" stroke-width="8"/>'))

# ---------- mặt cắt ba lớp kính ----------
IN_X, MID_X, OUT_X = 150, 300, 430          # mép trái của ba lớp
IN_W, MID_W, OUT_W = 16, 28, 44
HOLE_Y = 540
def slab(x, w, op, hole=False):
    if not hole:
        return f'<rect x="{x}" y="120" width="{w}" height="500" rx="{w / 2}" fill="{W}" fill-opacity="{op}"/>'
    return (f'<rect x="{x}" y="120" width="{w}" height="{HOLE_Y - 120 - 8}" rx="{w / 2}" fill="{W}" fill-opacity="{op}"/>'
            f'<rect x="{x}" y="{HOLE_Y + 8}" width="{w}" height="{620 - HOLE_Y - 8}" rx="{w / 2}" fill="{W}" fill-opacity="{op}"/>')


BALOP = (f'<rect x="{OUT_X + OUT_W}" y="80" width="{600 - OUT_X - OUT_W}" height="580" fill="{N}" fill-opacity="0.55"/>'
         + slab(IN_X, IN_W, 0.55) + slab(MID_X, MID_W, 0.85, True) + slab(OUT_X, OUT_W, 1.0))
A["A-BA-LOP"] = svg(BV, BALOP, g("cloud", f'<ellipse cx="540" cy="260" rx="40" ry="18" fill="{W}"/><ellipse cx="560" cy="420" rx="30" ry="14" fill="{W}"/>'))
glow = lambda x, w: f'<rect x="{x - 14}" y="106" width="{w + 28}" height="528" rx="{(w + 28) / 2}" fill="none" stroke="{Y}" stroke-width="9"/>'
A["A-SANG-TRONG"] = svg(BV, g("glow", glow(IN_X, IN_W)))
A["A-SANG-NGOAI"] = svg(BV, g("glow", glow(OUT_X, OUT_W)), g("push", "".join(arrow(OUT_X - 60, y, OUT_X - 8, y, O, 12, 18) for y in (220, 370, 520))))
A["A-SANG-GIUA"] = svg(BV, g("glow", glow(MID_X, MID_W)), g("ring", f'<circle cx="{MID_X + MID_W / 2}" cy="{HOLE_Y}" r="30" fill="none" stroke="{O}" stroke-width="8"/>'))
A["A-DAU-HOI"] = svg(BV, g("q", f'<text x="{MID_X + MID_W / 2}" y="400" font-family="{FONT}" font-size="220" font-weight="800" text-anchor="middle" fill="{O}">?</text>'))

# ---------- khe không khí: lỗ cân bằng áp suất ----------
GAP_X0, GAP_X1 = MID_X + MID_W, OUT_X
FLOW = f"M60 {HOLE_Y} L{MID_X + MID_W / 2} {HOLE_Y} L{(GAP_X0 + GAP_X1) / 2} {HOLE_Y - 40} L{(GAP_X0 + GAP_X1) / 2} 200"
A["A-KHE-KHI"] = svg(BV,
    g("gap", f'<rect x="{GAP_X0 + 6}" y="120" width="{GAP_X1 - GAP_X0 - 12}" height="500" fill="{W}" fill-opacity="0.22"/>'),
    g("air", flow(FLOW)),
    g("equal", "".join(arrow(MID_X - 70, y, MID_X - 10, y, W, 8, 14) + arrow(GAP_X1 - 14, y, MID_X + MID_W + 10, y, W, 8, 14) for y in (230, 380))))
A["A-NUT-VO"] = svg(BV,
    g("crack", f'<path d="M{OUT_X + 6} 180 L{OUT_X + 36} 240 L{OUT_X + 8} 300 L{OUT_X + 38} 360 L{OUT_X + 10} 420" stroke="{O}" stroke-width="9" fill="none"{RC}/>'),
    g("push", "".join(arrow(MID_X - 70, y, MID_X - 8, y, O, 12, 18) for y in (220, 370))),
    g("glow", glow(MID_X, MID_W)))

# ---------- khiên dự phòng ----------
A["A-KHIEN"] = svg(BV,
    g("shield", f'<path d="M300 110 L470 170 Q470 470 300 600 Q130 470 130 170Z" fill="{Y}"/><path d="M300 150 L430 196 Q430 450 300 556 Q170 450 170 196Z" fill="{N}"/>'
                f'<path d="M230 350 L285 405 L380 290" stroke="{W}" stroke-width="22" fill="none"{RC}/>'),
    g("spark", star4(500, 130, 26, W) + star4(110, 520, 20, W) + star4(500, 520, 16, W)))

A["A-BINH-LUAN"] = svg("0 0 400 225", g("bubble", bubble(40, 20, 320, 150)),
    g("dots", *[f'<circle cx="{x}" cy="95" r="16" fill="{NV}"/>' for x in (150, 200, 250)]),
    g("heart", f'<path d="M330 30 C330 14 354 12 356 30 C358 12 382 14 380 32 C378 48 356 58 356 66 C356 58 332 48 330 30Z" fill="{O}"/>'))
A["A-NUT-THEO-DOI"] = svg("0 0 520 180",
    f'<rect x="18" y="26" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="14" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="104" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-VONG-LO": ["ring"], "A-THAN-MAY-BAY": ["out", "in"], "A-TO-A4": ["weight"], "A-CHU-KY": ["dot", "pulse"], "A-CUA-VUONG": ["cracks"],
          "A-BO-TRON": ["crackp", "hold"], "A-BA-LOP": ["cloud"], "A-SANG-TRONG": ["glow"], "A-SANG-NGOAI": ["glow", "push"], "A-SANG-GIUA": ["glow", "ring"],
          "A-DAU-HOI": ["q"], "A-KHE-KHI": ["gap", "air", "equal"], "A-NUT-VO": ["crack", "push", "glow"], "A-KHIEN": ["shield", "spark"],
          "A-BINH-LUAN": ["bubble", "dots", "heart"], "A-NUT-THEO-DOI": ["button", "label"]}
TW = lambda layer, lo=0.3, p=0.8, hi=1: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": hi, "period_s": p}
DOT = lambda layer, color=Y, r=9, sp=40, p=0.6: {"layer": layer, "recipe": "along", "path": "flow", "spacing": sp, "period_s": p, "shape": "dot", "r": r, "fade": 0.2, "opacity": 1, "color": color}
BOB = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
MOTION = {
    "A-VONG-LO": [TW("ring", 0.2, 0.9)],
    "A-THAN-MAY-BAY": [TW("out", 0.3, 0.9), TW("in", 0.2, 1.3)],
    "A-TO-A4": [BOB("weight", 14, 0, 0.9)],
    "A-CHU-KY": [DOT("dot", W, 12, 200, 2.4), TW("pulse", 0.1, 1.2)],
    "A-CUA-VUONG": [TW("cracks", 0.1, 0.8)],
    "A-BO-TRON": [TW("crackp", 0.2, 0.8), TW("hold", 0.4, 1.2)],
    "A-BA-LOP": [BOB("cloud", 0, 20, 2.4)],
    "A-SANG-TRONG": [TW("glow", 0.2, 0.8)], "A-SANG-NGOAI": [TW("glow", 0.2, 0.8), BOB("push", 0, 12, 0.8)],
    "A-SANG-GIUA": [TW("glow", 0.2, 0.8), TW("ring", 0.1, 0.6)], "A-DAU-HOI": [TW("q", 0.3, 0.8)],
    "A-KHE-KHI": [TW("gap", 0.3, 1.4), DOT("air", W, 10, 50, 0.6), TW("equal", 0.3, 0.9)],
    "A-NUT-VO": [TW("crack", 0.1, 0.7), BOB("push", 0, 12, 0.8), TW("glow", 0.3, 0.8)],
    "A-KHIEN": [BOB("shield", 10, 0, 1.4), TW("spark", 0.0, 0.6)],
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
