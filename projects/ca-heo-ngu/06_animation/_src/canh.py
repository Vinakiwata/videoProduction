"""Cảnh (kind=scene) cho 'Cá heo ngủ mà vẫn bơi'. Khung 540×960. Cá heo theo bản chủ dự án duyệt 16/12/2026 (ca_heo.py)."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from ca_heo import ca_heo, W, DEEP, GR1, GR2, GR3, SAND  # noqa: E402

SKY, SEA, SEA2, NAVY, SAND2, BROWN, GRASS, ORG, RED, RED_D = "#8AA6CF", "#1F7FC4", "#145A9E", "#0A2A66", "#E3BC78", "#8A5A2B", "#5AA84C", "#FF7A2F", "#E0362B", "#A8231B"
V = "0 0 540 960"


def svg(vb, *parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def bien(top=200, night=False):
    sky = NAVY if night else SKY
    return f'<rect width="540" height="960" fill="{sky}"/><rect y="{top}" width="540" height="{960 - top}" fill="{SEA}"/><rect y="{top + 380}" width="540" height="{580 - top}" fill="{SEA2}" fill-opacity="0.6"/>'


def bot(pts):
    return "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="4" stroke-opacity="0.8"/>' for x, y, r in pts)


def bien_sau():
    return svg(V, f'<rect width="540" height="960" fill="{SEA2}"/>', g("bubbles", bot(((420, 300, 14), (440, 250, 10), (410, 210, 8), (120, 700, 12), (90, 650, 8)))), g("dolphin", ca_heo(250, 520, 0.9, rot=-12)))


def song_am():
    arcs = "".join(f'<path d="M{430 + 40 * k} {380 - 50 * k} A{60 + 50 * k} {60 + 50 * k} 0 0 1 {430 + 40 * k} {500 + 50 * k}" stroke="{SAND}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="{0.9 - 0.2 * k}"/>' for k in range(3))
    return svg(V, f'<rect width="540" height="960" fill="{SEA2}"/>', g("dolphin", ca_heo(200, 440, 0.75)), g("sonar", arcs))


def bai_cat():
    o = f'<rect width="540" height="960" fill="{SKY}"/><path d="M0 420 C150 400 300 440 540 410 L540 960 L0 960Z" fill="{SEA}"/><path d="M0 300 C180 280 360 320 540 300 L540 420 C300 440 150 400 0 420Z" fill="{SAND2}"/>'
    x = f'<path d="M150 270 L390 430 M390 270 L150 430" stroke="{ORG}" stroke-width="20" stroke-linecap="round"/>'
    return svg(V, o, g("x", x), g("dolphin", ca_heo(270, 680, 0.8, rot=-8)))


def mot_mat():
    head = (f'<ellipse cx="270" cy="520" rx="220" ry="180" fill="{GR2}"/><ellipse cx="270" cy="640" rx="150" ry="70" fill="{GR1}"/>'
            f'<ellipse cx="270" cy="700" rx="70" ry="40" fill="{GR2}"/>')
    closed = f'<path d="M130 470 C150 490 190 490 210 470" stroke="{DEEP}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    opened = f'<circle cx="370" cy="470" r="34" fill="{W}"/><circle cx="374" cy="470" r="20" fill="{DEEP}"/><circle cx="382" cy="462" r="7" fill="{W}"/>'
    zz = "".join(f'<path d="M{x} {y} l24 0 l-24 24 l24 0" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x, y in ((90, 320), (130, 260)))
    return svg(V, f'<rect width="540" height="960" fill="{SEA2}"/>', g("head", head), g("closed", closed + zz), g("open", opened))


def mat_canh():
    shark = f'<path d="M380 760 C420 740 480 740 520 760 C480 772 420 774 380 760Z M440 748 L460 720 L470 750Z" fill="{NAVY}" fill-opacity="0.55"/>'
    return svg(V, bien(140), g("dolphin", ca_heo(250, 440, 0.8)), g("shark", shark))


def xe_khach():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="640" width="540" height="320" fill="{GR3}"/><path d="M0 800 L540 800" stroke="{W}" stroke-width="10" stroke-dasharray="50 40"/><rect y="600" width="540" height="40" fill="{GRASS}"/>'
    bus = (f'<rect x="60" y="440" width="420" height="200" rx="30" fill="{ORG}"/><rect x="90" y="470" width="80" height="70" rx="10" fill="{SKY}"/><rect x="190" y="470" width="80" height="70" rx="10" fill="{SKY}"/><rect x="290" y="470" width="80" height="70" rx="10" fill="{SKY}"/>'
           f'<rect x="390" y="470" width="70" height="90" rx="10" fill="{SKY}"/><circle cx="150" cy="650" r="40" fill="{NAVY}"/><circle cx="400" cy="650" r="40" fill="{NAVY}"/><circle cx="150" cy="650" r="16" fill="{GR1}"/><circle cx="400" cy="650" r="16" fill="{GR1}"/>')
    drv = f'<circle cx="425" cy="505" r="20" fill="{SAND}"/><circle cx="335" cy="505" r="20" fill="{SAND}"/><path d="M325 500 l20 0" stroke="{NAVY}" stroke-width="4"/>'
    return svg(V, o, g("bus", bus), g("drivers", drv))


def ngoi_tho():
    spout = f'<path d="M300 300 C290 240 300 200 280 160 M300 300 C320 240 330 200 350 170 M300 300 C300 240 310 190 300 140" stroke="{W}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    return svg(V, bien(330), g("spout", spout), g("dolphin", ca_heo(250, 360, 0.8, rot=-6)))


def me_con():
    flow = "".join(f'<path d="M60 {y} C180 {y - 30} 300 {y + 30} 480 {y}" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round" stroke-opacity="0.5"/>' for y in (330, 740))
    return svg(V, f'<rect width="540" height="960" fill="{SEA}"/>', g("flow", flow), g("mom", ca_heo(250, 480, 0.8)), g("calf", ca_heo(220, 610, 0.45, eye_l="closed")))


def trang():
    moon = f'<circle cx="420" cy="140" r="56" fill="{SAND}"/><path d="M200 230 L340 230" stroke="{SAND}" stroke-width="6" stroke-opacity="0.5"/>'
    stars = "".join(f'<circle cx="{x}" cy="{y}" r="4" fill="{W}"/>' for x, y in ((80, 80), (160, 140), (300, 60), (500, 260)))
    return svg(V, bien(240, True), g("moon", moon), g("stars", stars), g("dolphin", ca_heo(250, 420, 0.85, eye_l="closed")))


def hong_hac():
    o = f'<rect width="540" height="960" fill="{SKY}"/><rect y="720" width="540" height="240" fill="{SEA}"/>'
    bird = (f'<path d="M270 720 L270 520" stroke="{GR3}" stroke-width="10"/><path d="M270 600 L230 560 L270 540" stroke="{GR3}" stroke-width="10" fill="none" stroke-linejoin="round"/>'
            f'<ellipse cx="290" cy="470" rx="110" ry="70" fill="{GR1}"/><path d="M370 450 C420 400 400 300 360 260 C340 230 360 200 390 200" stroke="{GR1}" stroke-width="24" fill="none" stroke-linecap="round"/>'
            f'<path d="M390 200 C420 200 430 220 420 250 L406 240Z" fill="{GR3}"/><circle cx="392" cy="210" r="5" fill="{NAVY}"/>')
    q = f'<path d="M110 260 C110 210 180 210 180 260 C180 296 146 300 146 340" stroke="{ORG}" stroke-width="20" fill="none" stroke-linecap="round"/><circle cx="146" cy="384" r="13" fill="{ORG}"/>'
    return svg(V, o, g("bird", bird), g("q", q))


S = {"A-CH-BIEN": bien_sau(), "A-CH-SONG-AM": song_am(), "A-BAI-CAT": bai_cat(), "A-MOT-MAT": mot_mat(), "A-MAT-CANH": mat_canh(),
     "A-XE-KHACH": xe_khach(), "A-NGOI-THO": ngoi_tho(), "A-ME-CON": me_con(), "A-TRANG": trang(), "A-HONG-HAC": hong_hac()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-CH-BIEN": [_B("dolphin", 24, 30, 1.2), _B("bubbles", 50, 0, 1.0), _T("bubbles", 0.3, 0.8)],
    "A-CH-SONG-AM": [_B("sonar", 10, 40, 0.6), _P("sonar", 0.2, 0.6), _B("dolphin", 14, 10, 1.0)],
    "A-BAI-CAT": [_P("x", 0.4, 0.8), _B("dolphin", 20, 30, 1.0)],
    "A-MOT-MAT": [_B("closed", 20, 0, 1.0), _P("open", 0.5, 0.9), _B("head", 8, 0, 1.6)],
    "A-MAT-CANH": [_B("dolphin", 24, 30, 1.0), _B("shark", 10, 80, 1.2)],
    "A-XE-KHACH": [_B("bus", 14, 30, 0.5), _B("drivers", 10, 30, 0.5)],
    "A-NGOI-THO": [_B("spout", 30, 0, 0.6), _P("spout", 0.3, 0.6), _B("dolphin", 14, 0, 1.0)],
    "A-ME-CON": [_B("flow", 10, 60, 1.0), _B("mom", 16, 20, 1.2), _B("calf", 16, 20, 1.2)],
    "A-TRANG": [_B("dolphin", 24, 30, 1.4), _T("stars", 0.0, 0.7), _P("moon", 0.4, 1.2)],
    "A-HONG-HAC": [_B("bird", 8, 0, 1.4), _B("q", 22, 0, 0.9)],
}
