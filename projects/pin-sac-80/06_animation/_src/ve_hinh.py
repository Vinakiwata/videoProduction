#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Điện thoại của bạn cố tình sạc chậm ở 80%' — phẳng, nét tròn.
Icon/sơ đồ/nút: chỉ màu nhận diện (≤ 4 màu/hình, sắc độ bằng fill-opacity). Cảnh (kind=scene): canh.py.
viewBox mỗi hình theo đúng tỉ lệ ô storyboard (rộng 1080×w%, cao 1920×h%).
Chạy: python3 projects/pin-sac-80/06_animation/_src/ve_hinh.py [thư_mục_ra]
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


A = {}

# --- Vạch pin ngang (ô 34% × 8% → tỉ lệ 2,39): viền trắng, ruột từ x 46 đến 546; 80% ở x 446 ---
_VB = "0 0 598 250"
_shell = (f'<rect x="30" y="55" width="530" height="140" rx="28" fill="{W}" fill-opacity="0.14" stroke="{W}" stroke-width="12"/>'
          f'<rect x="562" y="95" width="24" height="60" rx="8" fill="{W}"/>')
A["A-VACH-80"] = svg(_VB, _shell,
    f'<rect x="46" y="71" width="400" height="108" rx="16" fill="{G}"/>',
    f'<text x="246" y="152" font-family="{FONT}" font-size="84" font-weight="800" text-anchor="middle" fill="{W}">80%</text>',
    g("mark", f'<rect x="440" y="36" width="12" height="178" rx="6" fill="{Y}"/>'))
# --- Đoạn 80–100% (ô 5,8% × 8% → 102 × 250): cam, hiện dần bằng wipe ---
A["A-VACH-CUOI"] = svg("0 0 102 250", f'<rect x="2" y="71" width="98" height="108" rx="14" fill="{O}"/>',
    f'<rect x="2" y="71" width="98" height="30" rx="10" fill="{W}" fill-opacity="0.3"/>')
# --- Vạch pin đầy ---
A["A-VACH-DAY"] = svg(_VB, _shell,
    f'<rect x="46" y="71" width="500" height="108" rx="16" fill="{G}"/>',
    f'<text x="268" y="152" font-family="{FONT}" font-size="84" font-weight="800" text-anchor="middle" fill="{W}">100%</text>',
    g("bolt", f'<path d="M506 22 L470 112 L500 112 L482 200 L540 96 L508 96 L532 22Z" fill="{Y}" stroke="{W}" stroke-width="6" stroke-linejoin="round"/>'))

# --- Nút THEO DÕI ---
A["A-NUT-THEO-DOI"] = svg("0 0 520 185",
    f'<rect x="18" y="28" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="16" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="106" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

LAYERS = {"A-VACH-80": ["mark"], "A-VACH-DAY": ["bolt"], "A-NUT-THEO-DOI": ["button", "label"]}
_B = canh._B
_P = canh._P
MOTION = {"A-VACH-80": [_P("mark", 0.3, 0.8)], "A-VACH-DAY": [_P("bolt", 0.35, 0.9)]}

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
