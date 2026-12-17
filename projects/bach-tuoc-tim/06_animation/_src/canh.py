"""Cảnh (kind=scene) cho 'Bạch tuộc bơi thì tim ngừng đập'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient + độ trong suốt.
Một mạch hình: đáy biển → bạch tuộc phụt nước → kính lúp nhìn vào thân (3 tim, mạch bị ép) → ống nước tưới cây (ví dụ đời thường) → bò trên đáy."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from bt import bach_tuoc, bt_defs  # noqa: E402

SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, GRASS3, ORG, BLUE, SEA, SEA2, NAVY = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#5AA84C", "#2F7A3A", "#7CC36A", "#FF7A2F", "#3FA7E0", "#1F7FC4", "#145A9E", "#0A2A66"
W, RED, RED_D, GR1, GR2, GR3, LAKE, SKY = "#FFFFFF", "#E0362B", "#A8231B", "#B4B4BC", "#8C8C94", "#5E5E66", "#4A98D6", "#8AA6CF"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="0.5" stop-color="{SEA}"/><stop offset="1" stop-color="{SEA2}"/></linearGradient>'
            f'<linearGradient id="{p}sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<linearGradient id="{p}ray" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{W}" stop-opacity="0.35"/><stop offset="1" stop-color="{W}" stop-opacity="0"/></linearGradient>'
            + bt_defs(p) + '</defs>')


def nuoc(p, bed=780):
    o = f'<rect width="540" height="960" fill="url(#{p}sea)"/>'
    o += "".join(f'<path d="M{x} 0 L{x + 60} 0 L{x + 160} {bed} L{x + 90} {bed}Z" fill="url(#{p}ray)"/>' for x in (40, 230, 400))
    if bed < 960:
        o += f'<path d="M0 {bed + 20} C140 {bed - 10} 300 {bed + 30} 540 {bed} L540 960 L0 960Z" fill="url(#{p}sand)"/>'
        o += "".join(f'<ellipse cx="{x}" cy="{bed + 70 + (x * 7) % 60}" rx="14" ry="5" fill="{SAND2}"/>' for x in range(30, 540, 90))
    return o


def bong(n=6, seed=1):
    return "".join(f'<circle cx="{(i * 97 + seed * 53) % 520 + 10}" cy="{(i * 151 + seed * 31) % 700 + 100}" r="{4 + (i + seed) % 5}" fill="{W}" fill-opacity="0.35"/>' for i in range(n))


def san_ho(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M0 0 L0 -90 M0 -50 L-40 -110 M0 -70 L36 -130 M-40 -110 L-60 -150 M36 -130 L30 -170" stroke="{ORG}" stroke-width="16" fill="none"{RC}/>'
            f'<path d="M60 0 C40 -60 90 -80 70 -140 M60 0 C80 -50 120 -60 110 -110" stroke="{GRASS}" stroke-width="10" fill="none"{RC}/>'
            f'<ellipse cx="-70" cy="-6" rx="46" ry="30" fill="{GRASS2}"/><ellipse cx="-78" cy="-16" rx="28" ry="12" fill="{GRASS3}" fill-opacity="0.6"/></g>')


def ecg(x, y, w, h, mode="flat", col=W):
    """Đường nhịp tim. mode: beat | flat | stop (nhấp nhô rồi phẳng) | big."""
    seg = w / 4
    def beat(x0, a):
        return f"L{x0 + seg * 0.3:.0f} {y} L{x0 + seg * 0.4:.0f} {y - a:.0f} L{x0 + seg * 0.5:.0f} {y + a * 0.4:.0f} L{x0 + seg * 0.6:.0f} {y} L{x0 + seg:.0f} {y}"
    d = f"M{x} {y} "
    for i in range(4):
        x0 = x + i * seg
        if mode == "beat" or (mode == "stop" and i < 2):
            d += beat(x0, h)
        elif mode == "big":
            d += beat(x0, h * 1.9)
        else:
            d += f"L{x0 + seg:.0f} {y}"
    return f'<path d="{d}" stroke="{col}" stroke-width="7" fill="none"{RC}/>'


def man_hinh(x, y, w, h, mode):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="18" fill="{NAVY}" stroke="{GR3}" stroke-width="8"/>'
            + "".join(f'<path d="M{x + 10} {y + h * k / 4:.0f} L{x + w - 10} {y + h * k / 4:.0f}" stroke="{GRASS}" stroke-width="2" stroke-opacity="0.3"/>' for k in (1, 2, 3))
            + ecg(x + 16, y + h * 0.58, w - 32, h * 0.3, mode, GRASS3))


def tia_phut(x, y, length=180, dir_=-1):
    return "".join(f'<path d="M{x} {y + dy} L{x + dir_ * length * (1 - abs(dy) / 60):.0f} {y + dy * 2}" stroke="{W}" stroke-width="{10 - abs(dy) / 8:.0f}" stroke-opacity="0.55" stroke-dasharray="26 16"{RC}/>' for dy in (-24, 0, 24))


def kinh_lup(p, inner, cx=270, cy=420, r=215, bg=None):
    clip = f'<defs><clipPath id="{p}kl"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    base = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{bg or RED_D}"/>'
    ring = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GR3}" stroke-width="22"/><circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="none" stroke="{W}" stroke-width="5" stroke-opacity="0.6"/>'
    hdl = f'<path d="M{cx + r * 0.7:.0f} {cy + r * 0.7:.0f} L{cx + r * 0.7 + 80:.0f} {cy + r * 0.7 + 100:.0f}" stroke="{BROWN_D}" stroke-width="40"{RC}/>'
    glare = f'<path d="M{cx - r * 0.6:.0f} {cy - r * 0.35:.0f} A{r * 0.75:.0f} {r * 0.75:.0f} 0 0 1 {cx - r * 0.2:.0f} {cy - r * 0.7:.0f}" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.45"{RC}/>'
    return clip, base + f'<g clip-path="url(#{p}kl)">{inner}</g>', hdl + ring + glare


def tim(x, y, s=1.0, col=RED, flat=False):
    if flat:
        return f'<g transform="translate({x} {y}) scale({s})"><path d="M0 14 C-34 2 -30 -14 -12 -14 C-4 -14 0 -9 0 -8 C0 -9 4 -14 12 -14 C30 -14 34 2 0 14Z" fill="{RED_D}" stroke="{W}" stroke-width="4" stroke-dasharray="7 5" stroke-opacity="0.7"/></g>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 34 C-56 2 -50 -40 -18 -40 C-6 -40 0 -32 0 -28 C0 -32 6 -40 18 -40 C50 -40 56 2 0 34Z" fill="{col}"/>'
            f'<ellipse cx="-20" cy="-22" rx="12" ry="8" fill="{W}" fill-opacity="0.5"/></g>')


def mang(x, y, flip=1):
    return (f'<g transform="translate({x} {y}) scale({flip} 1)">' + "".join(f'<path d="M0 {i * 16} C30 {i * 16 - 10} 60 {i * 16 - 6} 80 {i * 16 + 4}" stroke="{ORG}" stroke-width="10" fill="none"{RC}/>' for i in range(6)) + '</g>')


def mach(d, col=BLUE, w=16, squeezed=False):
    if squeezed:
        return f'<path d="{d}" stroke="{col}" stroke-width="{w * 0.3:.0f}" fill="none"{RC}/><path d="{d}" stroke="{NAVY}" stroke-width="{w + 10}" fill="none" stroke-opacity="0.25"{RC}/>'
    return f'<path d="{d}" stroke="{col}" stroke-width="{w}" fill="none"{RC}/><path d="{d}" stroke="{W}" stroke-width="{w * 0.25:.0f}" fill="none" stroke-opacity="0.45" stroke-dasharray="14 18"{RC}/>'


def than_trong(p, state):
    """Mặt cắt trong thân (trong kính lúp). state: tim3 | mang | ep | xep | ve."""
    o = f'<rect x="0" y="150" width="540" height="560" fill="{RED_D}"/>' + "".join(f'<circle cx="{(i * 89) % 540}" cy="{(i * 67) % 540 + 160}" r="{10 + i % 4 * 6}" fill="{RED}" fill-opacity="0.35"/>' for i in range(18))
    veinL, veinR = "M60 640 C110 560 150 520 180 470", "M480 640 C430 560 390 520 360 470"
    art = "M270 380 C270 300 250 260 220 220 M270 380 C270 300 290 260 320 220"
    sq = state in ("ep", "xep")
    layers = {}
    layers["vessels"] = mach(veinL, BLUE, 18, sq) + mach(veinR, BLUE, 18, sq) + mach(art, BLUE, 14) + mach("M190 450 C220 420 240 410 250 400", BLUE, 12, sq) + mach("M350 450 C320 420 300 410 290 400", BLUE, 12, sq)
    layers["gills"] = mang(110, 410, -1) + mang(430, 410, 1)
    small = tim(180, 470, 0.55) + tim(360, 470, 0.55)
    big = tim(270, 400, 1.15) if state != "xep" else tim(270, 400, 2.2, flat=True)
    layers["hearts"] = small + big
    if sq:
        layers["squeeze"] = (f'<path d="M40 180 L120 300 M500 180 L420 300 M40 700 L120 600 M500 700 L420 600" stroke="{W}" stroke-width="14" stroke-opacity="0.8"{RC}/>'
                             f'<path d="M100 300 L120 300 L120 280 M440 300 L420 300 L420 280 M100 600 L120 600 L120 620 M440 600 L420 600 L420 620" stroke="{W}" stroke-width="10" fill="none" stroke-opacity="0.8"{RC}/>')
    if state in ("mang", "ve"):
        layers["flow"] = "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{W}" fill-opacity="0.85"/>' for x, y in ((90, 600), (140, 520), (450, 600), (400, 520), (240, 280), (300, 280), (250, 230)))
    return o, layers


def c_kl(p, state, oct_pose="float", heart=None):
    o, layers = than_trong(p, state)
    inner = o + "".join(layers[k] for k in ("gills", "vessels", "hearts", "squeeze", "flow") if k in layers)
    clip, body, frame = kinh_lup(p, inner)
    oct_ = bach_tuoc(p, 270, 640, 2.3, oct_pose, squeeze=state in ("ep", "xep"), rot=0)
    parts = [defs(p), clip, nuoc(p, 820), g("oct", oct_), g("lens", body, frame)]
    if state in ("xep",):
        parts.append(g("ecg", f'<rect x="300" y="700" width="200" height="90" rx="14" fill="{NAVY}" fill-opacity="0.85"/>', ecg(316, 750, 168, 26, "flat", GRASS3)))
    if state == "ve":
        parts.append(g("ecg", f'<rect x="300" y="700" width="200" height="90" rx="14" fill="{NAVY}" fill-opacity="0.85"/>', ecg(316, 750, 168, 26, "beat", GRASS3)))
    return svg(*parts)


# ---------------- cảnh ----------------
def c_phut(p="ph"):
    return svg(defs(p), nuoc(p, 860), g("bubbles", bong(10, 1)), g("jet", tia_phut(40, 440, 200, -1)), g("oct", bach_tuoc(p, 360, 440, 1.05, "swim", True, rot=90)),
               g("ecg", f'<rect x="250" y="600" width="190" height="96" rx="16" fill="{NAVY}" fill-opacity="0.85"/>', ecg(262, 654, 166, 26, "stop", GRASS3)))


def c_may_do(p="md"):
    return svg(defs(p), nuoc(p, 860), g("bubbles", bong(8, 2)), g("screen", man_hinh(50, 170, 440, 260, "stop")),
               g("oct", tia_phut(130, 660, 130, -1), bach_tuoc(p, 380, 660, 0.8, "swim", True, rot=90)))


def c_hoi(p="hb"):
    return svg(defs(p), nuoc(p, 840), san_ho(430, 860, 0.8), g("oct", bach_tuoc(p, 230, 640, 1.15, "float", heart="flat")), g("bubbles", bong(6, 3)))


def c_bo(p="bo", heart=False):
    parts = [defs(p), nuoc(p, 700), san_ho(420, 760, 1.0), san_ho(70, 800, 0.6), g("oct", bach_tuoc(p, 240, 690, 1.0, "crawl", heart="beat" if heart else None)), g("bubbles", bong(6, 4))]
    return svg(*parts)


def c_tim_day(p="td"):
    H = "M270 640 C90 520 100 330 200 320 C240 316 262 340 270 360 C278 340 300 316 340 320 C440 330 450 520 270 640Z"
    bag = (f'<defs><clipPath id="{p}hc"><path d="{H}"/></clipPath></defs><path d="{H}" fill="{W}" fill-opacity="0.25" stroke="{RED}" stroke-width="14"/>')
    fill = (f'<g clip-path="url(#{p}hc)"><rect x="80" y="400" width="380" height="260" fill="{RED}"/><path d="M80 400 C160 380 220 420 300 400 C380 380 420 410 460 400" stroke="{W}" stroke-width="8" fill="none" stroke-opacity="0.5"/></g>'
            f'<path d="M190 380 C200 350 220 340 240 344" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.6"{RC}/>')
    vin = mach("M60 200 C120 220 180 250 220 280", BLUE, 22) + mach("M480 200 C420 220 360 250 320 280", BLUE, 22)
    vout = mach("M270 640 L270 790", BLUE, 22)
    return svg(defs(p), nuoc(p, 960), g("veins", vin, vout), g("heart", bag), g("fill", fill), g("drops", "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{W}" fill-opacity="0.8"/>' for x, y in ((100, 214), (160, 240), (440, 214), (380, 240)))))


def c_hut_bop(p="hp"):
    inflow = "".join(f'<path d="M{430 + i * 20} {300 + i * 40} C{380} {330 + i * 30} {340} {370 + i * 20} {310} {400 + i * 10}" stroke="{W}" stroke-width="7" fill="none" stroke-opacity="0.6" stroke-dasharray="16 12"{RC}/>' for i in range(3))
    return svg(defs(p), nuoc(p, 860), g("inflow", inflow), g("jet", tia_phut(160, 520, 140, -1)), g("oct", bach_tuoc(p, 270, 600, 1.05, "float", squeeze=True)), g("bubbles", bong(6, 5)))


def c_lao(p="la"):
    trail = "".join(f'<circle cx="{40 + i * 22}" cy="{500 + (i % 3 - 1) * 20}" r="{4 + i % 3 * 2}" fill="{W}" fill-opacity="{0.2 + i * 0.03:.2f}"/>' for i in range(10))
    arrow = f'<path d="M180 330 L420 330" stroke="{W}" stroke-width="14"{RC}/><path d="M390 300 L430 330 L390 360" stroke="{W}" stroke-width="14" fill="none"{RC}/>'
    return svg(defs(p), nuoc(p, 880), g("trail", trail, tia_phut(110, 520, 150, -1)), g("oct", bach_tuoc(p, 400, 520, 0.95, "swim", True, rot=90)), g("arrow", arrow))


def c_cot(p="ct"):
    bars = (f'<rect x="90" y="320" width="140" height="390" rx="16" fill="{RED}"/><rect x="100" y="330" width="40" height="370" rx="12" fill="{W}" fill-opacity="0.25"/>'
            f'<rect x="310" y="690" width="140" height="20" rx="8" fill="{BLUE}"/><path d="M60 712 L480 712" stroke="{W}" stroke-width="6"/>')
    icons = bach_tuoc(p, 160, 830, 0.42, "float", squeeze=True) + mach("M330 790 C360 820 400 820 430 790", BLUE, 16)
    return svg(defs(p), nuoc(p, 960), g("bars", bars), g("icons", icons))


def c_ong_nuoc(p="on"):
    bg = (f'<rect width="540" height="960" fill="{SKY}"/><rect y="520" width="540" height="440" fill="{GRASS}"/><rect y="520" width="540" height="40" fill="{GRASS3}"/>'
          + "".join(f'<path d="M{x} 560 l-6 -24 M{x + 8} 560 l4 -22" stroke="{GRASS2}" stroke-width="4"{RC}/>' for x in range(20, 540, 46))
          + f'<rect x="20" y="300" width="110" height="230" fill="{BROWN}"/><rect x="40" y="330" width="34" height="60" fill="{SKY}"/>')
    hose = f'<path d="M40 640 C150 600 190 760 300 720 C340 690 350 640 380 640" stroke="{GRASS2}" stroke-width="24" fill="none"{RC}/><path d="M40 640 C150 600 190 760 300 720 C340 690 350 640 380 640" stroke="{GRASS3}" stroke-width="7" fill="none" stroke-opacity="0.7"{RC}/>'
    nozzle = f'<rect x="372" y="624" width="56" height="32" rx="8" fill="{ORG}"/>'
    water = "".join(f'<circle cx="{434 + i * 4}" cy="{676 + i * 30}" r="{6 - i}" fill="{BLUE}"/>' for i in range(3))
    dep = (f'<g transform="translate(200 712)"><path d="M-10 -330 L-6 -40 M40 -330 L44 -40" stroke="{NAVY}" stroke-width="44"{RC}/>'
           f'<path d="M-30 -340 L64 -340" stroke="{NAVY}" stroke-width="60"{RC}/><ellipse cx="0" cy="-20" rx="34" ry="18" fill="{SAND}"/><ellipse cx="56" cy="-20" rx="34" ry="18" fill="{SAND}"/>'
           f'<ellipse cx="0" cy="0" rx="52" ry="20" fill="{BROWN_D}"/><ellipse cx="58" cy="0" rx="52" ry="20" fill="{BROWN_D}"/></g>')
    stop = f'<path d="M380 540 L430 590 M430 540 L380 590" stroke="{RED}" stroke-width="12"{RC}/>'
    return svg(bg, g("hose", hose, nozzle), g("water", water, stop), g("dep", dep))


def c_lo_lung(p="ll"):
    return svg(defs(p), nuoc(p, 860), g("bubbles", bong(8, 6)), g("oct", bach_tuoc(p, 260, 640, 1.15, "float", blink=False)), g("blink", bach_tuoc(p, 260, 640, 1.15, "float", blink=True)))


def c_oxy(p="ox", far=False):
    o = [defs(p), nuoc(p, 800)]
    tank = f'<rect x="60" y="180" width="80" height="320" rx="20" fill="{NAVY}" fill-opacity="0.8" stroke="{W}" stroke-width="6"/>'
    level = f'<rect x="72" y="{430 if not far else 476}" width="56" height="{58 if not far else 12}" rx="10" fill="{GRASS3}"/>'
    if not far:
        o += [g("tank", tank), g("level", level), g("jet", tia_phut(170, 600, 120, -1)), g("oct", bach_tuoc(p, 420, 600, 0.8, "swim", True, rot=90))]
    else:
        ruler = f'<path d="M30 860 L510 860" stroke="{W}" stroke-width="8"/>' + "".join(f'<path d="M{30 + i * 96} 846 L{30 + i * 96} 874" stroke="{W}" stroke-width="6"/>' for i in range(6))
        path = f'<path d="M60 600 C160 560 260 560 360 620" stroke="{W}" stroke-width="6" fill="none" stroke-dasharray="14 12" stroke-opacity="0.8"{RC}/>'
        o += [g("tank", tank), g("level", level), g("ruler", ruler), g("path", path), g("oct", bach_tuoc(p, 390, 720, 0.7, "float"))]
    return svg(*o)


def c_chia(p="cd"):
    top = f'<g>{tia_phut(70, 260, 100, -1)}{bach_tuoc(p, 280, 260, 0.6, "swim", True, rot=90)}</g>'
    bot = bach_tuoc(p, 210, 820, 0.6, "crawl")
    div = f'<path d="M0 480 L540 480" stroke="{W}" stroke-width="6" stroke-dasharray="18 14" stroke-opacity="0.8"/>'
    return svg(defs(p), nuoc(p, 830), div, g("top", top, tim(420, 250, 0.9, flat=True)), g("bot", bot), g("heart", tim(420, 720, 1.0)))


def c_thoat(p="th"):
    ca = (f'<g transform="translate(110 360)"><path d="M-120 0 C-60 -80 80 -80 120 0 C80 80 -60 80 -120 0Z" fill="{GR2}"/><path d="M-120 0 L-180 -50 L-170 0 L-180 50Z" fill="{GR3}"/>'
          f'<path d="M40 30 L110 12" stroke="{W}" stroke-width="6"/><circle cx="70" cy="-16" r="12" fill="{W}"/><circle cx="74" cy="-16" r="6" fill="{NAVY}"/><path d="M-60 -60 C-20 -40 20 -40 60 -60" stroke="{GR1}" stroke-width="8" fill="none" stroke-opacity="0.6"/></g>')
    ink = "".join(f'<circle cx="{280 + (i * 37) % 120}" cy="{520 + (i * 53) % 140}" r="{40 + i % 3 * 18}" fill="{NAVY}" fill-opacity="0.75"/>' for i in range(8))
    return svg(defs(p), nuoc(p, 860), g("fish", ca), g("ink", ink), g("oct", tia_phut(330, 420, 90, -1), bach_tuoc(p, 400, 300, 0.6, "swim", True, rot=55)))


def c_ca_ngua(p="cn"):
    o = f'<rect width="540" height="960" fill="{SEA2}"/>' + "".join(f'<circle cx="{(i * 89) % 520}" cy="{(i * 131) % 900}" r="{4 + i % 4}" fill="{W}" fill-opacity="0.3"/>' for i in range(16))
    horse = (f'<g transform="translate(260 480)">'
             f'<path d="M20 -200 C80 -210 90 -150 50 -130 C90 -100 100 -20 60 40 C40 80 40 130 70 160 C100 190 60 230 30 200 C0 170 -20 120 0 60 C-60 40 -60 -60 0 -120 C-20 -160 -10 -200 20 -200Z" fill="{ORG}"/>'
             f'<ellipse cx="20" cy="-20" rx="56" ry="70" fill="{SAND}" fill-opacity="0.8"/>'
             f'<path d="M50 -180 L120 -170 L118 -156 L52 -160Z" fill="{ORG}"/><circle cx="40" cy="-180" r="8" fill="{NAVY}"/></g>')
    return svg(o, g("horse", horse), g("bubbles", "".join(f'<circle cx="{350 + i * 20}" cy="{300 - i * 40}" r="{8 - i}" fill="{W}" fill-opacity="0.6"/>' for i in range(4))))


S = {"A-PHUT": c_phut(), "A-MAY-DO": c_may_do(), "A-HOI-BT": c_hoi(), "A-BO": c_bo(), "A-KL-3TIM": c_kl("k3", "tim3"),
     "A-KL-MANG": c_kl("km", "mang"), "A-TIM-DAY": c_tim_day(), "A-HUT-BOP": c_hut_bop(), "A-LAO": c_lao(), "A-KL-EP": c_kl("ke", "ep"),
     "A-COT": c_cot(), "A-ONG-NUOC": c_ong_nuoc(), "A-KL-XEP": c_kl("kx", "xep"), "A-LO-LUNG": c_lo_lung(), "A-KL-VE": c_kl("kv", "ve"),
     "A-OXY": c_oxy("ox"), "A-VAI-MET": c_oxy("vm", True), "A-BO-TIM": c_bo("bt", True), "A-CHIA-DOI": c_chia(), "A-THOAT": c_thoat(), "A-CA-NGUA": c_ca_ngua()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-PHUT": [_B("oct", 40, 90, 0.9), _P("jet", 0.2, 0.45), _T("bubbles", 0.3, 0.8), _P("ecg", 0.6, 1.2)],
    "A-MAY-DO": [_P("screen", 0.7, 1.0), _B("oct", 30, 90, 0.9), _T("bubbles", 0.3, 0.8)],
    "A-HOI-BT": [_B("oct", 12, 0, 1.6), _T("bubbles", 0.3, 0.8)],
    "A-BO": [_B("oct", 30, 90, 2.0), _T("bubbles", 0.3, 0.9)],
    "A-KL-3TIM": [_P("lens", 0.85, 0.9), _B("oct", 8, 0, 1.6)],
    "A-KL-MANG": [_B("lens", 6, 0, 1.4), _B("oct", 8, 0, 1.6)],
    "A-TIM-DAY": [_P("fill", 0.2, 0.9), _B("drops", 30, 60, 0.9)],
    "A-HUT-BOP": [_P("inflow", 0.3, 0.8), _P("jet", 0.2, 0.5), _B("oct", 10, 0, 0.8)],
    "A-LAO": [_B("oct", 40, 90, 0.8), _P("trail", 0.3, 0.6), _P("arrow", 0.5, 0.8)],
    "A-KL-EP": [_B("lens", 6, 0, 0.7), _B("oct", 8, 0, 0.7)],
    "A-COT": [_P("bars", 0.7, 1.0), _B("icons", 8, 0, 1.2)],
    "A-ONG-NUOC": [_B("dep", 12, 0, 0.8), _P("water", 0.1, 0.8), _B("hose", 4, 0, 1.4)],
    "A-KL-XEP": [_P("ecg", 0.5, 1.0), _B("lens", 4, 0, 1.6)],
    "A-LO-LUNG": [_B("oct", 12, 0, 1.6), _P("blink", 0.0, 1.4), _T("bubbles", 0.3, 0.8)],
    "A-KL-VE": [_P("ecg", 0.4, 0.6), _B("lens", 6, 0, 1.0)],
    "A-OXY": [_P("level", 0.2, 0.6), _B("oct", 30, 90, 0.9), _P("jet", 0.2, 0.45)],
    "A-VAI-MET": [_P("path", 0.3, 0.9), _P("level", 0.1, 0.5), _B("oct", 10, 0, 1.4)],
    "A-BO-TIM": [_B("oct", 30, 90, 2.0), _T("bubbles", 0.3, 0.9)],
    "A-CHIA-DOI": [_B("top", 20, 90, 0.8), _B("bot", 14, 90, 2.0), _P("heart", 0.5, 0.8)],
    "A-THOAT": [_P("ink", 0.4, 0.9), _B("oct", 40, 120, 0.7), _B("fish", 16, 90, 1.0)],
    "A-CA-NGUA": [_B("horse", 14, 0, 1.2), _B("bubbles", 40, 0, 1.0)],
}
