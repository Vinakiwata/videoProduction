#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Mắt cú là hai cái ống' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình, sắc độ bằng fill-opacity). Cảnh (kind=scene): canh.py.
viewBox mỗi hình theo đúng tỉ lệ ô storyboard (rộng 1080×w%, cao 1920×h%).
Chạy: python3 projects/cu-khong-dao-mat/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import math
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

N, Y, W, D = "#0078E0", "#FFC907", "#FFFFFF", "#5E270E"
O, G = "#FD8305", "#669F2D"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
g = canh.g


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def tree_tiers(x, base, h, w, col=G, tiers=5, dark=D, light=W):
    """Cây thông phẳng nhiều tầng, mép dưới lượn; nửa trái sáng bằng trắng mờ, nửa phải tối bằng nâu mờ."""
    o = ""
    for i in range(tiers):
        f = i / (tiers - 1)
        top = base - h + h * 0.15 * i
        bot = top + h * (0.24 + 0.06 * f)
        hw = w * (0.16 + 0.34 * f)
        n = 4 + i
        d = f"M{x:.1f} {top:.1f} L{x - hw:.1f} {bot:.1f}"
        for k in range(n):
            ax = x - hw + 2 * hw * k / n
            bx = x - hw + 2 * hw * (k + 1) / n
            d += f" Q{(ax + bx) / 2:.1f} {bot + h * 0.045:.1f} {bx:.1f} {bot:.1f}"
        d += "Z"
        o += f'<path d="{d}" fill="{col}"/>'
        o += f'<path d="M{x:.1f} {top:.1f} L{x + hw:.1f} {bot:.1f} L{x + hw * 0.1:.1f} {bot + h * 0.02:.1f}Z" fill="{dark}" fill-opacity="0.22"/>'
        o += f'<path d="M{x:.1f} {top + h * 0.02:.1f} L{x - hw * 0.6:.1f} {bot - h * 0.02:.1f} L{x - hw * 0.25:.1f} {bot - h * 0.01:.1f}Z" fill="{light}" fill-opacity="0.2"/>'
    return o


def star(cx, cy, r, col=Y):
    pts = " ".join(f"{cx + (r if k % 2 == 0 else r * 0.45) * math.cos(-math.pi / 2 + k * math.pi / 5):.1f},{cy + (r if k % 2 == 0 else r * 0.45) * math.sin(-math.pi / 2 + k * math.pi / 5):.1f}" for k in range(10))
    return f'<polygon points="{pts}" fill="{col}" stroke="{col}" stroke-width="6" stroke-linejoin="round"/>'


A = {}

# --- Ô X quang nhỏ ở khung đầu: hộp sọ nhìn từ trên, hai ống mắt, vòng xương vàng ---
_vb = "0 0 600 495"
_eye = ""
for cx in (232, 368):
    _eye += (f'<circle cx="{cx}" cy="190" r="74" fill="{W}" fill-opacity="0.12" stroke="{W}" stroke-width="5"/>'
             f'<path d="M{cx - 70} 214 L{cx - 44} 330 L{cx + 44} 330 L{cx + 70} 214" fill="{W}" fill-opacity="0.1" stroke="{W}" stroke-width="5"/>'
             f'<path d="M{cx - 44} 330 Q{cx} 376 {cx + 44} 330" fill="{W}" fill-opacity="0.35" stroke="{W}" stroke-width="4"/>')
_ring = ""
for cx in (232, 368):
    for k in range(5):
        u = k / 4
        y = 226 + u * 96
        hw = 68 - u * 24
        _ring += f'<rect x="{cx - hw - 6:.0f}" y="{y:.0f}" width="13" height="16" rx="3" fill="{Y}"/><rect x="{cx + hw - 7:.0f}" y="{y:.0f}" width="13" height="16" rx="3" fill="{Y}"/>'
A["A-SO-NHO"] = svg(_vb,
    f'<rect x="6" y="6" width="588" height="483" rx="28" fill="{N}" fill-opacity="0.88" stroke="{W}" stroke-width="6"/>',
    f'<path d="M300 70 C430 70 470 170 455 280 C440 380 380 430 300 450 C220 430 160 380 145 280 C130 170 170 70 300 70Z" fill="{W}" fill-opacity="0.1" stroke="{W}" stroke-opacity="0.6" stroke-width="4"/>',
    _eye, g("ring", _ring), f'<path d="M286 440 L300 480 L314 440Z" fill="{W}" fill-opacity="0.6"/>')

# --- Mũi tên trái phải bị gạch ---
A["A-MUI-TEN-CAM"] = svg("0 0 618 200", g("x",
    f'<path d="M80 100 L538 100" stroke="{W}" stroke-width="18"{RC}/><path d="M130 50 L70 100 L130 150 M488 50 L548 100 L488 150" stroke="{W}" stroke-width="18" fill="none"{RC}/>',
    f'<path d="M230 20 L388 180 M388 20 L230 180" stroke="{O}" stroke-width="24"{RC}/>'))

# --- Cung 270 độ quanh đầu cú ---
_r = 200
_a0, _a1 = math.radians(-90), math.radians(180)
_x0, _y0 = 250 + _r * math.cos(_a0), 250 + _r * math.sin(_a0)
_x1, _y1 = 250 + _r * math.cos(_a1), 250 + _r * math.sin(_a1)
A["A-CUNG-270"] = svg("0 0 500 500", g("arc",
    f'<path d="M{_x0:.0f} {_y0:.0f} A{_r} {_r} 0 1 1 {_x1:.0f} {_y1:.0f}" stroke="{Y}" stroke-width="16" fill="none" stroke-dasharray="1 0"{RC}/>',
    f'<path d="M{_x1 - 28:.0f} {_y1 - 30:.0f} L{_x1:.0f} {_y1:.0f} L{_x1 + 30:.0f} {_y1 - 26:.0f}" stroke="{Y}" stroke-width="16" fill="none"{RC}/>'))

# --- Nút THEO DÕI ---
A["A-NUT-THEO-DOI"] = svg("0 0 520 185",
    f'<rect x="18" y="28" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="16" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="106" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-SO-NHO": ["ring"], "A-MUI-TEN-CAM": ["x"], "A-CUNG-270": ["arc"], "A-NUT-THEO-DOI": ["button", "label"]}
_B = canh._B
_P = canh._P
MOTION = {"A-SO-NHO": [_P("ring", 0.2, 0.9)], "A-MUI-TEN-CAM": [_B("x", 0, 8, 0.6)], "A-CUNG-270": [_P("arc", 0.5, 1.2)]}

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
