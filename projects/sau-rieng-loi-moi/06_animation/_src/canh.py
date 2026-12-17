"""Cảnh (kind=scene) cho 'Mùi sầu riêng không dành cho bạn'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient + độ trong suốt.
Một mạch hình: rừng, quả rơi dưới gốc → kính lúp vào múi thấy gen → mùi lan khắp rừng → thú tìm tới → loài rừng nứt trên cây → sạp chợ → ngửi rãnh gai."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from sr import (sr_defs, sau_rieng, sr_rung, lan_mui, cay, voi, duoi_uoi, doi, chuoi_gen,  # noqa: E402
                W, SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, GRASS3, GREEN_D, ORG, RED, RED_D, GR1, GR2, GR3, NAVY, BLUE, RC)

SKY, SKY2, LAKE = "#8AA6CF", "#5B7DB1", "#4A98D6"
V = "0 0 540 960"


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}jun" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GRASS3}"/><stop offset="0.5" stop-color="{GRASS}"/><stop offset="1" stop-color="{GRASS2}"/></linearGradient>'
            f'<linearGradient id="{p}flo" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN}"/><stop offset="1" stop-color="{BROWN_D}"/></linearGradient>'
            f'<linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY2}"/><stop offset="1" stop-color="{SKY}"/></linearGradient>'
            + sr_defs(p) + '</defs>')


def rung(p, floor=760):
    o = f'<rect width="540" height="960" fill="url(#{p}jun)"/>'
    o += "".join(f'<rect x="{x}" y="0" width="{w}" height="{floor}" fill="{BROWN_D}" fill-opacity="0.55"/>' for x, w in ((40, 30), (200, 22), (470, 36)))
    o += "".join(f'<circle cx="{(i * 113) % 560}" cy="{60 + (i * 71) % 260}" r="{60 + i % 3 * 20}" fill="{GRASS2}" fill-opacity="0.5"/>' for i in range(10))
    o += f'<path d="M0 {floor} C150 {floor - 20} 360 {floor + 20} 540 {floor - 10} L540 960 L0 960Z" fill="url(#{p}flo)"/>'
    o += "".join(f'<ellipse cx="{x}" cy="{floor + 50 + (x * 7) % 80}" rx="26" ry="9" fill="{ORG}" fill-opacity="0.5" transform="rotate({x % 40 - 20} {x} {floor + 50 + (x * 7) % 80})"/>' for x in range(20, 540, 70))
    return o


def kinh_lup(p, inner, cx=270, cy=420, r=215, bg=W):
    clip = f'<defs><clipPath id="{p}kl"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    base = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg}"/>'
    ring = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GR3}" stroke-width="22"/><circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="none" stroke="{W}" stroke-width="5" stroke-opacity="0.6"/>'
    hdl = f'<path d="M{cx + r * 0.7:.0f} {cy + r * 0.7:.0f} L{cx + r * 0.7 + 80:.0f} {cy + r * 0.7 + 100:.0f}" stroke="{BROWN_D}" stroke-width="40"{RC}/>'
    glare = f'<path d="M{cx - r * 0.6:.0f} {cy - r * 0.35:.0f} A{r * 0.75:.0f} {r * 0.75:.0f} 0 0 1 {cx - r * 0.2:.0f} {cy - r * 0.7:.0f}" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.45"{RC}/>'
    return clip, base + f'<g clip-path="url(#{p}kl)">{inner}</g>', hdl + ring + glare


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def tich(x, y, s=1.0):
    return f'<path d="M{x - 50 * s} {y} L{x - 10 * s} {y + 40 * s} L{x + 60 * s} {y - 40 * s}" stroke="{GRASS3}" stroke-width="{24 * s}" fill="none"{RC}/>'


def cheo(x, y, s=1.0):
    return f'<path d="M{x - 40 * s} {y - 40 * s} L{x + 40 * s} {y + 40 * s} M{x + 40 * s} {y - 40 * s} L{x - 40 * s} {y + 40 * s}" stroke="{RED}" stroke-width="{18 * s}"{RC}/>'


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    return svg(defs(p), rung(p, 760), g("tree", cay(140, 780, 0.9)), g("fruit", sau_rieng(p, 330, 760, 0.95)), g("smell", lan_mui(330, 640, 330, 90, 0.6)))


def c_pho(p="ph"):
    bg = f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect y="700" width="540" height="260" fill="{GR2}"/>'
    houses = (f'<rect x="20" y="300" width="230" height="400" fill="{SAND2}"/><rect x="250" y="360" width="270" height="340" fill="{SAND}"/>'
              + "".join(f'<rect x="{x}" y="{y}" width="50" height="60" fill="{SKY2}"/>' for x, y in ((50, 340), (150, 340), (50, 450), (150, 450), (290, 400), (400, 400))))
    stall = f'<rect x="40" y="600" width="250" height="100" rx="8" fill="{BROWN}"/><path d="M30 600 L300 600 L270 550 L60 550Z" fill="{RED}"/>' + sau_rieng(p, 110, 590, 0.32, stem=False) + sau_rieng(p, 190, 590, 0.32, stem=False)
    sign = (f'<g transform="translate(410 230)"><circle r="78" fill="{W}"/><circle r="78" fill="none" stroke="{RED}" stroke-width="16"/>'
            + sau_rieng(p, 0, 0, 0.42, stem=False) + f'<path d="M-55 -55 L55 55" stroke="{RED}" stroke-width="16"{RC}/></g>')
    return svg(defs(p), bg, houses, g("stall", stall), g("sign", sign), g("smell", lan_mui(160, 560, 300, 70, 0.55)))


def c_hoi(p="hb"):
    return svg(defs(p), rung(p, 760), g("fruit", sau_rieng(p, 230, 640, 1.25, cut=True)), g("smell", lan_mui(230, 560, 250, 80, 0.5)), g("q", hoi(430, 300, 1.1)))


def c_roi(p="ro"):
    trail = f'<path d="M380 260 L380 640" stroke="{W}" stroke-width="6" stroke-dasharray="16 18" stroke-opacity="0.8"/>'
    return svg(defs(p), rung(p, 780), g("tree", cay(380, 800, 1.0)), g("trail", trail), g("fruit", sau_rieng(p, 380, 720, 0.55)), g("thud", f'<path d="M300 790 L270 770 M460 790 L490 770 M380 800 L380 830" stroke="{SAND}" stroke-width="8"{RC}/>'))


def c_kl_gen(p, glow_many=False):
    glow = (3, 5, 7, 9, 11) if glow_many else ()
    inner = f'<rect width="540" height="960" fill="{SAND}"/>' + chuoi_gen(270, 420, 360, glow)
    clip, body, frame = kinh_lup(p, inner, bg=SAND)
    return svg(defs(p), rung(p, 800), g("fruit", sau_rieng(p, 270, 600, 2.3, cut=True)), clip, g("lens", body, frame))


def c_ca_cao(p="cc"):
    cacao = (f'<g transform="translate(140 520)"><path d="M-14 0 L-10 -300 L10 -300 L14 0Z" fill="{BROWN}"/><circle cx="0" cy="-330" r="110" fill="{GRASS2}"/><circle cx="-30" cy="-360" r="60" fill="{GRASS}"/>'
             + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="18" ry="34" fill="{ORG}"/><ellipse cx="{dx - 5}" cy="{dy - 10}" rx="6" ry="12" fill="{SAND}" fill-opacity="0.6"/>' for dx, dy in ((-16, -200), (18, -150), (-10, -100))) + '</g>')
    dna1 = chuoi_gen(140, 640, 170, (6,))
    dna2 = chuoi_gen(400, 640, 170, (2, 4, 6, 8, 10))
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect y="520" width="540" height="440" fill="{BROWN}"/>', g("cacao", cacao), g("durian", cay(400, 520, 0.5), sau_rieng(p, 430, 420, 0.34)), g("dna", dna1, dna2))


def c_ba_qua(p="bq"):
    o = [defs(p), rung(p, 760)]
    o.append(g("fruits", sau_rieng(p, 100, 640, 0.55, ripe=False), sau_rieng(p, 270, 640, 0.6), sau_rieng(p, 440, 640, 0.65)))
    o.append(g("smell", lan_mui(270, 560, 160, 50, 0.45), lan_mui(440, 560, 330, 90, 0.65)))
    return svg(*o)


def c_ban_do(p="bd"):
    o = f'<rect width="540" height="960" fill="{GRASS2}"/>' + "".join(f'<circle cx="{(i * 97) % 560}" cy="{(i * 137) % 980}" r="{30 + i % 4 * 12}" fill="{GRASS}" fill-opacity="0.8"/><circle cx="{(i * 97) % 560 - 8}" cy="{(i * 137) % 980 - 8}" r="{14 + i % 4 * 6}" fill="{GRASS3}" fill-opacity="0.6"/>' for i in range(40))
    rings = "".join(f'<ellipse cx="{230 + k * 30}" cy="480" rx="{60 + k * 70}" ry="{50 + k * 55}" fill="none" stroke="{SAND}" stroke-width="{10 - k * 2}" stroke-opacity="{0.8 - k * 0.15:.2f}" stroke-dasharray="20 14"/>' for k in range(4))
    wind = "".join(f'<path d="M{30} {300 + i * 300} L{150} {300 + i * 300}" stroke="{W}" stroke-width="8"{RC}/><path d="M130 {285 + i * 300} L152 {300 + i * 300} L130 {315 + i * 300}" stroke="{W}" stroke-width="8" fill="none"{RC}/>' for i in range(2))
    return svg(defs(p), o, g("rings", rings), g("wind", wind), g("fruit", sau_rieng(p, 230, 480, 0.35)))


def c_thu(p="th"):
    return svg(defs(p), rung(p, 780), g("bats", doi(120, 200, 0.9), doi(300, 150, 0.7)), g("smell", lan_mui(400, 760, 400, 60, 0.4)),
               g("ele", voi(p, 150, 800, 0.95, sniff=True)), g("ora", duoi_uoi(p, 470, 780, 0.75)), g("fruit", sau_rieng(p, 380, 790, 0.4)))


def c_hat(p="ha"):
    seeds = "".join(f'<g transform="translate({x} {y})"><ellipse rx="14" ry="10" fill="{BROWN}"/><path d="M0 -10 C-6 -30 6 -40 0 -54" stroke="{GRASS3}" stroke-width="6" fill="none"{RC}/><ellipse cx="6" cy="-52" rx="10" ry="6" fill="{GRASS3}"/></g>' for x, y in ((80, 850), (300, 870), (470, 840)))
    trail = f'<path d="M150 820 C250 800 320 800 460 780" stroke="{SAND}" stroke-width="6" stroke-dasharray="14 16" fill="none" stroke-opacity="0.8"/>'
    return svg(defs(p), rung(p, 780), g("trail", trail), g("seeds", seeds), g("ele", voi(p, 360, 790, 0.9)), g("fruit", sau_rieng(p, 110, 790, 0.38, cut=True)))


def c_chuong(p="cg"):
    egg = (f'<g transform="translate(180 620)"><path d="M0 -110 C70 -110 90 40 0 60 C-90 40 -70 -110 0 -110Z" fill="{SAND}"/><path d="M-60 -20 L-30 0 L0 -30 L30 0 L60 -20" stroke="{BROWN}" stroke-width="6" fill="none"/>'
           f'<path d="M-46 -30 C-56 -60 -40 -90 -20 -96" stroke="{W}" stroke-width="10" fill="none" stroke-opacity="0.6"{RC}/></g>')
    bell = (f'<g transform="translate(390 330)"><path d="M-70 40 C-70 -60 -40 -100 0 -100 C40 -100 70 -60 70 40 L90 60 L-90 60Z" fill="{RED}"/><circle cx="0" cy="76" r="18" fill="{RED_D}"/>'
            f'<path d="M-40 -60 C-30 -80 -14 -88 0 -88" stroke="{W}" stroke-width="10" fill="none" stroke-opacity="0.5"{RC}/>'
            f'<path d="M-120 -40 L-100 -20 M120 -40 L100 -20 M-130 20 L-104 20 M130 20 L104 20" stroke="{RED}" stroke-width="10"{RC}/></g>')
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect y="700" width="540" height="260" fill="{SAND2}"/>', g("egg", egg), g("smell", lan_mui(180, 510, 200, 60, 0.6, GR2)), g("bell", bell))


def c_voi_ngui(p="vn"):
    return svg(defs(p), rung(p, 780), g("smell", lan_mui(440, 790, 420, 70, 0.55)), g("ele", voi(p, 160, 800, 1.05, sniff=True)), g("fruit", sau_rieng(p, 440, 790, 0.42)))


def c_rung_cay(p, opened=False):
    tree = cay(270, 860, 1.25)
    fruits = (sr_rung(p, 160, 330, 0.75, opened) + sr_rung(p, 380, 300, 0.7, opened) + sr_rung(p, 300, 440, 0.6, opened))
    parts = [defs(p), rung(p, 860), g("tree", tree), g("fruits", fruits)]
    if opened:
        parts.append(g("nosmell", cheo(440, 560, 0.7)))
    return svg(*parts)


def c_roi_nut(p="rn"):
    return svg(defs(p), rung(p, 700), g("smell", lan_mui(270, 640, 400, 100, 0.6)), g("fruit", sau_rieng(p, 270, 740, 1.2)))


def c_cho(p="ch"):
    bg = f'<rect width="540" height="960" fill="{SAND}"/><rect y="0" width="540" height="300" fill="{RED}"/><path d="M0 300 L540 300 L540 330 L0 330Z" fill="{RED_D}"/>'
    bg += "".join(f'<path d="M{x} 300 L{x + 45} 360 L{x + 90} 300" fill="{RED}"/>' for x in range(0, 540, 90))
    table = f'<rect x="20" y="640" width="500" height="200" rx="10" fill="{BROWN}"/><rect x="20" y="640" width="500" height="26" fill="{BROWN_D}"/>'
    fr = "".join(sau_rieng(p, x, y, s, stem=False) for x, y, s in ((90, 600, 0.42), (200, 590, 0.48), (320, 600, 0.42), (430, 590, 0.46), (150, 520, 0.4), (370, 515, 0.4)))
    other = "".join(f'<circle cx="{x}" cy="790" r="34" fill="{c}"/>' for x, c in ((80, ORG), (170, GRASS), (260, SAND2), (350, RED), (440, GRASS3)))
    return svg(defs(p), bg, g("table", table, other), g("fruits", fr), g("smell", lan_mui(270, 500, 180, 120, 0.35)))


def c_hai_giong(p, which):
    left = sau_rieng(p, 150, 640, 0.7)
    right = sau_rieng(p, 390, 640, 0.75)
    small = lan_mui(150, 540, 110, 40, 0.45)
    big = lan_mui(390, 540, 380, 100, 0.7)
    return svg(defs(p), f'<rect width="540" height="960" fill="{SAND}"/><rect y="740" width="540" height="220" fill="{BROWN}"/>',
               g("fruits", left, right), g("small", small), g("big", big),
               g("hl", f'<ellipse cx="{150 if which == "mon" else 390}" cy="760" rx="120" ry="20" fill="{GRASS3}" fill-opacity="0.8"/>'))


def c_ngui(p="ng"):
    hand = (f'<g transform="translate(300 760)"><path d="M-120 60 C-140 -20 -100 -80 -40 -90 L80 -80 C120 -76 130 -40 100 -30 L20 -30 C60 0 40 60 -10 70Z" fill="{SAND2}"/>'
            f'<path d="M-40 -90 C-30 -110 0 -110 10 -86" stroke="{BROWN}" stroke-width="4" fill="none" stroke-opacity="0.5"/></g>')
    inner = f'<rect width="540" height="960" fill="{BROWN}"/>' + "".join(f'<path d="M{x} {y + 60} L{x + 40} {y - 40} L{x + 80} {y + 60}Z" fill="{SAND2}"/><path d="M{x} {y + 60} L{x + 40} {y - 40} L{x + 36} {y + 60}Z" fill="{SAND}"/>' for x in (100, 260, 420) for y in (300, 480)) + lan_mui(220, 560, 220, 30, 0.8)
    clip, body, frame = kinh_lup(p, inner, 270, 360, 190, BROWN)
    return svg(defs(p), rung(p, 860), g("fruit", sau_rieng(p, 260, 700, 1.1), hand), clip, g("lens", body, frame))


def c_thang(p="tg"):
    steps = ""
    for i, (h, op) in enumerate(((90, 0.25), (190, 0.5), (330, 0.8))):
        x = 100 + i * 170
        steps += sau_rieng(p, x, 700, 0.42, ripe=(i > 0)) + lan_mui(x, 640, h, 36, op)
    return svg(defs(p), rung(p, 780), g("steps", steps), g("tick", tich(440, 230, 0.9)))


def c_non(p="no"):
    return svg(defs(p), rung(p, 780), g("fruit", sau_rieng(p, 270, 600, 1.2, ripe=False)), g("x", cheo(270, 300, 0.9)))


def c_khach(p="kh"):
    person = (f'<g transform="translate(400 790)"><rect x="-40" y="-150" width="80" height="150" rx="30" fill="{BLUE}"/><circle cx="0" cy="-190" r="40" fill="{SAND2}"/>'
              f'<path d="M-40 -220 C-30 -250 30 -250 40 -220" stroke="{NAVY}" stroke-width="24" fill="none"{RC}/><circle cx="-12" cy="-192" r="5" fill="{NAVY}"/><circle cx="12" cy="-192" r="5" fill="{NAVY}"/></g>')
    return svg(defs(p), rung(p, 790), g("tree", cay(270, 790, 0.85)), g("ele", voi(p, 130, 800, 0.75)), g("person", person), g("fruit", sau_rieng(p, 270, 770, 0.6, cut=True)), g("smell", lan_mui(270, 700, 260, 80, 0.5)))


def c_ngat(p="ng0"):
    return svg(defs(p), rung(p, 760), g("tree", cay(270, 780, 1.0)))


def c_san(p="sa"):
    root = '<g transform="translate(270 470)">'
    for ang, L in ((-35, 300), (0, 340), (35, 290)):
        root += (f'<g transform="rotate({ang})"><path d="M-34 0 C-40 {L * 0.5:.0f} -16 {L * 0.85:.0f} 0 {L} C16 {L * 0.85:.0f} 40 {L * 0.5:.0f} 34 0Z" fill="{BROWN}"/>'
                 f'<path d="M-14 20 C-18 {L * 0.5:.0f} -8 {L * 0.8:.0f} 0 {L - 10}" stroke="{SAND2}" stroke-width="5" fill="none" stroke-opacity="0.5"/>'
                 + "".join(f'<path d="M-30 {y} L30 {y + 6}" stroke="{BROWN_D}" stroke-width="3"/>' for y in range(40, L - 40, 50)) + '</g>')
    root += f'<path d="M-26 0 L-30 -160 L30 -160 L26 0Z" fill="{BROWN_D}"/><path d="M-30 -150 L-80 -260 M30 -150 L70 -250" stroke="{GRASS2}" stroke-width="10"{RC}/>'
    # đầu củ giữa bị cắn vỡ: lộ ruột trắng có vết răng
    root += f'<ellipse cx="0" cy="250" rx="32" ry="24" fill="{W}"/><path d="M-30 244 l10 10 l10 -10 l10 10 l10 -10 l10 10" stroke="{BROWN}" stroke-width="5" fill="none"/></g>'
    fume = lan_mui(270, 690, 300, 80, 0.6, GR2)
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect y="380" width="540" height="580" fill="{SAND}"/><rect y="380" width="540" height="24" fill="{SAND2}"/>', g("root", root), g("fume", fume))


S = {"A-MO": c_mo(), "A-PHO": c_pho(), "A-HOI-SR": c_hoi(), "A-ROI": c_roi(), "A-KL-GEN": c_kl_gen("kg"), "A-KL-NHAN": c_kl_gen("kn", True),
     "A-CA-CAO": c_ca_cao(), "A-BA-QUA": c_ba_qua(), "A-BAN-DO": c_ban_do(), "A-THU": c_thu(), "A-HAT": c_hat(), "A-CHUONG": c_chuong(),
     "A-VOI-NGUI": c_voi_ngui(), "A-RUNG-CAY": c_rung_cay("rc"), "A-RUNG-NUT": c_rung_cay("rk", True), "A-ROI-NUT": c_roi_nut(), "A-CHO": c_cho(),
     "A-MONTHONG": c_hai_giong("mt", "mon"), "A-MUSANG": c_hai_giong("ms", "mus"), "A-NGUI": c_ngui(), "A-THANG": c_thang(), "A-NON": c_non(),
     "A-KHACH": c_khach(), "A-NGAT": c_ngat(), "A-SAN": c_san()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
SM = lambda l="smell": _B(l, 26, 0, 1.6)
MOTION = {
    "A-MO": [SM(), _P("smell", 0.4, 1.2), _B("tree", 4, 0, 2.0)], "A-PHO": [SM(), _P("sign", 0.6, 0.9)], "A-HOI-SR": [_B("q", 22, 0, 0.9), SM()],
    "A-ROI": [_B("fruit", 30, 0, 0.6), _P("thud", 0.1, 0.6), _P("trail", 0.3, 0.6)], "A-KL-GEN": [_B("lens", 6, 0, 1.4)], "A-KL-NHAN": [_B("lens", 6, 0, 1.4)],
    "A-CA-CAO": [_P("dna", 0.6, 0.9), _B("cacao", 4, 0, 1.8)], "A-BA-QUA": [SM(), _P("smell", 0.3, 1.0)], "A-BAN-DO": [_P("rings", 0.3, 1.0), _B("wind", 30, 0, 1.0)],
    "A-THU": [_B("bats", 20, 30, 0.6), _B("ele", 6, 0, 1.4), SM()], "A-HAT": [_B("ele", 20, 90, 1.6), _P("seeds", 0.4, 1.0)], "A-CHUONG": [_B("bell", 10, 90, 0.25), SM()],
    "A-VOI-NGUI": [_B("ele", 8, 0, 1.0), SM()], "A-RUNG-CAY": [_B("fruits", 8, 0, 1.4), _B("tree", 4, 0, 2.0)], "A-RUNG-NUT": [_B("fruits", 8, 0, 1.4), _P("nosmell", 0.4, 0.9)],
    "A-ROI-NUT": [_B("smell", 60, 0, 1.2), _P("smell", 0.2, 0.8), _B("fruit", 14, 90, 0.9)], "A-CHO": [_P("smell", 0.3, 1.2), _B("fruits", 4, 0, 1.6)], "A-MONTHONG": [_B("small", 10, 0, 1.4), _B("big", 20, 0, 1.6), _P("hl", 0.4, 0.8)],
    "A-MUSANG": [_B("small", 10, 0, 1.4), _B("big", 26, 0, 1.6), _P("hl", 0.4, 0.8)], "A-NGUI": [_B("lens", 6, 0, 1.2), _B("fruit", 8, 0, 1.6)], "A-THANG": [_B("steps", 6, 0, 1.6), _P("tick", 0.4, 0.8)],
    "A-NON": [_B("fruit", 6, 0, 1.6), _P("x", 0.4, 0.9)], "A-KHACH": [SM(), _B("ele", 6, 0, 1.6), _B("person", 4, 0, 1.4)], "A-NGAT": [_B("tree", 6, 0, 1.6)], "A-SAN": [_B("fume", 26, 0, 1.4), _P("fume", 0.4, 0.9)],
}
