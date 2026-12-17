"""Cảnh (kind=scene) cho 'Sao biển nôn dạ dày ra ngoài để ăn'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Cách dẫn hình tập này: góc máy đặt bên trong vỏ vẹm nhìn ra khe (không dùng mặt cắt túi hay kính lúp như các tập trước)."""
import math
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#8A5A2B"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
GRASS, GRASS2, GRASS3, GRASS4 = "#5AA84C", "#2F7A3A", "#7CC36A", "#2F7A3A"
BLUE, SEA, SEA2, SKY = "#3FA7E0", "#1F7FC4", "#145A9E", "#3FA7E0"
GR1, GR2, GR3, SL1, SL2, SL3 = "#B4B4BC", "#8C8C94", "#5E5E66", "#6F879E", "#8AA6CF", "#5B7DB1"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    body = "\n".join(parts)
    used = set(_re.findall(r'url\(#([^)]+)\)', body))
    body = _re.sub(r'<(linear|radial)Gradient id="([^"]+)".*?</\1Gradient>', lambda m: m.group(0) if m.group(2) in used else "", body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + body + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}sea" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BLUE}"/><stop offset="0.55" stop-color="{SEA}"/><stop offset="1" stop-color="{SEA2}"/></linearGradient>'
            f'<linearGradient id="{p}sand" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<linearGradient id="{p}rock" x1="0" y1="0" x2="0.4" y2="1"><stop offset="0" stop-color="{GR1}"/><stop offset="0.5" stop-color="{GR2}"/><stop offset="1" stop-color="{SL1}"/></linearGradient>'
            f'<radialGradient id="{p}star" cx="0.42" cy="0.38" r="0.65"><stop offset="0" stop-color="{ORG}"/><stop offset="0.7" stop-color="{RED}"/><stop offset="1" stop-color="{RED_D}"/></radialGradient>'
            f'<linearGradient id="{p}shell" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SL3}"/><stop offset="0.45" stop-color="{SEA2}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
            f'<radialGradient id="{p}stom" cx="0.45" cy="0.35" r="0.7"><stop offset="0" stop-color="{W}"/><stop offset="0.6" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></radialGradient>'
            f'<radialGradient id="{p}meat" cx="0.4" cy="0.4" r="0.7"><stop offset="0" stop-color="{SAND}"/><stop offset="0.5" stop-color="{ORG}"/><stop offset="1" stop-color="{RED}"/></radialGradient>'
            '</defs>')


def bien(p, bed=800, rocks=True):
    """Vũng đá ven biển: nước xanh, tia nắng, đá xám có khối, cát."""
    o = f'<rect width="540" height="960" fill="url(#{p}sea)"/>'
    o += "".join(f'<path d="M{x} 0 L{x + 50} 0 L{x + 140} {bed} L{x + 80} {bed}Z" fill="{W}" fill-opacity="0.08"/>' for x in (40, 250, 410))
    o += f'<path d="M0 {bed + 20} C160 {bed - 10} 340 {bed + 30} 540 {bed} L540 960 L0 960Z" fill="url(#{p}sand)"/>'
    if rocks:
        o += f'<path d="M-20 {bed + 60} C10 {bed - 60} 120 {bed - 80} 170 {bed + 10} L170 960 L-20 960Z" fill="url(#{p}rock)"/>'
        o += f'<path d="M400 {bed + 40} C420 {bed - 50} 520 {bed - 70} 560 {bed} L560 960 L400 960Z" fill="url(#{p}rock)"/>'
        for x, h in ((30, 70), (70, 100), (480, 90), (515, 60)):
            o += f'<path d="M{x} {bed - 20} C{x - 14} {bed - h * 0.5:.0f} {x + 14} {bed - h * 0.8:.0f} {x} {bed - h}" stroke="{GRASS2}" stroke-width="9" fill="none"{RC}/>'
    return o


def bong(n=6, seed=1):
    return "".join(f'<circle cx="{(i * 97 + seed * 53) % 500 + 20}" cy="{(i * 151 + seed * 31) % 600 + 240}" r="{4 + (i + seed) % 5}" fill="{W}" fill-opacity="0.35"/>' for i in range(n))


def sao(p, x, y, s=1.0, rot=0, arm=150, under=False, sy=1.0):
    """Sao biển thật: 5 cánh thon dần, mép cánh tối hơn, sống cánh sáng; 3 hàng gai sần dọc mỗi cánh,
    đĩa giữa có tấm lọc nước (madreporite); under=True: mặt dưới với miệng và rãnh hai hàng chân ống. sy<1: nhìn chếch."""
    o = ""
    for k in range(5):
        a = math.radians(-90 + k * 72)
        ca, sa = math.cos(a), math.sin(a)
        px, py = -sa, ca
        tip = (arm * ca, arm * sa)
        w0 = 38
        pts = []
        for t in (0.0, 0.3, 0.6, 0.85):
            w = w0 * (1 - t) ** 0.8 + 4
            pts.append((arm * t * ca, arm * t * sa, w))
        L = " ".join(f"{cx_ + w * px:.0f},{cy_ + w * py:.0f}" for cx_, cy_, w in pts)
        R = " ".join(f"{cx_ - w * px:.0f},{cy_ - w * py:.0f}" for cx_, cy_, w in reversed(pts))
        o += f'<path d="M{L.split()[0]} C{L.split()[1]} {L.split()[2]} {L.split()[3]} Q{tip[0] + 6 * ca:.0f},{tip[1] + 6 * sa:.0f} {R.split()[0]} C{R.split()[1]} {R.split()[2]} {R.split()[3]}Z" fill="{RED_D}"/>'
        L2 = [(cx_ + (w - 7) * px, cy_ + (w - 7) * py) for cx_, cy_, w in pts]
        R2 = [(cx_ - (w - 7) * px, cy_ - (w - 7) * py) for cx_, cy_, w in reversed(pts)]
        o += (f'<path d="M{L2[0][0]:.0f} {L2[0][1]:.0f} C{L2[1][0]:.0f} {L2[1][1]:.0f} {L2[2][0]:.0f} {L2[2][1]:.0f} {L2[3][0]:.0f} {L2[3][1]:.0f} '
              f'Q{tip[0]:.0f} {tip[1]:.0f} {R2[0][0]:.0f} {R2[0][1]:.0f} C{R2[1][0]:.0f} {R2[1][1]:.0f} {R2[2][0]:.0f} {R2[2][1]:.0f} {R2[3][0]:.0f} {R2[3][1]:.0f}Z" fill="url(#{p}star)"/>')
        if under:
            o += f'<path d="M{16 * ca:.0f} {16 * sa:.0f} L{arm * 0.93 * ca:.0f} {arm * 0.93 * sa:.0f}" stroke="{SAND2}" stroke-width="11"{RC}/>'
            for j in range(2, 14):
                d = arm * j / 14.5
                for side in (-1, 1):
                    o += f'<circle cx="{d * ca + side * 8 * px:.1f}" cy="{d * sa + side * 8 * py:.1f}" r="{4.8 - j * 0.22:.1f}" fill="{SAND}" stroke="{RED_D}" stroke-width="0.8"/>'
        else:
            o += f'<path d="M{arm * 0.08 * ca:.0f} {arm * 0.08 * sa:.0f} L{arm * 0.86 * ca:.0f} {arm * 0.86 * sa:.0f}" stroke="{ORG}" stroke-opacity="0.8" stroke-width="10"{RC}/>'
            for row in (-1, 0, 1):
                for j in range(1, 9):
                    t = j / 9.5
                    w = (w0 * (1 - t) ** 0.8) * 0.55 * row
                    r = 4.6 - t * 3
                    o += f'<circle cx="{arm * t * ca + w * px:.1f}" cy="{arm * t * sa + w * py:.1f}" r="{r:.1f}" fill="{SAND}"/><circle cx="{arm * t * ca + w * px + 1:.1f}" cy="{arm * t * sa + w * py + 1.2:.1f}" r="{r * 0.45:.1f}" fill="{RED_D}" fill-opacity="0.35"/>'
            o += f'<circle cx="{arm * 0.97 * ca:.0f}" cy="{arm * 0.97 * sa:.0f}" r="3.5" fill="{RED_D}"/>'
    o += f'<circle cx="0" cy="0" r="44" fill="url(#{p}star)"/>'
    if under:
        o += f'<circle cx="0" cy="0" r="15" fill="{RED_D}"/><circle cx="0" cy="0" r="8" fill="{NAVY}"/>'
    else:
        o += "".join(f'<circle cx="{22 * math.cos(math.radians(-90 + k * 72)):.0f}" cy="{22 * math.sin(math.radians(-90 + k * 72)):.0f}" r="4.5" fill="{SAND}"/>' for k in range(5))
        o += f'<circle cx="0" cy="0" r="5" fill="{SAND}"/><circle cx="14" cy="-16" r="8" fill="{SAND2}" stroke="{RED_D}" stroke-width="1.5"/>'
    shadow = f'<ellipse cx="6" cy="{arm * 0.95 * sy:.0f}" rx="{arm * 0.9:.0f}" ry="{arm * 0.12:.0f}" fill="{NAVY}" fill-opacity="0.25"/>' if not under and sy == 1.0 else ""
    return f'<g transform="translate({x} {y})">{shadow}<g transform="scale({s} {s * sy}) rotate({rot})">{o}</g></g>'


def vem(p, x, y, s=1.0, gap=0, rot=0):
    """Con vẹm nhìn nghiêng: hai mảnh vỏ xanh đen có vân tăng trưởng; gap (độ) mở mảnh trên quanh bản lề bên trái."""
    shell = "M0 0 C40 -46 150 -60 230 -26 C250 -16 250 6 230 12 C150 34 40 26 0 0Z"
    lines = "".join(f'<path d="M{20 + k * 14} {-4 - k * 2} C{60 + k * 30} {-28 - k * 4} {160 + k * 10} {-36 - k * 2} {214 - k * 4} {-18 - k}" stroke="{SL2}" stroke-opacity="0.45" stroke-width="3" fill="none"/>' for k in range(4))
    low = f'<path d="{shell}" transform="scale(1 -0.55) translate(0 -4)" fill="url(#{p}shell)"/>'
    up = f'<g transform="rotate({-gap})"><path d="{shell}" fill="url(#{p}shell)"/>{lines}<path d="M30 -10 C90 -40 170 -42 222 -22" stroke="{W}" stroke-opacity="0.25" stroke-width="6" fill="none"{RC}/></g>'
    meat = f'<path d="M24 0 C70 -12 170 -14 214 -2 C180 10 70 12 24 0Z" fill="url(#{p}meat)"/>' if gap > 0 else ""
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{low}{meat}{up}</g>'


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def da_day(p, x, y, s=1.0, rx=60, ry=40):
    """Dạ dày lộn ra: túi màng mỏng màu kem, gấp nếp, trong mờ."""
    folds = "".join(f'<path d="M{-rx * 0.7 + k * rx * 0.35:.0f} {-ry * 0.5:.0f} C{-rx * 0.6 + k * rx * 0.35:.0f} 0 {-rx * 0.8 + k * rx * 0.35:.0f} {ry * 0.4:.0f} {-rx * 0.6 + k * rx * 0.35:.0f} {ry * 0.7:.0f}" stroke="{SAND2}" stroke-width="4" fill="none"{RC}/>' for k in range(5))
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M{-rx} 0 C{-rx} {-ry * 1.1:.0f} {rx} {-ry * 1.1:.0f} {rx} 0 C{rx} {ry * 1.2:.0f} {-rx} {ry * 1.2:.0f} {-rx} 0Z" fill="url(#{p}stom)" fill-opacity="0.92"/>'
            f'{folds}<ellipse cx="{-rx * 0.3:.0f}" cy="{-ry * 0.45:.0f}" rx="{rx * 0.3:.0f}" ry="{ry * 0.18:.0f}" fill="{W}" fill-opacity="0.6"/></g>')


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    """Khung 0: sao biển khom lưng trùm con vẹm trên đá, dạ dày kem phồng ra dưới thân, phập phồng."""
    o, up, mus, body, feet, st, fl = nghieng(p, 6, True, 0.75)
    return svg(defs(p), bien(p), g("bubbles", bong(8, 1)), da(p), g("shell", o, up, mus), g("feet", feet), g("star", body), g("stomach", st))


def c_mieng(p="mi"):
    """Mặt dưới sao biển: miệng nhỏ ở giữa, không răng; năm rãnh chân ống; vòng đứt khoanh miệng."""
    star = sao(p, 260, 470, 1.25, 18, 170, under=True)
    ring = f'<circle cx="260" cy="470" r="44" fill="none" stroke="{W}" stroke-width="7" stroke-dasharray="14 12"/>'
    return svg(defs(p), bien(p, 800, False), g("star", star), g("ring", ring))


def c_hoi(p="hc"):
    shell = vem(p, 70, 560, 1.3, 0)
    lock = f'<g transform="translate(220 680)"><rect x="-40" y="-10" width="80" height="62" rx="12" fill="{GR2}"/><path d="M-24 -10 L-24 -34 C-24 -64 24 -64 24 -34 L24 -10" stroke="{GR1}" stroke-width="12" fill="none"/><circle cx="0" cy="20" r="9" fill="{GR3}"/></g>'
    return svg(defs(p), bien(p), g("shell", shell), g("lock", lock), g("q", hoi(380, 360, 1.2)))


def rope(x1, x2, y, sag=10, BROWN_D=SAND2, BROWN=SAND2):
    return (f'<path d="M{x1} {y} Q{(x1 + x2) / 2} {y + sag} {x2} {y}" stroke="{BROWN}" stroke-width="14" fill="none"{RC}/>'
            + "".join(f'<path d="M{x1 + (x2 - x1) * k / 12:.0f} {y - 5} l10 10" stroke="{BROWN_D}" stroke-width="4"{RC}/>' for k in range(1, 12)))


def c_keoco(p="kc"):
    shell = vem(p, 290, 520, 0.7, 0)
    star = sao(p, 120, 520, 0.6, 10, 150)
    r = rope(185, 292, 515, 10)
    flag = f'<path d="M238 520 L238 590" stroke="{RED_D}" stroke-width="8"/><path d="M238 524 L270 540 L238 556Z" fill="{RED_D}"/>'
    return svg(defs(p), bien(p), g("rope", r, flag), g("star", star), g("shell", shell))


def nghieng(p, gap=0, feet_on=True, stom=0.0, meat_k=1.0, flow=False, empty=False):
    """Nhìn nghiêng: vẹm (mặt cắt hai mảnh vỏ, bản lề trái) nằm trên đá; sao biển khom lưng trùm lên,
    hai cánh ôm hai bên, đĩa giữa ở trên; chân ống từ mặt dưới cánh bám vào vỏ; dạ dày (stom 0..1) thả từ miệng xuống khe."""
    cx, cy = 240, 640
    low = f'<path d="M{cx - 170} {cy} C{cx - 160} {cy + 90} {cx + 160} {cy + 90} {cx + 170} {cy} C{cx + 90} {cy + 18} {cx - 90} {cy + 18} {cx - 170} {cy}Z" fill="url(#{p}shell)"/>'
    up = (f'<g transform="rotate({-gap} {cx - 170} {cy})"><path d="M{cx - 170} {cy} C{cx - 160} {cy - 90} {cx + 160} {cy - 90} {cx + 170} {cy} C{cx + 90} {cy - 18} {cx - 90} {cy - 18} {cx - 170} {cy}Z" fill="url(#{p}shell)"/>'
          + "".join(f'<path d="M{cx - 150 + k * 20} {cy - 10} C{cx - 120 + k * 16} {cy - 70 + k * 12} {cx + 120 - k * 16} {cy - 70 + k * 12} {cx + 150 - k * 20} {cy - 10}" stroke="{SL2}" stroke-opacity="0.45" stroke-width="3" fill="none"/>' for k in range(3))
          + f'<path d="M{cx - 110} {cy - 50} C{cx - 40} {cy - 72} {cx + 40} {cy - 72} {cx + 100} {cy - 52}" stroke="{W}" stroke-opacity="0.3" stroke-width="7" fill="none"{RC}/></g>')
    mk = max(0.0, meat_k)
    meat = "" if empty or mk == 0 or gap <= 1 else f'<ellipse cx="{cx - 10}" cy="{cy - 6}" rx="{120 * mk:.0f}" ry="{8 + gap * 1.5 * mk:.0f}" fill="url(#{p}meat)"/>'
    muscle = "" if empty else f'<rect x="{cx + 80}" y="{cy - 22 - gap * 3:.0f}" width="20" height="{40 + gap * 3:.0f}" rx="10" fill="{RED}"/>'
    shell = low + meat
    # sao biển: đĩa giữa + hai cánh trái phải ôm xuống + cánh sau mờ
    D = cy - 125
    def arm(sign, back=False):
        x0 = cx + sign * 40
        tipx, tipy = cx + sign * 188, cy + 40
        col = f"url(#{p}star)"
        op = ' fill-opacity="0.75"' if back else ""
        return (f'<path d="M{x0 - sign * 40} {D - 30} C{cx + sign * 140} {D - 40} {cx + sign * 200} {cy - 120} {tipx} {tipy} '
                f'C{tipx - sign * 30} {tipy + 6} {cx + sign * 150} {cy - 100} {x0 - sign * 10} {D + 50}Z" fill="{col}"{op}/>')
    back = f'<path d="M{cx - 30} {D - 40} C{cx - 10} {D - 150} {cx + 60} {D - 170} {cx + 80} {D - 160} C{cx + 70} {D - 120} {cx + 40} {D - 60} {cx + 30} {D - 30}Z" fill="url(#{p}star)" fill-opacity="0.8"/>'
    disc = f'<ellipse cx="{cx}" cy="{D}" rx="92" ry="64" fill="url(#{p}star)"/>'
    spines = "".join(f'<circle cx="{cx + dx}" cy="{D + dy}" r="6" fill="{SAND}"/>' for dx, dy in ((-50, -20), (-15, -38), (25, -30), (55, -8), (0, 0), (-35, 14), (40, 18)))
    spines += "".join(f'<circle cx="{cx + sgn * (110 + k * 22)}" cy="{D - 10 + k * 40}" r="{6 - k * 0.6:.1f}" fill="{SAND}"/>' for sgn in (-1, 1) for k in range(5))
    body = sao(p, cx, D, 1.3, 0, 165, sy=0.5)
    feet = ""
    if feet_on:
        for sgn in (-1, 1):
            for k in range(5):
                t = 0.25 + k * 0.15
                fx = cx + sgn * (40 + 95 * t)
                fy0 = D + 20 + 25 * t
                tx = cx + sgn * (45 + 90 * t)
                ty = cy - 70 + 40 * t + (0 if sgn < 0 else gap * 2)
                feet += f'<path d="M{fx:.0f} {fy0:.0f} L{tx:.0f} {ty:.0f}" stroke="{SAND}" stroke-opacity="0.85" stroke-width="8"{RC}/><circle cx="{tx:.0f}" cy="{ty:.0f}" r="8" fill="{SAND2}"/>'
    st = ""
    if stom > 0:
        h = (cy - 40) - (D + 50)
        bot = D + 50 + h * min(1, stom * 1.4)
        wid = 30 + 110 * stom
        st = (f'<path d="M{cx - 22} {D + 40} C{cx - 30} {(D + bot) / 2:.0f} {cx - wid} {bot - 10:.0f} {cx - wid} {bot:.0f} C{cx - wid / 2:.0f} {bot + 26:.0f} {cx + wid / 2:.0f} {bot + 26:.0f} {cx + wid} {bot:.0f} '
              f'C{cx + wid} {bot - 10:.0f} {cx + 30} {(D + bot) / 2:.0f} {cx + 22} {D + 40}Z" fill="url(#{p}stom)" fill-opacity="0.9"/>'
              + "".join(f'<path d="M{cx - 10 + k * 10} {D + 60} C{cx - 14 + k * 12} {(D + bot) / 2:.0f} {cx - wid * 0.6 + k * wid * 0.4:.0f} {bot - 20:.0f} {cx - wid * 0.7 + k * wid * 0.45:.0f} {bot:.0f}" stroke="{SAND2}" stroke-width="3" fill="none"{RC}/>' for k in range(4)))
    fl = ""
    if flow:
        fl = "".join(f'<circle cx="{cx + (k % 2) * 8 - 4}" cy="{cy - 70 - k * 30}" r="8" fill="{SAND2}"/>' for k in range(6))
    return shell, up, muscle, body, feet, st, fl


def da(p):
    return f'<path d="M40 760 C70 690 420 690 450 760 L450 800 L40 800Z" fill="url(#{p}rock)"/>'


def c_bam(p="bm"):
    o, up, mus, body, feet, st, fl = nghieng(p, 0)
    return svg(defs(p), bien(p), da(p), g("shell", o, up, mus), g("feet", feet), g("star", body))


def c_gong(p="gg"):
    o, up, mus, body, feet, st, fl = nghieng(p, 1)
    return svg(defs(p), bien(p), da(p), g("shell", o, up), g("muscle", mus), g("feet", feet), g("star", body))


def c_khe(p="kh"):
    o, up, mus, body, feet, st, fl = nghieng(p, 6)
    glow = f'<path d="M80 636 L400 600" stroke="{W}" stroke-width="10" stroke-opacity="0.9"{RC}/>'
    return svg(defs(p), bien(p), da(p), g("shell", o, up), g("muscle", mus.replace(RED, RED_D)), g("feet", feet), g("star", body), g("glow", glow))


def tat(x, y, s=1.0, inside_out=0.5):
    """Chiếc tất đang lộn trái: ống tất xanh, phần lộn ra màu nhạt hơn."""
    k = inside_out
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -160 L40 -160 L40 40 C40 90 110 90 110 130 C110 170 -10 170 -40 120Z" fill="{SL3}"/>'
            f'<path d="M-40 -160 L40 -160 L40 -140 L-40 -140Z" fill="{SL1}"/>'
            f'<path d="M-46 -160 C-46 {-160 + 120 * k:.0f} 46 {-160 + 120 * k:.0f} 46 -160Z" fill="{SL2}"/>'
            f'<path d="M-30 -60 L30 -60 M-30 -20 L30 -20" stroke="{SL1}" stroke-width="6"{RC}/></g>')


def c_lon(p="lo"):
    """Trái: chiếc tất lộn trái minh hoạ. Phải: mặt dưới sao biển, dạ dày kem lộn ra từ miệng ở giữa."""
    sock = tat(95, 560, 0.7, 0.8)
    star = sao(p, 300, 470, 1.05, 18, 150, under=True)
    stom = da_day(p, 300, 495, 1.05, 70, 50)
    return svg(defs(p), bien(p, 820, False), g("sock", sock), g("star", star), g("stomach", stom))


def c_trong(p="tr"):
    """Góc máy trong vỏ vẹm nhìn ra: vỏ trong tối hai bên, khe sáng ở giữa, màng dạ dày tràn qua khe phủ thịt."""
    inner = (f'<rect width="540" height="960" fill="{NAVY}"/>'
             f'<path d="M0 0 L540 0 L540 300 C380 360 160 360 0 300Z" fill="url(#{p}shell)"/>'
             f'<path d="M0 960 L540 960 L540 640 C380 580 160 580 0 640Z" fill="url(#{p}shell)"/>'
             f'<path d="M0 330 C160 390 380 390 540 330 L540 360 C380 410 160 410 0 360Z" fill="{SL2}" fill-opacity="0.5"/>')
    gap = f'<path d="M40 470 C200 455 340 455 500 470 C340 485 200 485 40 470Z" fill="{SKY}"/>'
    meat = f'<path d="M60 640 C120 560 420 560 480 640 C420 700 120 700 60 640Z" fill="url(#{p}meat)"/>'
    film = (f'<path d="M150 470 C140 520 90 560 80 620 C150 600 390 600 460 620 C450 560 400 520 390 470Z" fill="url(#{p}stom)" fill-opacity="0.85"/>'
            + "".join(f'<path d="M{170 + k * 50} 480 C{160 + k * 50} 540 {150 + k * 52} 570 {140 + k * 56} 610" stroke="{SAND2}" stroke-width="4" fill="none"{RC}/>' for k in range(5)))
    return svg(defs(p), inner, gap, g("meat", meat), g("film", film))


def c_tieu(p="ti"):
    meat = f'<path d="M80 620 C140 520 400 520 460 620 C400 700 140 700 80 620Z" fill="url(#{p}meat)"/>'
    film = f'<path d="M60 600 C60 430 480 430 480 600 C480 640 440 660 400 640 C360 610 180 610 140 640 C100 660 60 640 60 600Z" fill="url(#{p}stom)" fill-opacity="0.85"/>'
    drops = "".join(f'<path d="M{x} {y} C{x - 10} {y + 16} {x - 10} {y + 26} {x} {y + 30} C{x + 10} {y + 26} {x + 10} {y + 16} {x} {y}Z" fill="{SAND2}"/>' for x, y in ((150, 560), (220, 590), (290, 575), (360, 595), (410, 565)))
    return svg(defs(p), f'<rect width="540" height="960" fill="{NAVY}"/>', f'<path d="M0 760 C180 700 360 700 540 760 L540 960 L0 960Z" fill="url(#{p}shell)"/>', g("meat", meat), g("film", film), g("drops", drops))


def c_soup(p="so"):
    meat = f'<ellipse cx="270" cy="640" rx="90" ry="34" fill="url(#{p}meat)"/>'
    soup = f'<path d="M100 660 C160 620 380 620 440 660 C460 700 80 700 100 660Z" fill="{SAND2}" fill-opacity="0.9"/>'
    flow = "".join(f'<circle cx="{170 + k * 40}" cy="{600 - (k % 3) * 18}" r="9" fill="{SAND}"/>' for k in range(6))
    film = f'<path d="M60 600 C60 400 480 400 480 600 L440 610 C430 470 110 470 100 610Z" fill="url(#{p}stom)" fill-opacity="0.85"/>'
    return svg(defs(p), f'<rect width="540" height="960" fill="{NAVY}"/>', f'<path d="M0 760 C180 700 360 700 540 760 L540 960 L0 960Z" fill="url(#{p}shell)"/>', g("soup", soup), g("meat", meat), g("film", film), g("flow", flow))


def c_thuve(p="tv"):
    o, up, mus, body, feet, st, fl = nghieng(p, 6, True, 0.35, 0, True, empty=True)
    return svg(defs(p), bien(p), da(p), g("shell", o, up), g("feet", feet), g("star", body), g("stomach", st), g("flow", fl))


def c_thu2(p="t2"):
    """Mặt cắt thân sao biển từ trên: dạ dày thứ hai ở giữa, năm nhánh tuyến tiêu hoá dọc năm cánh."""
    star = sao(p, 245, 470, 1.2, 0, 170)
    gl = ""
    for k in range(5):
        a = math.radians(-90 + k * 72)
        ca, sa = math.cos(a), math.sin(a)
        gl += f'<path d="M{245 + 50 * ca:.0f} {470 + 50 * sa:.0f} L{245 + 190 * ca:.0f} {470 + 190 * sa:.0f}" stroke="{GRASS3}" stroke-width="22"{RC}/>'
        gl += "".join(f'<circle cx="{245 + d * ca + 14 * -sa:.0f}" cy="{470 + d * sa + 14 * ca:.0f}" r="9" fill="{GRASS4}"/><circle cx="{245 + d * ca - 14 * -sa:.0f}" cy="{470 + d * sa - 14 * ca:.0f}" r="9" fill="{GRASS4}"/>' for d in (90, 130, 170))
    stom2 = f'<circle cx="245" cy="470" r="46" fill="{SAND}"/><circle cx="245" cy="470" r="26" fill="{SAND2}"/>'
    return svg(defs(p), bien(p, 820, False), g("star", star), g("glands", gl), g("stom2", stom2))


def vo_rong(p, x, y, s=0.5):
    return vem(p, x, y, s, 22)


def c_muoi(p="mu"):
    shells = "".join(f'<g>{vem(p, 50 + (k % 2) * 200, 300 + (k // 2) * 92, 0.66, 24)}</g>' for k in range(10))
    star = sao(p, 380, 790, 0.45, 0, 150)
    return svg(defs(p), bien(p, 840, False), g("shells", shells), g("star", star))


def nao_x(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 10 C-80 -40 -40 -70 0 -60 C40 -70 80 -40 60 10 C70 40 30 60 0 50 C-30 60 -70 40 -60 10Z" fill="{SAND}"/>'
            f'<path d="M0 -58 L0 48 M-40 -30 C-20 -20 -30 0 -10 10 M40 -30 C20 -20 30 0 10 10" stroke="{SAND2}" stroke-width="6" fill="none"{RC}/>'
            f'<path d="M-80 -80 L80 80" stroke="{RED}" stroke-width="16"{RC}/></g>')


def c_khongnao(p="kn"):
    star = sao(p, 260, 570, 1.0, 0, 160)
    nerve = f'<circle cx="260" cy="570" r="30" fill="none" stroke="{W}" stroke-width="8"/>'
    for k in range(5):
        a = math.radians(-90 + k * 72)
        nerve += f'<path d="M{260 + 30 * math.cos(a):.0f} {570 + 30 * math.sin(a):.0f} L{260 + 150 * math.cos(a):.0f} {570 + 150 * math.sin(a):.0f}" stroke="{W}" stroke-width="7"{RC}/>'
    return svg(defs(p), bien(p, 820, False), g("star", star), g("nerve", nerve), g("brain", nao_x(370, 300, 0.75)))


def c_khongmau(p="km"):
    star = sao(p, 245, 520, 1.2, 0, 165)
    canal = f'<circle cx="245" cy="520" r="36" fill="none" stroke="{SKY}" stroke-width="12"/>'
    dots = ""
    for k in range(5):
        a = math.radians(-90 + k * 72)
        canal += f'<path d="M{245 + 36 * math.cos(a):.0f} {520 + 36 * math.sin(a):.0f} L{245 + 180 * math.cos(a):.0f} {520 + 180 * math.sin(a):.0f}" stroke="{SKY}" stroke-width="12"{RC}/>'
        dots += "".join(f'<circle cx="{245 + d * math.cos(a):.0f}" cy="{520 + d * math.sin(a):.0f}" r="8" fill="{W}"/>' for d in (70, 120, 165))
    return svg(defs(p), bien(p, 820, False), g("star", star), g("canal", canal), g("dots", dots))


def c_tha(p="th"):
    """Sao biển được thả nhẹ lại vào vũng nước giữa đá; mũi tên đứt chỉ xuống; bọt khí quanh da."""
    pool = f'<path d="M30 690 C70 600 470 600 510 690 C480 770 60 770 30 690Z" fill="{SEA2}"/><path d="M30 690 C70 600 470 600 510 690" stroke="{GR1}" stroke-width="34" fill="none"{RC}/>'
    star = sao(p, 270, 470, 0.75, 12, 150)
    arr = f'<path d="M270 600 L270 660 M246 640 L270 664 L294 640" stroke="{W}" stroke-width="10" fill="none" stroke-dasharray="1 0"{RC}/>'
    bub = "".join(f'<circle cx="{170 + k * 40}" cy="{700 - (k % 3) * 16}" r="7" fill="{W}" fill-opacity="0.7"/>' for k in range(6))
    return svg(defs(p), bien(p, 780), pool, g("star", star), g("arrow", arr), g("bub", bub))


def c_ngat(p="ng"):
    return svg(defs(p), bien(p, 780), g("star", sao(p, 270, 700, 0.6, 20, 150)), g("bubbles", bong(10, 3)))


def c_chim(p="cl"):
    """Teaser: chim lia nâu đậu trên cành, đuôi dài hai lông cong hình đàn lia, sóng âm từ mỏ, dấu hỏi."""
    branch = f'<path d="M20 700 C160 680 360 690 520 660" stroke="{BROWN}" stroke-width="22" fill="none"{RC}/>'
    tail = (f'<path d="M230 640 C140 560 90 420 130 300 C150 260 180 270 170 320 C150 420 190 540 250 630Z" fill="{BROWN}"/>'
            f'<path d="M250 640 C330 560 380 420 340 300 C320 260 290 270 300 320 C320 420 280 540 230 630Z" fill="{BROWN}"/>'
            + "".join(f'<path d="M240 630 C{220 + k * 8} 520 {210 + k * 10} 420 {225 + k * 6} {330 + k * 6}" stroke="{SAND2}" stroke-width="3" fill="none"/>' for k in range(4))
            + f'<path d="M130 300 C120 280 140 262 160 272 M340 300 C350 280 330 262 310 272" stroke="{SAND}" stroke-width="6" fill="none"{RC}/>')
    body = (f'<ellipse cx="250" cy="640" rx="70" ry="44" fill="{BROWN}"/><ellipse cx="236" cy="652" rx="44" ry="24" fill="{SAND2}"/>'
            f'<circle cx="310" cy="600" r="30" fill="{BROWN}"/><circle cx="318" cy="594" r="6" fill="{NAVY}"/><circle cx="320" cy="592" r="2" fill="{W}"/>'
            f'<path d="M336 600 L366 608 L336 612Z" fill="{GR3}"/><path d="M240 684 L236 700 M262 684 L266 700" stroke="{GR3}" stroke-width="6"{RC}/>')
    waves = "".join(f'<path d="M{380 + k * 26} {570 + k * 4} C{392 + k * 26} {590} {392 + k * 26} {626 - k * 4} {380 + k * 26} {646 - k * 4}" stroke="{W}" stroke-width="7" fill="none"{RC}/>' for k in range(3))
    saw = (f'<g transform="translate(420 760)"><rect x="-40" y="-18" width="58" height="36" rx="8" fill="{ORG}"/><rect x="18" y="-8" width="80" height="16" fill="{GR1}"/>'
           + "".join(f'<path d="M{22 + k * 12} 8 l6 8 l6 -8" fill="{GR2}"/>' for k in range(6)) + '</g>')
    return svg(defs(p), f'<rect width="540" height="960" fill="{GRASS4}"/>' + "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 1.3:.0f}" fill="{c}"/>' for x, y, r, c in ((60, 200, 120, GRASS), (480, 260, 140, GRASS), (300, 120, 110, GRASS3), (90, 820, 150, GRASS), (470, 880, 160, GRASS3))) + "".join(f'<path d="M{x} 0 L{x + 40} 0 L{x + 120} 960 L{x + 70} 960Z" fill="{W}" fill-opacity="0.08"/>' for x in (80, 330)), branch, g("tail", tail), g("bird", body), g("waves", waves), g("saw", saw), g("q", hoi(110, 220, 0.8, W)))


S = {"A-MO": c_mo(), "A-MIENG": c_mieng(), "A-HOI-VEM": c_hoi(), "A-KEO-CO": c_keoco(),
     "A-BAM": c_bam(), "A-GONG": c_gong(), "A-KHE": c_khe(), "A-LON-TAT": c_lon(), "A-TRONG-VO": c_trong(), "A-TIEU": c_tieu(),
     "A-SUP": c_soup(), "A-THU-VE": c_thuve(), "A-DA-DAY-2": c_thu2(), "A-MUOI-CON": c_muoi(), "A-KHONG-NAO": c_khongnao(),
     "A-KHONG-MAU": c_khongmau(), "A-THA-NUOC": c_tha(), "A-NGAT": c_ngat(), "A-CHIM-LIA": c_chim()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
# bob: amp = px dọc, ax = px NGANG (không phải góc) — giữ ax nhỏ để hình không trôi
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-MO": [_B("stomach", 10, 0, 0.8), _B("star", 4, 0, 1.6), _B("feet", 4, 0, 0.6), _T("bubbles", 0.3, 0.8)],
    "A-MIENG": [_P("ring", 0.3, 0.8), _B("star", 8, 0, 1.6)],
    "A-HOI-VEM": [_B("q", 22, 0, 0.9), _B("lock", 8, 0, 1.2), _B("shell", 4, 0, 1.6)],
    "A-KEO-CO": [_B("rope", 10, 14, 0.7), _B("star", 8, 10, 0.7), _B("shell", 6, 0, 0.9)],
    "A-BAM": [_B("feet", 12, 0, 0.6), _B("star", 6, 0, 1.2)],
    "A-GONG": [_B("feet", 16, 0, 0.5), _P("muscle", 0.35, 0.4), _B("star", 6, 0, 1.0)],
    "A-KHE": [_P("glow", 0.2, 0.7), _B("feet", 6, 0, 0.8), _B("star", 4, 0, 1.4)],
    "A-LON-TAT": [_B("sock", 12, 0, 1.0), _B("stomach", 18, 0, 1.0), _B("star", 6, 0, 1.6)],
    "A-TRONG-VO": [_B("film", 26, 0, 1.2), _P("meat", 0.6, 1.0)],
    "A-TIEU": [_B("drops", 30, 0, 0.8), _B("film", 10, 0, 1.4), _P("meat", 0.5, 0.9)],
    "A-SUP": [_B("flow", 24, 0, 0.7), _P("meat", 0.25, 0.9), _B("film", 8, 0, 1.4)],
    "A-THU-VE": [_B("flow", 30, 0, 0.6), _B("stomach", 20, 0, 1.2), _B("feet", 8, 0, 1.0)],
    "A-DA-DAY-2": [_P("glands", 0.35, 0.7), _P("stom2", 0.5, 0.9), _B("star", 6, 0, 1.6)],
    "A-MUOI-CON": [_T("shells", 0.4, 0.6), _B("star", 12, 0, 1.0)],
    "A-KHONG-NAO": [_P("nerve", 0.3, 0.7), _B("brain", 16, 0, 1.0), _B("star", 6, 0, 1.6)],
    "A-KHONG-MAU": [_T("dots", 0.2, 0.5), _P("canal", 0.6, 1.0)],
    "A-THA-NUOC": [_B("star", 26, 0, 1.4), _P("arrow", 0.3, 0.7), _T("bub", 0.3, 0.6)],
    "A-NGAT": [_T("bubbles", 0.3, 0.9), _B("star", 6, 0, 1.6)],
    "A-CHIM-LIA": [_P("waves", 0.2, 0.5), _B("q", 20, 0, 0.9), _B("tail", 6, 0, 1.4), _B("bird", 4, 0, 1.2)],
}
