"""Cảnh (kind=scene) cho 'Cổ hươu cao cổ dài hai mét mà chỉ có 7 đốt, bằng cổ bạn' (hàm nền dùng chung với các tập trước). Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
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


def phong_ngu(p, r, window=True):
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += "" if not window else (f'<rect x="150" y="40" width="240" height="170" rx="10" fill="{NAVY}" stroke="{BROWN}" stroke-width="12"/>'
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


THUMB_PIVOT = {}   # p -> (cx, cy): khớp gốc ngón cái, dùng cho motion swing trong assets.yaml


def _curve(pts):
    """Đường cong mượt (Catmull-Rom → Bézier bậc 3) đi qua các điểm; trả về chuỗi lệnh C (không có M)."""
    o = ""
    P = [pts[0]] + list(pts) + [pts[-1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        o += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return o


def dien_thoai(p, x, y, w, h, screen, hand=True, thumb_id="ngon"):
    """Điện thoại ở (x,y) cỡ w×h; screen là nội dung màn hình (đã nằm trong clip màn hình).
    Bàn tay TRÁI cầm máy nhìn từ mắt người cầm, tỉ lệ theo số đo thật (u = 1 cm, máy rộng 7 cm):
    - lòng bàn tay nằm sau máy; lộ gót tay dưới đáy máy, cổ tay rộng 5,8 cm (hẹp hơn bàn tay 8,4 cm);
    - gò ngón cái phủ góc dưới-trái của máy, ngón cái hai đốt 3,0 + 2,5 cm, rộng 2,2 → 1,8 cm, có móng và nếp khớp;
    - bốn ngón ôm sau máy, chỉ lộ đầu ngón nhô 0,5 cm qua mép phải (ngón trỏ, giữa, áp út, út nhỏ dần).
    Ngón cái là lớp riêng (thumb_id), quay quanh khớp gốc THUMB_PIVOT[p] để gập/lướt mà không rời bàn tay."""
    import math as _m
    u = w / 7.0
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    cid = f"{p}scr{x}{y}"
    X0, X1, Y1 = x, x + w, y + h
    SK, SKL = SAND2, SAND
    shade = lambda op: f' fill="{BROWN}" fill-opacity="{op}"'
    line = lambda op, wd: f' stroke="{BROWN}" stroke-opacity="{op}" stroke-width="{wd:.1f}" fill="none"{RC}'
    o = ""
    # khớp gốc ngón cái (MCP) và đường tâm ngón
    M = (X0 + 0.55 * u, Y1 - 3.2 * u)
    a1, a2 = _m.radians(54), _m.radians(43)
    J = (M[0] + 3.0 * u * _m.cos(a1), M[1] - 3.0 * u * _m.sin(a1))
    T = (J[0] + 2.5 * u * _m.cos(a2), J[1] - 2.5 * u * _m.sin(a2))
    THUMB_PIVOT[p] = (round(M[0], 1), round(M[1], 1))
    fing = [1.65, 1.75, 1.6, 1.35]
    fy_bot = Y1 - 0.9 * u
    fy_top = fy_bot - sum(fing) * u - 0.15 * u
    if hand:
        cw = X0 + 0.45 * w
        wy = Y1 + 2.7 * u
        # cẳng tay + cổ tay (hẹp hơn bàn tay), rồi tay áo
        o += (f'<path d="M{cw - 2.9 * u:.1f} {wy - 1.0 * u:.1f} L{cw - 2.9 * u:.1f} {wy:.1f} C{cw - 3.0 * u:.1f} {wy + 2 * u:.1f} {cw - 3.2 * u:.1f} 900 {cw - 3.3 * u:.1f} 990 '
              f'L{cw + 3.3 * u:.1f} 990 C{cw + 3.2 * u:.1f} 900 {cw + 3.0 * u:.1f} {wy + 2 * u:.1f} {cw + 2.9 * u:.1f} {wy:.1f} L{cw + 2.9 * u:.1f} {wy - 1.0 * u:.1f}Z" fill="{SK}"/>')
        # lòng bàn tay sau máy: gót tay dưới đáy, cạnh ngón út bên phải
        o += (f'<path d="M{X0 - 0.3 * u:.1f} {Y1 - 1.5 * u:.1f}' + _curve([(X0 - 0.3 * u, Y1 - 1.5 * u), (X0 - 0.4 * u, Y1 + 1.0 * u), (cw - 2.9 * u, wy)])
              + f' L{cw + 2.9 * u:.1f} {wy:.1f}' + _curve([(cw + 2.9 * u, wy), (X1 + 0.25 * u, Y1 + 0.9 * u), (X1 + 0.38 * u, Y1 - 0.4 * u), (X1 + 0.3 * u, fy_bot)])
              + f' L{X0:.1f} {fy_bot:.1f}Z" fill="{SK}"/>')
        o += f'<path d="M{cw + 2.4 * u:.1f} {wy - 0.2 * u:.1f} C{cw + 2.6 * u:.1f} {wy - 1.2 * u:.1f} {X1:.1f} {Y1 + 1.2 * u:.1f} {X1 + 0.1 * u:.1f} {Y1 + 0.3 * u:.1f}"{line(0.18, 0.12 * u)}/>'
        o += (f'<path d="M{cw - 3.3 * u - 8:.1f} 880 C{cw - 1.5 * u:.1f} 866 {cw + 1.5 * u:.1f} 866 {cw + 3.3 * u + 8:.1f} 880 L{cw + 3.4 * u + 10:.1f} 990 L{cw - 3.4 * u - 10:.1f} 990Z" fill="{SEA2}"/>'
              f'<path d="M{cw - 3.3 * u - 8:.1f} 880 C{cw - 1.5 * u:.1f} 866 {cw + 1.5 * u:.1f} 866 {cw + 3.3 * u + 8:.1f} 880" stroke="{NAVY}" stroke-width="8" fill="none"{RC}/>')
        # bốn ngón ôm sau máy, lộ một dải nhô 0,3 cm qua mép phải: mép gợn nhẹ theo từng ngón, ngón út nhỏ nhất
        d = f"M{X1 - 2:.1f} {fy_top - 0.1 * u:.1f}"
        yy = fy_top
        seps = ""
        for k, fh in enumerate(fing):
            fh *= u
            bulge = (0.46 - 0.04 * k) * u
            d += (f" C{X1 + bulge * 0.7:.1f} {yy:.1f} {X1 + bulge:.1f} {yy + fh * 0.2:.1f} {X1 + bulge:.1f} {yy + fh * 0.5:.1f}"
                  f" C{X1 + bulge:.1f} {yy + fh * 0.82:.1f} {X1 + bulge * 0.75:.1f} {yy + fh:.1f} {X1 + 0.2 * u:.1f} {yy + fh + 0.05 * u:.1f}")
            if k < 3:
                seps += f'<path d="M{X1 + 0.14 * u:.1f} {yy + fh + 0.03 * u:.1f} l{0.22 * u:.1f} {-0.02 * u:.1f}"{line(0.38, 0.07 * u)}/>'
            seps += f'<path d="M{X1 + bulge * 0.55:.1f} {yy + fh * 0.22:.1f} q{bulge * 0.35:.1f} {fh * 0.2:.1f} {bulge * 0.3:.1f} {fh * 0.45:.1f}" stroke="{SKL}" stroke-width="{0.07 * u:.1f}" fill="none"{RC}/>'
            yy += fh + 0.05 * u
        d += f" L{X1 - 2:.1f} {yy + 0.2 * u:.1f}Z"
        o += f'<path d="{d}" fill="{SK}"/>' + seps
        # bóng máy đổ lên gót tay
        o += f'<rect x="{X0 + 0.3 * u:.1f}" y="{Y1 - 4:.1f}" width="{w - 0.3 * u:.1f}" height="{0.45 * u:.1f}" rx="{0.2 * u:.1f}"{shade(0.22)}/>'
    o += f'<rect x="{x - 6}" y="{y + 10}" width="{w + 12}" height="{h}" rx="34" fill="{NAVY}" fill-opacity="0.45"/>'
    o += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="32" fill="{GR3}"/><rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="28" fill="{NAVY}"/>'
    o += clip(cid, sx, sy, sw, sh, 12) + f'<g clip-path="url(#{cid})"><rect x="{sx}" y="{sy}" width="{sw}" height="{sh}" fill="url(#{p}scr)"/>{screen}</g>'
    o += f'<rect x="{x + w / 2 - 30:.0f}" y="{y + 12}" width="60" height="8" rx="4" fill="{GR3}"/>'
    if not hand:
        return o
    # gò ngón cái (phía trước, phủ góc dưới-trái máy), nối liền gót tay dưới đáy máy
    d1 = (_m.cos(a1), -_m.sin(a1))
    n1 = (d1[1], -d1[0])          # pháp tuyến hướng ra mép ngoài (trên-trái)
    rM = 1.12 * u
    Mo = (M[0] + n1[0] * rM, M[1] + n1[1] * rM)
    Mi = (M[0] - n1[0] * rM, M[1] - n1[1] * rM)
    then = (f'<path d="M{X0 + 1.6 * u:.1f} {Y1 + 1.4 * u:.1f} L{X0 - 0.35 * u:.1f} {Y1 + 1.4 * u:.1f}'
            + _curve([(X0 - 0.35 * u, Y1 + 1.4 * u), (X0 - 0.8 * u, Y1 - 0.7 * u), (Mo[0] - d1[0] * 0.75 * u, Mo[1] - d1[1] * 0.75 * u), Mo])
            + f' A{rM:.1f} {rM:.1f} 0 0 1 {Mi[0]:.1f} {Mi[1]:.1f}'
            + _curve([Mi, (X0 + 1.75 * u, Y1 - 1.5 * u), (X0 + 1.6 * u, Y1 + 1.4 * u)]) + 'Z" fill="' + SK + '"/>')
    then += f'<path d="M{X0 + 1.35 * u:.1f} {Y1 - 1.3 * u:.1f} C{X0 + 1.0 * u:.1f} {Y1 - 0.4 * u:.1f} {X0 + 1.1 * u:.1f} {Y1 + 0.5 * u:.1f} {X0 + 1.5 * u:.1f} {Y1 + 1.2 * u:.1f}"{line(0.18, 0.09 * u)}/>'
    o += then
    # ngón cái: hai đốt thuôn dần, đầu ngón hơi dẹt, mặt lưng có móng
    def off(P, n, r):
        return (P[0] + n[0] * r, P[1] + n[1] * r)
    d2 = (_m.cos(a2), -_m.sin(a2))
    n2 = (d2[1], -d2[0])
    dj = (_m.cos((a1 + a2) / 2), -_m.sin((a1 + a2) / 2))
    nj = (dj[1], -dj[0])
    rT = 0.86 * u
    C = (T[0] - d2[0] * rT, T[1] - d2[1] * rT)            # tâm cung đầu ngón
    mid1 = ((M[0] + J[0]) / 2, (M[1] + J[1]) / 2)
    mid2 = ((J[0] + C[0]) / 2, (J[1] + C[1]) / 2)
    outer = [Mo, off(mid1, n1, 1.02 * u), off(J, nj, 0.98 * u), off(mid2, n2, 0.9 * u), off(C, n2, rT)]
    inner = [off(C, n2, -rT), off(mid2, n2, -0.98 * u), off(J, nj, -0.95 * u), off(mid1, n1, -1.06 * u), Mi]
    tp = (f'M{outer[0][0]:.1f} {outer[0][1]:.1f}' + _curve(outer)
          + f' A{rT:.1f} {rT * 0.95:.1f} {_m.degrees(-a2):.1f} 0 1 {inner[0][0]:.1f} {inner[0][1]:.1f}' + _curve(inner)
          + f' A{rM:.1f} {rM:.1f} 0 0 1 {Mo[0]:.1f} {Mo[1]:.1f}Z')
    sp = (f'M{outer[1][0]:.1f} {outer[1][1]:.1f}' + _curve(outer[1:]) + f' A{rT:.1f} {rT * 0.95:.1f} {_m.degrees(-a2):.1f} 0 1 {inner[0][0]:.1f} {inner[0][1]:.1f}' + _curve(inner[:4]) + 'Z')
    thumb = f'<path d="{sp}" transform="translate({0.12 * u:.1f} {0.2 * u:.1f})"{shade(0.28)}/>'      # bóng ngón đổ lên màn hình
    thumb += f'<path d="{tp}" fill="{SK}"/>'
    thumb += f'<path d="M{outer[0][0]:.1f} {outer[0][1]:.1f}' + _curve(outer[:4]) + f'" stroke="{SKL}" stroke-width="{0.12 * u:.1f}" fill="none"{RC}/>'
    thumb += f'<path d="M{inner[1][0]:.1f} {inner[1][1]:.1f}' + _curve(inner[1:]) + f'"{line(0.22, 0.1 * u)}/>'
    ang = _m.degrees(_m.atan2(J[1] - M[1], J[0] - M[0])) + 90
    # nếp khớp ngón cái (mặt lưng): hai vạch ngắn cong ngang thân ngón
    for k, (ln, op) in enumerate(((0.62, 0.3), (0.45, 0.22))):
        cx_, cy_ = J[0] + (k * 0.22 - 0.05) * u * dj[0] + 0.1 * u * nj[0], J[1] + (k * 0.22 - 0.05) * u * dj[1] + 0.1 * u * nj[1]
        thumb += (f'<g transform="rotate({ang - 4:.1f} {cx_:.1f} {cy_:.1f})"><path d="M{cx_ - ln * u / 2:.1f} {cy_:.1f} q{ln * u / 2:.1f} {0.12 * u:.1f} {ln * u:.1f} 0"'
                  f'{line(op, 0.07 * u)}/></g>')
    # móng: dài 1,15 cm, rộng 0,95 cm, cách đầu ngón 0,22 cm, lệch nhẹ về mép ngoài
    nc = (T[0] - d2[0] * (0.22 * u + 0.58 * u) + n2[0] * 0.08 * u, T[1] - d2[1] * (0.22 * u + 0.58 * u) + n2[1] * 0.08 * u)
    nang = _m.degrees(_m.atan2(d2[1], d2[0]))
    thumb += (f'<g transform="rotate({nang:.1f} {nc[0]:.1f} {nc[1]:.1f})">'
              f'<path d="M{nc[0] - 0.58 * u:.1f} {nc[1] - 0.44 * u:.1f} L{nc[0] + 0.3 * u:.1f} {nc[1] - 0.47 * u:.1f} Q{nc[0] + 0.6 * u:.1f} {nc[1]:.1f} {nc[0] + 0.3 * u:.1f} {nc[1] + 0.47 * u:.1f} '
              f'L{nc[0] - 0.58 * u:.1f} {nc[1] + 0.44 * u:.1f} Q{nc[0] - 0.68 * u:.1f} {nc[1]:.1f} {nc[0] - 0.58 * u:.1f} {nc[1] - 0.44 * u:.1f}Z" fill="{SKL}"/>'
              f'<path d="M{nc[0] - 0.58 * u:.1f} {nc[1] - 0.44 * u:.1f} L{nc[0] + 0.3 * u:.1f} {nc[1] - 0.47 * u:.1f} Q{nc[0] + 0.6 * u:.1f} {nc[1]:.1f} {nc[0] + 0.3 * u:.1f} {nc[1] + 0.47 * u:.1f} '
              f'L{nc[0] - 0.58 * u:.1f} {nc[1] + 0.44 * u:.1f}"{line(0.3, 0.05 * u)}/>'
              f'<path d="M{nc[0] + 0.05 * u:.1f} {nc[1] - 0.3 * u:.1f} q{0.2 * u:.1f} {0.3 * u:.1f} 0 {0.6 * u:.1f}" stroke="{W}" stroke-opacity="0.6" stroke-width="{0.08 * u:.1f}" fill="none"{RC}/></g>')
    o += g(thumb_id, thumb)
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
    parts = [defs(p), o, counter if mode != "mo" else "", key, hopper, floor]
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
    # dây cờ sát mép trên, bút chì + tẩy sát mép dưới: hai mép không còn là mảng một màu (luật kín khung)
    cols = (ORG, YB, SKY1, G2)
    flags = f'<path d="M-10 6 Q270 40 550 6" stroke="{BROWN_D}" stroke-width="3" fill="none"/>' + "".join(
        f'<path d="M{x} {6 + 17 * (1 - ((x + 15 - 270) / 280) ** 2):.1f} l30 0 l-15 30Z" fill="{cols[i % 4]}"/>' for i, x in enumerate(range(0, 540, 45)))
    edge = (f'<rect x="150" y="930" width="160" height="14" rx="7" fill="{YB}" transform="rotate(-4 230 937)"/><path d="M150 932 l-16 7 l16 6Z" fill="{BROWN_D}"/>'
            f'<rect x="380" y="922" width="60" height="30" rx="6" fill="{W}"/><rect x="380" y="922" width="22" height="30" rx="6" fill="{SKY1}"/>')
    return svg(defs(p), wall, win, shelves, desk, plant, phone, books, flags, edge)



# ================= Bản viết lại 26/12/2026: một câu hỏi, hai con chim, một mẹo =================
def dong_ho(cx, cy, R, kim_id="kim"):
    """Đồng hồ treo tường: mặt trắng, viền gỗ, 12 vạch; kim giờ đứng, kim phút là lớp riêng (quay quanh tâm)."""
    import math as _m
    o = E(cx + 4, cy + 6, R + 8, R + 8, NAVY, ' fill-opacity="0.35"') + E(cx, cy, R + 8, R + 8, BROWN) + E(cx, cy, R, R, W)
    for k in range(12):
        a = _m.radians(k * 30)
        r0 = R * (0.78 if k % 3 else 0.7)
        o += f'<path d="M{cx + r0 * _m.sin(a):.1f} {cy - r0 * _m.cos(a):.1f} L{cx + R * 0.9 * _m.sin(a):.1f} {cy - R * 0.9 * _m.cos(a):.1f}" stroke="{NAVY}" stroke-width="{5 if k % 3 == 0 else 3}"{RC}/>'
    o += f'<path d="M{cx} {cy} L{cx - R * 0.3:.1f} {cy - R * 0.38:.1f}" stroke="{NAVY}" stroke-width="9"{RC}/>'
    o += g(kim_id, f'<path d="M{cx} {cy + R * 0.12:.1f} L{cx} {cy - R * 0.78:.1f}" stroke="{ORG}" stroke-width="6"{RC}/>')
    o += E(cx, cy, 8, 8, NAVY)
    return o


def c_dong_ho(p="dh"):
    """Khung 0: định xem một video, kim phút quay vèo — đã hết một tiếng."""
    r = random.Random(21)
    o = phong_ngu(p, r, window=False)
    o += dong_ho(270, 318, 62)
    x, y, w, h = 110, 410, 220, 380
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    tw = sw - 50
    col, D = cot_thumb(sx + 25, sy, tw, ("meo", "bong", "mon", "sao", "buon", "bong"), 18)
    phone = dien_thoai(p, x, y, w, h, g("cot", col))
    return svg(defs(p), o, phone), D


def hop_mini(p, x, y, w, h, letter, bird_pose="stand", bird_id=None, grains="full", glow_id=None, extra=""):
    """Mặt cắt hộp nuôi chim thu nhỏ (dùng cho cảnh so sánh A/B xếp trên–dưới)."""
    o = (f'<rect x="{x + 6}" y="{y + 10}" width="{w}" height="{h}" rx="12" fill="{NAVY}" fill-opacity="0.3"/>'
         f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{BROWN_D}"/><rect x="{x + 14}" y="{y + 14}" width="{w - 28}" height="{h - 28}" rx="6" fill="url(#{p}box)"/>')
    o += "".join(f'<path d="M{x + 14} {yy:.0f} L{x + w - 14} {yy:.0f}" stroke="{BROWN_D}" stroke-opacity="0.3" stroke-width="3"/>' for yy in (y + h * 0.35, y + h * 0.62))
    o += f'<rect x="{x + 28}" y="{y + 26}" width="76" height="76" rx="12" fill="{NAVY}"/>' + txt(x + 66, y + 86, letter, 60, YB)
    bx, byy = x + w - 90, y + h * 0.42
    o += E(bx, byy, 28, 28, GR3) + E(bx, byy, 19, 19, ORG)
    if glow_id:
        o += g(glow_id, f'<circle cx="{bx}" cy="{byy:.0f}" r="36" fill="none" stroke="{YB}" stroke-width="5"/>')
    hx, hy = x + w - 140, y + h - 80
    o += f'<rect x="{hx}" y="{hy}" width="100" height="44" rx="8" fill="{GR3}"/><rect x="{hx + 8}" y="{hy + 8}" width="84" height="28" rx="6" fill="{NAVY}" fill-opacity="0.6"/>'
    gr = "".join(E(hx + 16 + k * 13 + (k % 2) * 2, hy + 30 - (k % 3) * 5, 5, 3.5, SAND) for k in range(6))
    if grains == "full":
        o += gr
    else:
        o += f'<path d="M{hx + 20} {hy + 14} L{hx + 80} {hy + 32} M{hx + 80} {hy + 14} L{hx + 20} {hy + 32}" stroke="{W}" stroke-opacity="0.75" stroke-width="5"{RC}/>'
    o += f'<rect x="{x + 14}" y="{y + h - 36}" width="{w - 28}" height="22" fill="{BROWN}"/>'
    o += chim(x + 170, y + h - 36, 1.0, bird_pose, bird_id)
    return o + extra


def c_hai_hop(p, mode):
    """Hai hộp A (trên) và B (dưới) trong phòng thí nghiệm cũ.
    mode: 'dau' (cả hai đứng), 'het' (máng trống: A nằm nghỉ, B vẫn mổ), 'ban' (A mờ, B sáng viền — bạn là chim B)."""
    r = random.Random(31)
    o = lab(p, r, 760)
    X, Wd, H = 42, 456, 236
    yA, yB = 228, 488
    if mode == "dau":
        A = hop_mini(p, X, yA, Wd, H, "A", "stand", "dauA")
        B = hop_mini(p, X, yB, Wd, H, "B", "stand", "dauB")
    elif mode == "het":
        A = hop_mini(p, X, yA, Wd, H, "A", "rest", "nghiA", grains="empty")
        B = hop_mini(p, X, yB, Wd, H, "B", "stand", "dauB", grains="empty", glow_id="loeB")
    else:
        A = hop_mini(p, X, yA, Wd, H, "A", "rest", "nghiA") + f'<rect x="{X}" y="{yA}" width="{Wd}" height="{H}" rx="12" fill="{NAVY}" fill-opacity="0.55"/>'
        ph = (f'<rect x="{X + 290}" y="{yB + 112}" width="54" height="92" rx="10" fill="{GR3}"/><rect x="{X + 295}" y="{yB + 118}" width="44" height="80" rx="7" fill="{NAVY}"/>'
              + star(X + 317, yB + 158, 15, YB))
        B = hop_mini(p, X, yB, Wd, H, "B", "stand", "dauB", glow_id="loeB", extra=ph)
        B += g("vien", f'<rect x="{X - 8}" y="{yB - 8}" width="{Wd + 16}" height="{H + 16}" rx="18" fill="none" stroke="{YB}" stroke-width="9"/>')
    return svg(defs(p), o, A, B)


def c_chim_ab(p, which):
    """Cận một hộp: 'A' (đủ mười lần là có hạt, ăn xong nghỉ) hoặc 'B' (hạt lúc có lúc không, mổ mãi)."""
    r = random.Random(4)
    o = lab(p, r, 780)
    o += (f'<rect x="30" y="250" width="480" height="540" rx="12" fill="{BROWN_D}"/><rect x="50" y="270" width="440" height="500" rx="6" fill="url(#{p}box)"/>'
          + "".join(f'<path d="M50 {y} L490 {y}" stroke="{BROWN_D}" stroke-opacity="0.3" stroke-width="3"/>' for y in (370, 470, 570, 670)))
    key = f'<circle cx="420" cy="430" r="34" fill="{GR3}"/><circle cx="420" cy="430" r="24" fill="{ORG}"/>'
    hopper = f'<rect x="360" y="580" width="110" height="60" rx="8" fill="{GR3}"/><rect x="370" y="590" width="90" height="40" rx="6" fill="{NAVY}" fill-opacity="0.6"/>'
    grains = "".join(E(380 + k * 14 + (k % 2) * 3, 618 - (k % 3) * 6, 6, 4, SAND) for k in range(6))
    floor = f'<rect x="50" y="740" width="440" height="30" fill="{BROWN}"/>' + "".join(E(r.uniform(80, 460), r.uniform(745, 765), 4, 3, SAND, ' fill-opacity="0.7"') for _ in range(10))
    badge = f'<rect x="76" y="296" width="110" height="110" rx="16" fill="{NAVY}"/>' + txt(131, 382, which, 86, YB)
    parts = [defs(p), o, badge, key, hopper, floor]
    if which == "A":
        dots = "".join(E(214 + (k % 5) * 30, 330 + (k // 5) * 34, 11, 11, YB) for k in range(10))
        parts += [g("cham", dots), grains, chim(250, 740, 1.6, "rest", "nghi"),
                  g("thoi", f'<path d="M340 560 q10 -10 20 0 q10 10 20 0" stroke="{W}" stroke-width="5" fill="none"{RC}/><path d="M360 520 q8 -8 16 0 q8 8 16 0" stroke="{W}" stroke-width="4" fill="none"{RC}/>')]
    else:
        q = f'<rect x="206" y="296" width="110" height="110" rx="16" fill="{NAVY}" fill-opacity="0.85"/>' + txt(261, 382, "?", 86, W)
        parts += [q, g("hat", grains), chim(300, 740, 1.6, "stand", "dau"),
                  g("loe", f'<circle cx="420" cy="430" r="44" fill="none" stroke="{YB}" stroke-width="6"/>')]
    return svg(*parts)


def c_vuot_mo(p="vm"):
    """Vuốt = mổ: trên là khung tròn có chim B mổ nút, dưới là bàn tay vuốt điện thoại cùng nhịp."""
    r = random.Random(41)
    o = phong_ngu(p, r)
    cx, cy, R = 270, 335, 98
    cid = f"{p}tron"
    inset = (E(cx + 5, cy + 8, R + 10, R + 10, NAVY, ' fill-opacity="0.4"') + E(cx, cy, R + 10, R + 10, YB)
             + clip(cid, cx - R, cy - R, 2 * R, 2 * R, R) + f'<g clip-path="url(#{cid})"><rect x="{cx - R}" y="{cy - R}" width="{2 * R}" height="{2 * R}" fill="url(#{p}box)"/>'
             f'<rect x="{cx - R}" y="{cy + 50}" width="{2 * R}" height="60" fill="{BROWN}"/>'
             f'<circle cx="{cx + 50}" cy="{cy - 30}" r="20" fill="{GR3}"/><circle cx="{cx + 50}" cy="{cy - 30}" r="13" fill="{ORG}"/>'
             + chim(cx - 25, cy + 52, 0.95, "stand", "dau") + "</g>")
    x, y, w, h = 150, 470, 220, 370
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    tw = sw - 50
    col, D = cot_thumb(sx + 25, sy, tw, ("buon", "meo", "buon", "sao", "mon", "buon"), 18)
    phone = dien_thoai(p, x, y, w, h, g("cot", col))
    return svg(defs(p), o, inset, phone), D


def c_diem_dung(p="dd2"):
    """Mẹo: trước khi mở, thẻ nhắc trên màn hình — hồng tâm (xem để làm gì), đồng hồ cát (bao lâu), nút vàng."""
    r = random.Random(51)
    o = phong_ngu(p, r)
    x, y, w, h = 70, 250, 270, 470
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    cx = sx + sw / 2
    tx, hx, iy = cx - 52, cx + 56, sy + 112
    card = (f'<rect x="{sx + 14}" y="{sy + 40}" width="{sw - 28}" height="{sh - 120}" rx="22" fill="{W}"/>'
            + E(tx, iy, 44, 44, RED) + E(tx, iy, 30, 30, W) + E(tx, iy, 16, 16, RED)
            + f'<path d="M{hx - 26} {iy - 42} L{hx + 26} {iy - 42} L{hx} {iy} L{hx + 26} {iy + 42} L{hx - 26} {iy + 42} L{hx} {iy}Z" fill="{SAND2}" stroke="{BROWN}" stroke-width="6"{RC}/>'
            + f'<path d="M{hx - 12} {iy + 36} L{hx + 12} {iy + 36} L{hx} {iy + 18}Z" fill="{BROWN}"/>')
    by_ = sy + 176
    btn = g("nut", f'<rect x="{cx - 66}" y="{by_}" width="132" height="54" rx="27" fill="{YB}"/>'
            f'<path d="M{cx + 8} {by_ + 27} l12 12 l24 -24" stroke="{NAVY}" stroke-width="7" fill="none"{RC}/>')
    phone = dien_thoai(p, x, y, w, h, g("the", card) + btn)
    return svg(defs(p), o, phone)


def c_luot_it(p="li"):
    """Phòng ngủ: bảng tối trên tường làm nền cho hai thanh so sánh; điện thoại úp trên tủ đầu giường."""
    r = random.Random(61)
    o = phong_ngu(p, r, window=False)
    o += (f'<rect x="28" y="285" width="484" height="300" rx="16" fill="{BROWN}"/><rect x="40" y="297" width="460" height="276" rx="10" fill="{NAVY}"/>'
          f'<rect x="40" y="297" width="460" height="276" rx="10" fill="{SEA2}" fill-opacity="0.35"/>')
    o += f'<rect x="444" y="716" width="80" height="16" rx="5" fill="{GR3}"/><rect x="450" y="712" width="68" height="6" rx="3" fill="{GR2}"/>'
    o += g("sao", "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{W}"/>' for x, y in ((80, 240), (190, 255), (350, 235), (470, 250), (130, 640), (300, 650))))
    o += g("trang", f'<circle cx="440" cy="180" r="30" fill="{YB}"/><circle cx="454" cy="170" r="28" fill="{NAVY}"/>')
    return svg(defs(p), o)


_dh, D_DH = c_dong_ho()
_vm, D_VM = c_vuot_mo()


def vien_tren(r):
    """Kệ sách sát mép trên (y 40–110): mép trên không còn là mảng một màu (luật kín khung)."""
    return ke_sach(-10, 560, (110,), r, (SEA, SAND2, ORG, GR1, G2, SKY1))


def vien_duoi(y=880):
    """Đồ vật sát mép dưới trên mặt bàn: bút, tẩy, sổ — mép dưới có chi tiết."""
    return (f'<rect x="20" y="{y}" width="140" height="22" rx="5" fill="{SEA}"/><rect x="30" y="{y - 20}" width="120" height="22" rx="5" fill="{SAND2}"/>'
            f'<rect x="230" y="{y + 30}" width="110" height="12" rx="6" fill="{YB}" transform="rotate(-8 285 {y + 36})"/><path d="M228 {y + 44} l-14 4 l12 -14Z" fill="{BROWN_D}"/>'
            f'<rect x="400" y="{y + 10}" width="70" height="40" rx="6" fill="{W}"/>' + "".join(f'<path d="M410 {y + 22 + k * 10} L460 {y + 22 + k * 10}" stroke="{GR1}" stroke-width="3"/>' for k in range(3)))


# ================= Tập #5: AI đoán từng chữ =================
def chips_kb(sx, sw, kb_y, hot=1, hot_id="goi"):
    """Bàn phím điện thoại có hàng ba ô gợi ý chữ; ô `hot` sáng vàng (lớp riêng)."""
    o = f'<rect x="{sx}" y="{kb_y}" width="{sw}" height="170" fill="{GR1}"/>' + "".join(
        f'<rect x="{sx + 8 + c * ((sw - 16) / 7):.0f}" y="{kb_y + 52 + rr * 38}" width="{(sw - 16) / 7 - 6:.0f}" height="30" rx="6" fill="{W}"/>' for rr in range(3) for c in range(7))
    cw = (sw - 12) / 3
    for k in range(3):
        cx0 = sx + 6 + k * cw
        chip = (f'<rect x="{cx0:.0f}" y="{kb_y + 8}" width="{cw - 6:.0f}" height="36" rx="12" fill="{YB if k == hot else W}"/>'
                + f'<rect x="{cx0 + 12:.0f}" y="{kb_y + 22}" width="{cw - 30:.0f}" height="8" rx="4" fill="{NAVY if k == hot else SEA}"/>')
        o += g(hot_id, chip) if k == hot else chip
    return o


def dong_chu(x, y, lens, col, h=10, gap=22, ids=None):
    """Các dòng chữ giả (vạch bo tròn); ids: mã lớp cho từng dòng (None = không tách lớp)."""
    o = ""
    for k, L in enumerate(lens):
        d = f'<rect x="{x}" y="{y + k * gap}" width="{L}" height="{h}" rx="{h / 2}" fill="{col}"/>'
        o += g(ids[k], d) if ids and ids[k] else d
    return o


def c_go_phim(p="gp"):
    """Khung 0: đang gõ 'chúc mừng', hàng ô gợi ý nằm NGAY TRÊN đầu ngón cái (không bị che), ô giữa sáng vàng."""
    r = random.Random(51)
    o = phong_ngu(p, r)
    x, y, w, h = 80, 290, 260, 480
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    bubble = f'<rect x="{sx + 20}" y="{sy + 8}" width="{sw - 70}" height="42" rx="18" fill="{SKY1}"/>' + "".join(f'<rect x="{sx + 36 + k * 44}" y="{sy + 24}" width="34" height="10" rx="5" fill="{W}"/>' for k in range(3))
    typing = f'<rect x="{sx + 14}" y="{sy + 58}" width="{sw - 28}" height="42" rx="16" fill="{W}"/>' + "".join(f'<rect x="{sx + 28 + k * 50}" y="{sy + 74}" width="40" height="10" rx="5" fill="{GR3}"/>' for k in range(2))
    cursor = g("tro", f'<rect x="{sx + 132}" y="{sy + 66}" width="5" height="26" fill="{SEA}"/>')
    kb = chips_kb(sx, sw, sy + 104)
    return svg(defs(p), o, dien_thoai(p, x, y, w, h, bubble + typing + cursor + kb))


def c_chatbot(p="cb"):
    r = random.Random(52)
    o = phong_ngu(p, r, window=False) + vien_tren(r) + ban_go(p, 760) + vien_duoi()
    o += f'<circle cx="460" cy="200" r="34" fill="{YB}"/><circle cx="476" cy="188" r="32" fill="url(#{p}night)"/>'
    x, y, w, h = 120, 230, 300, 560
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    q = f'<rect x="{sx + 80}" y="{sy + 30}" width="{sw - 100}" height="56" rx="22" fill="{SEA}"/>' + dong_chu(sx + 100, sy + 52, (120,), W)
    cid = f"{p}tl"
    lines = dong_chu(sx + 36, sy + 132, (190, 170, 186, 150, 180, 120, 176, 160, 188, 140, 172, 130, 184, 150), GR3)
    a = (f'<rect x="{sx + 16}" y="{sy + 110}" width="{sw - 50}" height="300" rx="22" fill="{W}"/>'
         + clip(cid, sx + 16, sy + 122, sw - 50, 236) + f'<g clip-path="url(#{cid})">{g("chay", lines)}</g>')
    cursor = g("tro", f'<rect x="{sx + 36}" y="{sy + 368}" width="6" height="22" fill="{SEA}"/>')
    inp = f'<rect x="{sx + 14}" y="{sy + sh - 70}" width="{sw - 28}" height="50" rx="20" fill="{GR1}"/>'
    phone = dien_thoai(p, x, y, w, h, q + a + cursor + inp, hand=False)
    return svg(defs(p), o, phone)


def c_ba_goi_y(p="bg"):
    r = random.Random(53)
    o = lop(p, r)
    o += f'<rect x="40" y="380" width="180" height="56" rx="14" fill="{W}" fill-opacity="0.18"/>'
    arrows = ""
    for k, (yy, wd, col, op) in enumerate(((338, 10, YB, 1), (458, 6, W, 0.75), (578, 6, W, 0.6))):
        a = (f'<path d="M226 408 C252 408 252 {yy} {276} {yy}" stroke="{col}" stroke-opacity="{op}" stroke-width="{wd}" fill="none"{RC}/>'
             f'<path d="M{262} {yy - 12} L{280} {yy} L{262} {yy + 12}" stroke="{col}" stroke-opacity="{op}" stroke-width="{wd}" fill="none"{RC}/>')
        arrows += g("mui", a) if k == 0 else a
    o += f'<rect x="276" y="300" width="190" height="80" rx="16" fill="{YB}" fill-opacity="0.22"/>'
    o += f'<path d="M60 700 q20 -14 40 0 q20 14 40 0" stroke="{W}" stroke-opacity="0.7" stroke-width="6" fill="none"{RC}/>'
    return svg(defs(p), o, arrows)


def may_nao(cx, cy, s, p, glow_id="sang"):
    """Khối não máy: hộp bo tròn xám có đường mạch và lõi sáng."""
    o = (f'<rect x="{cx - 120 * s}" y="{cy - 90 * s}" width="{240 * s}" height="{180 * s}" rx="{40 * s}" fill="{GR3}"/>'
         f'<rect x="{cx - 104 * s}" y="{cy - 74 * s}" width="{208 * s}" height="{148 * s}" rx="{30 * s}" fill="{NAVY}"/>')
    for dx, dy in ((-70, -40), (60, -46), (-60, 44), (70, 40), (0, -60)):
        o += f'<path d="M{cx} {cy} L{cx + dx * s:.0f} {cy + dy * s:.0f}" stroke="{CYAN}" stroke-width="{5 * s:.1f}"{RC}/>' + E(cx + dx * s, cy + dy * s, 7 * s, 7 * s, CYAN)
    o += g(glow_id, f'<circle cx="{cx}" cy="{cy}" r="{60 * s:.0f}" fill="url(#{p}glow)"/>' + E(cx, cy, 20 * s, 20 * s, YB))
    return o


def c_kho_chu(p="kc"):
    r = random.Random(54)
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += vien_tren(r) + ke_sach(-10, 130, (300, 430, 560, 690), r, (SEA, SAND2, ORG, SKY1, GR1, G2)) + ke_sach(410, 560, (300, 430, 560, 690), r, (SAND, SEA, GR1, ORG, SKY1, G2))
    o += f'<rect x="0" y="760" width="540" height="200" fill="url(#{p}wood)"/><rect x="0" y="760" width="540" height="14" fill="{SAND2}" fill-opacity="0.5"/>'
    for k, (bx, c) in enumerate(((40, SEA), (70, ORG), (420, G2), (455, SAND2))):
        o += f'<rect x="{bx}" y="{800 - k % 2 * 20}" width="70" height="22" rx="4" fill="{c}"/>'
    o += vien_duoi()
    # đồ bay xuống: sách, trang giấy, cửa sổ web (lặp mỗi 240 px theo chiều dọc)
    cid = f"{p}cot"
    items = ""
    for row in range(3):
        y0 = -40 + row * 240
        items += (f'<rect x="160" y="{y0}" width="64" height="44" rx="6" fill="{ORG}"/><rect x="166" y="{y0 + 6}" width="8" height="32" fill="{RED}"/>'
                  f'<g transform="rotate(-8 300 {y0 + 60})"><rect x="270" y="{y0 + 40}" width="60" height="76" rx="4" fill="{W}"/>' + dong_chu(280, y0 + 54, (40, 34, 40, 28), GR1, h=6, gap=14) + "</g>"
                  f'<rect x="340" y="{y0 + 140}" width="84" height="62" rx="8" fill="{SKY1}"/><rect x="340" y="{y0 + 140}" width="84" height="14" rx="6" fill="{SEA}"/>' + dong_chu(350, y0 + 164, (60, 44), W, h=6, gap=14)
                  + f'<rect x="190" y="{y0 + 150}" width="56" height="40" rx="5" fill="{G2}"/><rect x="194" y="{y0 + 154}" width="8" height="32" fill="{SAND}"/>')
    fall = clip(cid, 130, 200, 280, 300) + f'<g clip-path="url(#{cid})">{g("bay", items)}</g>'
    o += f'<path d="M270 470 L270 500" stroke="{CYAN}" stroke-width="6" stroke-dasharray="6 8"/>'
    return svg(defs(p), o, fall, may_nao(270, 600, 1.0, p))


def toa(x, y, w, h, c, q=False):
    """Toa tàu mảnh chữ: khối bo tròn có vạch chữ, hai bánh; q=True là toa dấu hỏi."""
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="14" fill="{c}"/>'
         + E(x + w * 0.25, y + h + 4, 12, 12, GR3) + E(x + w * 0.75, y + h + 4, 12, 12, GR3) + E(x + w * 0.25, y + h + 4, 5, 5, GR1) + E(x + w * 0.75, y + h + 4, 5, 5, GR1))
    o += txt(x + w / 2, y + h * 0.72, "?", int(h * 0.62), W) if q else f'<rect x="{x + 14}" y="{y + h / 2 - 5}" width="{w - 28}" height="10" rx="5" fill="{W}" fill-opacity="0.85"/>'
    return o


def dau_tau(x, y, p):
    return (f'<rect x="{x}" y="{y - 20}" width="110" height="90" rx="18" fill="{RED}"/><rect x="{x + 60}" y="{y - 50}" width="40" height="40" rx="8" fill="{RED_D}"/>'
            f'<rect x="{x + 14}" y="{y - 6}" width="40" height="30" rx="6" fill="{SKY1}"/><rect x="{x + 20}" y="{y - 74}" width="24" height="54" rx="6" fill="{GR3}"/>'
            + E(x + 28, y + 74, 16, 16, GR3) + E(x + 82, y + 74, 16, 16, GR3) + E(x + 28, y + 74, 6, 6, GR1) + E(x + 82, y + 74, 6, 6, GR1))


def ray(y):
    return (f'<rect x="-10" y="{y}" width="560" height="10" fill="{GR3}"/>' + "".join(f'<rect x="{x}" y="{y + 8}" width="26" height="12" rx="3" fill="{BROWN_D}"/>' for x in range(-10, 560, 44)))


def c_tau_chu(p="tc"):
    r = random.Random(55)
    o = phong_ngu(p, r, window=False) + vien_tren(r) + ban_go(p, 640) + vien_duoi()
    o += ray(560)
    cols = (ORG, SEA, G2, SAND2)
    cars = "".join(toa(186 + k * 84, 480, 74, 62, c) for k, c in enumerate(cols[:2]))
    o += cars + dau_tau(356, 476, p)
    o += "".join(f'<path d="M{186 + k * 84 - 10} 520 l10 0" stroke="{GR3}" stroke-width="6"/>' for k in range(1, 3))
    newcar = g("moi", toa(84, 480, 74, 62, NAVY, q=True))
    smoke = g("khoi", E(388, 380, 22, 18, W, ' fill-opacity="0.8"') + E(410, 346, 28, 22, W, ' fill-opacity="0.6"') + E(436, 306, 34, 26, W, ' fill-opacity="0.4"'))
    return svg(defs(p), o, newcar, smoke)


def c_manh_chu(p="mc"):
    r = random.Random(56)
    o = lop(p, r)
    left = f'<rect x="60" y="360" width="150" height="90" rx="18" fill="{ORG}"/>' + dong_chu(80, 400, (110,), W)
    right = g("manh", f'<rect x="216" y="360" width="100" height="90" rx="18" fill="{SEA}"/>' + dong_chu(236, 400, (60,), W))
    cut = g("keo", f'<path d="M213 320 L213 480" stroke="{W}" stroke-width="5" stroke-dasharray="10 10"/>'
                   f'<circle cx="198" cy="300" r="14" fill="none" stroke="{YB}" stroke-width="7"/><circle cx="228" cy="300" r="14" fill="none" stroke="{YB}" stroke-width="7"/>'
                   f'<path d="M204 312 L222 340 M222 312 L204 340" stroke="{W}" stroke-width="7"{RC}/>')
    single = f'<rect x="350" y="360" width="120" height="90" rx="18" fill="{G2}"/>' + dong_chu(372, 400, (76,), W)
    hint = (f'<path d="M135 480 q0 40 0 60" stroke="{W}" stroke-opacity="0.5" stroke-width="5" fill="none"{RC}/>'
            f'<path d="M410 480 q0 40 0 60" stroke="{W}" stroke-opacity="0.5" stroke-width="5" fill="none"{RC}/>'
            + E(135, 570, 14, 14, YB) + E(266, 570, 14, 14, YB) + E(410, 570, 14, 14, YB))
    return svg(defs(p), o, left, right, cut, single, hint)


def c_tau_dai(p="td"):
    r = random.Random(57)
    o = phong_ngu(p, r, window=False) + vien_tren(r) + ban_go(p, 640) + vien_duoi()
    o += ray(560)
    cols = (ORG, SEA, G2, SAND2, SKY1, RED)
    cars = "".join(toa(-420 + k * 84, 480, 74, 62, cols[k % 6]) for k in range(16)) + "".join(f'<path d="M{-430 + k * 84} 520 l10 0" stroke="{GR3}" stroke-width="6"/>' for k in range(1, 16))
    smoke = g("khoi", E(470, 380, 22, 18, W, ' fill-opacity="0.8"') + E(440, 346, 28, 22, W, ' fill-opacity="0.6"') + E(400, 306, 34, 26, W, ' fill-opacity="0.4"'))
    o += f'<rect x="24" y="250" width="160" height="160" rx="80" fill="{NAVY}" fill-opacity="0.0"/>'
    cid = f"{p}doan"
    train = clip(cid, -10, 440, 446, 140) + f'<g clip-path="url(#{cid})">{g("tau", cars)}</g>'
    return svg(defs(p), o, train, dau_tau(430, 476, p), smoke)


def c_bang_diem(p="bd"):
    r = random.Random(58)
    o = lop(p, r)
    cols = (ORG, SEA, G2, SAND2, SKY1, RED)
    lens = (300, 250, 210, 150, 110, 70, 40)
    rows = ""
    for k, L in enumerate(lens):
        y = 250 + k * 54
        op = 1 if k < 3 else 0.45
        rows += f'<rect x="54" y="{y}" width="70" height="38" rx="10" fill="{cols[k % 6]}" fill-opacity="{op}"/><rect x="138" y="{y + 10}" width="{L}" height="18" rx="9" fill="{W}" fill-opacity="{op}"/>'
    pick = g("chon", f'<rect x="46" y="242" width="86" height="54" rx="14" fill="none" stroke="{YB}" stroke-width="7"/>')
    out = g("bat", f'<rect x="210" y="640" width="120" height="70" rx="16" fill="{ORG}"/>' + dong_chu(232, 670, (76,), W) + f'<path d="M89 300 C89 600 160 670 206 674" stroke="{YB}" stroke-width="6" stroke-dasharray="10 10" fill="none"/>')
    return svg(defs(p), o, rows, pick, out)


def xuc_xac(cx, cy, s):
    o = f'<rect x="{cx - 34 * s}" y="{cy - 34 * s}" width="{68 * s}" height="{68 * s}" rx="{14 * s}" fill="{W}"/>'
    for dx, dy in ((-16, -16), (16, 16), (0, 0), (16, -16), (-16, 16)):
        o += E(cx + dx * s, cy + dy * s, 6 * s, 6 * s, RED)
    return o


def c_hai_may(p="hm"):
    r = random.Random(59)
    o = phong_ngu(p, r, window=False) + vien_tren(r) + ban_go(p, 700) + vien_duoi()
    o += f'<circle cx="460" cy="190" r="34" fill="{YB}"/><circle cx="476" cy="178" r="32" fill="url(#{p}night)"/>'
    phones = ""
    for k, (x, lens, ic) in enumerate(((40, (150, 120, 160, 90), "sao"), (296, (110, 160, 80, 140), "tim"))):
        y, w, h = 250, 204, 420
        sx, sy, sw = x + 10, y + 24, w - 20
        scr = (f'<rect x="{sx + 40}" y="{sy + 16}" width="{sw - 50}" height="40" rx="16" fill="{SEA}"/>' + dong_chu(sx + 56, sy + 31, (90,), W)
               + f'<rect x="{sx + 8}" y="{sy + 74}" width="{sw - 24}" height="200" rx="18" fill="{W}"/>' + dong_chu(sx + 22, sy + 96, lens, GR3, gap=26)
               + thumb(sx + 40, sy + 210, 56, ic))
        phones += (f'<rect x="{x - 4}" y="{y + 8}" width="{w + 8}" height="{h}" rx="28" fill="{NAVY}" fill-opacity="0.45"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="26" fill="{GR3}"/>'
                   f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="22" fill="{NAVY}"/><g>{scr}</g>')
    dice = g("xx", xuc_xac(270, 760, 1.0))
    return svg(defs(p), o, phones, dice)


def c_sai_chac(p="sc"):
    r = random.Random(60)
    o = phong_ngu(p, r)
    x, y, w, h = 60, 250, 270, 480
    sx, sy, sw, sh = x + 12, y + 30, w - 24, h - 60
    a = (f'<rect x="{sx + 14}" y="{sy + 30}" width="{sw - 28}" height="230" rx="22" fill="{W}"/>'
         + dong_chu(sx + 32, sy + 60, (150, 120, 0, 160, 100), GR3, gap=34)
         + f'<rect x="{sx + 32}" y="{sy + 128}" width="70" height="10" rx="5" fill="{GR3}"/>')
    wrong = g("sai", f'<rect x="{sx + 110}" y="{sy + 124}" width="70" height="18" rx="6" fill="{RED}"/>'
              f'<path d="M{sx + 106} {sy + 152} q8 -8 16 0 q8 8 16 0 q8 -8 16 0 q8 8 16 0 q8 -8 16 0" stroke="{RED}" stroke-width="4" fill="none"{RC}/>')
    tick = g("tich", E(sx + sw - 30, sy + 34, 26, 26, G2) + f'<path d="M{sx + sw - 42} {sy + 34} l9 9 l17 -17" stroke="{W}" stroke-width="6" fill="none"{RC}/>')
    return svg(defs(p), o, dien_thoai(p, x, y, w, h, a + wrong + tick))


def c_nho_to(p="nt"):
    r = random.Random(61)
    o = phong_ngu(p, r, window=False) + vien_tren(r) + ban_go(p, 700) + vien_duoi()
    # điện thoại nhỏ có bàn phím + ô gợi ý
    x, y, w, h = 36, 420, 140, 260
    sx, sy, sw = x + 8, y + 20, w - 16
    phone = (f'<rect x="{x - 3}" y="{y + 6}" width="{w + 6}" height="{h}" rx="22" fill="{NAVY}" fill-opacity="0.45"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="20" fill="{GR3}"/>'
             f'<rect x="{x + 4}" y="{y + 4}" width="{w - 8}" height="{h - 8}" rx="16" fill="{NAVY}"/>')
    kb_y = y + h - 110
    phone += f'<rect x="{sx}" y="{kb_y}" width="{sw}" height="96" fill="{GR1}"/>' + "".join(
        f'<rect x="{sx + 4 + c * ((sw - 8) / 5):.0f}" y="{kb_y + 34 + rr * 20}" width="{(sw - 8) / 5 - 4:.0f}" height="16" rx="4" fill="{W}"/>' for rr in range(3) for c in range(5))
    phone += "".join(g("goi", f'<rect x="{sx + 4 + k * ((sw - 8) / 3):.0f}" y="{kb_y + 6}" width="{(sw - 8) / 3 - 4:.0f}" height="22" rx="8" fill="{YB}"/>') if k == 1 else
                     f'<rect x="{sx + 4 + k * ((sw - 8) / 3):.0f}" y="{kb_y + 6}" width="{(sw - 8) / 3 - 4:.0f}" height="22" rx="8" fill="{W}"/>' for k in range(3))
    phone += f'<rect x="{sx + 8}" y="{sy + 20}" width="{sw - 16}" height="30" rx="12" fill="{W}"/>'
    # màn hình lớn có cửa sổ trò chuyện
    mx, my, mw, mh = 228, 250, 290, 380
    mon = (f'<rect x="{mx + 120}" y="{my + mh}" width="50" height="60" fill="{GR3}"/><rect x="{mx + 70}" y="{my + mh + 56}" width="150" height="16" rx="6" fill="{GR3}"/>'
           f'<rect x="{mx}" y="{my}" width="{mw}" height="{mh}" rx="20" fill="{GR3}"/><rect x="{mx + 12}" y="{my + 12}" width="{mw - 24}" height="{mh - 24}" rx="12" fill="{NAVY}"/>'
           f'<rect x="{mx + 110}" y="{my + 34}" width="150" height="40" rx="16" fill="{SEA}"/>' + dong_chu(mx + 126, my + 50, (110,), W)
           + f'<rect x="{mx + 28}" y="{my + 96}" width="{mw - 70}" height="220" rx="18" fill="{W}"/>' + dong_chu(mx + 46, my + 120, (180, 150, 170, 120, 160, 90), GR3, gap=30, ids=(None, None, "m3", "m4", "m5", "m6")))
    cur = g("tro", f'<rect x="{mx + 142}" y="{my + 264}" width="6" height="22" fill="{SEA}"/>')
    eq = g("bang", f'<rect x="184" y="520" width="38" height="10" rx="5" fill="{YB}"/><rect x="184" y="544" width="38" height="10" rx="5" fill="{YB}"/>')
    return svg(defs(p), o, phone, mon, cur, eq)


def c_kiem_lai(p="kl"):
    r = random.Random(62)
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>' + ke_sach(-10, 560, (220,), r, (SEA, SAND2, ORG, GR1, G2)) + vien_tren(r)
    o += f'<circle cx="460" cy="380" r="170" fill="url(#{p}lamp)" fill-opacity="0.35"/>' + ban_go(p, 420) + vien_duoi()
    o += f'<path d="M480 470 L480 330 L420 290" stroke="{GR3}" stroke-width="10" fill="none"{RC}/><path d="M436 270 L380 290 L412 330Z" fill="{GR3}"/><rect x="450" y="462" width="60" height="14" rx="5" fill="{GR3}"/>'
    # điện thoại nằm trên bàn bên trái
    x, y, w, h = 40, 500, 170, 300
    o += (f'<rect x="{x - 3}" y="{y + 8}" width="{w + 6}" height="{h}" rx="24" fill="{BROWN_D}" fill-opacity="0.6"/><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="22" fill="{GR3}"/>'
          f'<rect x="{x + 6}" y="{y + 6}" width="{w - 12}" height="{h - 12}" rx="18" fill="{NAVY}"/><rect x="{x + 16}" y="{y + 40}" width="{w - 32}" height="170" rx="16" fill="{W}"/>'
          + dong_chu(x + 30, y + 62, (110, 90, 116, 70, 100), GR3, gap=28))
    # sách mở bên phải
    o += (f'<path d="M240 540 L360 520 L480 540 L480 760 L360 740 L240 760Z" fill="{W}"/><path d="M360 520 L360 740" stroke="{GR1}" stroke-width="4"/>'
          + "".join(f'<path d="M256 {566 + k * 24} L344 {562 + k * 24}" stroke="{GR1}" stroke-width="5"{RC}/>' for k in range(7))
          + "".join(f'<path d="M376 {562 + k * 24} L464 {566 + k * 24}" stroke="{GR1}" stroke-width="5"{RC}/>' for k in range(7))
          + f'<path d="M236 764 L360 744 L484 764" stroke="{BROWN_D}" stroke-width="6" fill="none"/>')
    lens = g("kinh", f'<circle cx="410" cy="620" r="52" fill="{SKY1}" fill-opacity="0.25" stroke="{GR3}" stroke-width="12"/><path d="M446 658 L492 706" stroke="{BROWN}" stroke-width="18"{RC}/>')
    tick = g("tich", E(224, 470, 34, 34, G2) + f'<path d="M208 470 l12 12 l22 -22" stroke="{W}" stroke-width="8" fill="none"{RC}/>')
    return svg(defs(p), o, lens, tick)


def c_ca_phe(p="cp"):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + vien_tren(random.Random(63))
    o += (f'<rect x="90" y="190" width="360" height="300" rx="12" fill="{SKY1}" stroke="{W}" stroke-width="14"/><path d="M270 190 L270 490 M90 340 L450 340" stroke="{W}" stroke-width="10"/>'
          f'<circle cx="370" cy="270" r="40" fill="{YB}"/>' + E(170, 420, 60, 20, W, ' fill-opacity="0.8"'))
    o += ban_go(p, 600) + vien_duoi()
    cup = (E(220, 790, 120, 18, BROWN_D, ' fill-opacity="0.6"') + f'<path d="M140 620 L300 620 L284 780 L156 780Z" fill="{W}"/><path d="M300 650 C350 650 350 730 292 730" stroke="{W}" stroke-width="16" fill="none"/>'
           + E(220, 622, 80, 12, BROWN) + f'<rect x="146" y="660" width="148" height="20" fill="{ORG}"/>')
    steam = g("khoi", "".join(f'<path d="M{x} 600 q-14 -24 0 -48 q14 -24 0 -48" stroke="{W}" stroke-width="7" fill="none" stroke-opacity="0.8"{RC}/>' for x in (190, 222, 254)))
    bat = (f'<rect x="370" y="640" width="90" height="150" rx="14" fill="none" stroke="{GR3}" stroke-width="10"/><rect x="398" y="622" width="34" height="20" rx="5" fill="{GR3}"/>')
    low = g("pin", f'<rect x="382" y="752" width="66" height="26" rx="6" fill="{RED}"/>')
    return svg(defs(p), o, cup, steam, bat, low)



# ================= Tập #23: hươu cao cổ 7 đốt cổ =================
import math as _m


def _pt(x0, y0, s, pts):
    """Đổi điểm (cm, trục y hướng lên, gốc ở móng chân trước) sang toạ độ SVG."""
    return [(x0 + s * x, y0 - s * y) for x, y in pts]


def _path(pts):
    return f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + _curve(pts + [pts[0]]) + "Z"


def _dom(cid, box, r, n=26):
    """Đốm hươu: đa giác bo tròn nâu, phủ đều trong hộp box=(x,y,w,h), cắt theo clip cid."""
    x, y, w, h = box
    o = ""
    cols = max(3, int(w / 26)); rows = max(3, int(h / 26))
    for i in range(cols + 1):
        for j in range(rows + 1):
            cx = x + (i + 0.5 * (j % 2)) * w / cols + r.uniform(-4, 4)
            cy = y + j * h / rows + r.uniform(-4, 4)
            rr = min(w / cols, h / rows) * r.uniform(0.32, 0.42)
            k = r.randint(5, 7)
            pts = [(cx + rr * r.uniform(0.8, 1.15) * _m.cos(2 * _m.pi * t / k + 0.3), cy + rr * r.uniform(0.8, 1.15) * _m.sin(2 * _m.pi * t / k + 0.3)) for t in range(k)]
            o += f'<path d="{_path(pts)}" fill="{BROWN}"/>'
    return f'<g clip-path="url(#{cid})">{o}</g>'


# Khung hươu (cm, gốc = móng chân trước, y lên). Cao tổng khoảng 5 m: chân 1,8 m, thân 1 m, cổ khoảng 2 m, đầu 0,55 m.
_BODY = [(92, 232), (80, 200), (45, 182), (-30, 174), (-95, 176), (-128, 190), (-146, 214), (-142, 240), (-110, 255), (-50, 270), (5, 290), (42, 306), (80, 290)]
_NECK_BASE = (58, 262)          # khớp gốc cổ (điểm quay của cả cổ + đầu)


def _neck_pts():
    # cổ thuôn từ gốc (rộng ~72 cm) lên đỉnh (~30 cm), nghiêng 68°; đầu cúi 30°, mõm thuôn
    return [(92, 238), (112, 300), (128, 370), (140, 430), (150, 452), (178, 446), (206, 436), (214, 426), (205, 418), (182, 420), (160, 416),
            (146, 420)][::-1] + []


def huou(p, x0, y0, s, bend=0, legs="dung", seed=5, dot_id=None, ghost=False, tail_id=None):
    """Hươu cao cổ (vẽ trong huou.py): một khối liền thân–cổ–đầu, bộ lông lưới nâu–kem như thật."""
    import huou as _h
    return _h.ve_huou(x0, y0, s, f"{p}{int(x0)}", bend=bend, legs=legs, seed=seed, dot_id=dot_id, ghost=ghost, tail_id=tail_id,
                      SAND=SAND, SAND2=SAND2, BROWN=BROWN, BROWN_D=BROWN_D, NAVY=NAVY, W=W, YB=YB)


def keo(x, y, s, r):
    """Cây keo châu Phi tán dẹt."""
    o = f'<path d="M{x} {y} C{x - 4 * s} {y - 60 * s} {x + 10 * s} {y - 100 * s} {x - 20 * s} {y - 150 * s}" stroke="{BROWN_D}" stroke-width="{12 * s:.1f}" fill="none"{RC}/>'
    o += f'<path d="M{x + 2 * s} {y - 90 * s} C{x + 30 * s} {y - 120 * s} {x + 50 * s} {y - 130 * s} {x + 70 * s} {y - 150 * s}" stroke="{BROWN_D}" stroke-width="{8 * s:.1f}" fill="none"{RC}/>'
    for dx, w, c in ((-60, 110, G4), (10, 130, G3), (60, 90, G4), (-10, 160, G2)):
        o += E(x + dx * s, y - 160 * s, w * s / 2, 22 * s, c)
    return o


def dong_co(p, r, horizon=600, trees=((90, 1.0), (470, 0.8)), extra_top=True):
    """Đồng cỏ châu Phi kín khung: trời nắng, mây và chim sát mép trên, đồi xa, cây keo, cỏ khô, đá và khóm cỏ sát mép dưới."""
    o = f'<rect width="540" height="{horizon + 10}" fill="url(#{p}sky)"/>'
    if extra_top:
        o += g("may", "".join(E(x, y, w, 16, W, ' fill-opacity="0.85"') + E(x + w * 0.4, y - 10, w * 0.5, 16, W, ' fill-opacity="0.85"') for x, y, w in ((70, 40, 70), (300, 70, 90), (500, 30, 60), (-40, 90, 60))))
        o += "".join(f'<path d="M{x - 10} {y} q5 -6 10 0 q5 -6 10 0" stroke="{NAVY}" stroke-width="3" fill="none"{RC}/>' for x, y in ((200, 40), (226, 52), (420, 100)))
    o += E(440, 210, 46, 46, YB, ' fill-opacity="0.9"')
    o += f'<path d="M0 {horizon - 40} C120 {horizon - 90} 220 {horizon - 60} 330 {horizon - 80} C420 {horizon - 96} 500 {horizon - 60} 540 {horizon - 70} L540 {horizon + 10} L0 {horizon + 10}Z" fill="{SL2}" fill-opacity="0.8"/>'
    for x, sc in trees:
        o += keo(x, horizon + 8, sc * 0.9, r)
    o += f'<rect x="0" y="{horizon}" width="540" height="{960 - horizon}" fill="{SAND}"/>'
    o += f'<path d="M0 {horizon} C150 {horizon + 20} 380 {horizon - 6} 540 {horizon + 12} L540 {horizon + 30} L0 {horizon + 30}Z" fill="{G1}" fill-opacity="0.55"/>'
    for _ in range(26):
        x, y = r.uniform(0, 540), r.uniform(horizon + 30, 950)
        o += f'<path d="M{x:.0f} {y:.0f} l-6 -16 M{x:.0f} {y:.0f} l0 -20 M{x:.0f} {y:.0f} l6 -16" stroke="{BROWN}" stroke-opacity="0.6" stroke-width="3"{RC}/>'
    o += "".join(E(x, y, w, w * 0.6, GR2) + E(x - 4, y - 4, w * 0.6, w * 0.35, W, ' fill-opacity="0.35"') for x, y, w in ((60, 920, 26), (300, 940, 18), (470, 905, 30)))
    o += "".join(f'<path d="M{x} 960 l-10 -40 M{x} 960 l0 -50 M{x} 960 l10 -40" stroke="{G4}" stroke-width="5"{RC}/>' for x in (150, 380, 520))
    return o


def c_dong_co(p="dc"):
    r = random.Random(3)
    o = dong_co(p, r, 640, ((80, 0.9), (480, 0.7)))
    return svg(defs(p), o, huou(p, 230, 880, 1.15, dot_id="dot", tail_id="duoi"))


def nguoi_nghieng(x, yg, h, cui=0, tay_gay=False, glow_id=None):
    """Người nhìn nghiêng quay phải, cao h px (đầu ≈ 1/7 chiều cao). cui: độ cúi đầu (độ). tay_gay: tay phải đưa ra sau sờ gáy."""
    u = h / 7.0
    o = E(x, yg + 2, u * 1.2, u * 0.18, BROWN_D, ' fill-opacity="0.3"')
    # chân, thân, vai
    o += f'<path d="M{x - u * 0.45:.1f} {yg - u * 3.3:.1f} L{x - u * 0.35:.1f} {yg - u * 0.1:.1f} L{x + u * 0.05:.1f} {yg - u * 0.1:.1f} L{x + u * 0.1:.1f} {yg - u * 3.3:.1f}Z" fill="{NAVY}"/>'
    o += f'<path d="M{x - u * 0.45:.1f} {yg - u * 0.15:.1f} l{u * 0.9:.1f} 0 l0 {u * 0.15:.1f} l{-u * 0.95:.1f} 0Z" fill="{GR3}"/>'
    sh = (x - u * 0.1, yg - u * 5.6)          # vai / chân cổ
    o += f'<path d="M{x - u * 0.6:.1f} {yg - u * 3.2:.1f} C{x - u * 0.75:.1f} {yg - u * 4.6:.1f} {x - u * 0.6:.1f} {sh[1]:.1f} {x - u * 0.2:.1f} {sh[1] - u * 0.05:.1f} L{x + u * 0.45:.1f} {sh[1] + u * 0.1:.1f} C{x + u * 0.6:.1f} {yg - u * 4.6:.1f} {x + u * 0.5:.1f} {yg - u * 3.6:.1f} {x + u * 0.35:.1f} {yg - u * 3.2:.1f}Z" fill="{SEA}"/>'
    # cổ + đầu quay quanh chân cổ
    nb = (x + u * 0.05, sh[1] + u * 0.05)
    head = (f'<path d="M{nb[0] - u * 0.22:.1f} {nb[1]:.1f} L{nb[0] - u * 0.2:.1f} {nb[1] - u * 0.7:.1f} L{nb[0] + u * 0.25:.1f} {nb[1] - u * 0.7:.1f} L{nb[0] + u * 0.28:.1f} {nb[1]:.1f}Z" fill="{SAND2}"/>'
            + E(nb[0] + u * 0.05, nb[1] - u * 1.25, u * 0.48, u * 0.58, SAND2)
            + f'<path d="M{nb[0] + u * 0.45:.1f} {nb[1] - u * 1.35:.1f} l{u * 0.14:.1f} {u * 0.22:.1f} l{-u * 0.14:.1f} {u * 0.05:.1f}" fill="{SAND2}"/>'
            + f'<path d="M{nb[0] - u * 0.45:.1f} {nb[1] - u * 1.35:.1f} C{nb[0] - u * 0.5:.1f} {nb[1] - u * 1.95:.1f} {nb[0] + u * 0.5:.1f} {nb[1] - u * 2.05:.1f} {nb[0] + u * 0.52:.1f} {nb[1] - u * 1.5:.1f} C{nb[0] + u * 0.2:.1f} {nb[1] - u * 1.6:.1f} {nb[0] - u * 0.1:.1f} {nb[1] - u * 1.4:.1f} {nb[0] - u * 0.2:.1f} {nb[1] - u * 1.05:.1f}Z" fill="{BROWN_D}"/>'
            + E(nb[0] + u * 0.3, nb[1] - u * 1.3, u * 0.06, u * 0.07, NAVY) + E(nb[0] - u * 0.12, nb[1] - u * 1.2, u * 0.11, u * 0.15, SAND))
    hd = f'<g transform="rotate({cui} {nb[0]:.1f} {nb[1]:.1f})">{head}</g>'
    o += g("dau", hd) if tay_gay else hd          # sờ gáy: đầu gật nhẹ để thấy cục xương nhô
    bump = (nb[0] - u * 0.26, nb[1] - u * 0.05)
    if glow_id:
        o += g(glow_id, E(bump[0], bump[1], u * 0.22, u * 0.22, YB, ' fill-opacity="0.9"') + E(bump[0], bump[1], u * 0.4, u * 0.4, YB, ' fill-opacity="0.35"'))
    if tay_gay:
        el = (x - u * 0.9, sh[1] - u * 0.6)
        o += f'<path d="M{x - u * 0.35:.1f} {sh[1] + u * 0.3:.1f} L{el[0]:.1f} {el[1]:.1f} L{bump[0] - u * 0.1:.1f} {bump[1] - u * 0.25:.1f}" stroke="{SEA}" stroke-width="{u * 0.32:.1f}" fill="none"{RC}/>'
        o += f'<path d="M{el[0] + u * 0.12:.1f} {el[1] + u * 0.08:.1f} L{bump[0] - u * 0.12:.1f} {bump[1] - u * 0.22:.1f}" stroke="{SAND2}" stroke-width="{u * 0.24:.1f}" fill="none"{RC}/>'
        o += E(bump[0] - u * 0.06, bump[1] - u * 0.18, u * 0.16, u * 0.13, SAND2) + f'<path d="M{bump[0] - u * 0.05:.1f} {bump[1] - u * 0.2:.1f} l{u * 0.08:.1f} {u * 0.2:.1f}" stroke="{SAND2}" stroke-width="{u * 0.1:.1f}"{RC}/>'
    else:
        o += f'<path d="M{x - u * 0.1:.1f} {sh[1] + u * 0.35:.1f} L{x - u * 0.05:.1f} {yg - u * 3.0:.1f}" stroke="{SEA}" stroke-width="{u * 0.32:.1f}"{RC}/>' + E(x - u * 0.05, yg - u * 2.9, u * 0.16, u * 0.18, SAND2)
    return o


def c_nguoi_huou(p="nh"):
    r = random.Random(11)
    o = dong_co(p, r, 640, ((70, 0.8), (490, 0.7)))
    return svg(defs(p), o, huou(p, 290, 860, 1.0, seed=6, dot_id="dotH", tail_id="duoi"),
               nguoi_nghieng(110, 860, 165, glow_id=None), g("dotN", f'<rect x="102" y="{860 - 165 * 5.6 / 7 - 12:.0f}" width="14" height="16" rx="5" fill="{YB}" stroke="{W}" stroke-width="2"/>'))


def xuong_dot(x, y, L, H, ang=0, c=W, extra=""):
    """Một đốt sống cổ nhìn nghiêng: thân trụ dài, hai đầu khớp loe ra, gờ gai thấp chạy dọc phía trên, hai mấu nhỏ phía dưới."""
    st = f' stroke="{GR3}" stroke-width="{max(2, H * 0.12):.1f}" stroke-linejoin="round"'
    o = (f'<path d="M{x - L / 2 + H * 0.2:.1f} {y - H * 0.75:.1f} L{x + L / 2 - H * 0.2:.1f} {y - H * 0.75:.1f} L{x + L * 0.3:.1f} {y - H * 1.05:.1f} L{x - L * 0.25:.1f} {y - H * 1.05:.1f}Z" fill="{c}"{st}/>'
         f'<path d="M{x - L / 2:.1f} {y - H * 0.55:.1f} Q{x:.1f} {y - H * 0.2:.1f} {x + L / 2:.1f} {y - H * 0.5:.1f} L{x + L / 2:.1f} {y + H * 0.5:.1f} Q{x:.1f} {y + H * 0.25:.1f} {x - L / 2:.1f} {y + H * 0.55:.1f}Z" fill="{c}"{st}/>'
         + E(x - L / 2, y, H * 0.32, H * 0.62, c, st) + E(x + L / 2, y, H * 0.3, H * 0.55, c, st)
         + f'<path d="M{x - L * 0.2:.1f} {y + H * 0.35:.1f} l{-H * 0.2:.1f} {H * 0.45:.1f} M{x + L * 0.2:.1f} {y + H * 0.35:.1f} l{H * 0.2:.1f} {H * 0.45:.1f}" stroke="{GR3}" stroke-width="{max(2, H * 0.14):.1f}" stroke-linecap="round"/>')
    return f'<g transform="rotate({ang:.1f} {x:.1f} {y:.1f})"{extra}>{o}</g>'


def c_co_nguoi(p="cn"):
    r = random.Random(12)
    o = lop(p, r) + vien_tren(r)
    # đầu và cổ người nét phấn trên bảng, nhìn nghiêng
    o += (f'<path d="M190 600 C190 540 200 500 214 470 C170 455 150 400 160 350 C170 290 230 260 290 270 C350 280 380 330 372 380 L392 420 L370 430 C372 450 360 470 330 470 L320 470 C318 500 322 540 330 600"'
          f' stroke="{W}" stroke-width="7" fill="none"{RC}/>')
    o += f'<path d="M110 620 C150 600 190 600 214 600 M330 600 C360 600 400 605 440 625" stroke="{W}" stroke-width="7" fill="none"{RC}/>'
    dots = "".join(f'<rect x="232" y="{460 + k * 20}" width="44" height="15" rx="6" fill="{YB}" stroke="{W}" stroke-width="2"/>' for k in range(7))
    return svg(defs(p), o, g("dot", dots))


def thuoc(x, y, L):
    o = f'<rect x="{x}" y="{y}" width="{L}" height="44" rx="6" fill="{YB}" stroke="{BROWN}" stroke-width="3"/>'
    o += "".join(f'<path d="M{x + 8 + k * (L - 16) / 30:.1f} {y} l0 {14 if k % 5 else 24}" stroke="{BROWN_D}" stroke-width="2"/>' for k in range(31))
    return o


def c_thuoc_ke(p="tk"):
    r = random.Random(13)
    o = f'<rect width="540" height="960" fill="{SAND}"/>' + "".join(f'<rect x="0" y="{y}" width="540" height="4" fill="{SAND2}"/>' for y in range(20, 560, 40))
    o += vien_tren(r) + f'<rect x="380" y="220" width="120" height="150" rx="8" fill="{W}" stroke="{BROWN}" stroke-width="6"/>' + huou("tkm", 434, 356, 0.2, seed=2)
    o += ban_go(p, 520) + vien_duoi()
    bone = g("xuong", xuong_dot(255, 470, 330, 54))
    o += f'<rect x="58" y="604" width="420" height="6" rx="3" fill="{BROWN_D}" fill-opacity="0.4"/>'
    return svg(defs(p), o, bone, g("thuoc", thuoc(75, 560, 380)))


def c_hai_hang(p="hh"):
    r = random.Random(14)
    o = lop(p, r) + vien_tren(r)
    o += nguoi_nghieng(70, 380, 110)
    o += f'<g transform="translate(0 0)">{huou("hhm", 80, 600, 0.17, seed=3)}</g>'
    small = "".join(f'<rect x="{120 + k * 26}" y="318" width="20" height="18" rx="6" fill="{YB}" stroke="{W}" stroke-width="2"/>' for k in range(7))
    long_ = "".join(f'<rect x="{120 + k * 54}" y="520" width="48" height="18" rx="8" fill="{YB}" stroke="{W}" stroke-width="2"/>' for k in range(7))
    o += f'<path d="M120 380 L300 380" stroke="{W}" stroke-opacity="0.5" stroke-width="4" stroke-dasharray="8 8"/>'
    return svg(defs(p), o, g("ngan", small), g("dai", long_))


def icon_thu(kind, cx, cy, s=1.0):
    if kind == "chuot":
        return (E(cx, cy + 10 * s, 30 * s, 18 * s, GR2) + E(cx + 26 * s, cy, 14 * s, 12 * s, GR2) + E(cx + 22 * s, cy - 12 * s, 7 * s, 7 * s, GR1)
                + E(cx + 34 * s, cy - 2 * s, 2.5 * s, 2.5 * s, NAVY) + f'<path d="M{cx - 28 * s} {cy + 12 * s} q-24 6 -30 -10" stroke="{GR2}" stroke-width="{4 * s}" fill="none"{RC}/>')
    if kind == "ca_voi":
        return (f'<path d="M{cx - 44 * s} {cy} C{cx - 40 * s} {cy - 26 * s} {cx + 30 * s} {cy - 30 * s} {cx + 44 * s} {cy + 2 * s} C{cx + 30 * s} {cy + 20 * s} {cx - 20 * s} {cy + 22 * s} {cx - 44 * s} {cy}Z" fill="{SEA}"/>'
                + f'<path d="M{cx - 44 * s} {cy} l-16 -16 l6 16 l-6 14Z" fill="{SEA}"/>' + E(cx + 26 * s, cy - 4 * s, 3 * s, 3 * s, W))
    if kind == "nguoi":
        return E(cx, cy - 20 * s, 12 * s, 13 * s, SAND2) + f'<rect x="{cx - 13 * s}" y="{cy - 6 * s}" width="{26 * s}" height="{36 * s}" rx="{10 * s}" fill="{ORG}"/>'
    if kind == "luoi":
        return (f'<path d="M{cx - 40 * s} {cy - 26 * s} L{cx + 40 * s} {cy - 26 * s}" stroke="{BROWN_D}" stroke-width="{6 * s}"{RC}/>' + E(cx, cy, 30 * s, 20 * s, BROWN)
                + f'<path d="M{cx - 20 * s} {cy - 10 * s} L{cx - 26 * s} {cy - 26 * s} M{cx + 20 * s} {cy - 10 * s} L{cx + 26 * s} {cy - 26 * s}" stroke="{BROWN}" stroke-width="{6 * s}"{RC}/>' + E(cx + 22 * s, cy + 6 * s, 12 * s, 11 * s, SAND2) + E(cx + 26 * s, cy + 4 * s, 2.5 * s, 2.5 * s, NAVY))
    if kind == "lon_bien":
        return (E(cx, cy, 40 * s, 20 * s, GR2) + f'<path d="M{cx - 38 * s} {cy} C{cx - 56 * s} {cy - 12 * s} {cx - 62 * s} {cy + 14 * s} {cx - 40 * s} {cy + 8 * s}Z" fill="{GR2}"/>'
                + E(cx + 36 * s, cy - 2 * s, 14 * s, 12 * s, GR1) + E(cx + 40 * s, cy - 6 * s, 2.5 * s, 2.5 * s, NAVY))
    return ""


def c_hang_thu(p="ht"):
    r = random.Random(15)
    o = lop(p, r) + vien_tren(r)
    cards = ""
    for k, (kind, x) in enumerate((("chuot", 92), ("nguoi", 206), ("huou", 320), ("ca_voi", 440))):
        cards += f'<rect x="{x - 50}" y="250" width="100" height="150" rx="14" fill="{W}" fill-opacity="0.16"/>'
        cards += huou("hth", x + 2, 384, 0.2, seed=4) if kind == "huou" else icon_thu(kind, x, 320, 1.0)
        cards += E(x, 430, 24, 24, YB) + txt(x, 444, "7", 38, NAVY)
    ex = ""
    for kind, x in (("luoi", 170), ("lon_bien", 370)):
        ex += f'<rect x="{x - 70}" y="480" width="140" height="130" rx="14" fill="{NAVY}" fill-opacity="0.35"/>' + icon_thu(kind, x, 540, 1.0) + E(x + 52, 498, 20, 20, ORG) + txt(x + 52, 510, "?", 32, W)
    return svg(defs(p), o, g("the", cards), g("ngoai", ex))


def c_gen(p="ge"):
    r = random.Random(16)
    o = lop(p, r) + vien_tren(r)
    hel = ""
    for k in range(13):
        y = 260 + k * 26
        a = _m.sin(k * 0.8)
        hel += f'<path d="M{130 - 40 * a:.1f} {y} L{130 + 40 * a:.1f} {y}" stroke="{W}" stroke-opacity="0.7" stroke-width="5"{RC}/>'
    s1 = [(130 + 40 * _m.sin(k * 0.8), 260 + k * 26) for k in range(13)]
    s2 = [(130 - 40 * _m.sin(k * 0.8), 260 + k * 26) for k in range(13)]
    hel += f'<path d="M{s1[0][0]:.1f} {s1[0][1]}' + _curve(s1) + f'" stroke="{YB}" stroke-width="9" fill="none"{RC}/>' + f'<path d="M{s2[0][0]:.1f} {s2[0][1]}' + _curve(s2) + f'" stroke="{CYAN}" stroke-width="9" fill="none"{RC}/>'
    wires = ""
    icons = ""
    for k, y in enumerate((290, 420, 550)):
        wires += f'<path d="M180 {420} C260 {420} 260 {y} 330 {y}" stroke="{YB}" stroke-width="6" stroke-dasharray="12 10" fill="none"/>'
        icons += f'<circle cx="390" cy="{y}" r="52" fill="{W}"/>'
    icons += "".join(f'<rect x="372" y="{258 + k * 9}" width="36" height="7" rx="3" fill="{YB}" stroke="{GR3}" stroke-width="1.5"/>' for k in range(7))
    icons += heart(390, 418, 1.6, RED) if True else ""
    icons += (f'<path d="M370 575 L370 535 M382 572 L382 527 M394 572 L394 525 M406 575 L406 532" stroke="{SAND2}" stroke-width="10"{RC}/>' + E(388, 578, 26, 16, SAND2)
              + f'<path d="M362 585 L350 560" stroke="{SAND2}" stroke-width="10"{RC}/>')
    return svg(defs(p), o, g("xoan", hel), g("day", wires), icons)


def c_khoa(p="kh"):
    r = random.Random(17)
    o = lop(p, r) + vien_tren(r)
    col = "".join(xuong_dot(270, 250 + k * 50, 120, 30) for k in range(7))
    lock = (f'<path d="M226 440 L226 400 C226 360 314 360 314 400 L314 440" stroke="{GR1}" stroke-width="18" fill="none"{RC}/>'
            f'<rect x="196" y="430" width="148" height="130" rx="20" fill="{YB}" stroke="{BROWN}" stroke-width="5"/>' + txt(270, 525, "7", 80, NAVY))
    return svg(defs(p), o, col, g("khoa", lock))


def c_dot8(p="d8"):
    """Bộ xương cổ trên nền hươu mờ: bảy đốt cổ trắng, đốt lưng đầu tiên (T1) sáng vàng như đốt cổ thứ tám."""
    r = random.Random(18)
    o = dong_co(p, r, 640, ((70, 0.8), (500, 0.6)))
    x0, y0, s = 230, 880, 1.15
    o += huou(p, x0, y0, s, ghost=True)
    P = lambda pts: _pt(x0, y0, s, pts)
    a, b = P([(50, 300)])[0], P([(140, 440)])[0]
    L = _m.hypot(b[0] - a[0], b[1] - a[1]); ang = _m.degrees(_m.atan2(b[1] - a[1], b[0] - a[0]))
    seg = L / 7
    ca, sa = _m.cos(_m.radians(ang)), _m.sin(_m.radians(ang))
    bones = "".join(xuong_dot(a[0] + (k + 0.5) * seg * ca, a[1] + (k + 0.5) * seg * sa, seg * 0.9, 13, ang) for k in range(7))
    t1c = (a[0] - seg * 0.55 * ca, a[1] - seg * 0.55 * sa)
    t1 = g("t1", E(t1c[0], t1c[1], seg * 0.9, seg * 0.9, YB, ' fill-opacity="0.35"') + xuong_dot(t1c[0], t1c[1], seg * 0.95, 15, ang * 0.7, YB))
    return svg(defs(p), o, bones, t1)


def c_tam_voi(p="tv"):
    r = random.Random(19)
    o = dong_co(p, r, 660, ((60, 0.7),))
    o += g("la", keo(470, 668, 2.3, r))
    gir = huou(p, 200, 880, 1.05, bend=-12, tail_id="duoi")
    pv = (200 + 1.05 * 170, 880 - 1.05 * 470)
    arc = g("cung", f'<path d="M{pv[0] - 60:.0f} {pv[1] - 70:.0f} A 260 260 0 0 1 {pv[0] + 160:.0f} {pv[1] + 330:.0f}" stroke="{YB}" stroke-width="8" stroke-dasharray="16 12" fill="none"{RC}/>')
    pool = E(470, 820, 70, 18, SEA, ' fill-opacity="0.85"') + E(470, 816, 50, 10, CYAN, ' fill-opacity="0.8"')
    return svg(defs(p), o, pool, arc, gir)


def c_uong_nuoc(p="un"):
    r = random.Random(20)
    o = dong_co(p, r, 470, ((60, 0.7), (500, 0.6)))
    o += E(446, 706, 100, 26, SEA) + E(446, 699, 76, 15, CYAN, ' fill-opacity="0.8"')
    gir = huou(p, 190, 730, 1.05, legs="dang", tail_id="duoi")
    rip = g("song", E(438, 699, 40, 8, W, ' fill-opacity="0"  stroke="#FFFFFF" stroke-width="3"') + E(438, 699, 22, 4, W, ' fill-opacity="0" stroke="#FFFFFF" stroke-width="3"'))
    return svg(defs(p), o, gir, rip)


def c_so_gay(p="sg"):
    r = random.Random(21)
    o = phong_ngu(p, r) + vien_duoi(900)
    return svg(defs(p), o, nguoi_nghieng(250, 900, 620, cui=28, tay_gay=True, glow_id="bump"))


def meo(cx, yg, s):
    o = E(cx, yg, 60 * s, 10 * s, BROWN_D, ' fill-opacity="0.3"')
    o += f'<path d="M{cx - 40 * s} {yg} C{cx - 50 * s} {yg - 80 * s} {cx - 20 * s} {yg - 120 * s} {cx} {yg - 120 * s} C{cx + 30 * s} {yg - 120 * s} {cx + 50 * s} {yg - 70 * s} {cx + 44 * s} {yg}Z" fill="{ORG}"/>'
    o += f'<path d="M{cx + 40 * s} {yg - 6 * s} C{cx + 90 * s} {yg} {cx + 100 * s} {yg - 60 * s} {cx + 80 * s} {yg - 80 * s}" stroke="{ORG}" stroke-width="{14 * s}" fill="none"{RC}/>'
    hx, hy = cx, yg - 150 * s
    o += f'<path d="M{hx - 40 * s} {hy - 20 * s} L{hx - 36 * s} {hy - 62 * s} L{hx - 12 * s} {hy - 38 * s} L{hx + 12 * s} {hy - 38 * s} L{hx + 36 * s} {hy - 62 * s} L{hx + 40 * s} {hy - 20 * s}Z" fill="{ORG}"/>'
    o += E(hx, hy, 44 * s, 38 * s, ORG) + E(hx - 16 * s, hy - 6 * s, 7 * s, 10 * s, NAVY) + E(hx + 16 * s, hy - 6 * s, 7 * s, 10 * s, NAVY) + E(hx, hy + 10 * s, 5 * s, 4 * s, RED)
    o += "".join(f'<path d="M{hx + d * 20 * s} {hy + 12 * s} l{d * 34 * s} {k * 6 * s}" stroke="{W}" stroke-width="{2.5 * s}"{RC}/>' for d in (-1, 1) for k in (-1, 1))
    o += "".join(f'<path d="M{cx + k * 12 * s} {yg - 60 * s} q6 -8 12 0" stroke="{BROWN}" stroke-width="{4 * s}" fill="none"/>' for k in (-2, 0))
    return o


def c_meo(p="me"):
    r = random.Random(22)
    o = phong_ngu(p, r) + vien_duoi(900)
    bub = g("bong", f'<path d="M300 300 L470 300 Q490 300 490 320 L490 400 Q490 420 470 420 L340 420 L300 460 L310 420 Q290 420 290 400 L290 320 Q290 300 300 300Z" fill="{W}"/>'
            + E(345, 360, 12, 12, SEA) + E(390, 360, 12, 12, SEA) + E(435, 360, 12, 12, SEA))
    return svg(defs(p), o, meo(200, 780, 1.6), bub)


S = {"A-DONG-CO": c_dong_co(), "A-NGUOI-HUOU": c_nguoi_huou(), "A-CO-NGUOI": c_co_nguoi(), "A-THUOC-KE": c_thuoc_ke(), "A-HAI-HANG": c_hai_hang(),
     "A-HANG-THU": c_hang_thu(), "A-GEN": c_gen(), "A-KHOA": c_khoa(), "A-DOT-8": c_dot8(), "A-TAM-VOI": c_tam_voi(), "A-UONG-NUOC": c_uong_nuoc(),
     "A-SO-GAY": c_so_gay(), "A-MEO": c_meo(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_W = lambda l, key, deg, p: {"layer": l, "recipe": "swing", "center": list(THUMB_PIVOT[key]), "deg": deg, "period_s": p}
MOTION = {
    "A-DONG-CO": [{"layer": "may", "recipe": "bob", "amp": 0, "ax": 22, "period_s": 3.0}, _P("dot", 0.35, 0.9), {"layer": "duoi", "recipe": "swing", "center": [46.0, 592.5], "deg": 12, "period_s": 1.4}],
    "A-NGUOI-HUOU": [{"layer": "may", "recipe": "bob", "amp": 0, "ax": 22, "period_s": 3.4}, _P("dotH", 0.3, 0.9), _P("dotN", 0.3, 0.9), {"layer": "duoi", "recipe": "swing", "center": [130.0, 610.0], "deg": 12, "period_s": 1.5}],
    "A-CO-NGUOI": [_P("dot", 0.3, 0.8)],
    "A-THUOC-KE": [_B("thuoc", 0, 12, 1.6), _B("xuong", 5, 0, 1.2)],
    "A-HAI-HANG": [_P("ngan", 0.4, 1.0), _B("dai", 0, 10, 1.2)],
    "A-HANG-THU": [_B("the", 6, 0, 1.4), _P("ngoai", 0.45, 1.0)],
    "A-GEN": [_B("xoan", 8, 0, 1.6), {"layer": "day", "recipe": "dashflow", "speed": 60}],
    "A-KHOA": [_B("khoa", 8, 0, 1.0)],
    "A-DOT-8": [{"layer": "may", "recipe": "bob", "amp": 0, "ax": 22, "period_s": 3.1}, _P("t1", 0.3, 0.8)],
    "A-TAM-VOI": [{"layer": "may", "recipe": "bob", "amp": 0, "ax": 22, "period_s": 3.6}, _P("cung", 0.2, 1.0), {"layer": "duoi", "recipe": "swing", "center": [32.0, 617.5], "deg": 12, "period_s": 1.3}, _B("la", 6, 4, 1.8)],
    "A-UONG-NUOC": [{"layer": "may", "recipe": "bob", "amp": 0, "ax": 22, "period_s": 3.2}, _P("song", 0.0, 0.9), {"layer": "duoi", "recipe": "swing", "center": [22.0, 467.5], "deg": 12, "period_s": 1.4}],
    "A-SO-GAY": [{"layer": "dau", "recipe": "swing", "center": [254.4, 408.4], "deg": 7, "period_s": 1.6}, _P("bump", 0.3, 0.8)],
    "A-MEO": [_B("bong", 8, 0, 1.2)],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
