"""Cảnh (kind=scene) cho 'Con bọ trồng cây chuối để uống nước'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient + độ trong suốt.
Một mạch hình: cồn cát trong sương → biển lạnh sinh sương → đêm bọ chui lên → chổng người → kính lúp lưng bọ → buồng sương → lưới đón sương."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bo import bo, bo_defs  # noqa: E402

SKY, SKY2, LAKE, SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, ORG, BLUE, SEA, SEA2 = "#8AA6CF", "#5B7DB1", "#4A98D6", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#5AA84C", "#2F7A3A", "#FF7A2F", "#3FA7E0", "#1F7FC4", "#145A9E"
W, RED, NAVY, GR1, GR2, GR3, NIGHT, ROCK = "#FFFFFF", "#E0362B", "#0A2A66", "#B4B4BC", "#8C8C94", "#5E5E66", "#145A9E", "#6F879E"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p, night=False):
    sky = (f'<linearGradient id="{p}sky" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{NAVY if night else SKY2}"/><stop offset="1" stop-color="{NIGHT if night else SKY}"/></linearGradient>')
    dune = (f'<linearGradient id="{p}dune" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="{ORG}"/><stop offset="0.55" stop-color="{SAND2}"/><stop offset="1" stop-color="{BROWN}"/></linearGradient>'
            f'<linearGradient id="{p}shade" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{BROWN}"/><stop offset="1" stop-color="{BROWN_D}"/></linearGradient>')
    return f'<defs>{sky}{dune}{bo_defs(p)}</defs>'


def nen_cat(p, crest=560, night=False):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    o += f'<path d="M0 {crest + 120} C120 {crest + 40} 220 {crest} 300 {crest} C380 {crest + 30} 460 {crest + 90} 540 {crest + 110} L540 960 L0 960Z" fill="url(#{p}dune)"/>'
    o += f'<path d="M300 {crest} C380 {crest + 30} 460 {crest + 90} 540 {crest + 110} L540 960 L360 960 C340 820 320 700 300 {crest}Z" fill="url(#{p}shade)" fill-opacity="0.55"/>'
    if night:
        o += f'<rect width="540" height="960" fill="{NAVY}" fill-opacity="0.35"/>'
    return o


def suong(y0=380, n=5, op=0.35):
    return "".join(f'<ellipse cx="{(i * 137) % 600 - 30}" cy="{y0 + (i * 53) % 180}" rx="{180 + (i * 37) % 80}" ry="{26 + i % 3 * 8}" fill="{W}" fill-opacity="{op}"/>' for i in range(n))


def kinh_lup(p, inner, cx=270, cy=440, r=210, handle=True):
    clip = f'<defs><clipPath id="{p}kl"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    ring = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GR3}" stroke-width="22"/><circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="none" stroke="{W}" stroke-width="5" stroke-opacity="0.6"/>'
    hdl = f'<path d="M{cx + r * 0.7:.0f} {cy + r * 0.7:.0f} L{cx + r * 0.7 + 90:.0f} {cy + r * 0.7 + 110:.0f}" stroke="{BROWN_D}" stroke-width="40"{RC}/>' if handle else ""
    glare = f'<path d="M{cx - r * 0.6:.0f} {cy - r * 0.35:.0f} A{r * 0.75:.0f} {r * 0.75:.0f} 0 0 1 {cx - r * 0.2:.0f} {cy - r * 0.7:.0f}" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.5"{RC}/>'
    return clip, f'<g clip-path="url(#{p}kl)">{inner}</g>', hdl + ring + glare


def giot(x, y, r=10, col=BLUE):
    return f'<path d="M{x} {y - r * 1.6:.0f} C{x - r} {y - r * 0.2:.0f} {x - r} {y + r:.0f} {x} {y + r:.0f} C{x + r} {y + r:.0f} {x + r} {y - r * 0.2:.0f} {x} {y - r * 1.6:.0f}Z" fill="{col}"/><circle cx="{x - r * 0.35:.0f}" cy="{y:.0f}" r="{r * 0.25:.1f}" fill="{W}" fill-opacity="0.8"/>'


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def tich(x, y, s=1.0):
    return f'<path d="M{x - 50 * s} {y} L{x - 10 * s} {y + 40 * s} L{x + 60 * s} {y - 40 * s}" stroke="{GRASS}" stroke-width="{24 * s}" fill="none"{RC}/>'


def luoi_hung(x, y, w=200, h=150):
    posts = f'<path d="M{x} {y} L{x} {y + h + 60} M{x + w} {y} L{x + w} {y + h + 60}" stroke="{GR3}" stroke-width="10"{RC}/>'
    mesh = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{W}" fill-opacity="0.25"/>' + "".join(f'<path d="M{x + i * w / 10:.0f} {y} L{x + i * w / 10:.0f} {y + h}" stroke="{W}" stroke-width="2" stroke-opacity="0.8"/>' for i in range(11)) + "".join(f'<path d="M{x} {y + j * h / 8:.0f} L{x + w} {y + j * h / 8:.0f}" stroke="{W}" stroke-width="2" stroke-opacity="0.8"/>' for j in range(9))
    trough = f'<rect x="{x - 6}" y="{y + h}" width="{w + 12}" height="14" rx="6" fill="{GR2}"/>'
    return posts + mesh + trough


def nui(p):
    return (f'<rect width="540" height="960" fill="url(#{p}sky)"/><path d="M-20 700 L140 380 L260 520 L380 300 L560 640 L560 960 L-20 960Z" fill="{ROCK}"/>'
            f'<path d="M140 380 L200 470 L170 520 L260 520Z" fill="{W}" fill-opacity="0.15"/><path d="M-20 760 C150 700 380 720 560 690 L560 960 L-20 960Z" fill="{BROWN}"/>')


# ---------------- cảnh ----------------
def c_bo_chong(p="bc"):
    return svg(defs(p), nen_cat(p, 600), g("fog", suong(300, 6, 0.3)), g("beetle", bo(p, 300, 610, 1.6, "head", True)), g("fog2", suong(520, 4, 0.22)))


def c_sa_mac(p="sm"):
    sun = f'<circle cx="420" cy="180" r="70" fill="{SAND}"/><circle cx="420" cy="180" r="100" fill="{SAND}" fill-opacity="0.25"/>'
    dunes = (f'<path d="M0 640 C140 560 260 600 360 560 C440 530 500 560 540 580 L540 960 L0 960Z" fill="url(#{p}dune)"/>'
             f'<path d="M0 760 C160 700 330 740 540 690 L540 960 L0 960Z" fill="{SAND2}"/>')
    gauge = (f'<rect x="200" y="360" width="90" height="240" rx="14" fill="{W}" fill-opacity="0.55"/><rect x="200" y="360" width="90" height="240" rx="14" fill="none" stroke="{GR3}" stroke-width="6"/>'
             + "".join(f'<path d="M200 {y} L226 {y}" stroke="{GR3}" stroke-width="4"/>' for y in range(390, 600, 30))
             + f'<rect x="206" y="586" width="78" height="10" rx="4" fill="{BLUE}"/><path d="M180 360 L310 360" stroke="{GR3}" stroke-width="10"{RC}/>')
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/>', g("sun", sun), dunes, g("gauge", gauge))


def c_hoi(p="hb"):
    return svg(defs(p), nen_cat(p, 640), g("beetle", bo(p, 230, 660, 2.0, "stand")), g("q", hoi(420, 300, 1.2)))


def c_luoi_nui(p="ln", water=False):
    parts = [defs(p), nui(p), g("nets", luoi_hung(60, 430, 190, 150), luoi_hung(300, 400, 190, 150)), g("fog", suong(380, 6, 0.35))]
    if water:
        drips = "".join(giot(x, y, 7) for x, y in ((110, 610), (180, 625), (360, 580), (430, 600)))
        tank = (f'<rect x="200" y="720" width="160" height="120" rx="12" fill="{GR1}"/><rect x="206" y="760" width="148" height="74" rx="8" fill="{BLUE}"/>'
                f'<path d="M150 594 C150 660 200 690 230 720 M390 564 C390 640 340 690 330 720" stroke="{GR2}" stroke-width="10" fill="none"{RC}/>')
        house = "".join(f'<g transform="translate({x} 860)"><rect x="-34" y="-40" width="68" height="44" fill="{SAND}"/><path d="M-42 -40 L0 -74 L42 -40Z" fill="{RED}" fill-opacity="0.8"/></g>' for x in (70, 470))
        parts += [g("drips", drips), g("tank", tank, house)]
    return svg(*parts)


def c_bien(p="bs"):
    sea = f'<rect width="540" height="960" fill="url(#{p}sky)"/><path d="M0 560 L260 560 C230 620 220 700 240 960 L0 960Z" fill="{SEA}"/><path d="M0 640 L240 640 L236 960 L0 960Z" fill="{SEA2}" fill-opacity="0.6"/>'
    dune = f'<path d="M240 960 C220 700 260 600 320 560 C400 520 470 540 540 560 L540 960Z" fill="url(#{p}dune)"/>'
    cold = "".join(f'<path d="M{x} {y} l0 -16 M{x - 8} {y - 8} l16 0" stroke="{W}" stroke-width="4"{RC}/>' for x, y in ((60, 700), (140, 760), (90, 840), (190, 690)))
    fog = suong(420, 6, 0.4)
    wind = "".join(f'<path d="M{40 + i * 30} {350 + i * 40} C{160 + i * 30} {330 + i * 40} {280 + i * 30} {370 + i * 40} {420 + i * 30} {350 + i * 40}" stroke="{W}" stroke-width="6" fill="none" stroke-dasharray="20 14" stroke-opacity="0.8"{RC}/>' for i in range(3))
    return svg(defs(p), sea, dune, g("cold", cold), g("fog", fog), g("wind", wind))


def c_lich(p="li"):
    bg = nen_cat(p, 720)
    cal = f'<rect x="60" y="220" width="420" height="440" rx="22" fill="{W}"/><rect x="60" y="220" width="420" height="70" rx="22" fill="{RED}"/><rect x="60" y="260" width="420" height="30" fill="{RED}"/>'
    cells = ""
    for r in range(5):
        for c in range(6):
            x, y = 82 + c * 66, 306 + r * 68
            cells += f'<rect x="{x}" y="{y}" width="54" height="56" rx="8" fill="{SAND}" fill-opacity="0.8"/>'
            if (r, c) != (2, 3):
                cells += f'<path d="M{x + 12} {y + 20} l10 10 l-6 10 l12 6" stroke="{BROWN}" stroke-width="3" fill="none" stroke-opacity="0.5"/>'
    drop = giot(82 + 3 * 66 + 27, 306 + 2 * 68 + 32, 14)
    return svg(defs(p), bg, g("cal", cal, cells), g("drop", drop))


def c_dem_chui(p="dc"):
    moon = f'<circle cx="420" cy="160" r="50" fill="{SAND}"/><circle cx="440" cy="148" r="46" fill="{NAVY}" fill-opacity="0.9"/>'
    stars = "".join(f'<circle cx="{(i * 97) % 520 + 10}" cy="{(i * 61) % 300 + 40}" r="3" fill="{W}"/>' for i in range(14))
    holes = "".join(f'<ellipse cx="{x}" cy="{y + 6}" rx="40" ry="10" fill="{BROWN_D}" fill-opacity="0.7"/>' for x, y in ((140, 700), (300, 650), (420, 720)))
    beetles = bo(p, 140, 700, 0.8, "stand") + bo(p, 300, 650, 0.8, "stand") + bo(p, 420, 720, 0.8, "stand")
    sand_cover = "".join(f'<path d="M{x - 60} {y + 2} C{x - 20} {y - 14} {x + 20} {y - 14} {x + 60} {y + 2}Z" fill="{SAND2}"/>' for x, y in ((140, 700), (300, 650), (420, 720)))
    return svg(defs(p, True), nen_cat(p, 560, True), g("stars", stars), g("moon", moon), holes, g("beetles", beetles), sand_cover)


def c_gio(p="gi"):
    grass = f'<g transform="translate(270 640)"><path d="M0 0 C-10 -60 -40 -110 -80 -130 M0 0 C0 -70 -20 -120 -50 -160 M0 0 C10 -60 -10 -120 -30 -170" stroke="{SAND}" stroke-width="7" fill="none"{RC}/></g>'
    arrows = (f'<path d="M80 360 C180 330 300 390 420 350" stroke="{W}" stroke-width="10" fill="none"{RC}/><path d="M400 330 L430 350 L400 372" stroke="{W}" stroke-width="10" fill="none"{RC}/>'
              f'<path d="M460 460 C360 430 240 490 120 450" stroke="{BLUE}" stroke-width="10" fill="none"{RC}/><path d="M140 430 L110 450 L140 472" stroke="{BLUE}" stroke-width="10" fill="none"{RC}/>')
    return svg(defs(p, True), nen_cat(p, 620, True), g("grass", grass), g("arrows", arrows), g("fog", suong(500, 3, 0.18)))


def c_len_dinh(p="ld"):
    line = "".join(bo(p, x, y, 0.55, "stand") for x, y in ((70, 860), (140, 800), (205, 740), (260, 690), (310, 650)))
    return svg(defs(p, True), nen_cat(p, 620, True), g("beetles", line), g("fog", suong(420, 5, 0.22)))


def c_goc(p="gc"):
    arc = (f'<path d="M180 640 L460 640" stroke="{W}" stroke-width="5" stroke-dasharray="14 10"/><path d="M180 640 L438 530" stroke="{W}" stroke-width="5" stroke-dasharray="14 10"/>'
           f'<path d="M380 640 A200 200 0 0 0 364 566" stroke="{SAND}" stroke-width="8" fill="none"{RC}/>')
    wind = "".join(f'<path d="M520 {300 + i * 60} L400 {320 + i * 60}" stroke="{W}" stroke-width="6" stroke-dasharray="16 12" stroke-opacity="0.8"{RC}/>' for i in range(4))
    return svg(defs(p), nen_cat(p, 640), g("wind", wind, suong(330, 4, 0.3)), g("beetle", bo(p, 200, 650, 1.8, "head")), g("arc", arc))


def kl_lung(p, stage):
    inner = f'<rect x="40" y="200" width="460" height="480" fill="{NAVY}"/>'
    inner += "".join(f'<path d="M40 {y} C200 {y - 30} 340 {y - 30} 500 {y}" stroke="{GR3}" stroke-width="16" fill="none"/>' for y in range(260, 700, 70))
    inner += f'<path d="M60 240 C180 210 300 210 420 240" stroke="{W}" stroke-width="16" fill="none" stroke-opacity="0.3"{RC}/>'
    small = "".join(f'<circle cx="{(i * 83) % 420 + 60}" cy="{(i * 57) % 380 + 240}" r="{4 + i % 3}" fill="{W}" fill-opacity="0.85"/>' for i in range(40))
    big = "".join(giot(x, y, 16, BLUE) for x, y in ((160, 360), (310, 330), (230, 500), (400, 470)))
    if stage == 1:
        layers = g("small", small) + g("big", big)
    else:
        path = f'<path d="M140 300 C200 380 280 450 360 530" stroke="{BLUE}" stroke-width="10" fill="none" stroke-dasharray="18 14" stroke-opacity="0.8"{RC}/>'
        mouth = f'<ellipse cx="390" cy="560" rx="60" ry="46" fill="{GR3}" stroke="{GR1}" stroke-width="6"/><path d="M360 590 L340 620 M420 590 L440 620" stroke="{GR1}" stroke-width="8" stroke-linecap="round"/><path d="M385 600 L410 620" stroke="{GR2}" stroke-width="8"{RC}/>'
        layers = g("small", small) + g("path", path) + g("mouth", mouth) + g("big", giot(300, 470, 22, BLUE))
    return inner, layers


def c_kl(p, stage):
    inner, layers = kl_lung(p, stage)
    clip, body, frame = kinh_lup(p, inner + layers)
    return svg(defs(p), clip, nen_cat(p, 700), g("beetle", bo(p, 270, 860, 1.0, "head", True)), g("lens", body, frame))


def c_giot_to(p="gt"):
    return svg(defs(p), nen_cat(p, 640), g("beetle", bo(p, 200, 660, 2.0, "stand")), g("drop", giot(420, 560, 58, BLUE)))


def c_20lit(p="hl"):
    person = f'<circle cx="110" cy="300" r="42" fill="{GR3}"/><path d="M50 620 L60 380 C60 350 160 350 160 380 L170 620Z" fill="{GR3}"/>'
    bottles = ""
    for i in range(20):
        x, y = 210 + (i % 5) * 62, 340 + (i // 5) * 110
        bottles += f'<rect x="{x}" y="{y}" width="44" height="90" rx="10" fill="{BLUE}" fill-opacity="0.7"/><rect x="{x}" y="{y}" width="44" height="90" rx="10" fill="none" stroke="{W}" stroke-width="3"/><rect x="{x + 14}" y="{y - 12}" width="16" height="14" fill="{W}"/>'
    return svg(defs(p), nen_cat(p, 740), g("person", person), g("bottles", bottles))


def buong(p, done=False):
    box = f'<rect x="30" y="240" width="480" height="440" rx="16" fill="{W}" fill-opacity="0.25"/><rect x="30" y="240" width="480" height="440" rx="16" fill="none" stroke="{W}" stroke-width="8"/>'
    floor = f'<rect x="36" y="530" width="468" height="12" fill="{SAND2}"/><rect x="36" y="640" width="468" height="34" fill="{SAND2}"/>'
    fog = suong(330, 5, 0.35)
    beetles = (bo(p, 110, 520, 0.75, "stand").replace(f'url(#{p}shell)', GR2) + bo(p, 330, 520, 0.75, "stand").replace(f'url(#{p}shell)', BROWN)
               + bo(p, 110, 630, 0.75, "stand").replace(f'url(#{p}shell)', GR3) + bo(p, 330, 630, 0.85, "head", True))
    parts = [defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect y="700" width="540" height="260" fill="{BROWN}"/>', g("box", box, floor), g("fog", fog), g("beetles", beetles)]
    if done:
        parts.append(g("tick", tich(250, 600, 0.8)))
    return svg(*parts)


def c_han(p="hh"):
    left = f'<path d="M0 760 C80 640 200 620 260 700 L270 960 L0 960Z" fill="url(#{p}dune)"/>' + bo(p, 140, 690, 0.5, "stand").replace(f'url(#{p}shell)', GR1)
    right = f'<path d="M270 700 C330 600 460 610 540 700 L540 960 L270 960Z" fill="url(#{p}dune)"/>' + "".join(bo(p, x, y, 0.45, "stand") for x, y in ((320, 700), (380, 670), (440, 665), (500, 690), (350, 760), (420, 740), (480, 770)))
    div = f'<path d="M270 200 L270 960" stroke="{W}" stroke-width="6" stroke-dasharray="18 14" stroke-opacity="0.8"/>'
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/><circle cx="130" cy="260" r="60" fill="{SAND}"/>', g("left", left), g("right", right), div)


def c_bo_luoi(p="bl"):
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}sky)"/>', g("fog", suong(300, 7, 0.35)),
               f'<path d="M0 760 C80 660 200 640 270 700 L270 960 L0 960Z" fill="url(#{p}dune)"/><path d="M270 700 L380 520 L540 640 L540 960 L270 960Z" fill="{ROCK}"/>',
               g("beetle", bo(p, 140, 720, 1.1, "head", True)), g("net", luoi_hung(320, 420, 180, 140)))


def c_ca_ngua(p="cn"):
    o = f'<rect width="540" height="960" fill="{SEA2}"/>' + "".join(f'<circle cx="{(i * 89) % 520}" cy="{(i * 131) % 900}" r="{4 + i % 4}" fill="{W}" fill-opacity="0.3"/>' for i in range(16))
    horse = (f'<g transform="translate(260 480)">'
             f'<path d="M20 -200 C80 -210 90 -150 50 -130 C90 -100 100 -20 60 40 C40 80 40 130 70 160 C100 190 60 230 30 200 C0 170 -20 120 0 60 C-60 40 -60 -60 0 -120 C-20 -160 -10 -200 20 -200Z" fill="{ORG}"/>'
             f'<ellipse cx="20" cy="-20" rx="56" ry="70" fill="{SAND}" fill-opacity="0.8"/>'
             f'<path d="M50 -180 L120 -170 L118 -156 L52 -160Z" fill="{ORG}"/><circle cx="40" cy="-180" r="8" fill="{NAVY}"/></g>')
    return svg(o, g("horse", horse), g("bubbles", "".join(f'<circle cx="{350 + i * 20}" cy="{300 - i * 40}" r="{8 - i}" fill="{W}" fill-opacity="0.6"/>' for i in range(4))))


S = {"A-BO-CHONG": c_bo_chong(), "A-SA-MAC": c_sa_mac(), "A-HOI-BO": c_hoi(), "A-LUOI-NUI": c_luoi_nui(), "A-BIEN-SUONG": c_bien(),
     "A-LICH": c_lich(), "A-DEM-CHUI": c_dem_chui(), "A-GIO": c_gio(), "A-LEN-DINH": c_len_dinh(), "A-GOC-23": c_goc(),
     "A-KL-SUONG": c_kl("ks", 1), "A-KL-MIENG": c_kl("km", 2), "A-GIOT-TO": c_giot_to(), "A-20-LIT": c_20lit(),
     "A-BUONG": buong("bu"), "A-BUONG-KQ": buong("bk", True), "A-HAN": c_han(), "A-LUOI-MAROC": c_luoi_nui("lm", True),
     "A-BO-LUOI": c_bo_luoi(), "A-CA-NGUA": c_ca_ngua()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-BO-CHONG": [_B("fog", 40, 0, 2.0), _B("fog2", 30, 0, 1.6), _B("beetle", 6, 0, 1.2)],
    "A-SA-MAC": [_P("sun", 0.6, 1.4), _B("gauge", 8, 0, 1.2)],
    "A-HOI-BO": [_B("q", 24, 0, 0.9), _B("beetle", 6, 0, 1.0)],
    "A-LUOI-NUI": [_B("fog", 40, 0, 1.8), _B("nets", 4, 0, 1.4)],
    "A-BIEN-SUONG": [_B("fog", 50, 0, 1.6), _P("wind", 0.3, 0.8), _T("cold", 0.4, 0.7)],
    "A-LICH": [_P("drop", 0.3, 0.8), _B("cal", 6, 0, 1.4)],
    "A-DEM-CHUI": [_B("beetles", 14, 0, 0.8), _T("stars", 0.3, 0.9)],
    "A-GIO": [_B("grass", 16, 40, 0.8), _P("arrows", 0.3, 0.8), _B("fog", 30, 0, 1.6)],
    "A-LEN-DINH": [_B("beetles", 12, 30, 0.7), _B("fog", 30, 0, 1.6)],
    "A-GOC-23": [_P("arc", 0.4, 0.9), _B("wind", 30, 0, 0.8), _B("beetle", 4, 0, 1.2)],
    "A-KL-SUONG": [_T("small", 0.3, 0.6), _P("big", 0.4, 1.0), _B("lens", 6, 0, 1.4)],
    "A-KL-MIENG": [_B("big", 60, 50, 1.0), _P("path", 0.3, 0.8), _B("lens", 6, 0, 1.4)],
    "A-GIOT-TO": [_B("drop", 16, 0, 0.9), _B("beetle", 6, 0, 1.2)],
    "A-20-LIT": [_T("bottles", 0.6, 0.9), _B("person", 6, 0, 1.4)],
    "A-BUONG": [_B("fog", 40, 0, 1.6), _B("beetles", 6, 0, 1.0)],
    "A-BUONG-KQ": [_P("tick", 0.4, 0.8), _B("fog", 40, 0, 1.6), _B("beetles", 6, 0, 1.0)],
    "A-HAN": [_B("right", 8, 0, 1.0), _P("left", 0.5, 1.4)],
    "A-LUOI-MAROC": [_B("drips", 40, 0, 0.8), _B("fog", 40, 0, 1.8), _T("tank", 0.8, 1.0)],
    "A-BO-LUOI": [_B("fog", 50, 0, 1.8), _B("beetle", 6, 0, 1.2), _B("net", 4, 0, 1.4)],
    "A-CA-NGUA": [_B("horse", 14, 0, 1.2), _B("bubbles", 40, 0, 1.0)],
}
