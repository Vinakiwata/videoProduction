"""Cảnh (kind=scene) cho 'Ngón tay bạn đang kéo một chiếc máy đánh bạc'. Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
Luật kín khung (22/12/2026): mọi cảnh tràn bốn mép, có chi tiết ở hai mép và dải dưới (kệ, giường, bàn, đèn),
không để mảng một màu quanh nội dung (Facebook coi là video có viền).
Vật chính trong vùng an toàn chia 2 (x 32–454, y 230–730); tấm chữ chiếm đỉnh khung (y 115–200).
Điện thoại, máy đánh bạc, bảng tin vẽ chung, không logo hay chữ thương hiệu."""
import random
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
G1, G2, G3, G4 = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A"
SEA, SEA2, CYAN = "#1F7FC4", "#145A9E", "#3FA7E0"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
SKY1, SL2, SL3 = "#4A98D6", "#8AA6CF", "#5B7DB1"
YB = "#FFC907"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(*parts):
    body = "\n".join(parts)
    used = set(_re.findall(r'url\(#([^)]+)\)', body))
    body = _re.sub(r'<(linear|radial)Gradient id="([^"]+)".*?</\1Gradient>', lambda m: m.group(0) if m.group(2) in used else "", body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + body + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def lg(i, a, b, x2=0, y2=1):
    return f'<linearGradient id="{i}" x1="0" y1="0" x2="{x2}" y2="{y2}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}"/></linearGradient>'


def rg(i, a, b, r=0.6):
    return f'<radialGradient id="{i}" cx="0.5" cy="0.5" r="{r}"><stop offset="0" stop-color="{a}"/><stop offset="1" stop-color="{b}" stop-opacity="0"/></radialGradient>'


def defs(p):
    return ("<defs>" + lg(f"{p}night", NAVY, SEA2) + lg(f"{p}wood", BROWN, BROWN_D) + lg(f"{p}blank", SEA, SEA2) + lg(f"{p}lab", SL2, SL3)
            + lg(f"{p}box", SAND2, BROWN) + lg(f"{p}board", G3, G4) + lg(f"{p}sky", SKY1, SL2) + lg(f"{p}scr", SEA2, NAVY)
            + rg(f"{p}glow", YB, ORG, 0.5) + rg(f"{p}lamp", ORG, ORG, 0.5) + lg(f"{p}casino", NAVY, SEA2) + lg(f"{p}red", RED, RED_D) + "</defs>")


def E(cx, cy, rx, ry, fill, extra=""):
    return f'<ellipse cx="{cx:.1f}" cy="{cy:.1f}" rx="{rx:.1f}" ry="{ry:.1f}" fill="{fill}"{extra}/>'


def clip(id_, x, y, w, h, rx=0):
    return f'<defs><clipPath id="{id_}"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath></defs>'


def txt(x, y, s, size, fill, weight=800):
    return f'<text x="{x}" y="{y}" font-family="{FONT}" font-size="{size}" font-weight="{weight}" text-anchor="middle" fill="{fill}">{s}</text>'


# ---------- Hình thu nhỏ video ----------
def thumb(x, y, w, kind):
    """Ô hình thu nhỏ vuông bo góc, góc trên trái (x,y), cạnh w."""
    c = w / 2
    bg = {"meo": SL2, "bong": G2, "mon": SAND, "sao": NAVY, "buon": GR2, "tim": SKY1}[kind]
    o = f'<rect x="{x}" y="{y}" width="{w}" height="{w}" rx="{w * 0.14:.0f}" fill="{bg}"/>'
    X, Y = x + c, y + c
    s = w / 100
    if kind == "meo":
        o += (f'<path d="M{X - 30 * s} {Y - 12 * s} L{X - 26 * s} {Y - 40 * s} L{X - 8 * s} {Y - 22 * s} L{X + 8 * s} {Y - 22 * s} L{X + 26 * s} {Y - 40 * s} L{X + 30 * s} {Y - 12 * s}Z" fill="{ORG}"/>'
              + E(X, Y + 2 * s, 32 * s, 26 * s, ORG) + E(X - 11 * s, Y - 2 * s, 4 * s, 5 * s, NAVY) + E(X + 11 * s, Y - 2 * s, 4 * s, 5 * s, NAVY) + E(X, Y + 9 * s, 4 * s, 3 * s, SAND2))
    elif kind == "bong":
        o += E(X, Y, 30 * s, 30 * s, W) + f'<path d="M{X} {Y - 12 * s} L{X + 11 * s} {Y - 4 * s} L{X + 7 * s} {Y + 10 * s} L{X - 7 * s} {Y + 10 * s} L{X - 11 * s} {Y - 4 * s}Z" fill="{NAVY}"/>'
    elif kind == "mon":
        o += (f'<path d="M{X - 34 * s} {Y} L{X + 34 * s} {Y} C{X + 30 * s} {Y + 30 * s} {X - 30 * s} {Y + 30 * s} {X - 34 * s} {Y}Z" fill="{SEA}"/>' + E(X, Y, 34 * s, 8 * s, W)
              + "".join(f'<path d="M{X + d * s} {Y - 12 * s} q-6 -10 0 -20 q6 -10 0 -20" stroke="{W}" stroke-width="{4 * s:.1f}" fill="none"{RC}/>' for d in (-12, 0, 12)))
    elif kind == "sao":
        o += star(X, Y, 34 * s, YB) + "".join(E(X + a * s, Y + b * s, 3 * s, 3 * s, W) for a, b in ((-34, -30), (32, -28), (30, 30), (-30, 26)))
    elif kind == "buon":
        o += (E(X, Y, 30 * s, 30 * s, GR1) + E(X - 10 * s, Y - 6 * s, 4 * s, 4 * s, GR3) + E(X + 10 * s, Y - 6 * s, 4 * s, 4 * s, GR3)
              + f'<path d="M{X - 12 * s} {Y + 14 * s} Q{X} {Y + 4 * s} {X + 12 * s} {Y + 14 * s}" stroke="{GR3}" stroke-width="{4 * s:.1f}" fill="none"{RC}/>')
    elif kind == "tim":
        o += heart(X, Y, s * 1.6, RED)
    return o


def star(x, y, r, c):
    import math
    pts = []
    for k in range(10):
        a = -math.pi / 2 + k * math.pi / 5
        rr = r if k % 2 == 0 else r * 0.45
        pts.append(f"{x + rr * math.cos(a):.1f},{y + rr * math.sin(a):.1f}")
    return f'<polygon points="{" ".join(pts)}" fill="{c}"/>'


def heart(x, y, s, c):
    return f'<path transform="translate({x} {y}) scale({s})" d="M0 14 C-20 0 -20 -16 -8 -16 C-3 -16 0 -11 0 -8 C0 -11 3 -16 8 -16 C20 -16 20 0 0 14Z" fill="{c}"/>'


# ---------- Phòng ngủ buổi tối ----------
def ke_sach(x0, x1, ys, r, cols):
    o = ""
    for y in ys:
        o += f'<rect x="{x0}" y="{y}" width="{x1 - x0}" height="14" fill="{BROWN}"/>'
        x = x0 + 6
        while x < x1 - 14:
            w = r.choice((12, 16, 20))
            h = r.choice((60, 72, 84))
            o += f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="3" fill="{r.choice(cols)}"/>'
            x += w + 3
    return o


def phong_ngu(p, r):
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += (f'<rect x="150" y="40" width="240" height="170" rx="10" fill="{NAVY}" stroke="{BROWN}" stroke-width="12"/>'
          f'<path d="M270 40 L270 210 M150 125 L390 125" stroke="{BROWN}" stroke-width="8"/>'
          f'<circle cx="330" cy="90" r="26" fill="{YB}"/><circle cx="342" cy="82" r="24" fill="{NAVY}"/>'
          + "".join(f'<circle cx="{x}" cy="{y}" r="2.5" fill="{W}"/>' for x, y in ((180, 70), (220, 160), (300, 180), (360, 160), (200, 100))))
    o += ke_sach(-10, 100, (330, 480, 630), r, (SEA, SAND2, ORG, SKY1, GR1)) + ke_sach(450, 560, (330, 480, 630), r, (SAND, SEA, GR1, ORG, SKY1))
    # đèn ngủ bên phải
    o += (f'<circle cx="490" cy="690" r="120" fill="url(#{p}lamp)" fill-opacity="0.45"/>'
          f'<path d="M462 640 L518 640 L506 690 L474 690Z" fill="{ORG}"/><rect x="486" y="690" width="8" height="40" fill="{SAND2}"/>'
          f'<rect x="430" y="730" width="130" height="40" fill="url(#{p}wood)"/>')
    # giường dải dưới
    o += (f'<rect x="-20" y="760" width="580" height="220" rx="20" fill="url(#{p}blank)"/>'
          + "".join(f'<path d="M{x} 790 l30 30 M{x + 30} 790 l-30 30" stroke="{SKY1}" stroke-width="5" stroke-opacity="0.6"/>' for x in range(0, 560, 70))
          + f'<rect x="-30" y="730" width="230" height="80" rx="36" fill="{W}"/><rect x="-30" y="730" width="230" height="80" rx="36" fill="{GR1}" fill-opacity="0.25"/>')
    return o


def dien_thoai(p, x, y, w, h, screen, hand=True, thumb_id="ngon"):
    """Điện thoại ở (x,y) cỡ w×h; screen là nội dung màn hình (đã nằm trong clip màn hình).
    Bàn tay trái cầm máy kiểu thật: lòng bàn tay nằm SAU máy (chỉ lộ gò cái bên trái và gót tay dưới đáy máy),
    bốn đầu ngón ôm qua mép phải, ngón cái đặt chéo lên màn hình, có móng, nếp đốt; cổ tay đi xuống, có ống tay áo."""
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    cid = f"{p}scr{x}{y}"
    bx, by = x + w / 2, y + h
    SH = f' fill="{BROWN}" fill-opacity="0.22"'
    o = ""
    if hand:
        # cổ tay + ống tay áo (sau cùng)
        o += (f'<path d="M{x + 34} {by + 40} C{x + 40} {by + 130} {x + 44} 900 {x + 46} 980 L{x + w - 16} 980 C{x + w - 14} 900 {x + w - 10} {by + 130} {x + w - 4} {by + 40}Z" fill="{SAND2}"/>'
              f'<path d="M{x + 46} {by + 70} C{x + 52} {by + 150} {x + 56} 900 {x + 58} 980" stroke="{BROWN}" stroke-opacity="0.18" stroke-width="10" fill="none"/>'
              f'<path d="M{x + 24} 880 C{x + 90} 868 {x + w - 60} 868 {x + w + 8} 880 L{x + w + 16} 980 L{x + 16} 980Z" fill="{SEA2}"/>'
              f'<path d="M{x + 24} 880 C{x + 90} 868 {x + w - 60} 868 {x + w + 8} 880" stroke="{NAVY}" stroke-width="8" fill="none"/>')
        # lòng bàn tay sau máy: gò cái nhô ra bên trái, gót tay dưới đáy
        o += (f'<path d="M{x + 10} {by - 190} C{x - 30} {by - 150} {x - 42} {by - 40} {x - 8} {by + 30} C{x + 20} {by + 80} {x + w - 30} {by + 90} {x + w + 4} {by + 30} '
              f'C{x + w + 18} {by - 10} {x + w + 16} {by - 60} {x + w} {by - 80} L{x + 10} {by - 80}Z" fill="{SAND2}"/>'
              f'<path d="M{x - 26} {by - 70} C{x - 22} {by - 10} {x + 6} {by + 40} {x + 40} {by + 58}"{SH.replace("fill=", "stroke=").replace("fill-opacity", "stroke-opacity")} stroke-width="8" fill="none"/>')
    if hand:
        fy0 = y + h * 0.42
        o += (f'<rect x="{x + w - 16}" y="{fy0 - 4:.0f}" width="48" height="{y + h - 60 - fy0:.0f}" rx="24" fill="{SAND2}"/>'
              f'<path d="M{x + w + 26} {fy0 + 14:.0f} L{x + w + 26} {fy0 + 4 * 44 - 14:.0f}" stroke="{BROWN}" stroke-opacity="0.22" stroke-width="8"{RC}/>')
    o += f'<rect x="{x - 6}" y="{y + 10}" width="{w + 12}" height="{h}" rx="34" fill="{NAVY}" fill-opacity="0.45"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="32" fill="{GR3}"/><rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="28" fill="{NAVY}"/>'
    o += clip(cid, sx, sy, sw, sh, 12) + f'<g clip-path="url(#{cid})"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#{p}scr)"/>{screen}</g>'
    o += f'<rect x="{x + w / 2 - 30:.0f}" y="{y + 12}" width="60" height="8" rx="4" fill="{GR3}"/>'
    if hand:
        # bốn đầu ngón ôm qua mép phải: các ngón sát nhau (không hở), nhỏ dần xuống ngón út, nối với khối ngón phía sau máy
        fy0 = y + h * 0.42
        fingers = ""
        for k in range(4):
            fh = 54 - k * 4
            fy = fy0 + k * 50 - k * (k - 1)
            L = 30 - k * 3
            fingers += (f'<rect x="{x + w - L}" y="{fy:.0f}" width="{L + 30}" height="{fh}" rx="{fh / 2:.0f}" fill="{SAND2}"/>'
                        f'<path d="M{x + w - L + 10} {fy + fh - 3:.0f} L{x + w + 22} {fy + fh - 3:.0f}" stroke="{BROWN}" stroke-opacity="0.35" stroke-width="4"{RC}/>'
                        f'<path d="M{x + w - L + 8} {fy + 10:.0f} q-5 {fh / 2 - 10:.0f} 0 {fh - 20:.0f}" stroke="{SAND}" stroke-width="6" fill="none"{RC}/>'
                        f'<path d="M{x + w + 10} {fy + 9:.0f} q-4 {fh / 2 - 9:.0f} 0 {fh - 18:.0f}" stroke="{BROWN}" stroke-opacity="0.28" stroke-width="3" fill="none"{RC}/>')
        o += fingers
        # ngón cái theo tỉ lệ thật (máy rộng ~7 cm → ngón cái ~2 cm bề ngang): hai đốt, gập nhẹ ở khớp,
        # đốt gốc to liền với gò cái, đốt ngọn nhỏ hơn, thấy mặt lưng ngón có móng; viền dưới tối hơn cho khối
        import math as _m
        b0 = (x + 2, by - 24)            # gốc ngón (gò cái)
        k1 = (x + 66, by - 112)          # khớp
        t1 = (x + 112, by - 168)         # đầu ngón
        def seg(p0, p1, wd, col, op=None):
            ex = f' stroke-opacity="{op}"' if op else ""
            return f'<path d="M{p0[0]:.0f} {p0[1]:.0f} L{p1[0]:.0f} {p1[1]:.0f}" stroke="{col}" stroke-width="{wd}"{ex} stroke-linecap="round" fill="none"/>'
        sh_off = lambda p: (p[0] + 5, p[1] + 6)
        thumbp = (seg(sh_off(b0), sh_off(k1), 74, BROWN, 0.25) + seg(sh_off(k1), sh_off(t1), 58, BROWN, 0.25)
                  + seg(b0, k1, 74, SAND2) + seg(k1, t1, 58, SAND2)
                  + f'<path d="M{b0[0] - 30:.0f} {b0[1] - 6:.0f} C{b0[0] - 10:.0f} {b0[1] - 60:.0f} {k1[0] - 40:.0f} {k1[1] - 10:.0f} {k1[0] - 18:.0f} {k1[1] - 26:.0f}" stroke="{SAND}" stroke-width="6" stroke-opacity="0.8" fill="none"{RC}/>')
        ang = _m.degrees(_m.atan2(t1[1] - k1[1], t1[0] - k1[0]))
        # nếp khớp
        thumbp += f'<g transform="rotate({ang:.1f} {k1[0]} {k1[1]})"><path d="M{k1[0] - 4} {k1[1] - 20} q-6 20 0 40" stroke="{BROWN}" stroke-opacity="0.35" stroke-width="3" fill="none"{RC}/><path d="M{k1[0] + 4} {k1[1] - 18} q-5 18 0 34" stroke="{BROWN}" stroke-opacity="0.25" stroke-width="3" fill="none"{RC}/></g>'
        # móng: nằm trên đốt ngọn, sát đầu ngón
        nx, ny = t1[0] - 8 * _m.cos(_m.radians(ang)), t1[1] - 8 * _m.sin(_m.radians(ang))
        thumbp += (f'<g transform="rotate({ang:.1f} {nx:.0f} {ny:.0f})"><rect x="{nx - 20:.0f}" y="{ny - 15:.0f}" width="34" height="30" rx="13" fill="{SAND}"/>'
                   f'<rect x="{nx - 20:.0f}" y="{ny - 15:.0f}" width="34" height="30" rx="13" fill="none" stroke="{BROWN}" stroke-opacity="0.3" stroke-width="2"/>'
                   f'<path d="M{nx + 8:.0f} {ny - 11:.0f} q5 11 0 22" stroke="{W}" stroke-opacity="0.7" stroke-width="3" fill="none"{RC}/></g>')
        o += g(thumb_id, thumbp)
    return o


def cot_thumb(x, y0, w, kinds, gap=16):
    """Cột hình thu nhỏ bắt đầu ở y0; trả về (svg, chiều dài một chu kỳ)."""
    o = ""
    for k, kind in enumerate(kinds):
        o += thumb(x, y0 + k * (w + gap), w, kind)
    return o, len(kinds) * (w + gap)


# ---------- 1. Phòng ngủ: điện thoại là máy đánh bạc ----------
def c_phong_ngu(p="pn"):
    r = random.Random(1)
    o = phong_ngu(p, r)
    x, y, w, h = 110, 250, 250, 430
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    cw = 62
    reels = ""
    D = 0
    seqs = (("meo", "bong", "mon", "sao", "buon"), ("bong", "buon", "meo", "mon", "sao"), ("mon", "sao", "buon", "bong", "meo"))
    for i, ks in enumerate(seqs):
        cx = sx + 14 + i * (cw + 8)
        col, D = cot_thumb(cx, sy, cw, ks, 14)
        reels += g(f"o{i + 1}", col)
    frame = (f'<rect x="{sx + 4}" y="{sy + sh / 2 - 46:.0f}" width="{sw - 8}" height="92" rx="10" fill="none" stroke="{YB}" stroke-width="7"/>'
             f'<rect x="{sx}" y="{sy}" width="{sw}" height="{sh / 2 - 50:.0f}" fill="{NAVY}" fill-opacity="0.55"/>'
             f'<rect x="{sx}" y="{sy + sh / 2 + 50:.0f}" width="{sw}" height="{sh / 2 - 50:.0f}" fill="{NAVY}" fill-opacity="0.55"/>')
    lights = g("den", "".join(E(sx + 12 + k * 26, sy + 14, 5, 5, YB if k % 2 else ORG) for k in range(9)) + "".join(E(sx + 12 + k * 26, sy + sh - 14, 5, 5, ORG if k % 2 else YB) for k in range(9)))
    phone = dien_thoai(p, x, y, w, h, reels + frame + lights)
    return svg(defs(p), o, phone), D


# ---------- 2. Kết quả: chán rồi cực hay ----------
def c_ket_qua(p="kq"):
    r = random.Random(2)
    o = phong_ngu(p, r)
    x, y, w, h = 90, 240, 300, 500
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    chan = thumb(sx + 40, sy + 20, sw - 80, "buon")
    hay = thumb(sx + 40, sy + sh / 2 + 10, sw - 80, "sao")
    arrow = f'<path d="M{sx + sw / 2:.0f} {sy + sh / 2 + 4:.0f} l0 -24 m-14 14 l14 -14 l14 14" stroke="{W}" stroke-width="6" fill="none"{RC}/>'
    phone = dien_thoai(p, x, y, w, h, g("chan", chan) + g("hay", hay) + arrow)
    return svg(defs(p), o, phone)


# ---------- Phòng thí nghiệm cũ, hộp chim ----------
def lab(p, r, desk=640):
    o = f'<rect width="540" height="960" fill="url(#{p}lab)"/>'
    o += f'<rect x="0" y="0" width="540" height="40" fill="{BROWN_D}" fill-opacity="0.5"/>'
    for x0, x1 in ((-10, 110), (440, 560)):
        for yy in (300, 450):
            o += f'<rect x="{x0}" y="{yy}" width="{x1 - x0}" height="12" fill="{BROWN}"/>'
            for k in range(4):
                jx = x0 + 14 + k * 26
                c = r.choice((G1, ORG, SAND))
                o += f'<rect x="{jx}" y="{yy - 50}" width="20" height="50" rx="5" fill="{W}" fill-opacity="0.5"/><rect x="{jx}" y="{yy - 30}" width="20" height="30" rx="5" fill="{c}"/>'
    o += f'<rect x="0" y="{desk}" width="540" height="{960 - desk}" fill="url(#{p}wood)"/><rect x="0" y="{desk}" width="540" height="14" fill="{SAND2}" fill-opacity="0.5"/>'
    for k in range(6):
        yy = desk + 40 + k * 50
        o += f'<path d="M-10 {yy} C140 {yy + r.uniform(-10, 10):.0f} 380 {yy + r.uniform(-10, 10):.0f} 560 {yy}" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="3" fill="none"/>'
    o += f'<rect x="40" y="{desk + 120}" width="120" height="16" rx="4" fill="{SAND}"/><rect x="50" y="{desk + 100}" width="100" height="20" rx="4" fill="{W}"/>'
    return o


def chim(x, y, s=1.0, pose="stand", head_id=None):
    """Chim bồ câu xám nhìn nghiêng, quay sang phải; gốc ở chân.
    Thân, cổ, đầu là MỘT khối liền (cổ phủ chồng lên cả thân và đầu), vệt óng ánh nằm trong lòng cổ;
    chuyển động áp cho cả con chim (không tách đầu), nên cổ không bao giờ lìa."""
    hx, hy = (50, -112) if pose != "rest" else (46, -94)
    legs = (f'<path d="M-6 -18 L-8 0 M8 -18 L10 0" stroke="{ORG}" stroke-width="5"{RC}/><path d="M-18 0 L2 0 M2 0 L22 0" stroke="{ORG}" stroke-width="4"{RC}/>'
            if pose != "rest" else "")
    by = -50 if pose != "rest" else -40
    tail = f'<path d="M-36 {by - 8} C-68 {by - 4} -86 {by + 10} -98 {by + 22} L-60 {by + 26} L-36 {by + 22}Z" fill="{GR2}"/>'
    body = E(-4, by, 48, 34 if pose != "rest" else 38, GR1)
    # cổ liền: từ vai (trên thân) vươn lên ôm lấy nửa dưới đầu
    neck = (f'<path d="M6 {by - 26} C16 {by - 44} {hx - 22} {hy + 22} {hx - 18} {hy + 4} L{hx + 14} {hy + 6} '
            f'C{hx + 12} {hy + 26} {hx + 2} {by - 24} {hx - 6} {by - 6} C26 {by + 4} 10 {by - 8} 6 {by - 26}Z" fill="{GR1}"/>')
    sheen = (f'<path d="M14 {by - 28} C22 {by - 44} {hx - 16} {hy + 26} {hx - 12} {hy + 14} L{hx + 8} {hy + 16} '
             f'C{hx + 6} {hy + 30} {hx - 2} {by - 26} {hx - 10} {by - 12} C26 {by - 6} 16 {by - 16} 14 {by - 28}Z" fill="{G3}" fill-opacity="0.75"/>'
             f'<path d="M{hx - 14} {hy + 22} C{hx - 10} {hy + 34} {hx - 6} {by - 30} {hx - 8} {by - 18}" stroke="{SEA}" stroke-opacity="0.7" stroke-width="7" fill="none"{RC}/>')
    wing = (f'<path d="M-34 {by - 14} C-6 {by - 30} 26 {by - 16} 28 {by + 2} C8 {by + 10} -18 {by + 10} -36 {by + 2}Z" fill="{GR2}"/>'
            + "".join(f'<path d="M{-24 + k * 11} {by + 2} l7 9" stroke="{GR3}" stroke-width="3"{RC}/>' for k in range(4)))
    head = (E(hx, hy, 21, 19, GR1) + f'<path d="M{hx + 16} {hy - 2} L{hx + 34} {hy + 4} L{hx + 16} {hy + 9}Z" fill="{GR3}"/>' + E(hx + 15, hy - 5, 5, 3, W)
            + E(hx + 2, hy - 4, 6, 6, ORG) + E(hx + 3, hy - 4, 3, 3, NAVY))
    if pose == "rest":
        head += f'<path d="M{hx} {hy - 4} q6 -4 12 0" stroke="{NAVY}" stroke-width="3" fill="none"{RC}/>'
    bird = legs + tail + body + neck + sheen + wing + head
    inner = g(head_id, bird) if head_id else bird
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def c_hop_chim(p="hc"):
    r = random.Random(3)
    o = lab(p, r, 640)
    box = (f'<rect x="110" y="300" width="320" height="350" rx="10" fill="url(#{p}box)"/>'
           f'<rect x="110" y="300" width="320" height="26" fill="{BROWN_D}" fill-opacity="0.5"/>'
           + "".join(f'<path d="M110 {y} L430 {y}" stroke="{BROWN_D}" stroke-opacity="0.4" stroke-width="3"/>' for y in (380, 460, 540, 620)))
    win_id = f"{p}win"
    pigeon = chim(250, 590, 1.5, "stand", "dau")
    window = (clip(win_id, 180, 380, 180, 160, 12) + f'<rect x="180" y="380" width="180" height="160" rx="12" fill="{BROWN_D}"/>'
              + f'<g clip-path="url(#{win_id})">{pigeon}</g>'
              + f'<rect x="180" y="380" width="180" height="160" rx="12" fill="{W}" fill-opacity="0.12" stroke="{BROWN_D}" stroke-width="10"/>'
              + f'<path d="M200 400 L250 450 M220 396 L280 456" stroke="{W}" stroke-opacity="0.5" stroke-width="6"{RC}/>')
    lamp = (f'<path d="M470 640 L470 560 L420 500" stroke="{GR3}" stroke-width="10" fill="none"{RC}/><path d="M392 486 L446 470 L448 520Z" fill="{GR3}"/>'
            f'<rect x="440" y="630" width="60" height="16" rx="6" fill="{GR3}"/>')
    glow = g("anh", f'<path d="M400 500 L446 484 L470 640 L330 640Z" fill="{YB}" fill-opacity="0.25"/>')
    note = g("so", f'<rect x="300" y="672" width="150" height="90" rx="6" fill="{W}"/>' + "".join(f'<rect x="314" y="{688 + k * 18}" width="{80 + (k % 2) * 30}" height="6" rx="3" fill="{GR1}"/>' for k in range(4)))
    return svg(defs(p), o, box, window, lamp, glow, note)


def hop_cat(p, mode):
    """Mặt cắt hộp nuôi chim: vách trong, nút mổ, máng hạt, bộ đếm."""
    r = random.Random(4)
    o = lab(p, r, 780)
    o += (f'<rect x="30" y="250" width="480" height="540" rx="12" fill="{BROWN_D}"/><rect x="50" y="270" width="440" height="500" rx="6" fill="url(#{p}box)"/>'
          + "".join(f'<path d="M50 {y} L490 {y}" stroke="{BROWN_D}" stroke-opacity="0.3" stroke-width="3"/>' for y in (370, 470, 570, 670)))
    key = (f'<circle cx="420" cy="430" r="34" fill="{GR3}"/><circle cx="420" cy="430" r="24" fill="{ORG}"/>'
           f'<circle cx="420" cy="430" r="24" fill="{W}" fill-opacity="0.0"/>')
    hopper = (f'<rect x="360" y="580" width="110" height="60" rx="8" fill="{GR3}"/><rect x="370" y="590" width="90" height="40" rx="6" fill="{NAVY}" fill-opacity="0.6"/>')
    grains = "".join(E(380 + k * 14 + (k % 2) * 3, 618 - (k % 3) * 6, 6, 4, SAND) for k in range(6))
    counter = (f'<rect x="80" y="300" width="170" height="100" rx="12" fill="{GR3}"/><rect x="92" y="312" width="146" height="76" rx="8" fill="{NAVY}"/>')
    floor = f'<rect x="50" y="740" width="440" height="30" fill="{BROWN}"/>' + "".join(E(r.uniform(80, 460), r.uniform(745, 765), 4, 3, SAND, ' fill-opacity="0.7"') for _ in range(10))
    parts = [defs(p), o, counter, key, hopper, floor]
    if mode == "mo":
        parts += [g("hat", grains, "".join(E(415 + k * 6, 650 + k * 30, 5, 4, SAND) for k in range(3))), chim(300, 740, 1.6, "stand", "dau"),
                  g("loe", f'<circle cx="420" cy="430" r="44" fill="none" stroke="{YB}" stroke-width="6"/>')]
    elif mode == "deu":
        parts += [grains, txt(165, 372, "10", 60, YB), chim(250, 740, 1.6, "rest", "nghi"),
                  g("thoi", f'<path d="M340 560 q10 -10 20 0 q10 10 20 0" stroke="{W}" stroke-width="5" fill="none"{RC}/><path d="M360 520 q8 -8 16 0 q8 8 16 0" stroke="{W}" stroke-width="4" fill="none"{RC}/>')]
    elif mode == "loan":
        cid = f"{p}cnt"
        nums = "".join(txt(165, 372 + k * 80, n, 60, YB) for k, n in enumerate(("3", "11", "6", "2", "9", "14")))
        parts += [grains, clip(cid, 92, 312, 146, 76, 8), f'<g clip-path="url(#{cid})">{g("so", nums)}</g>', chim(300, 740, 1.6, "stand", "dau"),
                  g("loe", f'<circle cx="420" cy="430" r="44" fill="none" stroke="{YB}" stroke-width="6"/>')]
    else:  # het
        parts += [txt(165, 372, "?", 60, YB), chim(300, 740, 1.6, "stand", "dau"),
                  g("loe", f'<circle cx="420" cy="430" r="44" fill="none" stroke="{YB}" stroke-width="6"/>'),
                  f'<path d="M378 600 L452 620 M452 600 L378 620" stroke="{W}" stroke-opacity="0.7" stroke-width="6"{RC}/>']
    return svg(*parts)


# ---------- 8. Máy đánh bạc kiểu chung ----------
def may(x, y, s, p, reel_ids=None):
    o = (f'<rect x="{-90}" y="{-300}" width="180" height="300" rx="20" fill="url(#{p}red)"/>'
         f'<path d="M-90 -300 C-90 -380 90 -380 90 -300Z" fill="{YB}"/>'
         f'<rect x="-70" y="-250" width="140" height="110" rx="10" fill="{W}"/>'
         f'<rect x="-100" y="-40" width="200" height="40" rx="10" fill="{RED_D}"/><rect x="-60" y="-110" width="120" height="40" rx="8" fill="{NAVY}"/>'
         + "".join(E(-80 + k * 32, -330, 6, 6, W) for k in range(6)))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_may_danh_bac(p="md"):
    r = random.Random(8)
    o = f'<rect width="540" height="960" fill="url(#{p}casino)"/>'
    lights = "".join(E(x, y, 6, 6, r.choice((YB, ORG, W))) for x in range(10, 560, 36) for y in (40, 230))
    o += f'<rect x="0" y="800" width="540" height="160" fill="{RED_D}"/>' + "".join(f'<path d="M{x} 800 l40 160" stroke="{RED}" stroke-width="10" stroke-opacity="0.5"/>' for x in range(-40, 560, 60))
    side = may(30, 790, 1.0, p) + may(520, 790, 1.0, p)
    side += f'<rect x="0" y="0" width="540" height="960" fill="{NAVY}" fill-opacity="0.0"/>'
    # máy chính
    mx, my, s = 250, 790, 1.7
    main = may(mx, my, s, p)
    wx, wy, ww, wh = mx - 70 * s, my - 250 * s, 140 * s, 110 * s
    cid = f"{p}reel"
    reels = ""
    seqs = (("sao", "meo", "bong", "mon"), ("bong", "sao", "mon", "meo"), ("mon", "bong", "meo", "sao"))
    rw = ww / 3 - 8
    D = 0
    for i, ks in enumerate(seqs):
        col, D = cot_thumb(wx + 6 + i * (rw + 6), wy, rw, ks, 10)
        reels += g(f"o{i + 1}", col)
    win = clip(cid, wx, wy, ww, wh, 10) + f'<g clip-path="url(#{cid})">{reels}</g>' + f'<path d="M{wx} {wy + wh / 2:.0f} L{wx + ww} {wy + wh / 2:.0f}" stroke="{RED}" stroke-width="4" stroke-opacity="0.7"/>'
    lever = g("can", f'<path d="M{mx + 90 * s + 10} {my - 150 * s} L{mx + 90 * s + 40} {my - 150 * s} L{mx + 90 * s + 40} {my - 290 * s}" stroke="{GR1}" stroke-width="12" fill="none"{RC}/>'
              + E(mx + 90 * s + 40, my - 300 * s, 22, 22, RED))
    return svg(defs(p), o, g("den", lights), side, main, win, lever), D


# ---------- 9–10. Não trên bảng lớp học ----------
def nao(cx, cy, s, glow, p):
    o = (f'<path transform="translate({cx} {cy}) scale({s})" d="M-150 30 C-170 -40 -120 -110 -40 -120 C20 -150 110 -120 140 -60 C175 -20 165 40 130 60 '
         f'C110 90 60 90 30 80 L20 120 L-10 120 L-6 80 C-60 90 -130 80 -150 30Z" fill="none" stroke="{W}" stroke-width="{6 / s:.1f}" stroke-opacity="0.9"/>')
    for d in ("M-120 -40 C-90 -70 -60 -40 -30 -70", "M-60 -100 C-30 -80 10 -110 40 -90", "M60 -90 C90 -70 110 -60 130 -30",
              "M-130 20 C-100 0 -70 30 -40 10", "M40 -20 C70 -40 90 0 120 10"):
        o += f'<path transform="translate({cx} {cy}) scale({s})" d="{d}" fill="none" stroke="{W}" stroke-opacity="0.6" stroke-width="{5 / s:.1f}"{RC}/>'
    vx, vy = cx + 0 * s, cy + 40 * s
    if glow:
        o += g("sang", f'<circle cx="{vx}" cy="{vy}" r="{70 * s:.0f}" fill="url(#{p}glow)"/>' + E(vx, vy, 22 * s, 16 * s, YB)
               + "".join(f'<path d="M{vx} {vy} l{dx * s:.0f} {dy * s:.0f}" stroke="{YB}" stroke-width="6"{RC}/>' for dx, dy in ((70, -40), (-70, -40), (0, -80), (80, 20), (-80, 20))))
    else:
        o += E(vx, vy, 22 * s, 16 * s, GR2) + E(vx, vy, 22 * s, 16 * s, "none", f' stroke="{W}" stroke-width="3" stroke-dasharray="6 6"')
    return o


def lop(p, r):
    o = f'<rect width="540" height="960" fill="{SAND}"/>' + "".join(f'<rect x="0" y="{y}" width="540" height="4" fill="{SAND2}"/>' for y in range(20, 960, 40))
    o += f'<rect x="10" y="210" width="520" height="440" rx="10" fill="{BROWN}"/><rect x="26" y="226" width="488" height="408" rx="6" fill="url(#{p}board)"/>'
    o += f'<rect x="40" y="640" width="460" height="16" fill="{BROWN_D}"/>' + "".join(f'<rect x="{x}" y="634" width="26" height="8" rx="3" fill="{c}"/>' for x, c in ((80, W), (120, YB), (420, SKY1)))
    o += f'<rect x="0" y="760" width="540" height="200" fill="url(#{p}wood)"/><rect x="0" y="760" width="540" height="14" fill="{SAND2}" fill-opacity="0.5"/>'
    o += f'<rect x="-10" y="660" width="40" height="110" fill="{BROWN_D}"/><rect x="510" y="660" width="40" height="110" fill="{BROWN_D}"/>'
    return o


def c_nao_im(p="ni"):
    r = random.Random(9)
    o = lop(p, r)
    brain = nao(270, 430, 1.25, False, p)
    bowl = (f'<path d="M150 800 L290 800 C284 870 156 870 150 800Z" fill="{SEA}"/>' + E(220, 800, 70, 14, W) + E(220, 794, 60, 14, W)
            + g("hoi", "".join(f'<path d="M{x} 776 q-8 -14 0 -28 q8 -14 0 -28" stroke="{W}" stroke-width="5" fill="none" stroke-opacity="0.8"{RC}/>' for x in (200, 220, 240))))
    sticks = f'<path d="M300 790 L380 740 M306 800 L390 752" stroke="{BROWN}" stroke-width="6"{RC}/>'
    return svg(defs(p), o, brain, bowl, sticks)


def c_nao_sang(p="ns"):
    r = random.Random(10)
    o = lop(p, r)
    brain = nao(270, 430, 1.25, True, p)
    gift = (f'<rect x="150" y="800" width="140" height="100" rx="8" fill="{RED}"/><rect x="210" y="800" width="20" height="100" fill="{YB}"/>'
            f'<path d="M140 790 L300 760 L304 780 L144 812Z" fill="{RED_D}"/><path d="M220 790 C190 740 160 760 200 790 M220 790 C250 740 280 760 240 790" stroke="{YB}" stroke-width="8" fill="none"{RC}/>')
    spark = g("lap", "".join(star(x, y, 14, YB) for x, y in ((140, 740), (320, 720), (360, 820), (110, 860))))
    return svg(defs(p), o, brain, gift, spark)


# ---------- 11. Cột video trôi, một cái lấp lánh ----------
def c_chuoi_video(p="cv"):
    r = random.Random(11)
    o = phong_ngu(p, r)
    x, y, w, h = 110, 240, 260, 470
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    kinds = ("meo", "bong", "buon", "mon", "sao", "bong", "meo", "buon")
    tw = sw - 60
    col, D = cot_thumb(sx + 30, sy, tw, kinds, 20)
    sparkle = g("lap", star(sx + 30 + tw - 6, sy + 4 * (tw + 20) + 10, 16, YB))
    phone = dien_thoai(p, x, y, w, h, g("cot", col) + "")
    return svg(defs(p), o, phone), D


# ---------- 12. Bảng tin chọn riêng ----------
def c_chon_rieng(p="cr"):
    r = random.Random(12)
    o = phong_ngu(p, r)
    x, y, w, h = 100, 240, 280, 480
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    kinds = ("bong", "meo", "mon", "bong", "meo", "mon")
    tw = (sw - 36) / 2
    feed = ""
    for k, kind in enumerate(kinds):
        cx = sx + 12 + (k % 2) * (tw + 12)
        cy = sy + (k // 2) * (tw + 14)
        feed += thumb(cx, cy, tw, kind) + heart(cx + tw - 16, cy + 18, 0.9, RED)
    D = 3 * (tw + 14)
    hearts = g("tim", heart(420, 380, 2.2, RED) + heart(60, 470, 1.6, ORG) + heart(440, 520, 1.3, RED))
    phone = dien_thoai(p, x, y, w, h, g("bang", feed))
    return svg(defs(p), o, phone, hearts), D


# ---------- 13. Hai phim chụp não trên hộp đèn ----------
def lat_cat(cx, cy, s, glow, p):
    o = (E(cx, cy, 70 * s, 86 * s, GR3) + E(cx, cy, 64 * s, 80 * s, GR2)
         + f'<path d="M{cx} {cy - 80 * s:.0f} L{cx} {cy + 80 * s:.0f}" stroke="{GR3}" stroke-width="4"/>'
         + "".join(f'<path d="M{cx + sg * 20 * s:.0f} {cy + dy * s:.0f} q{sg * 20 * s:.0f} -10 {sg * 40 * s:.0f} 0" stroke="{GR1}" stroke-width="4" fill="none"{RC}/>' for sg in (-1, 1) for dy in (-50, -20, 10, 40))
         + E(cx, cy + 10 * s, 26 * s, 18 * s, GR1, ' fill-opacity="0.6"'))
    if glow:
        o += g("sang", f'<circle cx="{cx}" cy="{cy + 10 * s:.0f}" r="{46 * s:.0f}" fill="url(#{p}glow)"/>' + E(cx, cy + 10 * s, 18 * s, 13 * s, YB))
    return o


def c_hai_nao(p="hn"):
    r = random.Random(13)
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += "".join(f'<rect x="{x}" y="0" width="6" height="960" fill="{SEA}" fill-opacity="0.3"/>' for x in range(30, 540, 60))
    box = (f'<rect x="20" y="250" width="500" height="380" rx="14" fill="{GR3}"/><rect x="36" y="266" width="468" height="348" rx="8" fill="{W}"/>'
           f'<rect x="56" y="290" width="200" height="300" rx="6" fill="{NAVY}"/><rect x="284" y="290" width="200" height="300" rx="6" fill="{NAVY}"/>')
    films = lat_cat(156, 430, 1.0, False, p) + lat_cat(384, 430, 1.0, True, p)
    icons = (f'<g fill="{GR1}">' + "".join(f'<circle cx="{x}" cy="566" r="8"/><rect x="{x - 9}" y="576" width="18" height="12" rx="5"/>' for x in (126, 156, 186)) + "</g>"
             + f'<circle cx="384" cy="566" r="9" fill="{YB}"/><rect x="374" y="576" width="20" height="12" rx="5" fill="{YB}"/>' + heart(410, 562, 0.7, RED))
    desk = f'<rect x="0" y="760" width="540" height="200" fill="url(#{p}wood)"/><rect x="0" y="760" width="540" height="14" fill="{SAND2}" fill-opacity="0.5"/>'
    lamp = f'<path d="M60 760 L60 680 L110 650" stroke="{GR1}" stroke-width="10" fill="none"{RC}/><path d="M96 632 L150 650 L120 690Z" fill="{GR1}"/>'
    papers = f'<rect x="260" y="800" width="160" height="110" rx="6" fill="{W}" transform="rotate(-6 340 855)"/>' + "".join(f'<rect x="280" y="{820 + k * 18}" width="{110 - k * 10}" height="6" rx="3" fill="{GR1}" transform="rotate(-6 340 855)"/>' for k in range(5))
    return svg(defs(p), o, box, films, icons, desk, lamp, papers)


# ---------- 14. Sách có trang cuối, bảng tin không đáy ----------
def c_sach_bang_tin(p="sb"):
    r = random.Random(14)
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += ke_sach(-10, 560, (200,), r, (SEA, SAND2, ORG, GR1))
    o += f'<circle cx="80" cy="360" r="160" fill="url(#{p}lamp)" fill-opacity="0.35"/>'
    o += f'<rect x="0" y="420" width="540" height="540" fill="url(#{p}wood)"/><rect x="0" y="420" width="540" height="14" fill="{SAND2}" fill-opacity="0.5"/>'
    o += "".join(f'<path d="M-10 {y} C140 {y + 8} 380 {y - 8} 560 {y}" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="3" fill="none"/>' for y in range(480, 960, 60))
    lamp = f'<path d="M60 470 L60 330 L120 290" stroke="{GR3}" stroke-width="10" fill="none"{RC}/><path d="M104 270 L160 290 L128 330Z" fill="{GR3}"/><rect x="30" y="462" width="60" height="14" rx="5" fill="{GR3}"/>'
    book = (f'<path d="M40 520 L140 500 L240 520 L240 720 L140 700 L40 720Z" fill="{W}"/><path d="M140 500 L140 700" stroke="{GR1}" stroke-width="4"/>'
            + "".join(f'<path d="M{54} {546 + k * 22} L{126} {542 + k * 22}" stroke="{GR1}" stroke-width="5"{RC}/>' for k in range(7))
            + "".join(f'<path d="M{154} {542 + k * 22} L{226} {546 + k * 22}" stroke="{GR1}" stroke-width="5"{RC}/>' for k in range(3))
            + E(190, 640, 12, 12, RED) + f'<path d="M36 724 L140 704 L244 724" stroke="{BROWN_D}" stroke-width="6" fill="none"/>')
    # điện thoại nằm trên bàn, bảng tin tràn ra thành dải giấy chạy xuống mép dưới
    px, py, pw, ph = 300, 470, 190, 300
    strip_x, strip_w = px + 30, pw - 60
    kinds = ("meo", "bong", "mon", "buon", "sao", "bong")
    col, D = cot_thumb(strip_x + 10, py + 40, strip_w - 20, kinds, 18)
    cid = f"{p}strip"
    strip = (clip(cid, strip_x, py + 30, strip_w, 960 - py) + f'<g clip-path="url(#{cid})"><rect x="{strip_x}" y="{py + 30}" width="{strip_w}" height="{960 - py}" fill="{W}"/>'
             + g("cot", col) + "</g>")
    phone = (f'<rect x="{px}" y="{py}" width="{pw}" height="{ph}" rx="26" fill="{GR3}"/><rect x="{px + 8}" y="{py + 8}" width="{pw - 16}" height="{ph - 16}" rx="20" fill="{NAVY}"/>')
    arrow = g("mui", f'<path d="M{strip_x + strip_w / 2:.0f} 880 l0 50 m-18 -18 l18 18 l18 -18" stroke="{RED}" stroke-width="8" fill="none"{RC}/>')
    return svg(defs(p), o, lamp, book, phone, strip, arrow), D


# ---------- 15. Gợi ý chữ (teaser AI) ----------
def c_ai_doan(p="ai"):
    r = random.Random(15)
    o = phong_ngu(p, r)
    x, y, w, h = 110, 240, 260, 480
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    bubble = f'<rect x="{sx + 20}" y="{sy + 40}" width="{sw - 60}" height="54" rx="20" fill="{SKY1}"/>' + "".join(f'<rect x="{sx + 36 + k * 44}" y="{sy + 62}" width="34" height="10" rx="5" fill="{W}"/>' for k in range(3))
    typing = f'<rect x="{sx + 20}" y="{sy + 120}" width="{sw - 40}" height="44" rx="16" fill="{W}"/>' + "".join(f'<rect x="{sx + 34 + k * 40}" y="{sy + 137}" width="30" height="10" rx="5" fill="{GR2}"/>' for k in range(3))
    cursor = g("tro", f'<rect x="{sx + 34 + 3 * 40}" y="{sy + 130}" width="5" height="24" fill="{SEA}"/>')
    kb_y = sy + sh - 170
    keys = f'<rect x="{sx}" y="{kb_y}" width="{sw}" height="170" fill="{GR1}"/>' + "".join(
        f'<rect x="{sx + 8 + c * ((sw - 16) / 7):.0f}" y="{kb_y + 52 + rr * 38}" width="{(sw - 16) / 7 - 6:.0f}" height="30" rx="6" fill="{W}"/>' for rr in range(3) for c in range(7))
    chips = "".join(g(f"c{k}", f'<rect x="{sx + 6 + k * ((sw - 12) / 3):.0f}" y="{kb_y + 8}" width="{(sw - 12) / 3 - 6:.0f}" height="36" rx="12" fill="{W}"/>'
                         + f'<rect x="{sx + 18 + k * ((sw - 12) / 3):.0f}" y="{kb_y + 22}" width="{(sw - 12) / 3 - 30:.0f}" height="8" rx="4" fill="{SEA}"/>') for k in range(3))
    phone = dien_thoai(p, x, y, w, h, bubble + typing + cursor + keys + chips)
    return svg(defs(p), o, phone)


# ---------- 16. Màn kết ----------
def ban_go(p, y):
    o = f'<rect x="0" y="{y}" width="540" height="{960 - y}" fill="url(#{p}wood)"/>'
    o += f'<rect x="0" y="{y}" width="540" height="14" fill="{SAND2}" fill-opacity="0.55"/>'
    r = random.Random(y)
    for k in range(7):
        yy = y + 40 + k * (960 - y - 40) / 7
        o += f'<path d="M{r.uniform(-40, 0):.0f} {yy:.0f} C140 {yy + r.uniform(-12, 12):.0f} 380 {yy + r.uniform(-12, 12):.0f} 580 {yy:.0f}" stroke="{BROWN_D}" stroke-opacity="0.45" stroke-width="3" fill="none"/>'
    return o


def c_nen_ket(p="nk"):
    r = random.Random(11)
    wall = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    win = (f'<rect x="150" y="60" width="240" height="190" rx="10" fill="{SL2}" stroke="{BROWN}" stroke-width="12"/>'
           f'<path d="M270 60 L270 250 M150 155 L390 155" stroke="{BROWN}" stroke-width="8"/>'
           f'<g fill="{W}" fill-opacity="0.9"><circle cx="210" cy="120" r="18"/><circle cx="232" cy="112" r="22"/><circle cx="254" cy="122" r="16"/></g>')
    shelves = ke_sach(-10, 110, (300, 440, 580), r, (SAND2, G2, BROWN_D, W)) + ke_sach(440, 560, (300, 440, 580), r, (SAND, G1, BROWN, GR3))
    desk = ban_go(p, 760)
    plant = (f'<path d="M440 760 L456 690 L520 690 L536 760Z" fill="{BROWN}"/>'
             + g("leaves", "".join(f'<ellipse cx="{488 + dx}" cy="{650 + dy}" rx="18" ry="44" fill="{c}" transform="rotate({a} {488 + dx} {650 + dy})"/>' for dx, dy, a, c in ((-20, 0, -24, G2), (0, -14, 0, G1), (22, 0, 26, G2)))))
    phone = (f'<rect x="60" y="820" width="56" height="110" rx="10" fill="{GR3}"/><rect x="66" y="828" width="44" height="94" rx="6" fill="{G1}"/>'
             f'<path d="M86 850 L78 874 L88 874 L82 898 L98 868 L88 868 L94 850Z" fill="{W}"/>')
    books = f'<rect x="200" y="840" width="150" height="26" rx="4" fill="{SAND2}"/><rect x="214" y="814" width="130" height="26" rx="4" fill="{G2}"/>'
    return svg(defs(p), wall, win, shelves, desk, plant, phone, books)


_pn, D_PN = c_phong_ngu()
_md, D_MD = c_may_danh_bac()
_cv, D_CV = c_chuoi_video()
_cr, D_CR = c_chon_rieng()
_sb, D_SB = c_sach_bang_tin()
S = {"A-PHONG-NGU": _pn, "A-KET-QUA": c_ket_qua(), "A-HOP-CHIM": c_hop_chim(), "A-MO-NUT": hop_cat("mn", "mo"), "A-DEM-DEU": hop_cat("dd", "deu"),
     "A-DEM-LOAN": hop_cat("dl", "loan"), "A-HET-HAT": hop_cat("hh", "het"), "A-MAY-DANH-BAC": _md, "A-NAO-IM": c_nao_im(), "A-NAO-SANG": c_nao_sang(),
     "A-CHUOI-VIDEO": _cv, "A-CHON-RIENG": _cr, "A-HAI-NAO": c_hai_nao(), "A-SACH-BANG-TIN": _sb, "A-AI-DOAN": c_ai_doan(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_R = lambda l, dy, p: {"layer": l, "recipe": "rise", "dx": 0, "dy": -round(dy, 1), "period_s": p}
_F = lambda l, dy, p: {"layer": l, "recipe": "fall", "dx": 0, "dy": round(dy, 1), "period_s": p}
MOTION = {
    "A-PHONG-NGU": [_R("o1", D_PN, 1.1), _R("o2", D_PN, 0.9), _R("o3", D_PN, 1.3), _B("ngon", 22, 0, 0.9), _T("den", 0.3, 0.6)],
    "A-KET-QUA": [_P("chan", 0.25, 2.0), _T("hay", 0.4, 0.7)],
    "A-HOP-CHIM": [_B("dau", 6, 10, 0.9), _P("anh", 0.2, 1.4), _B("so", 4, 6, 1.8)],
    "A-MO-NUT": [_B("dau", 5, 10, 0.7), _P("loe", 0.0, 0.7), _B("hat", 8, 0, 0.7)],
    "A-DEM-DEU": [_B("nghi", 3, 0, 2.2), _P("thoi", 0.1, 1.6)],
    "A-DEM-LOAN": [_R("so", 480, 1.8), _B("dau", 5, 10, 0.38), _P("loe", 0.0, 0.38)],
    "A-HET-HAT": [_B("dau", 5, 10, 0.5), _P("loe", 0.0, 0.5)],
    "A-MAY-DANH-BAC": [_R("o1", D_MD, 0.7), _R("o2", D_MD, 0.55), _R("o3", D_MD, 0.85), _B("can", 14, 0, 1.2), _T("den", 0.3, 0.5)],
    "A-NAO-IM": [_B("hoi", 6, 0, 1.8)],
    "A-NAO-SANG": [_P("sang", 0.4, 0.8), _T("lap", 0.2, 0.6)],
    "A-CHUOI-VIDEO": [_R("cot", D_CV, 3.0), _B("ngon", 22, 0, 0.75)],
    "A-CHON-RIENG": [_R("bang", D_CR, 3.4), _B("tim", 16, 0, 1.4), _B("ngon", 18, 0, 1.0)],
    "A-HAI-NAO": [_P("sang", 0.35, 1.0)],
    "A-SACH-BANG-TIN": [_F("cot", D_SB, 2.4), _P("mui", 0.3, 0.8)],
    "A-AI-DOAN": [_T("tro", 0.0, 0.8), _P("c0", 0.4, 1.2), _P("c1", 0.4, 1.5), _P("c2", 0.4, 1.8), _B("ngon", 10, 0, 1.0)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
