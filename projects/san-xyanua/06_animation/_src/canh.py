"""Cảnh (kind=scene) cho 'Củ sắn bạn luộc có chứa chất sinh ra xyanua'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Cách dẫn hình tập này: tế bào sắn như chiếc két hai ngăn (khác kính lúp, mặt cắt túi các tập trước)."""
import sys
import math
sys.dont_write_bytecode = True
import re as _re

W, SAND, SAND2, BROWN, BROWN_D, ORG, RED, RED_D, NAVY = "#FFFFFF", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
GRASS, GRASS2, GRASS3, BLUE, SEA, SEA2, GR1, GR2, GR3, SKY, SKY2 = "#5AA84C", "#2F7A3A", "#7CC36A", "#3FA7E0", "#1F7FC4", "#145A9E", "#B4B4BC", "#8C8C94", "#5E5E66", "#8AA6CF", "#5B7DB1"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}peel" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN}"/><stop offset="0.5" stop-color="{BROWN_D}"/><stop offset="1" stop-color="{BROWN}"/></linearGradient>'
            f'<radialGradient id="{p}flesh" cx="0.45" cy="0.4" r="0.7"><stop offset="0" stop-color="{W}"/><stop offset="0.8" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></radialGradient>'
            f'<linearGradient id="{p}room" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<linearGradient id="{p}wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN}"/><stop offset="1" stop-color="{BROWN_D}"/></linearGradient>'
            f'<radialGradient id="{p}cell" cx="0.5" cy="0.45" r="0.6"><stop offset="0" stop-color="{W}"/><stop offset="1" stop-color="{GRASS3}"/></radialGradient>'
            f'<radialGradient id="{p}vac" cx="0.4" cy="0.35" r="0.7"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{ORG}"/></radialGradient>'
            f'<radialGradient id="{p}pot" cx="0.35" cy="0.3" r="0.9"><stop offset="0" stop-color="{GR1}"/><stop offset="1" stop-color="{GR3}"/></radialGradient></defs>')


def bep(p, floor=720):
    """Nền bếp quê: tường cát, mặt bàn gỗ."""
    return (f'<rect width="540" height="960" fill="url(#{p}room)"/><rect x="40" y="160" width="160" height="140" rx="10" fill="{SKY}"/><path d="M120 160 L120 300 M40 230 L200 230" stroke="{BROWN}" stroke-width="10"/>'
            f'<rect y="{floor}" width="540" height="{960 - floor}" fill="url(#{p}wood)"/><rect y="{floor}" width="540" height="18" fill="{BROWN_D}"/>')


def cu_san(p, x, y, L=300, s=1.0, rot=0, cut=False, peeled=False):
    """Củ sắn thuôn hai đầu, vỏ nâu có vằn; cut: đầu bẻ lộ ruột trắng có xơ giữa; peeled: ruột trắng toàn thân."""
    body = f'url(#{p}flesh)' if peeled else f'url(#{p}peel)'
    o = f'<path d="M{-L / 2:.0f} 0 C{-L * 0.4:.0f} -62 {L * 0.3:.0f} -70 {L / 2:.0f} -14 C{L * 0.3:.0f} 58 {-L * 0.4:.0f} 62 {-L / 2:.0f} 0Z" fill="{body}"/>'
    if not peeled:
        o += "".join(f'<path d="M{-L / 2 + k * L / 9:.0f} -34 C{-L / 2 + k * L / 9 + 8:.0f} -10 {-L / 2 + k * L / 9 - 4:.0f} 14 {-L / 2 + k * L / 9 + 6:.0f} 34" stroke="{BROWN_D}" stroke-width="3" fill="none" stroke-opacity="0.6"/>' for k in range(1, 9))
        o += f'<path d="M{-L * 0.35:.0f} -26 C{-L * 0.1:.0f} -38 {L * 0.15:.0f} -36 {L * 0.35:.0f} -20" stroke="{SAND2}" stroke-width="6" fill="none" stroke-opacity="0.5"{RC}/>'
    if cut:
        o += f'<ellipse cx="{L / 2 - 6:.0f}" cy="-8" rx="20" ry="52" fill="url(#{p}flesh)" stroke="{BROWN_D}" stroke-width="6"/><circle cx="{L / 2 - 6:.0f}" cy="-6" r="6" fill="{SAND2}"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def khuc_san(x, y, s=1.0, rot=0):
    """Khúc sắn luộc: trụ ngắn vàng ngà, mặt cắt tròn có lõi xơ ở giữa, vệt sáng."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})"><rect x="-60" y="-34" width="120" height="68" rx="20" fill="{SAND}"/>'
            f'<rect x="-60" y="-34" width="120" height="68" rx="20" fill="none" stroke="{SAND2}" stroke-width="5"/>'
            f'<ellipse cx="58" cy="0" rx="18" ry="34" fill="{W}" stroke="{SAND2}" stroke-width="4"/><circle cx="58" cy="0" r="5" fill="{SAND2}"/>'
            f'<path d="M-46 -20 L34 -20" stroke="{W}" stroke-width="8" stroke-opacity="0.7"{RC}/></g>')


def khi(x, y, h=200, w=60, op=0.55, col=GR2):
    o = ""
    for k, dx in enumerate((-w * 0.5, 0, w * 0.5)):
        d = f"M{x + dx:.0f} {y} C{x + dx - 26:.0f} {y - h * 0.3:.0f} {x + dx + 26:.0f} {y - h * 0.6:.0f} {x + dx:.0f} {y - h:.0f}"
        o += f'<path d="{d}" stroke="{col}" stroke-width="{14 - k * 3}" fill="none" stroke-opacity="{op}"{RC}/>'
    return o


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def tich(x, y, s=1.0):
    return f'<path d="M{x - 50 * s} {y} L{x - 10 * s} {y + 40 * s} L{x + 60 * s} {y - 40 * s}" stroke="{GRASS}" stroke-width="{24 * s}" fill="none"{RC}/>'


def cheo(x, y, s=1.0):
    return f'<path d="M{x - 40 * s} {y - 40 * s} L{x + 40 * s} {y + 40 * s} M{x + 40 * s} {y - 40 * s} L{x - 40 * s} {y + 40 * s}" stroke="{RED}" stroke-width="{18 * s}"{RC}/>'


def noi(p, x, y, s=1.0, lid_open=True, steam=True, content="san"):
    o = (f'<g transform="translate({x} {y}) scale({s})"><path d="M-120 -60 L120 -60 L104 60 C100 80 -100 80 -104 60Z" fill="url(#{p}pot)"/>'
         f'<rect x="-136" y="-74" width="272" height="20" rx="10" fill="{GR3}"/><path d="M-150 -40 L-122 -40 M150 -40 L122 -40" stroke="{GR3}" stroke-width="16"{RC}/>')
    if content == "san":
        o += "".join(khuc_san(dx, -76, 0.55, r) for dx, r in ((-60, -10), (0, 6), (60, -4)))
    if lid_open:
        o += f'<g transform="translate(150 -160) rotate(30)"><ellipse cx="0" cy="0" rx="110" ry="18" fill="{GR2}"/><rect x="-16" y="-30" width="32" height="16" rx="6" fill="{GR3}"/></g>'
    else:
        o += f'<ellipse cx="0" cy="-80" rx="130" ry="20" fill="{GR2}"/>'
    o += '</g>'
    if steam:
        o += khi(x, y - 90 * s, 260 * s, 70 * s, 0.55)
    return o


def te_bao(p, x, y, s=1.0, broken=False, react=0.0):
    """Tế bào sắn như két hai ngăn: thành dày (men xanh lam) bao một túi vàng (linamarin). broken: thành vỡ, men tràn vào."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    if not broken:
        o += f'<rect x="-190" y="-170" width="380" height="340" rx="40" fill="url(#{p}cell)" stroke="{GRASS2}" stroke-width="26"/>'
        o += f'<rect x="-120" y="-100" width="240" height="200" rx="60" fill="url(#{p}vac)"/>'
        o += "".join(f'<circle cx="{-80 + (i % 4) * 54}" cy="{-50 + (i // 4) * 50}" r="12" fill="{SAND}" stroke="{ORG}" stroke-width="3"/>' for i in range(12))
        o += "".join(f'<circle cx="{180 * math.cos(a):.0f}" cy="{160 * math.sin(a):.0f}" r="9" fill="{BLUE}"/>' for a in [k * math.pi / 8 for k in range(16)])
        o += f'<rect x="-30" y="-176" width="60" height="16" rx="6" fill="{GR3}"/><circle cx="0" cy="-168" r="6" fill="{SAND}"/>'
    else:
        pieces = [(-120, -110, -20), (110, -120, 25), (-130, 100, 15), (120, 110, -18)]
        for dx, dy, r in pieces:
            o += f'<g transform="translate({dx} {dy}) rotate({r})"><path d="M-70 -30 L70 -40 L60 30 L-60 34Z" fill="url(#{p}cell)" stroke="{GRASS2}" stroke-width="18"/></g>'
        n = 12
        for i in range(n):
            bx, by = -80 + (i % 4) * 54, -50 + (i // 4) * 50
            o += f'<circle cx="{bx}" cy="{by}" r="12" fill="{SAND}" stroke="{ORG}" stroke-width="3"/>'
            ex, ey = bx + (1 - react) * (60 if bx > 0 else -60), by + (1 - react) * (40 if by > 0 else -40)
            o += f'<circle cx="{ex:.0f}" cy="{ey:.0f}" r="9" fill="{BLUE}"/>'
    o += '</g>'
    return o


def la_san(x, y, s=1.0):
    o = f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 L0 220" stroke="{RED_D}" stroke-width="10"{RC}/>'
    for k in range(7):
        a = -150 + k * 20
        r = math.radians(a)
        L = 170 - abs(k - 3) * 18
        tx, ty = L * math.cos(r), L * math.sin(r)
        nx, ny = -math.sin(r) * 22, math.cos(r) * 22
        o += f'<path d="M0 0 C{tx * 0.4 + nx:.0f} {ty * 0.4 + ny:.0f} {tx * 0.8 + nx * 0.6:.0f} {ty * 0.8 + ny * 0.6:.0f} {tx:.0f} {ty:.0f} C{tx * 0.8 - nx * 0.6:.0f} {ty * 0.8 - ny * 0.6:.0f} {tx * 0.4 - nx:.0f} {ty * 0.4 - ny:.0f} 0 0Z" fill="{GRASS if k % 2 else GRASS2}"/>'
        o += f'<path d="M0 0 L{tx * 0.9:.0f} {ty * 0.9:.0f}" stroke="{GRASS3}" stroke-width="3"/>'
    return o + '</g>'


def chuot(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="70" ry="44" fill="{GR2}"/><circle cx="60" cy="-14" r="34" fill="{GR2}"/>'
            f'<circle cx="52" cy="-46" r="18" fill="{GR1}"/><circle cx="74" cy="-20" r="5" fill="{NAVY}"/><circle cx="94" cy="-8" r="6" fill="{RED_D}"/>'
            f'<path d="M-66 10 C-120 20 -130 -20 -150 -10" stroke="{GR2}" stroke-width="8" fill="none"{RC}/></g>')


def mam(p, x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="200" ry="60" fill="{BROWN}"/><ellipse cx="0" cy="-10" rx="190" ry="54" fill="{SAND2}"/>'
            f'<ellipse cx="-80" cy="-20" rx="70" ry="24" fill="{W}"/>' + khuc_san(-90, -36, 0.6, -4) + khuc_san(-50, -40, 0.6, 6) +
            f'<ellipse cx="60" cy="-14" rx="56" ry="20" fill="{W}"/><ellipse cx="60" cy="-20" rx="40" ry="12" fill="{GRASS}"/>'
            f'<ellipse cx="150" cy="-10" rx="30" ry="14" fill="{W}"/><ellipse cx="150" cy="-14" rx="20" ry="8" fill="{SAND}"/></g>')


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    basket = (f'<g transform="translate(200 640)"><path d="M-150 -30 L150 -30 L120 60 L-120 60Z" fill="{SAND2}"/>' + "".join(f'<path d="M{-140 + i * 28} -30 L{-112 + i * 24} 60" stroke="{BROWN}" stroke-width="4"/>' for i in range(11)) + '</g>')
    boiled = "".join(khuc_san(200 + dx, 590 + dy, 1.0, r) for dx, dy, r in ((-60, 0, -8), (50, -6, 10), (-10, -46, 2)))
    raw = cu_san(p, 330, 690, 220, 1, -10, cut=True)
    return svg(defs(p), bep(p, 720), g("basket", basket, boiled), g("steam", khi(200, 540, 200, 70, 0.4, W)), g("raw", raw), g("gas", khi(430, 650, 260, 40, 0.6)))


def c_say(p="sa"):
    bowl = f'<g transform="translate(170 650)"><path d="M-110 -20 C-110 70 110 70 110 -20Z" fill="{W}"/><ellipse cx="0" cy="-20" rx="110" ry="22" fill="{SAND2}"/>' + khuc_san(-30, -40, 0.9, -6) + khuc_san(40, -46, 0.9, 8) + '</g>'
    spiral = "".join(f'<circle cx="390" cy="330" r="{r}" fill="none" stroke="{GR3}" stroke-width="10" stroke-dasharray="{r * 2} {r}"/>' for r in (30, 60, 90))
    cross = f'<g transform="translate(400 600)"><rect x="-80" y="-80" width="160" height="160" rx="24" fill="{W}"/><rect x="-22" y="-60" width="44" height="120" fill="{RED}"/><rect x="-60" y="-22" width="120" height="44" fill="{RED}"/></g>'
    return svg(defs(p), bep(p, 720), g("bowl", bowl), g("spiral", spiral), g("cross", cross))


def c_mam(p="mm"):
    return svg(defs(p), bep(p, 640), g("tray", mam(p, 270, 720, 1.1)), g("q", hoi(420, 320, 1.0)))


def c_khoa(p="kh"):
    lock = (f'<g transform="translate(270 560)"><path d="M-70 -60 L-70 -120 C-70 -200 70 -200 70 -120 L70 -60" stroke="{GR3}" stroke-width="30" fill="none"/>'
            f'<rect x="-110" y="-70" width="220" height="180" rx="24" fill="{ORG}"/><circle cx="0" cy="10" r="22" fill="{BROWN_D}"/><rect x="-8" y="20" width="16" height="50" fill="{BROWN_D}"/></g>')
    nums = "".join(f'<g transform="translate({120 + i * 150} 820)"><circle r="46" fill="{W}"/><circle r="46" fill="none" stroke="{GRASS}" stroke-width="10"/>' + "".join(f'<circle cx="{-14 + j * 14}" cy="0" r="7" fill="{GRASS2}"/>' for j in range(i + 1)) + '</g>' for i in range(3))
    return svg(defs(p), bep(p, 760), cu_san(p, 270, 600, 420, 1, 0), g("lock", lock), g("nums", nums))


def c_cell(p, mode):
    o = [defs(p), f'<rect width="540" height="960" fill="{SAND}"/>', f'<g opacity="0.25">{cu_san(p, 270, 860, 520, 1, 0)}</g>']
    if mode in ("ngan", "tach", "yen"):
        o.append(g("cell", te_bao(p, 270, 480, 1.1)))
        if mode == "tach":
            o.append(g("labels", f'<circle cx="270" cy="480" r="150" fill="none" stroke="{ORG}" stroke-width="6" stroke-dasharray="14 10"/><rect x="58" y="250" width="424" height="460" rx="56" fill="none" stroke="{BLUE}" stroke-width="6" stroke-dasharray="14 10"/>'))
        if mode == "yen":
            o.append(g("tick", tich(270, 800, 1.0)))
    elif mode == "vo":
        o.append(g("cell", te_bao(p, 270, 480, 1.1, broken=True, react=0.0)))
        o.append(g("crack", f'<path d="M150 300 L230 420 L180 480 L260 560" stroke="{BROWN_D}" stroke-width="10" fill="none"{RC}/>'))
    elif mode == "no":
        o.append(g("cell", te_bao(p, 270, 520, 1.1, broken=True, react=1.0)))
        o.append(g("gas", khi(270, 460, 300, 120, 0.7)))
    return svg(*o)


def c_chuot(p="ch"):
    return svg(defs(p), f'<rect width="540" height="960" fill="url(#{p}room)"/><rect y="700" width="540" height="260" fill="{BROWN}"/>',
               g("root", cu_san(p, 330, 720, 300, 1, -8, cut=True)), g("mouse", chuot(150, 700, 1.1)), g("gas", khi(170, 640, 220, 60, 0.6)))


def c_boc(p="bc"):
    # củ nằm ngang: nửa trái đã bóc lộ ruột trắng, nửa phải còn vỏ nâu; dải vỏ cuộn đang bong lên ở giữa
    root = cu_san(p, 270, 560, 380, 1, 0) + f'<path d="M80 560 C80 500 150 490 270 494 L270 628 C150 632 80 620 80 560Z" fill="url(#{p}flesh)"/>'
    root += f'<path d="M100 560 L262 560" stroke="{SAND2}" stroke-width="6" stroke-dasharray="16 10"/>'
    peel = (f'<path d="M270 494 C300 440 340 430 360 470 C372 496 340 510 320 490" stroke="{BROWN_D}" stroke-width="22" fill="none"{RC}/>'
            f'<path d="M270 494 C300 440 340 430 360 470" stroke="{BROWN}" stroke-width="8" fill="none"{RC}/>')
    ends = cu_san(p, 110, 760, 90, 1, 12) + cu_san(p, 420, 770, 90, 1, -8)
    knife = f'<g transform="translate(440 400) rotate(-35)"><rect x="-10" y="-120" width="26" height="140" rx="8" fill="{GR1}"/><rect x="-14" y="20" width="34" height="90" rx="10" fill="{BROWN_D}"/></g>'
    return svg(defs(p), bep(p, 700), g("root", root), g("peel", peel), g("ends", ends), g("knife", knife))


def c_ngam(p="ng"):
    basin = (f'<g transform="translate(270 640)"><path d="M-200 -60 L200 -60 L160 110 L-160 110Z" fill="{GR1}"/><ellipse cx="0" cy="-60" rx="200" ry="34" fill="{BLUE}" fill-opacity="0.8"/>'
             + "".join(khuc_san(dx, -70, 0.8, r) for dx, r in ((-90, -6), (20, 8), (110, -4))) + '</g>')
    cloudy = f'<ellipse cx="270" cy="580" rx="180" ry="26" fill="{SAND}" fill-opacity="0.5"/>'
    jug = f'<g transform="translate(440 360) rotate(30)"><rect x="-40" y="-60" width="80" height="120" rx="16" fill="{BLUE}" fill-opacity="0.7"/><rect x="-40" y="-60" width="80" height="120" rx="16" fill="none" stroke="{W}" stroke-width="5"/></g><path d="M420 420 C400 480 380 520 360 560" stroke="{BLUE}" stroke-width="10" fill="none" stroke-dasharray="14 10"{RC}/>'
    return svg(defs(p), bep(p, 760), g("basin", basin), g("cloudy", cloudy), g("jug", jug))


def c_luoc(p="lu"):
    stove = f'<rect x="80" y="700" width="380" height="60" rx="10" fill="{GR3}"/>' + "".join(f'<path d="M{170 + i * 50} 700 C{160 + i * 50} 670 {190 + i * 50} 660 {180 + i * 50} 630" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>' for i in range(5))
    return svg(defs(p), bep(p, 760), g("stove", stove), g("pot", noi(p, 270, 600, 1.1, True, False)), g("gas", khi(270, 500, 300, 80, 0.6)))


def c_la(p="la"):
    # cột cao có lá sắn ở đỉnh, cột thấp có khúc củ ở đỉnh: so sánh chất sinh xyanua
    bars = (f'<rect x="250" y="300" width="80" height="390" rx="12" fill="{GRASS2}"/><rect x="360" y="652" width="80" height="38" rx="10" fill="{ORG}"/><path d="M230 692 L460 692" stroke="{BROWN_D}" stroke-width="6"/>')
    icons = la_san(290, 250, 0.4) + khuc_san(400, 610, 0.55, 0)
    return svg(defs(p), bep(p, 760), g("leaf", la_san(110, 470, 0.7)), g("bars", bars, icons))


def c_gia(p="gi"):
    mortar = (f'<g transform="translate(160 640)"><path d="M-110 -40 C-110 70 110 70 110 -40Z" fill="{GR2}"/><ellipse cx="0" cy="-40" rx="110" ry="24" fill="{GR3}"/><ellipse cx="0" cy="-44" rx="90" ry="16" fill="{GRASS2}"/>'
              f'<g transform="rotate(-20)"><rect x="-16" y="-240" width="32" height="200" rx="14" fill="{BROWN}"/></g></g>')
    return svg(defs(p), bep(p, 760), g("mortar", mortar), g("pot", noi(p, 390, 640, 0.75, True, True, "la")))


def c_dang(p="da"):
    piece = khuc_san(200, 580, 1.4, -6)
    tongue = (f'<g transform="translate(400 380)"><circle r="90" fill="{SAND2}"/><path d="M-50 -24 L-20 -14 M50 -24 L20 -14" stroke="{BROWN_D}" stroke-width="10"{RC}/>'
              f'<path d="M-40 40 C-24 24 -10 50 4 32 C18 16 30 44 40 30" stroke="{BROWN_D}" stroke-width="9" fill="none"{RC}/><path d="M-10 44 C-10 74 14 74 14 46Z" fill="{RED}"/>'
              f'<path d="M-104 -50 L-84 -36 M104 -50 L84 -36 M-110 0 L-94 0 M110 0 L94 0" stroke="{GR3}" stroke-width="8"{RC}/></g>')
    bin_ = f'<g transform="translate(400 700)"><path d="M-70 -60 L70 -60 L56 80 L-56 80Z" fill="{GR2}"/><rect x="-80" y="-76" width="160" height="20" rx="8" fill="{GR3}"/></g>'
    return svg(defs(p), bep(p, 760), g("piece", piece), g("tongue", tongue), g("x", cheo(220, 400, 0.8)), g("bin", bin_))


def c_y_te(p="yt"):
    sign = f'<g transform="translate(270 440)"><rect x="-140" y="-140" width="280" height="280" rx="40" fill="{W}"/><rect x="-36" y="-100" width="72" height="200" fill="{GRASS}"/><rect x="-100" y="-36" width="200" height="72" fill="{GRASS}"/></g>'
    arrow = f'<path d="M150 760 L390 760" stroke="{NAVY}" stroke-width="18"{RC}/><path d="M360 730 L396 760 L360 790" stroke="{NAVY}" stroke-width="18" fill="none"{RC}/>'
    return svg(defs(p), f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{GR2}"/>', g("sign", sign), g("arrow", arrow))


def c_ca_nha(p="cn"):
    people = "".join(f'<g transform="translate({x} 760)"><rect x="-34" y="-110" width="68" height="110" rx="26" fill="{c}"/><circle cx="0" cy="-140" r="32" fill="{SAND2}"/><path d="M-32 -158 C-24 -184 24 -184 32 -158" stroke="{NAVY}" stroke-width="20" fill="none"{RC}/></g>' for x, c in ((70, BLUE), (470, RED)))
    return svg(defs(p), bep(p, 760), g("pot", noi(p, 270, 640, 1.0, True, True)), g("people", people))


def c_ngat(p="nt"):
    return svg(defs(p), bep(p, 760), g("steam", khi(270, 700, 420, 100, 0.35, W)))


def c_rau_mui(p="rm"):
    herb = ""
    for k in range(6):
        a = math.radians(-130 + k * 16)
        x2, y2 = 200 + 220 * math.cos(a), 700 + 220 * math.sin(a)
        herb += f'<path d="M200 760 L{x2:.0f} {y2:.0f}" stroke="{GRASS2}" stroke-width="6"/>'
        for j in range(3):
            cx, cy = x2 + (j - 1) * 22, y2 - 10 + abs(j - 1) * 10
            herb += f'<circle cx="{cx:.0f}" cy="{cy:.0f}" r="22" fill="{GRASS if j % 2 else GRASS3}"/>'
    soap = f'<g transform="translate(400 600)"><rect x="-80" y="-44" width="160" height="88" rx="24" fill="{W}"/><rect x="-80" y="-44" width="160" height="88" rx="24" fill="none" stroke="{BLUE}" stroke-width="6"/></g>'
    bubbles = "".join(f'<circle cx="{380 + (i * 31) % 120}" cy="{480 - (i * 47) % 160}" r="{10 + i % 3 * 6}" fill="none" stroke="{BLUE}" stroke-width="4"/>' for i in range(7))
    return svg(defs(p), bep(p, 760), g("herb", herb), g("soap", soap), g("bubbles", bubbles))


S = {"A-MO": c_mo(), "A-SAY": c_say(), "A-MAM": c_mam(), "A-KHOA": c_khoa(), "A-CELL-NGAN": c_cell("cg", "ngan"), "A-CELL-TACH": c_cell("ct", "tach"),
     "A-CELL-YEN": c_cell("cy", "yen"), "A-CELL-VO": c_cell("cv", "vo"), "A-CELL-NO": c_cell("cx", "no"), "A-CHUOT": c_chuot(), "A-BOC": c_boc(),
     "A-NGAM": c_ngam(), "A-LUOC": c_luoc(), "A-LA": c_la(), "A-GIA": c_gia(), "A-DANG": c_dang(), "A-Y-TE": c_y_te(), "A-CA-NHA": c_ca_nha(),
     "A-NGAT": c_ngat(), "A-RAU-MUI": c_rau_mui()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-MO": [_B("gas", 40, 90, 1.4), _P("gas", 0.3, 1.0), _B("steam", 30, 90, 1.6)], "A-SAY": [{"layer": "spiral", "recipe": "rotate", "period_s": 2.0}, _P("cross", 0.5, 0.8)],
    "A-MAM": [_B("q", 22, 90, 0.9), _B("tray", 4, 90, 1.6)], "A-KHOA": [_B("lock", 10, 90, 0.8), _T("nums", 0.4, 0.9)],
    "A-CELL-NGAN": [_B("cell", 6, 90, 1.6)], "A-CELL-TACH": [_P("labels", 0.3, 0.8), _B("cell", 6, 90, 1.6)], "A-CELL-YEN": [_P("tick", 0.4, 0.8), _B("cell", 4, 90, 2.0)],
    "A-CELL-VO": [_B("cell", 10, 0, 0.5), _P("crack", 0.3, 0.6)], "A-CELL-NO": [_B("gas", 50, 90, 1.2), _P("gas", 0.3, 0.8)],
    "A-CHUOT": [_B("mouse", 8, 0, 0.6), _B("gas", 40, 90, 1.4)], "A-BOC": [_B("knife", 20, 120, 0.8), _B("peel", 14, 90, 1.0), _B("ends", 8, 90, 1.4)],
    "A-NGAM": [_P("cloudy", 0.3, 1.0), _B("jug", 10, 90, 1.2)], "A-LUOC": [_B("gas", 50, 90, 1.2), _P("gas", 0.3, 0.8), _T("stove", 0.6, 0.4)],
    "A-LA": [_B("leaf", 8, 0, 1.6), _P("bars", 0.6, 0.9)], "A-GIA": [_B("mortar", 30, 90, 0.5), _B("pot", 4, 90, 1.4)],
    "A-DANG": [_P("x", 0.4, 0.8), _B("tongue", 8, 0, 0.6)], "A-Y-TE": [_P("sign", 0.5, 0.8), _B("arrow", 20, 0, 0.8)],
    "A-CA-NHA": [_B("pot", 6, 90, 1.2), _B("people", 6, 90, 1.6)], "A-NGAT": [_B("steam", 30, 90, 1.6)], "A-RAU-MUI": [_B("bubbles", 40, 90, 1.2), _B("herb", 6, 0, 1.6)],
}
