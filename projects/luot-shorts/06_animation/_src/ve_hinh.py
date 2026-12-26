#!/usr/bin/env python3
"""Vẽ toàn bộ hình SVG cho 'Vì sao lướt video ngắn mãi không dừng được?' — phẳng, nét tròn.
Nút: chỉ màu nhận diện. Cảnh (kind=scene): canh.py.
Chạy: python3 projects/luot-shorts/06_animation/_src/ve_hinh.py [thư_mục_ra]
"""
import sys

sys.dont_write_bytecode = True   # không sinh __pycache__ trong 06_animation (làm cổng duyệt hết hiệu lực)
from pathlib import Path  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
import canh  # noqa: E402

Y, D = "#FFC907", "#5E270E"
OUT = Path(__file__).resolve().parents[1] / "assets"
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"
g = canh.g


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


A = {}
A["A-NUT-THEO-DOI"] = svg("0 0 520 185",
    f'<rect x="18" y="28" width="490" height="140" rx="70" fill="{D}" fill-opacity="0.25"/>',
    g("button", f'<rect x="10" y="16" width="490" height="140" rx="70" fill="{Y}"/>'),
    g("label", f'<text x="255" y="106" font-family="{FONT}" font-size="64" font-weight="800" text-anchor="middle" fill="{D}">THEO DÕI</text>'))

A["A-THANH-DAI"] = svg("0 0 675 100", f'<rect x="4" y="10" width="667" height="80" rx="40" fill="#FFFFFF"/>')
A["A-THANH-NGAN"] = svg("0 0 368 100", f'<rect x="4" y="10" width="360" height="80" rx="40" fill="#669F2D"/>')
LAYERS = {"A-NUT-THEO-DOI": ["button", "label"], "A-THANH-DAI": [], "A-THANH-NGAN": []}
MOTION = {}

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
