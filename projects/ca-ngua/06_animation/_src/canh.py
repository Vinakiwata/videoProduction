"""Cảnh (kind=scene) cho 'Cá ngựa bố đang đẻ con'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient + độ trong suốt.
Cách dẫn hình tập này: mặt cắt túi phóng to (không dùng kính lúp như các tập trước)."""
import sys
sys.dont_write_bytecode = True
import re as _re
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from cn import cn_defs, ca_ngua, ca_con, trung, sao_bien  # noqa: E402
from sr_gen import chuoi_gen  # noqa: E402

W, SAND, SAND2, BROWN, BROWN_D, ORG, RED, RED_D, NAVY = "#FFFFFF", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
GRASS, GRASS2, GRASS3, BLUE, SEA, SEA2, GR1, GR2, GR3 = "#5AA84C", "#2F7A3A", "#7CC36A", "#3FA7E0", "#1F7FC4", "#145A9E", "#B4B4BC", "#8C8C94", "#5E5E66"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="0.55" stop-color="{SEA}"/><stop offset="1" stop-color="{SEA2}"/></linearGradient>'
            f'<linearGradient id="{p}sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<radialGradient id="{p}wall" cx="0.5" cy="0.5" r="0.5"><stop offset="0.7" stop-color="{SAND}"/><stop offset="0.86" stop-color="{ORG}"/><stop offset="1" stop-color="{RED_D}"/></radialGradient>'
            + cn_defs(p) + '</defs>')


def bien(p, bed=820, grass=True):
    o = f'<rect width="540" height="960" fill="url(#{p}sea)"/>'
    o += "".join(f'<path d="M{x} 0 L{x + 50} 0 L{x + 140} {bed} L{x + 80} {bed}Z" fill="{W}" fill-opacity="0.08"/>' for x in (60, 260, 420))
    o += f'<path d="M0 {bed + 20} C160 {bed - 10} 340 {bed + 30} 540 {bed} L540 960 L0 960Z" fill="url(#{p}sand)"/>'
    if grass:
        for i, x in enumerate(range(10, 540, 42)):
            h = 140 + (i * 37) % 120
            c = GRASS2 if i % 2 else GRASS
            o += f'<path d="M{x} {bed + 30} C{x - 20} {bed - h * 0.4:.0f} {x + 24} {bed - h * 0.7:.0f} {x + 4} {bed - h}" stroke="{c}" stroke-width="12" fill="none"{RC}/>'
    return o


def bong(n=6, seed=1):
    return "".join(f'<circle cx="{(i * 97 + seed * 53) % 520 + 10}" cy="{(i * 151 + seed * 31) % 700 + 120}" r="{4 + (i + seed) % 5}" fill="{W}" fill-opacity="0.35"/>' for i in range(n))


def dan_con(x0, y0, n=18, spread=1.0, seed=0):
    return "".join(ca_con(x0 + ((i * 53 + seed * 17) % 200) * spread, y0 - ((i * 71 + seed * 29) % 300) * spread, 0.9 + (i % 3) * 0.2) for i in range(n))


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def tich(x, y, s=1.0):
    return f'<path d="M{x - 50 * s} {y} L{x - 10 * s} {y + 40 * s} L{x + 60 * s} {y - 40 * s}" stroke="{GRASS3}" stroke-width="{24 * s}" fill="none"{RC}/>'


# ---------------- cảnh ----------------
def dong_con(ox, oy, n=14, reach=1.0, seed=0):
    """Đàn cá con tuôn ra từ miệng túi (ox, oy), toả sang phải và lên trên, tránh vùng đầu bố."""
    o = ""
    for i in range(n):
        t = ((i * 37 + seed * 11) % 100) / 100
        a = -0.45 + ((i * 53 + seed) % 100) / 100 * 0.95  # góc toả: hơi chếch lên tới chếch xuống, luôn thấp hơn đầu bố
        import math
        d = 40 + t * 220 * reach
        o += ca_con(ox + d * math.cos(a), oy + d * math.sin(a), 0.9 + (i % 3) * 0.25)
    return o


def c_de(p="de", belly="full", n=14, reach=0.9):
    dad = ca_ngua(p, 170, 600, 1.55, belly=belly, pouch_open=True)
    r = {"full": 52, "mid": 38}[belly]
    ox, oy = 170 + (14 + r * 0.6) * 1.55, 600 + (30 - r * 1.0) * 1.55
    return svg(defs(p), bien(p), g("bubbles", bong(8, 1)), g("dad", dad), g("babies", dong_con(ox + 10, oy, n, reach)))


def c_hoi(p="hc"):
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 150, 560, 1.15)), g("mom", ca_ngua(p, 390, 560, 1.15, male=False, flip=True)), g("q", hoi(270, 250, 0.9)))


def c_tui(p="tu"):
    ring = f'<circle cx="290" cy="740" r="120" fill="none" stroke="{W}" stroke-width="8" stroke-dasharray="18 14"/>'
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 220, 680, 2.0)), g("ring", ring))


def c_trao(p="tr"):
    # dòng trứng to đi theo vòng cung từ ống đẻ trứng của mẹ (phải) vào miệng túi bố (trái)
    import math
    eggs = ""
    for i in range(7):
        t = i / 6
        x = 282 - t * 56
        y = 664 - math.sin(t * math.pi) * 30 - t * 82
        eggs += trung(x, y, 11)
    tails = f'<path d="M190 820 C240 880 300 880 350 820" stroke="{SAND2}" stroke-width="10" fill="none" stroke-opacity="0.6"{RC}/>'
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 170, 600, 1.2, pouch_open=True)), g("mom", ca_ngua(p, 370, 600, 1.2, male=False, flip=True, mouth_tube=True)), tails, g("eggs", eggs))


def c_khep(p="kh"):
    eggs = "".join(trung(240 + (i % 3) * 22, 610 + (i // 3) * 22, 9) for i in range(6))
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 210, 600, 1.6)), g("eggs", f'<g opacity="0.55">{eggs}</g>'))


def mat_cat(p, mode):
    """Mặt cắt túi phóng to: vòng thành túi dày (gradient), mạch máu đỏ/xanh chằng chịt quanh trứng."""
    o = f'<circle cx="270" cy="470" r="250" fill="url(#{p}wall)"/>'
    vessels = ""
    for k in range(12):
        import math
        a = k * math.pi / 6
        x1, y1 = 270 + 240 * math.cos(a), 470 + 240 * math.sin(a)
        x2, y2 = 270 + 120 * math.cos(a + 0.4), 470 + 120 * math.sin(a + 0.4)
        col = RED if k % 2 else BLUE
        vessels += f'<path d="M{x1:.0f} {y1:.0f} C{(x1 + 270) / 2:.0f} {(y1 + 470) / 2 + 30:.0f} {x2 + 20:.0f} {y2:.0f} {x2:.0f} {y2:.0f}" stroke="{col}" stroke-width="10" fill="none" stroke-opacity="0.85"{RC}/>'
    phoi = {"mach": 0.0, "oxy": 0.2, "nuoi": 0.9, "man": 0.6}[mode]
    eggs = "".join(trung(270 + dx, 470 + dy, 30, phoi) for dx, dy in ((-70, -60), (40, -80), (-90, 50), (20, 20), (90, 70), (-20, 110)))
    layers = {"vessels": vessels, "eggs": eggs}
    if mode == "oxy":
        layers["flow"] = "".join(f'<circle cx="{270 + dx}" cy="{470 + dy}" r="9" fill="{BLUE}"/><circle cx="{270 + dx + 26}" cy="{470 + dy + 14}" r="8" fill="{GR2}"/>' for dx, dy in ((-130, -40), (100, -140), (-150, 90), (140, 20)))
    if mode == "nuoi":
        layers["flow"] = "".join(f'<circle cx="{270 + dx}" cy="{470 + dy}" r="10" fill="{SAND}"/><circle cx="{270 + dx + 22}" cy="{470 + dy - 10}" r="8" fill="{W}"/>' for dx, dy in ((-140, -10), (90, -150), (-120, 140), (150, 60)))
    if mode == "man":
        layers["gauge"] = (f'<g transform="translate(270 850)"><path d="M-160 0 A160 160 0 0 1 160 0" stroke="{GR3}" stroke-width="30" fill="none"/>'
                           f'<path d="M-50 -152 A160 160 0 0 1 50 -152" stroke="{GRASS3}" stroke-width="30" fill="none"/><path d="M0 0 L0 -130" stroke="{NAVY}" stroke-width="10"{RC}/><circle r="16" fill="{NAVY}"/></g>')
    return o, layers


def c_cat(p, mode):
    o, layers = mat_cat(p, mode)
    parts = [defs(p), f'<rect width="540" height="960" fill="{SEA2}"/>', g("wall", o)]
    for k in ("vessels", "eggs", "flow", "gauge"):
        if k in layers:
            parts.append(g(k, layers[k]))
    return svg(*parts)


def c_hormone(p="ho"):
    dots = "".join(f'<circle cx="{170 + (i * 47) % 140}" cy="{420 + (i * 83) % 300}" r="{8 + i % 3 * 3}" fill="{SAND}" fill-opacity="0.85"/>' for i in range(14))
    bottle = (f'<g transform="translate(420 560)"><rect x="-36" y="-50" width="72" height="130" rx="20" fill="{W}"/><rect x="-36" y="10" width="72" height="70" rx="12" fill="{SAND}"/>'
              f'<rect x="-22" y="-86" width="44" height="40" rx="8" fill="{ORG}"/><path d="M-12 -86 C-12 -110 12 -110 12 -86" fill="{SAND2}"/></g>')
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 200, 600, 1.6)), g("dots", dots), g("bottle", bottle))


def meo(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="44" fill="{GR2}"/><circle cx="64" cy="-40" r="34" fill="{GR2}"/>'
            f'<path d="M44 -66 L50 -96 L66 -70Z M76 -70 L92 -96 L94 -62Z" fill="{GR2}"/><circle cx="74" cy="-44" r="5" fill="{NAVY}"/>'
            f'<path d="M-66 -10 C-110 -30 -110 -70 -84 -80" stroke="{GR2}" stroke-width="14" fill="none"{RC}/>'
            + "".join(f'<rect x="{lx}" y="30" width="16" height="36" rx="6" fill="{GR3}"/>' for lx in (-50, -20, 20, 44)) + '</g>')


def c_gen(p="gn"):
    return svg(defs(p), f'<rect width="540" height="960" fill="{SEA2}"/><rect y="560" width="540" height="400" fill="{SEA}"/>',
               g("animals", ca_ngua(p, 140, 420, 0.8), meo(380, 440, 1.0)),
               g("dna", chuoi_gen(140, 720, 220, (3, 6, 9, 12)), chuoi_gen(400, 720, 220, (3, 6, 9, 12))))


def c_me_lua(p="ml"):
    glow = "".join(trung(392 + (i % 2) * 18, 590 + (i // 2) * 18, 8) for i in range(6))
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 160, 600, 1.15)), g("mom", ca_ngua(p, 380, 600, 1.15, male=False, flip=True)), g("eggs", glow))


def c_lich(p="li"):
    cards = ""
    for i, (title_col, belly) in enumerate(((ORG, "thin"), (GRASS3, "full"))):
        x = 50 + i * 240
        cards += f'<rect x="{x}" y="260" width="200" height="380" rx="20" fill="{W}"/><rect x="{x}" y="260" width="200" height="60" rx="20" fill="{title_col}"/><rect x="{x}" y="300" width="200" height="20" fill="{title_col}"/>'
        cards += ca_ngua(p, x + 90, 500, 0.75, belly=belly, pouch_open=(i == 0))
    babies = dan_con(140, 420, 6, 0.4, 2)
    arrow = f'<path d="M250 450 L290 450" stroke="{W}" stroke-width="12"{RC}/><path d="M276 432 L296 450 L276 468" stroke="{W}" stroke-width="12" fill="none"{RC}/>'
    return svg(defs(p), bien(p, 860), g("cards", cards), g("babies", babies), g("arrow", arrow))


def c_vong(p="vg"):
    ring = (f'<path d="M270 260 A190 190 0 0 1 460 450" stroke="{W}" stroke-width="12" fill="none" stroke-dasharray="22 14"{RC}/>'
            f'<path d="M270 640 A190 190 0 0 1 80 450" stroke="{W}" stroke-width="12" fill="none" stroke-dasharray="22 14"{RC}/>'
            f'<path d="M440 420 L462 456 L482 420" stroke="{W}" stroke-width="12" fill="none"{RC}/><path d="M100 480 L78 444 L58 480" stroke="{W}" stroke-width="12" fill="none"{RC}/>')
    return svg(defs(p), bien(p), g("ring", ring), g("pair", ca_ngua(p, 160, 520, 0.85), ca_ngua(p, 390, 520, 0.85, male=False, flip=True)))


def ca_lon(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-130 0 C-70 -80 80 -80 130 0 C80 80 -70 80 -130 0Z" fill="{GR2}"/><path d="M-130 0 L-190 -50 L-180 0 L-190 50Z" fill="{GR3}"/>'
            f'<circle cx="80" cy="-16" r="12" fill="{W}"/><circle cx="84" cy="-16" r="6" fill="{NAVY}"/><path d="M110 18 L134 6" stroke="{NAVY}" stroke-width="6"{RC}/></g>')


def c_song_sot(p="ss"):
    return svg(defs(p), bien(p), g("fish", ca_lon(330, 380, 0.9)), g("babies", dan_con(80, 760, 5, 0.7, 4)), g("bubbles", bong(6, 5)))


def c_chao(p="ch"):
    heart = f'<path d="M400 330 C360 300 360 250 392 250 C404 250 410 260 410 266 C410 260 416 250 428 250 C460 250 460 300 420 330Z" fill="{RED}"/>'
    return svg(defs(p), bien(p), g("dad", ca_ngua(p, 220, 600, 1.6)), g("heart", heart))


def c_ngat(p="ng"):
    return svg(defs(p), bien(p), g("bubbles", bong(10, 7)))


def c_sao(p="sb"):
    clam = (f'<g transform="translate(300 660)"><path d="M-110 0 C-110 -80 110 -80 110 0Z" fill="{GR1}"/><path d="M-110 0 C-110 60 110 60 110 0Z" fill="{GR2}"/>'
            + "".join(f'<path d="M{dx} 0 L{dx * 0.6:.0f} -60" stroke="{GR3}" stroke-width="3"/>' for dx in (-80, -40, 0, 40, 80)) + '</g>')
    stomach = f'<path d="M260 600 C230 640 250 680 300 680 C350 680 360 640 330 600Z" fill="{W}" fill-opacity="0.9"/>'
    return svg(defs(p), bien(p, 760, False), g("clam", clam), g("star", sao_bien(270, 560, 1.4)), g("stomach", stomach))


S = {"A-DE": c_de(), "A-CO-THAT": c_de("ct", "mid", 24, 1.2), "A-HOI-CN": c_hoi(), "A-TUI": c_tui(), "A-TRAO": c_trao(), "A-KHEP": c_khep(),
     "A-CAT-MACH": c_cat("cm", "mach"), "A-CAT-OXY": c_cat("co", "oxy"), "A-CAT-NUOI": c_cat("cn", "nuoi"), "A-CAT-MAN": c_cat("cs", "man"),
     "A-HORMONE": c_hormone(), "A-GEN": c_gen(), "A-ME-LUA": c_me_lua(), "A-LICH": c_lich(), "A-VONG": c_vong(), "A-SONG-SOT": c_song_sot(),
     "A-CHAO": c_chao(), "A-NGAT": c_ngat(), "A-SAO-BIEN": c_sao()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-DE": [_B("babies", 40, 0, 1.2), _B("dad", 10, 0, 0.9), _T("bubbles", 0.3, 0.8)],
    "A-CO-THAT": [_B("babies", 44, 0, 1.0), _B("dad", 12, 0, 0.6)],
    "A-HOI-CN": [_B("q", 22, 0, 0.9), _B("dad", 10, 0, 1.6), _B("mom", 10, 0, 1.4)],
    "A-TUI": [_P("ring", 0.3, 0.8), _B("dad", 8, 0, 1.6)],
    "A-TRAO": [_T("eggs", 0.3, 0.6), _B("dad", 8, 0, 1.4), _B("mom", 8, 0, 1.2)],
    "A-KHEP": [_P("eggs", 0.3, 1.0), _B("dad", 10, 0, 1.6)],
    "A-CAT-MACH": [_P("vessels", 0.5, 0.8), _B("eggs", 6, 0, 1.6)],
    "A-CAT-OXY": [_B("flow", 50, 30, 1.0), _P("vessels", 0.6, 0.9)],
    "A-CAT-NUOI": [_B("flow", 50, 210, 1.0), _B("eggs", 8, 0, 1.2)],
    "A-CAT-MAN": [_B("gauge", 6, 0, 1.0), _B("eggs", 6, 0, 1.6)],
    "A-HORMONE": [_T("dots", 0.3, 0.7), _B("bottle", 10, 0, 1.2), _B("dad", 8, 0, 1.6)],
    "A-GEN": [_P("dna", 0.5, 0.9), _B("animals", 8, 0, 1.6)],
    "A-ME-LUA": [_P("eggs", 0.3, 0.8), _B("mom", 8, 0, 1.4), _B("dad", 8, 0, 1.6)],
    "A-LICH": [_B("babies", 40, 60, 1.0), _P("arrow", 0.3, 0.8)],
    "A-VONG": [_P("ring", 0.4, 0.9), _B("pair", 10, 0, 1.4)],
    "A-SONG-SOT": [_B("fish", 40, 180, 1.4), _B("babies", 30, 60, 1.0)],
    "A-CHAO": [_P("heart", 0.4, 0.7), _B("dad", 12, 0, 1.2)],
    "A-NGAT": [_T("bubbles", 0.3, 0.9)],
    "A-SAO-BIEN": [_P("stomach", 0.4, 0.9), _B("star", 6, 0, 1.6)],
}
