"""Cảnh (kind=scene) cho 'Mèo lớn gần như không kêu meo với nhau, chỉ kêu với bạn' (hàm nền dùng chung với các tập trước). Khung 540×960, chỉ màu brand + scene_colors; khối bằng gradient.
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




# ================= Tập Đời thường kỳ lạ #6: cà phê gần như 0 calo mà làm bạn tỉnh =================
import math as _m

SKIN, SKIN_D, HAIR = SAND, SAND2, BROWN_D
COFFEE = BROWN_D


def mep_tren(cols=(ORG, YB, SKY1, G2)):
    """Dây cờ sát mép trên (y 0–36): mép trên không còn là mảng một màu (luật kín khung)."""
    return f'<path d="M-10 4 Q270 34 550 4" stroke="{BROWN_D}" stroke-width="3" fill="none"/>' + "".join(
        f'<path d="M{x} {4 + 15 * (1 - ((x + 15 - 270) / 280) ** 2):.1f} l30 0 l-15 28Z" fill="{cols[i % 4]}"/>' for i, x in enumerate(range(0, 540, 45)))


def mep_duoi():
    """Thước kẻ nằm sát mép dưới (y 934–960), có vạch chia: mép dưới có chi tiết."""
    return (f'<rect x="-10" y="934" width="560" height="30" fill="{SAND2}"/><rect x="-10" y="934" width="560" height="5" fill="{W}" fill-opacity="0.5"/>'
            + "".join(f'<path d="M{x} 934 L{x} {946 if x % 50 else 954}" stroke="{BROWN_D}" stroke-width="2"/>' for x in range(0, 541, 10)))


def mep_dem(bot=True):
    """Phòng tối: rèm và thanh treo sát mép trên, chăn kẻ ô tới mép dưới."""
    top = f'<rect x="-10" y="0" width="560" height="14" fill="{BROWN}"/>' + "".join(E(x, 22, 16, 14, BROWN_D) for x in range(10, 541, 44))
    ch = "".join(f'<path d="M{x} 920 l30 30 M{x + 30} 920 l-30 30" stroke="{SKY1}" stroke-width="5" stroke-opacity="0.6"/>' for x in range(0, 560, 70))
    return top + (ch if bot else "")


def quan(p, r, desk=640, window=True):
    """Góc quán / bàn học buổi sáng kín khung: tường xanh nhạt, kệ sát mép trên, cửa sổ nắng, bàn gỗ, đồ vật sát mép dưới."""
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + vien_tren(r)
    if window:
        o += (f'<rect x="300" y="230" width="200" height="230" rx="10" fill="{SKY1}" stroke="{W}" stroke-width="12"/>'
              f'<path d="M400 230 L400 460 M300 345 L500 345" stroke="{W}" stroke-width="8"/><circle cx="455" cy="285" r="26" fill="{YB}"/>')
    o += ban_go(p, desk) + vien_duoi(880) + mep_tren() + mep_duoi()
    return o


def phin_ly(cx, top, s=1.0, p="pl", drip_id=None, steam_id=None, level=0.55, phin=True):
    """Ly thuỷ tinh cà phê đen có phin nhôm trên miệng. Giọt cà phê rơi trong lòng ly (lớp drip_id, cắt trong khoảng phin → mặt nước),
    khói bốc trên nắp phin (lớp steam_id, cắt trong dải phía trên)."""
    w, h = 190 * s, 300 * s
    x0, y0 = cx - w / 2, top + (110 * s if phin else 0)
    surf = y0 + h * (1 - level)
    o = E(cx, y0 + h + 6 * s, w * 0.62, 16 * s, NAVY, ' fill-opacity="0.25"')
    # thân ly: kính trong (trắng mờ), cà phê bên trong
    o += f'<path d="M{x0:.1f} {y0:.1f} L{x0 + w:.1f} {y0:.1f} L{x0 + w * 0.92:.1f} {y0 + h:.1f} L{x0 + w * 0.08:.1f} {y0 + h:.1f}Z" fill="{W}" fill-opacity="0.35" stroke="{W}" stroke-width="{6 * s:.1f}"/>'
    k = (surf - y0) / h
    o += (f'<path d="M{x0 + w * 0.04 * k + 4:.1f} {surf:.1f} L{x0 + w - w * 0.04 * k - 4:.1f} {surf:.1f} L{x0 + w * 0.92 - 3:.1f} {y0 + h - 3:.1f} L{x0 + w * 0.08 + 3:.1f} {y0 + h - 3:.1f}Z" fill="{COFFEE}"/>'
          + E(cx, surf, w * 0.46 - 4, 9 * s, BROWN))
    o += f'<rect x="{x0 + w * 0.12:.1f}" y="{y0 + 14 * s:.1f}" width="{12 * s:.1f}" height="{h * 0.7:.1f}" rx="{6 * s:.1f}" fill="{W}" fill-opacity="0.55"/>'
    if phin:
        py = y0 - 100 * s          # đỉnh phin
        o += (f'<path d="M{cx - 95 * s:.1f} {y0 - 4 * s:.1f} L{cx + 95 * s:.1f} {y0 - 4 * s:.1f} L{cx + 88 * s:.1f} {y0 + 8 * s:.1f} L{cx - 88 * s:.1f} {y0 + 8 * s:.1f}Z" fill="{GR2}"/>'
              f'<path d="M{cx - 62 * s:.1f} {py + 22 * s:.1f} L{cx + 62 * s:.1f} {py + 22 * s:.1f} L{cx + 52 * s:.1f} {y0 - 4 * s:.1f} L{cx - 52 * s:.1f} {y0 - 4 * s:.1f}Z" fill="{GR1}"/>'
              f'<rect x="{cx - 46 * s:.1f}" y="{py + 30 * s:.1f}" width="{12 * s:.1f}" height="{56 * s:.1f}" rx="{6 * s:.1f}" fill="{W}" fill-opacity="0.6"/>'
              + E(cx, py + 20 * s, 70 * s, 14 * s, GR2) + E(cx, py + 6 * s, 40 * s, 10 * s, GR1)
              + f'<rect x="{cx - 9 * s:.1f}" y="{py - 12 * s:.1f}" width="{18 * s:.1f}" height="{16 * s:.1f}" rx="{5 * s:.1f}" fill="{GR3}"/>')
        if drip_id:
            cid = f"{p}dc"
            drops = "".join(f'<path d="M{cx:.1f} {y:.1f} q{7 * s:.1f} {12 * s:.1f} 0 {16 * s:.1f} q{-7 * s:.1f} {-4 * s:.1f} 0 {-16 * s:.1f}Z" fill="{COFFEE}"/>'
                            for y in [y0 + 10 * s + k2 * 44 * s for k2 in range(-3, 9)])
            o += (f'<defs><clipPath id="{cid}"><rect x="{cx - 20 * s:.1f}" y="{y0 + 8 * s:.1f}" width="{40 * s:.1f}" height="{surf - y0 - 12 * s:.1f}"/></clipPath></defs>'
                  f'<g clip-path="url(#{cid})">' + g(drip_id, drops) + "</g>")
            o += g(f"{drip_id}_gon", E(cx, surf, 22 * s, 5 * s, "none", f' stroke="{SAND2}" stroke-width="{3 * s:.1f}"'))
        top_steam = py - 14 * s
    else:
        top_steam = y0 - 4 * s
    if steam_id:
        cid = f"{p}sc"
        wis = "".join(f'<path d="M{cx + dx * s:.1f} {yy:.1f} q{-16 * s:.1f} {-26 * s:.1f} 0 {-52 * s:.1f} q{16 * s:.1f} {-26 * s:.1f} 0 {-52 * s:.1f}" stroke="{W}" stroke-width="{8 * s:.1f}" fill="none" stroke-opacity="0.85"{RC}/>'
                      for dx in (-30, 0, 30) for yy in (top_steam + 104 * s * j for j in range(0, 3)))
        o += (f'<defs><clipPath id="{cid}"><rect x="{cx - 70 * s:.1f}" y="{top_steam - 150 * s:.1f}" width="{140 * s:.1f}" height="{150 * s:.1f}"/></clipPath></defs>'
              f'<g clip-path="url(#{cid})">' + g(steam_id, wis) + "</g>")
    return o


def chuoi(cx, cy, s=1.0, ang=0):
    """Quả chuối chín vàng, cong, hai đầu nâu."""
    d = f"M{-120} {-10} C{-80} {60} {80} {60} {120} {-20} C{90} {20} {-70} {30} {-120} {-10}Z"
    return (f'<g transform="translate({cx} {cy}) rotate({ang}) scale({s})">'
            f'<path d="{d}" fill="{YB}" stroke="{ORG}" stroke-width="4"/>'
            f'<path d="M-96 6 C-50 38 50 38 96 0" stroke="{ORG}" stroke-width="3" fill="none" stroke-opacity="0.7"/>'
            f'<path d="M-120 -10 l-14 -8 l4 14Z" fill="{BROWN_D}"/><path d="M118 -20 l12 -4 l-4 12Z" fill="{BROWN_D}"/></g>')


def nguoi(cx, ys, mood="tinh", s=1.0, head_id=None, eye_id=None, shirt=SEA):
    """Người ngồi bàn, nhìn chính diện, đến vai. mood: tinh (mắt mở to, ngồi thẳng) | ngap (mắt lim dim, miệng ngáp) | ngu (gục trên tay)."""
    o = f'<path d="M{cx - 120 * s:.1f} {ys + 150 * s:.1f} C{cx - 118 * s:.1f} {ys + 40 * s:.1f} {cx - 70 * s:.1f} {ys:.1f} {cx:.1f} {ys:.1f} C{cx + 70 * s:.1f} {ys:.1f} {cx + 118 * s:.1f} {ys + 40 * s:.1f} {cx + 120 * s:.1f} {ys + 150 * s:.1f}Z" fill="{shirt}"/>'
    if mood == "ngu":
        hx, hy = cx, ys + 20 * s
        head = (E(hx, hy, 66 * s, 56 * s, HAIR) + E(hx, hy + 30 * s, 58 * s, 30 * s, SKIN)
                + f'<path d="M{cx - 150 * s:.1f} {ys + 70 * s:.1f} C{cx - 60 * s:.1f} {ys + 30 * s:.1f} {cx + 60 * s:.1f} {ys + 30 * s:.1f} {cx + 150 * s:.1f} {ys + 70 * s:.1f} L{cx + 150 * s:.1f} {ys + 110 * s:.1f} L{cx - 150 * s:.1f} {ys + 110 * s:.1f}Z" fill="{shirt}"/>'
                + f'<path d="M{cx - 30 * s:.1f} {hy + 30 * s:.1f} q10 6 20 0 M{cx + 10 * s:.1f} {hy + 30 * s:.1f} q10 6 20 0" stroke="{HAIR}" stroke-width="{4 * s:.1f}" fill="none"{RC}/>')
        return o + (g(head_id, head) if head_id else head)
    hx, hy = cx, ys - 70 * s
    head = E(hx, hy + 8 * s, 20 * s, 20 * s, SKIN_D) + E(hx, hy - 10 * s, 64 * s, 72 * s, SKIN)
    head += f'<path d="M{hx - 66 * s:.1f} {hy - 14 * s:.1f} C{hx - 70 * s:.1f} {hy - 90 * s:.1f} {hx + 70 * s:.1f} {hy - 96 * s:.1f} {hx + 66 * s:.1f} {hy - 14 * s:.1f} C{hx + 40 * s:.1f} {hy - 50 * s:.1f} {hx - 30 * s:.1f} {hy - 54 * s:.1f} {hx - 66 * s:.1f} {hy - 14 * s:.1f}Z" fill="{HAIR}"/>'
    head += E(hx - 62 * s, hy, 9 * s, 14 * s, SKIN_D) + E(hx + 62 * s, hy, 9 * s, 14 * s, SKIN_D)
    if mood == "tinh":
        eyes = (E(hx - 24 * s, hy - 4 * s, 13 * s, 15 * s, W) + E(hx + 24 * s, hy - 4 * s, 13 * s, 15 * s, W)
                + E(hx - 22 * s, hy - 2 * s, 7 * s, 8 * s, NAVY) + E(hx + 26 * s, hy - 2 * s, 7 * s, 8 * s, NAVY)
                + f'<path d="M{hx - 38 * s:.1f} {hy - 26 * s:.1f} l22 -6 M{hx + 16 * s:.1f} {hy - 32 * s:.1f} l22 6" stroke="{HAIR}" stroke-width="{5 * s:.1f}"{RC}/>')
        mouth = f'<path d="M{hx - 16 * s:.1f} {hy + 30 * s:.1f} q16 14 32 0" stroke="{RED_D}" stroke-width="{5 * s:.1f}" fill="none"{RC}/>'
    else:
        eyes = (f'<path d="M{hx - 36 * s:.1f} {hy - 2 * s:.1f} q12 7 24 0 M{hx + 12 * s:.1f} {hy - 2 * s:.1f} q12 7 24 0" stroke="{HAIR}" stroke-width="{5 * s:.1f}" fill="none"{RC}/>'
                + f'<path d="M{hx - 36 * s:.1f} {hy - 8 * s:.1f} q12 -4 24 0 M{hx + 12 * s:.1f} {hy - 8 * s:.1f} q12 -4 24 0" stroke="{SKIN_D}" stroke-width="{6 * s:.1f}" fill="none"{RC}/>')
        mouth = E(hx, hy + 34 * s, 13 * s, 17 * s, RED_D)
    face = eyes + mouth
    head += g(eye_id, face) if eye_id else face
    return o + (g(head_id, head) if head_id else head)


def chia(x, y, s=1.0, col=YB, ang=0, fake=False):
    """Chìa khoá: vòng tròn đầu chìa + thân + răng. Chìa thật (adenosine) vàng; chìa giả (caffeine) nâu, răng gần giống."""
    dk = BROWN_D if col == YB else NAVY
    teeth = "M40 0 l0 16 l10 0 l0 -8 l10 0 l0 12 l10 0 l0 -20" if not fake else "M40 0 l0 16 l10 0 l0 -10 l10 0 l0 12 l10 0 l0 -18"
    return (f'<g transform="translate({x:.1f} {y:.1f}) rotate({ang}) scale({s})">'
            f'<circle cx="-22" cy="0" r="22" fill="{col}" stroke="{dk}" stroke-width="4"/><circle cx="-22" cy="0" r="8" fill="{dk}"/>'
            f'<rect x="-2" y="-6" width="82" height="12" rx="4" fill="{col}" stroke="{dk}" stroke-width="4"/>'
            f'<path d="{teeth}Z" fill="{col}" stroke="{dk}" stroke-width="4" stroke-linejoin="round"/></g>')


def o_khoa(x, y, s=1.0, lit=False, p="ok"):
    """Ổ khoá trên màng tế bào: thân tròn bo, lỗ khoá; sáng vàng khi chìa thật xoay."""
    o = ""
    if lit:
        o += f'<circle cx="{x}" cy="{y}" r="{62 * s:.0f}" fill="url(#{p}glow)"/>'
    o += (f'<rect x="{x - 32 * s:.1f}" y="{y - 30 * s:.1f}" width="{64 * s:.1f}" height="{60 * s:.1f}" rx="{14 * s:.1f}" fill="{YB if lit else GR1}" stroke="{NAVY}" stroke-width="{4 * s:.1f}"/>'
          f'<circle cx="{x}" cy="{y - 6 * s:.1f}" r="{9 * s:.1f}" fill="{NAVY}"/><rect x="{x - 4 * s:.1f}" y="{y - 6 * s:.1f}" width="{8 * s:.1f}" height="{20 * s:.1f}" fill="{NAVY}"/>')
    return o


def te_bao(p, cx=270, cy=1060, R=760):
    """Nền bên trong não: xanh đêm, chấm sáng li ti, một tế bào lớn tròn (chỉ thấy phần trên) màu xanh biển."""
    r = random.Random(7)
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, 960):.0f}" r="{r.uniform(1.5, 3.5):.1f}" fill="{CYAN}" fill-opacity="{r.uniform(0.3, 0.7):.2f}"/>' for _ in range(70))
    # sợi nhánh thần kinh sát mép trên (mép trên có chi tiết)
    o += "".join(f'<path d="M{x0} -10 C{x0 + 40} 60 {x0 - 30} 120 {x0 + 20} 190" stroke="{SEA}" stroke-width="{w}" fill="none" stroke-opacity="0.8"{RC}/>' for x0, w in ((40, 14), (150, 9), (300, 12), (470, 10)))
    o += E(cx, cy, R, R * 0.62, SEA, f' stroke="{CYAN}" stroke-width="10"') + E(cx, cy - 40, R * 0.92, R * 0.54, SEA2, ' fill-opacity="0.45"')
    # nhân tế bào và hạt sát mép dưới
    o += E(270, 860, 120, 60, NAVY, ' fill-opacity="0.5"') + "".join(E(x, y, 10, 7, CYAN, ' fill-opacity="0.7"') for x, y in ((60, 860), (120, 930), (420, 880), (490, 940), (330, 940)))
    return o


def mem_y(x):
    """Độ cao mép tế bào tại hoành độ x (khớp te_bao mặc định) để đặt ổ khoá trên màng."""
    cx, cy, rx, ry = 270, 1060, 760, 760 * 0.62
    return cy - ry * _m.sqrt(max(0.0, 1 - ((x - cx) / rx) ** 2))


LOCK_X = (75, 205, 335, 465)


def c_rot_ca_phe(p="rc"):
    """Khung 0: cận cảnh phin cà phê đen đang nhỏ giọt, khói bốc — chuyển động ngay từ khung 0."""
    r = random.Random(61)
    o = quan(p, r, desk=700)
    o += phin_ly(270, 300, 1.25, p, drip_id="giot", steam_id="khoi", level=0.5)
    return svg(defs(p), o)


def can(cx, cy, beam_id="can", tilt=-9):
    """Cân đĩa: chân đế, trụ, đòn cân nghiêng về phía nặng (lớp beam_id)."""
    o = (f'<path d="M{cx - 70} {cy + 250} L{cx + 70} {cy + 250} L{cx + 40} {cy + 224} L{cx - 40} {cy + 224}Z" fill="{GR3}"/>'
         f'<rect x="{cx - 10}" y="{cy}" width="20" height="230" fill="{GR2}"/>')
    return o


def c_can_chuoi(p="cc"):
    r = random.Random(62)
    o = quan(p, r, desk=720, window=False)
    o += can(270, 440)
    beam = f'<rect x="60" y="432" width="420" height="16" rx="8" fill="{GR3}"/><circle cx="270" cy="440" r="16" fill="{GR1}" stroke="{GR3}" stroke-width="5"/>'
    pan_l = (f'<path d="M90 440 L60 560 M90 440 L120 560" stroke="{GR3}" stroke-width="4"/>' + E(90, 562, 80, 14, GR1)
             + phin_ly(90, 470, 0.36, p + "l", phin=False, level=0.6))
    pan_r = (f'<path d="M450 440 L420 560 M450 440 L480 560" stroke="{GR3}" stroke-width="4"/>' + E(450, 562, 80, 14, GR1) + chuoi(450, 530, 0.62, -8))
    # đòn cân nghiêng về chuối (phải thấp), quay quanh trụ; cả hai đĩa theo đòn
    o += g("can", f'<g transform="rotate(8 270 440)">' + beam + pan_l + pan_r + "</g>")
    return svg(defs(p), o)


def c_hai_nguoi(p="hn"):
    r = random.Random(63)
    o = quan(p, r, desk=640, window=False)
    o += nguoi(140, 520, "tinh", 0.92, eye_id="mat", shirt=SEA) + nguoi(390, 520, "ngap", 0.92, head_id="dau2", shirt=G2)
    o += ban_go(p, 640) + vien_duoi(880)
    o += phin_ly(150, 560, 0.42, p + "a", phin=False, level=0.6)
    o += chuoi(380, 700, 0.55, 6)
    # tia tỉnh táo quanh người uống cà phê
    o += g("tia", "".join(f'<path d="M{140 + 100 * _m.cos(a):.0f} {440 + 100 * _m.sin(a):.0f} l{26 * _m.cos(a):.0f} {26 * _m.sin(a):.0f}" stroke="{YB}" stroke-width="8"{RC}/>'
                          for a in (_m.radians(d) for d in (-150, -120, -90, -60, -30))))
    o += mep_duoi()
    return svg(defs(p), o)


def c_dau_hoi(p="dh2"):
    r = random.Random(64)
    o = quan(p, r, desk=700, window=False)
    o += phin_ly(250, 330, 1.05, p, drip_id="giot", steam_id="khoi", level=0.5)
    o += g("hoi", f'<circle cx="420" cy="380" r="62" fill="{YB}" stroke="{BROWN_D}" stroke-width="6"/>' + txt(420, 412, "?", 96, BROWN_D))
    return svg(defs(p), o)


def pin(x, y, w, h, level, col=G2):
    o = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{w * 0.16:.0f}" fill="{NAVY}" fill-opacity="0.35" stroke="{W}" stroke-width="10"/>'
         f'<rect x="{x + w * 0.32:.0f}" y="{y - 20}" width="{w * 0.36:.0f}" height="22" rx="6" fill="{W}"/>')
    hh = (h - 24) * level
    o += f'<rect x="{x + 12}" y="{y + h - 12 - hh:.0f}" width="{w - 24}" height="{hh:.0f}" rx="8" fill="{col}"/>'
    return o


def phong_bi(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-70" y="-46" width="140" height="92" rx="10" fill="{W}" stroke="{GR3}" stroke-width="4"/>'
            f'<path d="M-66 -40 L0 8 L66 -40" stroke="{GR3}" stroke-width="5" fill="none"{RC}/>'
            f'<circle cx="44" cy="-40" r="18" fill="{RED}"/>' + txt(44, -31, "z", 26, W) + "</g>")


def dau_nghieng(cx, cy, s=1.0):
    """Đầu người nhìn nghiêng (bóng da), dùng làm khung nhìn vào trong."""
    d = ("M-110 140 C-150 60 -150 -80 -60 -140 C20 -190 130 -150 150 -60 C160 -20 180 10 196 40 C204 54 190 62 176 64 "
         "C180 90 176 110 160 116 C166 140 150 160 110 156 L90 200 L-60 200 Z")
    hair = "M-118 40 C-150 -60 -110 -150 -30 -170 C50 -190 130 -150 146 -80 C100 -110 40 -120 -10 -100 C-40 -60 -70 -10 -118 40Z"
    return (f'<path transform="translate({cx} {cy}) scale({s})" d="{d}" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="6"/>'
            f'<path transform="translate({cx} {cy}) scale({s})" d="{hair}" fill="{HAIR}"/>'
            + E(cx + 112 * s, cy - 40 * s, 9 * s, 7 * s, NAVY))


def c_loi_nhan(p="ln"):
    r = random.Random(65)
    o = phong_ngu(p, r)
    o += dau_nghieng(230, 470, 1.25)
    o += pin(150, 360, 120, 210, 0.92)
    o += g("thu", phong_bi(420, 300, 0.95) + f'<path d="M340 330 q-40 30 -70 40" stroke="{W}" stroke-width="5" stroke-dasharray="10 10" fill="none"{RC}/>')
    o += mep_dem()
    return svg(defs(p), o)


def c_nao_chia(p="nc"):
    o = te_bao(p)
    o += dong_ho(400, 300, 70, kim_id="kim")
    rr = random.Random(9)
    pts = [(rr.uniform(50, 430), rr.uniform(420, 560), rr.uniform(-40, 40)) for _ in range(15)]
    for i, gid in enumerate(("chia1", "chia2", "chia3")):
        o += g(gid, "".join(chia(x, y, 0.7, YB, a) for x, y, a in pts[i * 5:(i + 1) * 5]))
    o += g("nhan", nao(150, 300, 0.7, False, p))
    return svg(defs(p), o)


def khoa_hang(p, lit=(), keys=(), fakes=(), key_id=None, fake_id=None):
    """Hàng ổ khoá trên màng. Chìa cắm vẽ TRƯỚC ổ nên phần răng khuất trong ổ — nhìn là đang cắm vào."""
    o = ""
    for i, x in enumerate(LOCK_X):
        y = mem_y(x) + 10
        if i in keys:
            k = chia(x, y - 92, 0.9, YB, 90)
            o += g(f"{key_id}{i}", k) if key_id else k
        if i in fakes:
            k = chia(x, y - 92, 0.9, BROWN, 90, fake=True)
            o += g(f"{fake_id}{i}", k) if fake_id else k
        o += o_khoa(x, y, 1.0, i in lit, p)
    return o


def c_o_khoa(p="ok2"):
    o = te_bao(p)
    o += khoa_hang(p, lit=(1,), keys=(1,))
    o += g("vao", chia(300, 360, 1.0, YB, 70))
    o += g("sang", f'<circle cx="205" cy="{mem_y(205) + 10:.0f}" r="90" fill="url(#{p}glow)" fill-opacity="0.8"/>')
    return svg(defs(p), o)


def c_o_sang(p="os"):
    o = te_bao(p)
    o += g("sang", "".join(f'<circle cx="{x}" cy="{mem_y(x) + 10:.0f}" r="88" fill="url(#{p}glow)"/>' for x in LOCK_X))
    o += khoa_hang(p, lit=(0, 1, 2, 3), keys=(0, 1, 2, 3))
    zz = "".join(txt(x, y, "z", sz, W) for x, y, sz in ((120, 330, 64), (180, 280, 80), (250, 220, 96)))
    o += g("zz", zz)
    return svg(defs(p), o)


def c_hai_chia(p="hc2"):
    o = te_bao(p)
    o += g("that", chia(160, 360, 1.9, YB, 0))
    o += g("gia", chia(160, 560, 1.9, BROWN, 0, fake=True))
    return svg(defs(p), o)


def c_chia_gia(p="cg"):
    o = te_bao(p)
    o += khoa_hang(p, fakes=(0, 1, 2, 3))
    o += g("cho", "".join(chia(x, y, 0.8, YB, a) for x, y, a in ((80, 300, -20), (200, 250, 15), (330, 300, -10), (430, 240, 25))))
    o += g("vao", chia(250, 420, 0.9, BROWN, 80, fake=True))
    return svg(defs(p), o)


def c_tom_lai(p="tl"):
    r = random.Random(66)
    o = quan(p, r, desk=700, window=False)
    o += phin_ly(140, 380, 0.85, p, steam_id="khoi", level=0.5)
    o += pin(310, 470, 110, 200, 0.5)
    o += g("thu", phong_bi(380, 330, 0.8))
    o += g("bien", f'<rect x="276" y="250" width="12" height="210" fill="{GR3}"/><circle cx="282" cy="250" r="44" fill="{RED}" stroke="{W}" stroke-width="8"/><rect x="254" y="242" width="56" height="16" rx="4" fill="{W}"/>')
    return svg(defs(p), o)


def c_ngu_15(p="n15"):
    r = random.Random(67)
    o = phong_ngu(p, r, window=False)
    o += dong_ho(270, 300, 80, kim_id="kim")
    o += ban_go(p, 660) + vien_duoi(880)
    o += nguoi(250, 600, "ngu", 1.15, head_id="dau")
    o += phin_ly(450, 560, 0.42, p, phin=False, level=0.08)
    zz = "".join(txt(x, y, "z", sz, W) for x, y, sz in ((330, 560, 56), (370, 500, 72), (420, 430, 88)))
    o += g("zz", zz)
    o += mep_dem(False) + mep_duoi()
    return svg(defs(p), o)


def choi(x, y, ang=-20):
    return (f'<g transform="translate({x} {y}) rotate({ang})"><rect x="-8" y="-200" width="16" height="200" rx="8" fill="{BROWN}"/>'
            f'<path d="M-50 0 L50 0 L66 80 L-66 80Z" fill="{YB}" stroke="{ORG}" stroke-width="5"/>'
            + "".join(f'<path d="M{x2} 10 L{x2 * 1.3:.0f} 78" stroke="{ORG}" stroke-width="3"/>' for x2 in (-36, -12, 12, 36)) + "</g>")


def c_don_chia(p="dc2"):
    o = te_bao(p)
    o += khoa_hang(p, keys=(0,))
    o += "".join(chia(x, y, 0.7, YB, a) for x, y, a in ((330, 520, 20), (380, 550, -15), (430, 510, 40)))
    o += g("choi", choi(300, 500, -25))
    o += g("den", "".join(chia(x, y, 0.85, BROWN, 80, fake=True) for x, y in ((205, 330), (335, 300), (465, 330))))
    return svg(defs(p), o)


def c_hang_cho(p="hgc"):
    o = te_bao(p)
    o += khoa_hang(p, fakes=(0, 2), fake_id="gia")
    o += khoa_hang(p, lit=(1, 3), keys=(1, 3))
    o += g("hang", "".join(chia(x, 300, 0.75, YB, 90) for x in (60, 130, 200, 270, 340, 410, 480)))
    o += g("roi", chia(335, 520, 0.85, BROWN, 140, fake=True) + chia(75, 560, 0.85, BROWN, 40, fake=True))
    return svg(defs(p), o)


def c_nua_ngay(p="nn"):
    r = random.Random(68)
    o = f'<rect width="540" height="960" fill="url(#{p}lab)"/>' + vien_tren(r)
    o += (f'<rect x="320" y="200" width="190" height="220" rx="10" fill="{ORG}" stroke="{W}" stroke-width="12"/>'
          f'<path d="M415 200 L415 420 M320 310 L510 310" stroke="{W}" stroke-width="8"/><circle cx="450" cy="380" r="30" fill="{YB}"/>')
    o += dong_ho(170, 330, 110, kim_id="kim")
    o += ban_go(p, 700) + vien_duoi(880)
    o += phin_ly(270, 470, 0.85, p, phin=False, level=0.5)
    o += g("muc", E(270, 470 + 300 * 0.85 * 0.5 + 6, 72, 8, YB, ' fill-opacity="0.9"'))
    o += mep_tren() + mep_duoi()
    return svg(defs(p), o)


def giuong(x, y, w):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="70" rx="14" fill="{SEA}"/><rect x="{x}" y="{y - 60}" width="26" height="160" rx="8" fill="{BROWN}"/>'
            f'<rect x="{x + w - 20}" y="{y - 20}" width="20" height="120" rx="8" fill="{BROWN}"/>'
            f'<rect x="{x + 30}" y="{y - 28}" width="90" height="36" rx="16" fill="{W}"/><rect x="{x + 100}" y="{y - 14}" width="{w - 120}" height="34" rx="12" fill="{SKY1}"/>')


def c_lich(p="li2"):
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/><rect x="270" width="270" height="960" fill="url(#{p}night)"/>'
    r = random.Random(69)
    o += ke_sach(-10, 270, (110,), r, (SEA, SAND2, ORG, G2)) + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{W}"/>' for x, y in ((320, 60), (400, 90), (480, 50), (450, 140), (350, 150)))
    o += f'<circle cx="130" cy="260" r="46" fill="{YB}"/>' + "".join(f'<path d="M{130 + 62 * _m.cos(a):.0f} {260 + 62 * _m.sin(a):.0f} l{16 * _m.cos(a):.0f} {16 * _m.sin(a):.0f}" stroke="{YB}" stroke-width="7"{RC}/>' for a in (_m.radians(d) for d in range(0, 360, 45)))
    o += f'<circle cx="410" cy="260" r="42" fill="{YB}"/><circle cx="428" cy="248" r="38" fill="{NAVY}"/>'
    o += ban_go(p, 700) + vien_duoi(880)
    o += phin_ly(130, 420, 0.62, p, phin=False, level=0.6)
    o += giuong(330, 600, 190)
    o += g("muiten", f'<path d="M150 360 C230 300 320 300 380 380" stroke="{YB}" stroke-width="10" stroke-dasharray="22 16" fill="none"{RC}/>')
    o += f'<path d="M392 398 l-34 -6 l22 -26Z" fill="{YB}"/>'
    o += mep_tren() + mep_duoi()
    return svg(defs(p), o)


def c_tra_sua(p="ts"):
    r = random.Random(70)
    o = quan(p, r, desk=700, window=False)
    cup = (E(170, 790, 100, 16, NAVY, ' fill-opacity="0.25"') + f'<path d="M90 360 L250 360 L232 780 L108 780Z" fill="{SAND}" stroke="{W}" stroke-width="6"/>'
           f'<rect x="80" y="340" width="180" height="26" rx="8" fill="{W}"/><rect x="160" y="230" width="16" height="130" rx="6" fill="{RED}" transform="rotate(10 168 300)"/>')
    pearls = g("chau", "".join(E(x, y, 15, 15, BROWN_D) + E(x - 4, y - 5, 4, 4, W, ' fill-opacity="0.5"') for x, y in ((130, 760), (160, 750), (195, 760), (145, 730), (180, 728), (120, 735), (210, 735), (160, 705))))
    cu = (f'<path d="M300 690 C300 560 360 480 450 470 C470 520 460 640 420 720 C400 760 300 760 300 690Z" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/>'
          + "".join(f'<path d="M{x} {y} q14 -6 28 0" stroke="{BROWN_D}" stroke-width="4" fill="none"/>' for x, y in ((330, 640), (360, 580), (400, 530), (350, 700))))
    o += cup + pearls + cu + g("hoi", f'<circle cx="420" cy="380" r="56" fill="{YB}" stroke="{BROWN_D}" stroke-width="6"/>' + txt(420, 410, "?", 88, BROWN_D))
    return svg(defs(p), o)




# ================= Động vật kỳ lạ #24: mèo lớn không kêu meo với nhau, chỉ kêu với bạn =================
import meo as M
import math


def bong(x, y, t, s=1.0, col=W, tc=NAVY, tail="left"):
    """Bong bóng lời bo tròn có đuôi; chữ to (≥ 40 px trên khung 540) dùng font kênh."""
    w = (len(t) * 22 + 40) * s
    h = 66 * s
    tx = x - w * 0.25 if tail == "left" else x + w * 0.25
    return (f'<rect x="{x - w / 2:.1f}" y="{y - h / 2:.1f}" width="{w:.1f}" height="{h:.1f}" rx="{h / 2:.1f}" fill="{col}" stroke="{NAVY}" stroke-width="4"/>'
            f'<path d="M{tx - 10 * s:.1f} {y + h / 2 - 2:.1f} L{tx + (-24 if tail == "left" else 24) * s:.1f} {y + h / 2 + 26 * s:.1f} L{tx + 12 * s:.1f} {y + h / 2 - 2:.1f}Z" fill="{col}" stroke="{NAVY}" stroke-width="4" stroke-linejoin="round"/>'
            f'<rect x="{tx - 12 * s:.1f}" y="{y + h / 2 - 8:.1f}" width="{24 * s:.1f}" height="8" fill="{col}"/>'
            + txt(x, y + 14 * s, t, int(40 * s), tc))


def san_vuon(p, r, wall_y=560):
    """Sân sau ban ngày kín khung: trời, cây, bờ tường gạch (mèo ngồi trên), cỏ và sỏi sát mép dưới; dây cờ mép trên."""
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>'
    o += "".join(E(x, y, w, 18, W, ' fill-opacity="0.85"') + E(x + w * 0.4, y - 12, w * 0.5, 18, W, ' fill-opacity="0.85"') for x, y, w in ((90, 120, 70), (420, 90, 80)))
    o += E(470, 330, 120, 140, G3) + E(420, 300, 90, 100, G2) + f'<rect x="452" y="400" width="26" height="170" fill="{BROWN_D}"/>'
    o += E(40, 360, 100, 120, G2) + f'<rect x="20" y="420" width="22" height="150" fill="{BROWN_D}"/>'
    o += f'<rect x="-10" y="{wall_y}" width="560" height="{960 - wall_y}" fill="{RED_D}"/>'
    for row, y in enumerate(range(wall_y + 20, 960, 40)):
        off = 0 if row % 2 else 40
        o += "".join(f'<rect x="{x}" y="{y}" width="76" height="34" rx="4" fill="{RED}" fill-opacity="0.75"/>' for x in range(-40 + off, 560, 80))
    o += f'<rect x="-10" y="{wall_y - 14}" width="560" height="30" rx="6" fill="{GR1}"/><rect x="-10" y="{wall_y + 12}" width="560" height="8" fill="{GR3}" fill-opacity="0.5"/>'
    o += mep_tren()
    o += "".join(E(x, 950, r.uniform(14, 26), 12, GR2) for x in range(10, 560, 45))
    return o


def mai_dem(p, r):
    """Mái nhà ban đêm: trời sao, trăng, đèn đường, dãy mái ngói; ống khói sát mép trên; ngói sát mép dưới."""
    o = f'<rect width="540" height="960" fill="url(#{p}night)"/>'
    o += "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, 520):.0f}" r="{r.uniform(1.5, 3):.1f}" fill="{W}"/>' for _ in range(40))
    o += f'<circle cx="420" cy="170" r="56" fill="{SAND}"/><circle cx="440" cy="155" r="50" fill="{NAVY}" fill-opacity="0.0"/>'
    o += f'<rect x="60" y="-10" width="60" height="120" fill="{BROWN_D}"/><rect x="50" y="100" width="80" height="20" fill="{GR3}"/>'
    o += f'<rect x="438" y="420" width="12" height="540" fill="{GR3}"/><path d="M444 420 q0 -40 -50 -40" stroke="{GR3}" stroke-width="10" fill="none"/>'
    o += g("den", f'<circle cx="394" cy="398" r="80" fill="url(#{p}lamp)" fill-opacity="0.55"/>') + f'<path d="M374 380 L414 380 L404 404 L384 404Z" fill="{YB}"/>'
    o += f'<path d="M-20 640 L270 540 L560 640 L560 980 L-20 980Z" fill="{SEA2}"/>'
    for k, y in enumerate(range(640, 980, 36)):
        o += f'<path d="M-20 {y} L560 {y}" stroke="{NAVY}" stroke-width="6" stroke-opacity="0.6"/>'
        o += "".join(f'<path d="M{x} {y} q18 18 36 0" stroke="{CYAN}" stroke-width="3" fill="none" stroke-opacity="0.35"/>' for x in range(-20 + (k % 2) * 18, 560, 36))
    return o


def bep(p, r, floor=780):
    """Bếp kín khung: tủ trên sát mép trên, gạch men tường, kệ bếp, sàn gạch caro tới mép dưới."""
    o = f'<rect width="540" height="960" fill="{W}"/>'
    o += "".join(f'<rect x="{x}" y="{y}" width="58" height="58" fill="{SKY1}" fill-opacity="{0.18 if (x // 60 + y // 60) % 2 else 0.08}"/>' for x in range(0, 540, 60) for y in range(240, floor, 60))
    o += f'<rect x="-10" y="-10" width="560" height="250" fill="url(#{p}wood)"/>' + "".join(f'<rect x="{x}" y="10" width="160" height="200" rx="10" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/><circle cx="{x + 140}" cy="180" r="7" fill="{SAND}"/>' for x in (10, 190, 370))
    o += f'<rect x="-10" y="{floor - 300}" width="230" height="300" fill="url(#{p}wood)"/><rect x="-10" y="{floor - 314}" width="240" height="22" fill="{GR1}"/>'
    o += f'<rect x="20" y="{floor - 260}" width="170" height="110" rx="8" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="5"/><rect x="20" y="{floor - 140}" width="170" height="110" rx="8" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="5"/>'
    o += f'<rect x="-10" y="{floor}" width="560" height="{970 - floor}" fill="{SAND}"/>'
    o += "".join(f'<rect x="{x}" y="{y}" width="60" height="45" fill="{SAND2}"/>' for x in range(-10, 560, 120) for y in range(floor, 970, 90)) + "".join(f'<rect x="{x}" y="{y}" width="60" height="45" fill="{SAND2}"/>' for x in range(50, 560, 120) for y in range(floor + 45, 970, 90))
    return o


def chan_nguoi(x, y_floor, s=1.0):
    """Hai ống chân người (quần xanh) và dép, từ gối xuống."""
    o = ""
    for dx in (0, 70):
        o += (f'<path d="M{x + dx:.0f} {y_floor - 330 * s:.0f} L{x + dx + 56 * s:.0f} {y_floor - 330 * s:.0f} L{x + dx + 50 * s:.0f} {y_floor - 28 * s:.0f} L{x + dx + 6 * s:.0f} {y_floor - 28 * s:.0f}Z" fill="{SEA}"/>'
              f'<rect x="{x + dx - 4:.0f}" y="{y_floor - 34 * s:.0f}" width="{66 * s:.0f}" height="{30 * s:.0f}" rx="{14 * s:.0f}" fill="{SAND}"/>'
              f'<rect x="{x + dx - 8:.0f}" y="{y_floor - 10 * s:.0f}" width="{76 * s:.0f}" height="{14 * s:.0f}" rx="6" fill="{RED}"/>')
    return o


def bat(x, y, full=True):
    o = f'<path d="M{x - 52} {y - 30} L{x + 52} {y - 30} L{x + 40} {y} L{x - 40} {y}Z" fill="{RED}" stroke="{RED_D}" stroke-width="4"/>'
    if full:
        o += "".join(E(x + dx, y - 34 - abs(dx) * 0.1, 9, 7, BROWN) for dx in range(-40, 44, 14)) + "".join(E(x + dx, y - 44, 9, 7, BROWN_D) for dx in range(-26, 30, 14))
    return o


def c_hai_meo(p="hm"):
    r = random.Random(81)
    o = san_vuon(p, r, 600)
    o += M.meo(135, 590, 0.95, "ngoi", "cam", tail_id="duoi1", head_id="dau1")
    o += M.meo(405, 590, 0.95, "ngoi", "xam", flip=True, tail_id="duoi2", head_id="dau2")
    return svg(defs(p), o)


def c_meo_hoang(p="mh"):
    r = random.Random(82)
    o = mai_dem(p, r)
    o += M.meo(220, 572, 0.9, "ngoi", "xam", flip=True, tail_id="duoi", mood="tinh")
    return svg(defs(p), o)


def c_meo_keu(p="mk"):
    r = random.Random(83)
    o = bep(p, r)
    o += chan_nguoi(330, 790, 1.0)
    o += M.meo(200, 790, 1.05, "keu", "cam", tail_id="duoi")
    o += g("meo1", bong(150, 340, "meo!", 1.0)) + g("meo2", bong(330, 280, "meo!", 0.9, tail="right")) + g("meo3", bong(230, 420, "meo!", 0.8))
    return svg(defs(p), o)


def c_meo_hoi(p="mq"):
    r = random.Random(84)
    o = bep(p, r)
    o += M.meo(250, 790, 1.25, "ngoi", "cam", tail_id="duoi", head_id="dau")
    o += g("hoi", f'<circle cx="440" cy="300" r="62" fill="{YB}" stroke="{BROWN_D}" stroke-width="6"/>' + txt(440, 332, "?", 96, BROWN_D))
    return svg(defs(p), o)


def o_meo(cx, y):
    """Ổ mèo: giỏ mây có đệm."""
    return (f'<path d="M{cx - 230} {y - 120} C{cx - 230} {y + 40} {cx + 230} {y + 40} {cx + 230} {y - 120}Z" fill="{SAND2}" stroke="{BROWN}" stroke-width="6"/>'
            + "".join(f'<path d="M{cx - 220 + k * 40} {y - 110} q20 40 0 90" stroke="{BROWN}" stroke-width="4" fill="none" stroke-opacity="0.5"/>' for k in range(12))
            + E(cx, y - 120, 230, 40, SAND) + E(cx, y - 122, 210, 30, SL2))


def phong_khach(p, r):
    """Phòng khách ấm kín khung: tường cam nhạt, khung tranh, kệ sát mép trên, sàn gỗ và thảm sát mép dưới."""
    o = f'<rect width="540" height="960" fill="{SAND}"/>' + vien_tren(r)
    o += f'<rect x="-10" y="700" width="560" height="270" fill="url(#{p}wood)"/>' + "".join(f'<path d="M-10 {y} L560 {y}" stroke="{BROWN_D}" stroke-width="3"/>' for y in range(740, 960, 40))
    o += E(270, 900, 260, 50, RED, ' fill-opacity="0.75"') + E(270, 900, 200, 34, ORG, ' fill-opacity="0.6"') + mep_duoi()
    return o


def c_meo_con(p="mc"):
    r = random.Random(85)
    o = phong_khach(p, r)
    o += o_meo(270, 860)
    for i, (x, coat, fl) in enumerate(((150, "cam", False), (270, "xam", False), (390, "trang", True))):
        o += M.meo(x, 760, 0.62, "keu", coat, flip=fl, shadow=False, tilt=18)
    o += g("mi1", bong(130, 470, "mi!", 0.8)) + g("mi2", bong(290, 420, "mi!", 0.8)) + g("mi3", bong(420, 480, "mi!", 0.8, tail="right"))
    return svg(defs(p), o)


def c_me_nam_de(p="md"):
    r = random.Random(86)
    o = phong_khach(p, r)
    o += o_meo(270, 860)
    o += M.meo(215, 770, 0.5, "keu", "cam", shadow=False, tilt=20)
    o += M.meo_nam(300, 790, 0.95, "xam", mood="tinh", head_id="dau", lift=24)
    o += g("mi", bong(160, 520, "mi!", 0.8))
    return svg(defs(p), o)


def c_cham_mui(p="cm"):
    r = random.Random(87)
    o = san_vuon(p, r, 620)
    o += M.meo(150, 610, 0.95, "ngoi", "cam", tilt=-6, tail_id="duoi1")
    o += M.meo(390, 610, 0.95, "ngoi", "trang", flip=True, tilt=-6, tail_id="duoi2")
    o += g("mui", "".join(f'<path d="M{150 + 40} {380 + k * 26} C230 {350 + k * 26} 310 {410 + k * 26} 350 {380 + k * 26}" stroke="{W}" stroke-width="5" stroke-dasharray="12 12" fill="none" stroke-opacity="0.9"{RC}/>' for k in range(3)))
    return svg(defs(p), o)


def ghe(x, y):
    return (f'<rect x="{x}" y="{y}" width="200" height="140" rx="30" fill="{SEA}"/><rect x="{x - 20}" y="{y + 60}" width="50" height="120" rx="20" fill="{SEA2}"/>'
            f'<rect x="{x + 170}" y="{y + 60}" width="50" height="120" rx="20" fill="{SEA2}"/><rect x="{x + 10}" y="{y + 120}" width="180" height="60" rx="14" fill="{SEA2}"/>'
            f'<rect x="{x + 10}" y="{y + 180}" width="14" height="40" fill="{BROWN_D}"/><rect x="{x + 176}" y="{y + 180}" width="14" height="40" fill="{BROWN_D}"/>')


def c_vao_nha(p="vn"):
    r = random.Random(88)
    o = phong_khach(p, r)
    o += f'<rect x="20" y="300" width="190" height="420" fill="{SKY1}"/><rect x="20" y="300" width="190" height="420" fill="none" stroke="{BROWN_D}" stroke-width="14"/>'
    o += E(90, 420, 60, 40, G2) + E(150, 460, 70, 50, G3)
    o += g("cua", f'<path d="M210 300 L290 330 L290 700 L210 720Z" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/><circle cx="276" cy="520" r="8" fill="{YB}"/>')
    o += ghe(300, 520) + nguoi(400, 600, "tinh", 0.7, shirt=G2)
    o += M.meo(120, 730, 0.75, "ngoi", "cam", tail_id="duoi")
    return svg(defs(p), o)


def c_bong_me(p="bm"):
    r = random.Random(89)
    o = bep(p, r)
    o += chan_nguoi(290, 790, 1.0)
    o += g("me", '<g opacity="0.3">' + M.meo(330, 780, 1.45, "ngoi", "xam", flip=True, shadow=False, mood="nham") + "</g>")
    o += M.meo(160, 790, 1.0, "keu", "cam", tail_id="duoi")
    return svg(defs(p), o)


def c_tu_an(p="ta"):
    r = random.Random(90)
    o = bep(p, r)
    o += g("cua", f'<path d="M190 10 L120 30 L120 230 L190 210Z" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/>')
    o += f'<rect x="200" y="30" width="140" height="160" fill="{BROWN_D}"/><rect x="230" y="90" width="80" height="100" rx="8" fill="{RED}"/>' + txt(270, 150, "hạt", 30, W)
    o += M.meo(150, 790, 1.0, "keu", "cam", tail_id="duoi") + bat(380, 790, True)
    o += g("vong", f'<path d="M190 470 C260 360 380 420 380 680" stroke="{YB}" stroke-width="10" stroke-dasharray="22 16" fill="none"{RC}/>') + f'<path d="M362 676 l18 34 l18 -34Z" fill="{YB}"/>'
    o += g("meo1", bong(160, 420, "meo!", 0.9))
    return svg(defs(p), o)


def c_tom_lai(p="tl2"):
    r = random.Random(91)
    o = f'<rect width="270" height="960" fill="{SAND}"/><rect x="270" width="270" height="960" fill="{W}"/>' + vien_tren(r)
    o += f'<rect x="-10" y="760" width="560" height="210" fill="url(#{p}wood)"/>' + mep_duoi()
    o += f'<rect x="266" y="120" width="8" height="660" fill="{BROWN_D}"/>'
    o += M.meo_nam(130, 760, 0.6, "xam", mood="tinh", lift=20) + M.meo(70, 760, 0.42, "keu", "cam", shadow=False, tilt=18)
    o += chan_nguoi(440, 770, 0.8) + M.meo(360, 770, 0.72, "keu", "cam", tail_id="duoi")
    o += g("b1", bong(110, 430, "meo!", 0.8)) + g("b2", bong(370, 430, "meo!", 0.8, tail="right"))
    return svg(defs(p), o)


def song_am(x0, x1, y, amp=30, spike=True, cut=False, p="sa"):
    pts = []
    for k in range(0, int(x1 - x0) + 1, 6):
        x = x0 + k
        a = amp * (0.7 + 0.3 * math.sin(k / 37))
        pts.append(f"{x:.0f} {y + a * math.sin(k / 9):.1f}")
    o = f'<path d="M{" L".join(pts)}" stroke="{W}" stroke-width="7" fill="none"{RC}/>'
    if spike:
        sx = (x0 + x1) / 2
        o += g(f"{p}_gai", f'<path d="M{sx - 40} {y} L{sx - 20} {y - 110} L{sx} {y + 60} L{sx + 20} {y - 130} L{sx + 40} {y}" stroke="{RED}" stroke-width="9" fill="none"{RC}/>')
    return o


def c_goi_sang(p="gs"):
    r = random.Random(92)
    o = phong_ngu(p, r)
    o += f'<rect x="-30" y="690" width="260" height="90" rx="40" fill="{W}"/>' + E(110, 690, 70, 56, SAND) + f'<path d="M50 670 C60 610 170 610 176 670Z" fill="{BROWN_D}"/>'
    o += f'<path d="M84 700 q10 6 20 0 M124 700 q10 6 20 0" stroke="{BROWN_D}" stroke-width="4" fill="none"{RC}/>'
    o += M.meo(330, 740, 0.9, "ngoi", "cam", flip=True, mood="nheo", tail_id="duoi", head_id="dau")
    o += f'<rect x="40" y="300" width="460" height="200" rx="26" fill="{NAVY}" fill-opacity="0.55"/>' + song_am(70, 470, 400, 26, True, p=p).replace(RED, ORG)
    return svg(defs(p), o)


def dong_ho_do(cx, cy, r, ang, p):
    """Đồng hồ đo 'gấp' nửa vòng: vùng xanh → đỏ, kim ở lớp kim (góc ang độ, 0 = trái)."""
    o = f'<path d="M{cx - r} {cy} A{r} {r} 0 0 1 {cx + r} {cy}Z" fill="{W}" stroke="{NAVY}" stroke-width="6"/>'
    for k, col in enumerate((G2, YB, ORG, RED)):
        a0, a1 = math.pi - k * math.pi / 4, math.pi - (k + 1) * math.pi / 4
        o += f'<path d="M{cx + (r - 14) * math.cos(a0):.1f} {cy - (r - 14) * math.sin(a0):.1f} A{r - 14} {r - 14} 0 0 1 {cx + (r - 14) * math.cos(a1):.1f} {cy - (r - 14) * math.sin(a1):.1f}" stroke="{col}" stroke-width="18" fill="none"/>'
    o += g("kim", f'<g transform="rotate({ang} {cx} {cy})"><path d="M{cx} {cy} L{cx - r + 30} {cy}" stroke="{NAVY}" stroke-width="9"{RC}/></g>') + f'<circle cx="{cx}" cy="{cy}" r="12" fill="{NAVY}"/>'
    return o


def dau_nghe(x, y, shirt):
    return (f'<path d="M{x - 50} {y + 110} C{x - 50} {y + 50} {x + 50} {y + 50} {x + 50} {y + 110}Z" fill="{shirt}"/>' + E(x, y, 38, 42, SAND)
            + f'<path d="M{x - 40} {y - 8} C{x - 44} {y - 60} {x + 44} {y - 60} {x + 40} {y - 8}" stroke="{NAVY}" stroke-width="8" fill="none"/>'
            + E(x - 40, y, 10, 18, NAVY) + E(x + 40, y, 10, 18, NAVY)
            + f'<path d="M{x - 16} {y - 6} l10 4 M{x + 16} {y - 6} l-10 4" stroke="{BROWN_D}" stroke-width="4"{RC}/><path d="M{x - 10} {y + 22} q10 -8 20 0" stroke="{BROWN_D}" stroke-width="4" fill="none"{RC}/>')


def phong_lab(p, r):
    o = f'<rect width="540" height="960" fill="url(#{p}lab)"/>' + vien_tren(r)
    o += f'<rect x="-10" y="760" width="560" height="210" fill="{GR1}"/>' + mep_duoi()
    return o


def c_nguoi_nghe(p="nn2"):
    r = random.Random(93)
    o = phong_lab(p, r)
    o += dong_ho_do(270, 470, 150, 150, p)
    o += "".join(dau_nghe(x, 680, c) for x, c in ((80, SEA), (200, G2), (320, ORG), (440, RED)))
    return svg(defs(p), o)


def c_cat_song(p="cs"):
    r = random.Random(94)
    o = phong_lab(p, r)
    o += f'<rect x="40" y="250" width="460" height="230" rx="26" fill="{NAVY}"/>' + song_am(70, 470, 370, 26, True, p=p)
    o += g("keo", f'<g transform="translate(330 250) rotate(30)"><circle cx="-26" cy="70" r="22" fill="none" stroke="{RED}" stroke-width="10"/><circle cx="26" cy="70" r="22" fill="none" stroke="{RED}" stroke-width="10"/>'
               f'<path d="M-14 50 L18 -60 L26 -56 L-6 52Z" fill="{GR1}" stroke="{GR3}" stroke-width="3"/><path d="M14 50 L-18 -60 L-26 -56 L6 52Z" fill="{GR1}" stroke="{GR3}" stroke-width="3"/></g>')
    o += dong_ho_do(270, 700, 120, 30, p)
    return svg(defs(p), o)


def nha_nho(x, y, wall, roof):
    return (f'<rect x="{x - 90}" y="{y - 150}" width="180" height="150" fill="{wall}"/><path d="M{x - 110} {y - 150} L{x} {y - 240} L{x + 110} {y - 150}Z" fill="{roof}"/>'
            f'<rect x="{x - 26}" y="{y - 80}" width="52" height="80" fill="{BROWN_D}"/><rect x="{x - 72}" y="{y - 120}" width="40" height="40" fill="{SKY1}" stroke="{W}" stroke-width="4"/>')


def c_hai_nha(p="hn2"):
    r = random.Random(95)
    o = san_vuon(p, r, 700)
    o += nha_nho(140, 700, SAND, RED) + nha_nho(400, 700, W, SEA)
    o += M.meo(90, 700, 0.42, "keu", "cam", shadow=False) + M.meo(450, 700, 0.42, "keu", "xam", flip=True, shadow=False)
    o += g("b1", bong(130, 330, "meo~", 0.8, col=YB)) + g("b2", bong(400, 330, "mèo!", 0.8, col=G1, tail="right"))
    return svg(defs(p), o)


def c_chop_mat(p="cmt"):
    r = random.Random(96)
    o = phong_khach(p, r)
    # mặt người cận cảnh nửa trên
    o += E(270, 330, 230, 190, SAND) + f'<path d="M40 300 C40 130 500 130 500 300 C420 220 120 220 40 300Z" fill="{BROWN_D}"/>'
    for ex in (180, 360):
        o += E(ex, 340, 44, 22, W) + E(ex, 340, 16, 16, BROWN_D)
        o += g(f"mi{ex}", f'<path d="M{ex - 48} 340 Q{ex} 300 {ex + 48} 340 L{ex + 48} 318 L{ex - 48} 318Z" fill="{SAND}"/><path d="M{ex - 48} 340 Q{ex} 330 {ex + 48} 340" stroke="{BROWN_D}" stroke-width="5" fill="none"{RC}/>')
    o += f'<path d="M244 450 q26 20 52 0" stroke="{RED_D}" stroke-width="6" fill="none"{RC}/>'
    o += M.meo(270, 880, 0.95, "ngoi", "cam", mood="nheo", tail_id="duoi")
    return svg(defs(p), o)


def c_meo_dui(p="mdu"):
    r = random.Random(97)
    o = phong_khach(p, r)
    o += M.meo(200, 820, 1.15, "ngoi", "cam", mood="nham", tilt=-18, tail_id="duoi", head_id="dau")
    o += (f'<path d="M470 548 L380 566 C334 574 330 628 372 634 L470 628Z" fill="{SAND2}" stroke="{BROWN_D}" stroke-width="5" stroke-linejoin="round"/>'
          f'<path d="M372 600 L410 598 M376 616 L412 614" stroke="{BROWN_D}" stroke-width="3" stroke-opacity="0.6"{RC}/>'
          f'<path d="M462 530 L560 520 L560 650 L462 646Z" fill="{SEA}"/>')
    o += g("tim", "".join(f'<path transform="translate({x} {y}) scale({s})" d="M0 10 C-20 -10 -30 15 0 35 C30 15 20 -10 0 10Z" fill="{RED}"/>' for x, y, s in ((380, 330, 1.4), (440, 280, 1.0), (330, 260, 0.9))))
    return svg(defs(p), o)


def voi(x, y, s=1.0, flip=False, raise_foot=False):
    """Voi châu Phi nhìn nghiêng: thân, đầu, tai lớn, vòi buông, ngà, 4 chân (một chân trước nhấc lên)."""
    sg = -1 if flip else 1
    T = lambda px, py: (x + sg * px * s, y - py * s)
    def path(pts):
        return "M" + " L".join(f"{T(*p)[0]:.1f} {T(*p)[1]:.1f}" for p in pts) + "Z"
    o = E(x, y + 4, 160 * s, 14 * s, NAVY, ' fill-opacity="0.25"')
    legs = [(-100, 0, 0), (-50, 0, 0), (40, 0, 0), (90, 20 if raise_foot else 0, 0)]
    for lx, lift, _ in legs:
        o += f'<path d="{path([(lx - 28, 160), (lx + 28, 160), (lx + 24, lift + 6), (lx - 24, lift + 6)])}" fill="{GR2}" stroke="{GR3}" stroke-width="{3 * s:.1f}" stroke-linejoin="round"/>'
        o += f'<path d="{path([(lx - 25, lift + 12), (lx + 25, lift + 12), (lx + 25, lift), (lx - 25, lift)])}" fill="{GR3}"/>'
        o += "".join(f'<circle cx="{T(lx + d, lift + 6)[0]:.1f}" cy="{T(lx + d, lift + 6)[1]:.1f}" r="{4 * s:.1f}" fill="{W}" fill-opacity="0.7"/>' for d in (-12, 0, 12))
    body = "M" + " C".join([f"{T(-140,120)[0]:.1f} {T(-140,120)[1]:.1f}", f"{T(-150,230)[0]:.1f} {T(-150,230)[1]:.1f} {T(-40,250)[0]:.1f} {T(-40,250)[1]:.1f} {T(40,235)[0]:.1f} {T(40,235)[1]:.1f}",
                                f"{T(110,225)[0]:.1f} {T(110,225)[1]:.1f} {T(130,170)[0]:.1f} {T(130,170)[1]:.1f} {T(120,110)[0]:.1f} {T(120,110)[1]:.1f}",
                                f"{T(60,90)[0]:.1f} {T(60,90)[1]:.1f} {T(-80,90)[0]:.1f} {T(-80,90)[1]:.1f} {T(-140,120)[0]:.1f} {T(-140,120)[1]:.1f}"]) + "Z"
    o += f'<path d="{body}" fill="{GR1}" stroke="{GR3}" stroke-width="{3.5 * s:.1f}"/>'
    hd = [T(*q) for q in ((110, 250), (170, 250), (200, 200), (196, 150), (170, 120), (130, 130))]
    o += f'<path d="{M._cr(hd)}" fill="{GR1}" stroke="{GR3}" stroke-width="{3.5 * s:.1f}"/>'
    tr = [T(*q) for q in ((196, 160), (214, 100), (210, 40), (226, 10), (240, 20))]
    o += f'<path d="{M._cr(tr, False)}" stroke="{GR3}" stroke-width="{30 * s:.1f}" fill="none"{RC}/><path d="{M._cr(tr, False)}" stroke="{GR1}" stroke-width="{24 * s:.1f}" fill="none"{RC}/>'
    tk = [T(*q) for q in ((178, 130), (212, 96), (236, 104))]
    o += f'<path d="{M._cr(tk, False)}" stroke="{W}" stroke-width="{10 * s:.1f}" fill="none"{RC}/>'
    ear = [T(*q) for q in ((100, 250), (60, 240), (40, 180), (60, 120), (110, 120), (130, 180))]
    o += f'<path d="{M._cr(ear)}" fill="{GR2}" stroke="{GR3}" stroke-width="{3.5 * s:.1f}"/>'
    e = T(170, 200); o += f'<circle cx="{e[0]:.1f}" cy="{e[1]:.1f}" r="{6 * s:.1f}" fill="{NAVY}"/>'
    tl = [T(*q) for q in ((-140, 190), (-162, 140), (-160, 100))]
    o += f'<path d="{M._cr(tl, False)}" stroke="{GR3}" stroke-width="{6 * s:.1f}" fill="none"{RC}/>'
    return o


def c_dan_voi(p="dv"):
    r = random.Random(98)
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + mep_tren()
    o += f'<circle cx="430" cy="240" r="60" fill="{YB}"/>'
    o += f'<rect x="-10" y="560" width="560" height="410" fill="{SAND2}"/>' + E(270, 560, 400, 40, G1, ' fill-opacity="0.6"')
    o += g("song", "".join(E(270, 760, rx, rx * 0.22, "none", f' stroke="{BROWN}" stroke-width="5" stroke-opacity="{0.8 - k * 0.18:.2f}"') for k, rx in enumerate((90, 160, 230, 300))))
    o += voi(150, 660, 0.5, True) + voi(390, 670, 0.5, False) + voi(240, 830, 0.85, False, raise_foot=True)
    o += "".join(f'<path d="M{x} 960 l8 -40 l8 40Z" fill="{G3}"/>' for x in range(0, 540, 24))
    return svg(defs(p), o)


def tay(x_tip, y, s=1.0, from_right=True, sleeve=SEA):
    """Cánh tay người đưa vào khung từ mép phải (hoặc trái): bàn tay viền nâu, tay áo xanh."""
    k = 1 if from_right else -1
    hx = lambda dx: x_tip + k * dx * s
    return (f'<path d="M{hx(140):.0f} {y - 40 * s:.0f} L{hx(50):.0f} {y - 22 * s:.0f} C{hx(4):.0f} {y - 14 * s:.0f} {hx(0):.0f} {y + 40 * s:.0f} {hx(42):.0f} {y + 46 * s:.0f} L{hx(140):.0f} {y + 40 * s:.0f}Z" fill="{SAND2}" stroke="{BROWN_D}" stroke-width="5" stroke-linejoin="round"/>'
            f'<path d="M{hx(132):.0f} {y - 58 * s:.0f} L{hx(400):.0f} {y - 70 * s:.0f} L{hx(400):.0f} {y + 70 * s:.0f} L{hx(132):.0f} {y + 60 * s:.0f}Z" fill="{sleeve}"/>')


def c_duoi_khe(p="dk"):
    r = random.Random(101)
    o = san_vuon(p, r, 640)
    o += f'<rect x="268" y="120" width="6" height="520" fill="{W}" fill-opacity="0.8"/>'
    o += M.meo(70, 640, 0.55, "ngoi", "cam", tail="up", tail_id="duoi1", shadow=False) + M.meo(210, 640, 0.55, "ngoi", "xam", flip=True, tail="up", tail_id="duoi2", shadow=False)
    o += M.meo(400, 640, 0.8, "keu", "trang", flip=True, hiss=True, head_id="khe", tilt=-4)
    return svg(defs(p), o)


def c_mo_cua(p="mc2"):
    r = random.Random(102)
    o = phong_khach(p, r)
    o += f'<rect x="300" y="260" width="210" height="450" fill="{SKY1}"/>' + E(380, 420, 70, 50, G2) + f'<rect x="300" y="260" width="210" height="450" fill="none" stroke="{BROWN_D}" stroke-width="14"/>'
    o += g("cua", f'<path d="M300 260 L230 290 L230 690 L300 710Z" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/><circle cx="244" cy="500" r="8" fill="{YB}"/>')
    o += chan_nguoi(355, 712, 1.0)
    o += M.meo(150, 760, 0.95, "keu", "cam", tail="up", tail_id="duoi", tilt=20)
    o += g("meo1", bong(170, 370, "meo!", 1.0))
    return svg(defs(p), o)


def c_meo_con4(p="mc4"):
    r = random.Random(103)
    o = phong_khach(p, r)
    o += o_meo(270, 860)
    for x, coat, fl in ((110, "cam", False), (215, "xam", False), (325, "trang", True), (430, "cam", True)):
        o += M.meo(x, 760, 0.55, "keu", coat, flip=fl, shadow=False, tilt=18)
    o += g("mi1", bong(110, 480, "mi!", 0.75)) + g("mi2", bong(260, 430, "mi!", 0.75)) + g("mi3", bong(420, 490, "mi!", 0.75, tail="right"))
    return svg(defs(p), o)


def c_me_tha_con(p="mt"):
    r = random.Random(104)
    o = phong_khach(p, r)
    o += o_meo(380, 860)
    o += M.meo(380, 760, 0.9, "ngoi", "xam", flip=True, head_id="dau", tail_id="duoi")
    o += M.meo(110, 830, 0.5, "keu", "cam", shadow=False, tilt=20)
    o += g("mi", bong(120, 560, "mi!", 0.8))
    return svg(defs(p), o)


def c_lon_dan(p="ld"):
    r = random.Random(105)
    o = phong_khach(p, r)
    o += M.meo(90, 800, 0.42, "keu", "cam", tilt=16) + M.meo(240, 800, 0.66, "keu", "cam", tilt=10) + M.meo(410, 800, 0.92, "ngoi", "cam")
    o += g("b1", bong(90, 560, "meo!", 0.9)) + g("b2", bong(250, 460, "meo", 0.65)) + g("b3", f'<circle cx="420" cy="360" r="26" fill="none" stroke="{NAVY}" stroke-width="4" stroke-dasharray="8 8"/>')
    return svg(defs(p), o)


def c_bep_tay(p="bt"):
    r = random.Random(106)
    o = bep(p, r)
    o += M.meo(220, 790, 1.15, "ngoi", "cam", tail_id="duoi", head_id="dau", tilt=8)
    o += g("tay", tay(380, 440, 1.0))
    return svg(defs(p), o)


def c_ba_nhip(p="bn"):
    r = random.Random(107)
    o = f'<rect width="540" height="960" fill="{W}"/>' + vien_tren(r) + mep_duoi()
    bands = ((130, SAND), (400, SKY1), (670, G1))
    for i, (y0, col) in enumerate(bands):
        o += f'<rect x="0" y="{y0}" width="540" height="262" fill="{col}" fill-opacity="0.45"/><rect x="0" y="{y0 + 222}" width="540" height="40" fill="url(#{p}wood)"/>'
        o += M.meo(120, y0 + 236, 0.5, "keu", "cam", shadow=False, tilt=16)
    o += g("n1", bat(330, 366, True) + tay(300, 250, 0.7))
    o += g("n2", f'<rect x="300" y="420" width="140" height="215" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/><circle cx="318" cy="530" r="7" fill="{YB}"/>' + tay(420, 520, 0.6))
    o += g("n3", tay(190, 770, 0.6))
    return svg(defs(p), o)


def c_song_be(p="sb"):
    r = random.Random(108)
    o = phong_lab(p, r)
    o += f'<rect x="130" y="230" width="380" height="150" rx="22" fill="{NAVY}"/>' + song_am(150, 490, 305, 18, True, p=p + "m").replace(RED, ORG)
    o += f'<rect x="130" y="400" width="380" height="150" rx="22" fill="{NAVY}"/>' + song_am(150, 490, 475, 18, True, p=p + "b").replace(RED, ORG)
    # biểu tượng: đầu mèo cạnh dải trên, mặt em bé cạnh dải dưới
    o += (E(70, 305, 44, 38, ORG) + f'<path d="M34 285 L40 250 L62 272Z M106 285 L100 250 L78 272Z" fill="{ORG}"/>' + E(56, 300, 6, 7, NAVY) + E(84, 300, 6, 7, NAVY)
          + f'<path d="M64 318 q6 5 12 0" stroke="{BROWN_D}" stroke-width="3" fill="none"/>')
    o += (E(70, 475, 42, 44, SAND) + f'<path d="M50 440 q20 -18 40 0" stroke="{BROWN_D}" stroke-width="5" fill="none"{RC}/>' + E(56, 470, 5, 3, NAVY) + E(84, 470, 5, 3, NAVY)
          + E(70, 496, 12, 10, RED_D))
    o += "".join(dau_nghe(x, 680, c) for x, c in ((130, SEA), (270, G2), (410, ORG)))
    return svg(defs(p), o)


def ong_chu(cx, y_floor, nu=False, s=1.0, shirt=SEA):
    """Người đứng cả thân (đơn giản): chủ nam tóc ngắn, chủ nữ tóc dài."""
    o = (f'<rect x="{cx - 22 * s:.0f}" y="{y_floor - 170 * s:.0f}" width="{18 * s:.0f}" height="{170 * s:.0f}" fill="{NAVY}"/><rect x="{cx + 4 * s:.0f}" y="{y_floor - 170 * s:.0f}" width="{18 * s:.0f}" height="{170 * s:.0f}" fill="{NAVY}"/>'
         f'<path d="M{cx - 46 * s:.0f} {y_floor - 160 * s:.0f} L{cx - 38 * s:.0f} {y_floor - 330 * s:.0f} L{cx + 38 * s:.0f} {y_floor - 330 * s:.0f} L{cx + 46 * s:.0f} {y_floor - 160 * s:.0f}Z" fill="{shirt}"/>')
    hy = y_floor - 380 * s
    if nu:
        o += f'<path d="M{cx - 44 * s:.0f} {hy - 10 * s:.0f} C{cx - 50 * s:.0f} {hy - 70 * s:.0f} {cx + 50 * s:.0f} {hy - 70 * s:.0f} {cx + 44 * s:.0f} {hy - 10 * s:.0f} L{cx + 50 * s:.0f} {hy + 80 * s:.0f} L{cx - 50 * s:.0f} {hy + 80 * s:.0f}Z" fill="{BROWN_D}"/>'
    o += E(cx, hy, 40 * s, 46 * s, SAND)
    o += f'<path d="M{cx - 42 * s:.0f} {hy - 6 * s:.0f} C{cx - 44 * s:.0f} {hy - 60 * s:.0f} {cx + 44 * s:.0f} {hy - 60 * s:.0f} {cx + 42 * s:.0f} {hy - 6 * s:.0f} C{cx + 20 * s:.0f} {hy - 30 * s:.0f} {cx - 20 * s:.0f} {hy - 30 * s:.0f} {cx - 42 * s:.0f} {hy - 6 * s:.0f}Z" fill="{BROWN_D}"/>'
    o += E(cx - 14 * s, hy + 2 * s, 5 * s, 6 * s, NAVY) + E(cx + 14 * s, hy + 2 * s, 5 * s, 6 * s, NAVY) + f'<path d="M{cx - 10 * s:.0f} {hy + 20 * s:.0f} q{10 * s:.0f} {8 * s:.0f} {20 * s:.0f} 0" stroke="{RED_D}" stroke-width="{4 * s:.0f}" fill="none"{RC}/>'
    return o


def c_hai_cua(p="hc3"):
    r = random.Random(109)
    o = phong_khach(p, r)
    o += f'<rect x="266" y="120" width="8" height="640" fill="{BROWN_D}"/>'
    for cx in (135, 405):
        o += f'<rect x="{cx - 95}" y="250" width="190" height="450" fill="{SKY1}" stroke="{BROWN_D}" stroke-width="12"/>'
    o += ong_chu(135, 700, False, 0.95, SEA) + ong_chu(405, 700, True, 0.95, RED)
    o += M.meo(60, 790, 0.45, "keu", "cam", shadow=False, tilt=16) + M.meo(330, 790, 0.45, "keu", "xam", shadow=False, tilt=16)
    for i, (x, y) in enumerate(((70, 430), (210, 380), (70, 330), (210, 280))):
        o += g(f"nam{i}", bong(x, y, "meo", 0.6))
    for i, (x, y) in enumerate(((340, 430), (470, 380))):
        o += g(f"nu{i}", bong(x, y, "meo", 0.6))
    return svg(defs(p), o)


def c_dien_thoai(p="dt"):
    r = random.Random(110)
    o = phong_khach(p, r)
    o += f'<rect x="120" y="470" width="420" height="250" rx="40" fill="{SEA2}"/>' + nguoi(380, 600, "tinh", 0.85, shirt=SEA)
    o += f'<rect x="300" y="590" width="70" height="110" rx="12" fill="{NAVY}"/><rect x="308" y="600" width="54" height="86" rx="6" fill="{CYAN}"/>'
    o += f'<rect x="20" y="700" width="300" height="24" fill="{BROWN_D}"/><rect x="40" y="724" width="18" height="90" fill="{BROWN_D}"/><rect x="282" y="724" width="18" height="90" fill="{BROWN_D}"/>'
    o += M.meo(230, 700, 0.75, "keu", "cam", tilt=22, tail_id="duoi")
    o += g("b1", bong(110, 380, "meo!", 0.8)) + g("b2", bong(170, 300, "meo!", 0.8)) + g("b3", bong(90, 220, "MEO!", 0.9))
    return svg(defs(p), o)


def c_tai_nghe(p="tn"):
    r = random.Random(111)
    o = phong_lab(p, r)
    o += dau_nghe(270, 560, G2).replace('rx="38" ry="42"', 'rx="38" ry="42"')
    o += f'<g transform="translate(0 0)">' + M.meo(110, 430, 0.45, "keu", "cam", shadow=False, tilt=14) + M.meo(430, 430, 0.45, "keu", "xam", flip=True, shadow=False, tilt=14) + "</g>"
    o += g("dung", f'<circle cx="110" cy="260" r="40" fill="{G2}"/><path d="M90 260 l14 14 l28 -30" stroke="{W}" stroke-width="9" fill="none"{RC}/>')
    o += g("hoi", f'<circle cx="430" cy="260" r="40" fill="{YB}"/>' + txt(430, 280, "?", 56, BROWN_D))
    return svg(defs(p), o)


def c_goi_rieng(p="gr"):
    r = random.Random(112)
    o = phong_khach(p, r)
    o += g("ma", '<g opacity="0.35">' + o_meo(140, 860) + M.meo(140, 760, 0.55, "keu", "cam", shadow=False, tilt=18) + "</g>")
    o += chan_nguoi(400, 770, 0.85) + M.meo(330, 770, 0.8, "keu", "cam", tail_id="duoi", tilt=18)
    o += g("b1", bong(300, 430, "meo!", 0.9))
    return svg(defs(p), o)


def c_dung_canh(p="dc3"):
    r = random.Random(113)
    o = bep(p, r)
    o += bat(90, 790, False) + f'<rect x="200" y="420" width="130" height="370" fill="{BROWN}" stroke="{BROWN_D}" stroke-width="6"/><circle cx="314" cy="610" r="8" fill="{YB}"/>'
    o += chan_nguoi(400, 790, 0.85)
    for i, (x, y, rr) in enumerate(((90, 760, 80), (265, 700, 110), (440, 700, 110))):
        o += g(f"vong{i}", E(x, y, rr, rr * 0.5, "none", f' stroke="{YB}" stroke-width="8"'))
    o += M.meo(360, 790, 0.75, "ngoi", "cam", mood="nham", tilt=-14, tail_id="duoi")
    return svg(defs(p), o)


def qua(x, y, s=1.0):
    """Quạ đen đậu trên dây: thân, đầu, mỏ xám, mắt sáng, đuôi."""
    return (f'<path d="M{x - 60 * s:.0f} {y - 10 * s:.0f} C{x - 40 * s:.0f} {y - 80 * s:.0f} {x + 40 * s:.0f} {y - 90 * s:.0f} {x + 56 * s:.0f} {y - 40 * s:.0f} C{x + 60 * s:.0f} {y} {x + 20 * s:.0f} {y + 20 * s:.0f} {x - 20 * s:.0f} {y + 10 * s:.0f} L{x - 110 * s:.0f} {y + 40 * s:.0f}Z" fill="{NAVY}"/>'
            + E(x + 50 * s, y - 70 * s, 32 * s, 30 * s, NAVY)
            + f'<path d="M{x + 76 * s:.0f} {y - 78 * s:.0f} L{x + 122 * s:.0f} {y - 66 * s:.0f} L{x + 76 * s:.0f} {y - 58 * s:.0f}Z" fill="{GR3}"/>'
            + f'<path d="M{x - 10 * s:.0f} {y + 14 * s:.0f} l-6 {24 * s:.0f} M{x + 14 * s:.0f} {y + 10 * s:.0f} l4 {26 * s:.0f}" stroke="{GR3}" stroke-width="{5 * s:.0f}"{RC}/>')


def c_qua(p="qu"):
    r = random.Random(114)
    o = f'<rect width="540" height="960" fill="url(#{p}sky)"/>' + mep_tren()
    o += f'<rect x="-10" y="640" width="560" height="330" fill="{GR1}"/>' + mep_duoi()
    o += f'<rect x="40" y="150" width="20" height="500" fill="{BROWN_D}"/><path d="M-10 330 Q270 380 560 320" stroke="{GR3}" stroke-width="5" fill="none"/>'
    o += qua(250, 350, 1.3)
    o += g("mat", f'<circle cx="{250 + 58 * 1.3:.0f}" cy="{350 - 74 * 1.3:.0f}" r="9" fill="{YB}"/>')
    o += ong_chu(380, 900, False, 0.9, G2) + f'<path d="M330 {900 - 380 * 0.9 - 20} L430 {900 - 380 * 0.9 - 20} L410 {900 - 380 * 0.9 - 60} L350 {900 - 380 * 0.9 - 60}Z" fill="{RED}"/><rect x="316" y="{900 - 380 * 0.9 - 26}" width="128" height="12" rx="6" fill="{RED_D}"/>'
    o += g("nhin", f'<path d="M330 330 L370 520" stroke="{YB}" stroke-width="6" stroke-dasharray="14 12" fill="none"{RC}/>')
    return svg(defs(p), o)


S = {"A-HAI-MEO": c_hai_meo(), "A-DUOI-KHE": c_duoi_khe(), "A-MO-CUA": c_mo_cua(), "A-MEO-HOANG": c_meo_hoang(), "A-MEO-HOI": c_meo_hoi(),
     "A-MEO-CON": c_meo_con4(), "A-ME-THA-CON": c_me_tha_con(), "A-LON-DAN": c_lon_dan(), "A-BEP-TAY": c_bep_tay(), "A-BA-NHIP": c_ba_nhip(),
     "A-HAI-BONG": c_tom_lai(), "A-GOI-SANG": c_goi_sang(), "A-SONG-BE": c_song_be(), "A-HAI-CUA": c_hai_cua(), "A-DIEN-THOAI": c_dien_thoai(),
     "A-TAI-NGHE": c_tai_nghe(), "A-GOI-RIENG": c_goi_rieng(), "A-DUNG-CANH": c_dung_canh(), "A-QUA": c_qua(), "A-NEN-KET": c_nen_ket()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
_SW = lambda l, c, deg, p: {"layer": l, "recipe": "swing", "center": [round(c[0], 1), round(c[1], 1)], "deg": deg, "period_s": p}


def tail_c(x0, y0, s, flip=False, up=False):
    return (x0 + (96 if flip else -96) * s, y0 - 40 * s) if up else (x0 + (92 if flip else -92) * s, y0 - 34 * s)


def head_c(x0, y0, s, flip=False):
    return (x0 + (-40 if flip else 40) * s, y0 - 190 * s)


MOTION = {
    "A-HAI-MEO": [_SW("duoi1", tail_c(135, 590, 0.95), 16, 1.1), _SW("duoi2", tail_c(405, 590, 0.95, True), 16, 1.4),
                  _SW("dau1", head_c(135, 590, 0.95), 5, 1.8), _SW("dau2", head_c(405, 590, 0.95, True), 5, 2.1)],
    "A-DUOI-KHE": [_SW("duoi1", tail_c(70, 640, 0.55, up=True), 10, 0.9), _SW("duoi2", tail_c(210, 640, 0.55, True, up=True), 10, 1.1), _B("khe", 4, 3, 0.35)],
    "A-MO-CUA": [_SW("cua", (300, 485), 8, 1.6), _P("meo1", 0.0, 0.8), _SW("duoi", tail_c(150, 760, 0.95, up=True), 10, 0.8)],
    "A-MEO-HOANG": [_SW("duoi", tail_c(220, 572, 0.9, True), 14, 1.6), _P("den", 0.35, 1.2)],
    "A-MEO-HOI": [_SW("duoi", tail_c(250, 790, 1.25), 12, 1.3), _B("hoi", 10, 0, 1.2), _SW("dau", head_c(250, 790, 1.25), 7, 1.6)],
    "A-MEO-CON": [_P("mi1", 0.0, 0.7), _P("mi2", 0.0, 0.9), _P("mi3", 0.0, 1.1)],
    "A-ME-THA-CON": [_P("mi", 0.0, 0.8), _SW("dau", head_c(380, 760, 0.9, True), 9, 1.2), _SW("duoi", tail_c(380, 760, 0.9, True), 14, 1.0)],
    "A-LON-DAN": [_P("b1", 0.2, 0.9), _P("b2", 0.0, 1.2), _P("b3", 0.0, 1.6)],
    "A-BEP-TAY": [_B("tay", 10, -16, 1.4), _SW("duoi", tail_c(220, 790, 1.15), 12, 1.2), _SW("dau", head_c(220, 790, 1.15), 6, 1.5)],
    "A-BA-NHIP": [_P("n1", 0.0, 1.2), _P("n2", 0.0, 1.5), _P("n3", 0.0, 1.8)],
    "A-HAI-BONG": [_P("b1", 0.1, 1.0), _P("b2", 0.1, 1.0), _SW("duoi", tail_c(360, 770, 0.72), 14, 1.1)],
    "A-GOI-SANG": [_P("gs_gai", 0.15, 0.7), _SW("duoi", tail_c(330, 740, 0.9, True), 12, 1.3), _SW("dau", head_c(330, 740, 0.9, True), 6, 1.5)],
    "A-SONG-BE": [_P("sbm_gai", 0.15, 0.7), _P("sbb_gai", 0.15, 0.9)],
    "A-HAI-CUA": [_P("nam0", 0.0, 0.6), _P("nam1", 0.0, 0.8), _P("nam2", 0.0, 1.0), _P("nam3", 0.0, 1.2), _P("nu0", 0.0, 1.6), _P("nu1", 0.0, 2.2)],
    "A-DIEN-THOAI": [_P("b1", 0.0, 0.8), _P("b2", 0.0, 1.0), _P("b3", 0.0, 1.3), _SW("duoi", tail_c(230, 700, 0.75), 16, 0.8)],
    "A-TAI-NGHE": [_P("dung", 0.2, 1.0), _B("hoi", 10, 0, 1.2)],
    "A-GOI-RIENG": [_P("ma", 0.2, 1.6), _P("b1", 0.2, 1.0), _SW("duoi", tail_c(330, 770, 0.8), 14, 1.1)],
    "A-DUNG-CANH": [_P("vong0", 0.0, 1.5), _P("vong1", 0.0, 1.8), _P("vong2", 0.2, 1.0), _SW("duoi", tail_c(360, 790, 0.75), 14, 1.2)],
    "A-QUA": [_P("mat", 0.2, 0.8), {"layer": "nhin", "recipe": "dashflow", "speed": 60}],
    "A-NEN-KET": [_B("leaves", 3, 5, 2.2)],
}
