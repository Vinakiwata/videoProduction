"""Hươu cao cổ vẽ lại (27/12/2026, chủ dự án chê bản đầu 'quá xấu').
Thân + cổ + đầu là MỘT đường viền liền; cổ uốn dần từ gốc khi cúi/ngẩng (không xoay cả khúc).
Bộ lông: mảng nâu khít nhau, ngăn bằng đường kem mảnh (lưới Voronoi), như hươu thật; mảng ở chân nhỏ dần, cẳng chân trơn.
Đơn vị cm, gốc = móng chân trước, trục y hướng lên. Cao tổng khoảng 5 m; vai 3,2 m; chân 1,8 m; cổ khoảng 2 m."""
import math as _m
import random
import numpy as np
from scipy.spatial import Voronoi

PIV = (40.0, 262.0)        # gốc cổ: điểm bắt đầu uốn

# Đường viền theo chiều kim đồng hồ khi nhìn (bắt đầu ở ức, đi về bụng → mông → lưng → cổ sau → đầu → cổ trước)
BODY = [(30, 186), (-10, 176), (-70, 174), (-118, 180), (-138, 196), (-158, 214), (-166, 238), (-158, 258), (-128, 272), (-80, 284), (-30, 300), (12, 318)]
NECK_BACK = [(30, 330), (52, 360), (74, 395), (96, 428), (118, 455), (136, 470)]          # gáy, từ vai lên chẩm
HEAD = [(150, 476), (168, 474), (192, 458), (214, 442), (224, 430), (218, 420), (204, 418), (184, 420), (166, 424)]
NECK_FRONT = [(156, 420), (142, 398), (122, 362), (100, 318), (78, 276), (58, 238), (44, 206)]   # họng → ức


def _curve(pts):
    o = ""
    P = [pts[-1]] + list(pts) + [pts[0], pts[1]]
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        o += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return o


def open_curve(pts):
    P = [pts[0]] + list(pts) + [pts[-1]]
    o = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    for i in range(1, len(P) - 2):
        p0, p1, p2, p3 = P[i - 1], P[i], P[i + 1], P[i + 2]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        o += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return o


def closed(pts):
    return f"M{pts[0][0]:.1f} {pts[0][1]:.1f}" + _curve(pts) + "Z"


def _rot(pt, c, deg):
    a = _m.radians(deg)
    x, y = pt[0] - c[0], pt[1] - c[1]
    return (c[0] + x * _m.cos(a) - y * _m.sin(a), c[1] + x * _m.sin(a) + y * _m.cos(a))


RIGID = {"on": False}


def _bend(pts, deg):
    """Uốn cổ: điểm càng xa gốc càng quay nhiều (deg ở đầu); deg > 0 là cúi xuống (theo chiều kim đồng hồ khi y lên).
    RIGID: cổ gần như thẳng, chỉ cong ở sát gốc (dáng cúi uống nước)."""
    out = []
    for x, y in pts:
        d = _m.hypot(x - PIV[0], y - PIV[1])
        t = min(1.0, max(0.0, (d - 10) / (45 if RIGID["on"] else 190)))
        t = t * t * (3 - 2 * t)
        out.append(_rot((x, y), PIV, -deg * t))
    return out


def _cells(xmin, ymin, xmax, ymax, step, rnd):
    pts = []
    y = ymin - step
    row = 0
    while y < ymax + step:
        x = xmin - step + (step / 2 if row % 2 else 0)
        while x < xmax + step:
            pts.append((x + rnd.uniform(-0.3, 0.3) * step, y + rnd.uniform(-0.3, 0.3) * step))
            x += step
        y += step * 0.87
        row += 1
    vor = Voronoi(np.array(pts))
    polys = []
    for i, reg in enumerate(vor.point_region):
        R = vor.regions[reg]
        if not R or -1 in R:
            continue
        poly = vor.vertices[R]
        c = poly.mean(axis=0)
        polys.append([(c[0] + (px - c[0]) * 0.80, c[1] + (py - c[1]) * 0.80) for px, py in poly])
    return polys


def ve_huou(x0, y0, s, pid, bend=0.0, legs="dung", seed=5, dot_id=None, ghost=False, tail_id=None,
            SAND="#F2D49B", SAND2="#E3BC78", BROWN="#8A5A2B", BROWN_D="#6B4A2E", NAVY="#0A2A66", W="#FFFFFF", YB="#FFC907", g=None):
    rnd = random.Random(seed)
    RIGID["on"] = legs == "dang"
    T = lambda pts: [(x0 + s * x, y0 - s * y) for x, y in pts]
    lower = 0.0
    body = list(BODY)
    nb, hd, nf = list(NECK_BACK), list(HEAD), list(NECK_FRONT)
    if legs == "dang":
        # hạ phần trước thân khi dạng chân (ức thấp hơn khoảng 45 cm), nghiêng người về trước
        drop = lambda pts: [(x, y - 45 * max(0.0, (x + 166) / 210)) for x, y in pts]
        body, nb, hd, nf = drop(body), drop(nb), drop(hd), drop(nf)
    SIM = None
    if legs == "dang":
        # dáng uống nước: cổ gần thẳng chúi xuống trước; đầu giữ nguyên hình, xoay + dời bằng phép đồng dạng
        A, B, A2, B2 = (136, 470), (224, 430), (212, 122), (236, 60)
        za, zb, za2, zb2 = complex(*A), complex(*B), complex(*A2), complex(*B2)
        k = (zb2 - za2) / (zb - za)
        SIM = lambda q: ((za2 + k * (complex(*q) - za)).real, (za2 + k * (complex(*q) - za)).imag)
        hd = [SIM(q) for q in HEAD]
        nb = [(30, 292), (66, 290), (104, 270), (140, 238), (172, 200), (196, 160), SIM((118, 455)), SIM((136, 470))]
        nf = [SIM((156, 420)), SIM((142, 398)), (172, 132), (142, 160), (108, 184), (74, 198), (46, 184)]
    else:
        nb, hd, nf = _bend(nb, bend), _bend(hd, bend), _bend(nf, bend)
    outline = body + nb + hd + nf
    d = closed(T(outline))
    o = f'<g{" opacity=\"0.35\"" if ghost else ""}>'
    o += f'<ellipse cx="{x0 - s * 70:.1f}" cy="{y0 + 3:.1f}" rx="{s * 150:.1f}" ry="{s * 13:.1f}" fill="{BROWN_D}" fill-opacity="0.28"/>'

    # ---- chân ----
    def leg(xt, yt, xk, yk, xb, far, hind):
        """Chân: gốc cắm sâu trong thân (thân vẽ sau che kín), đùi/vai to thon dần xuống gối, cẳng mảnh, viền cong mềm."""
        c = SAND2 if far else SAND
        top = yt + 45                       # cắm lên trong thân
        wt, wm, wk, wb = (46, 30, 17, 11) if hind else (36, 24, 16, 11)
        xm, ym = (xt + xk) / 2 + (6 if hind else 0), (yt + yk) / 2 + 8
        pts = T([(xt - wt / 2, top), (xt + wt / 2, top), (xt + wt / 2, yt - 10), (xm + wm / 2, ym), (xk + wk / 2 + 2, yk + 6), (xk + wk / 2, yk - 10),
                 ((xk + xb) / 2 + wb / 2 + 1, (yk + 16) / 2), (xb + wb / 2, 18), (xb - wb / 2, 18), ((xk + xb) / 2 - wb / 2 - 1, (yk + 16) / 2),
                 (xk - wk / 2, yk - 10), (xk - wk / 2 - 2, yk + 6), (xm - wm / 2, ym), (xt - wt / 2, yt - 10)])
        dd = closed(pts)
        cid = f"{pid}L{int(xt)}{int(far)}"
        sp = "".join(f'<path d="{closed(T(pl))}" fill="{BROWN}" fill-opacity="{0.8 if far else 1}"/>' for pl in _cells(xt - 30, yk - 10, xt + 30, top, 15, rnd))
        out = (f'<defs><clipPath id="{cid}"><path d="{dd}"/></clipPath></defs><path d="{dd}" fill="{c}" stroke="{BROWN_D}" stroke-width="{s * 2.2:.1f}" stroke-linejoin="round"/>'
               f'<g clip-path="url(#{cid})">{sp}</g>')
        hf = T([(xb - 7, 16), (xb + 7, 16), (xb + 9, 0), (xb - 8, 0)])
        out += "<path d=\"M" + " L".join(f"{a:.1f} {b:.1f}" for a, b in hf) + f'Z" fill="{BROWN_D}"/>'
        return out

    if legs == "dang":
        o += leg(-120, 200, -132, 108, -128, True, True) + leg(-98, 196, -108, 104, -100, False, True)
        o += leg(0, 160, -26, 88, -52, True, False) + leg(16, 162, 66, 88, 112, False, False)
    else:
        o += leg(-118, 200, -134, 110, -126, True, True) + leg(4, 194, 20, 96, 18, True, False)
        o += leg(-96, 196, -112, 106, -104, False, True) + leg(22, 194, 42, 96, 42, False, False)

    # ---- đuôi (lớp riêng để vẫy) ----
    tr = T([(-160, 250)])[0]; tb = T([(-168, 148)])[0]
    tail = (f'<path d="M{tr[0]:.1f} {tr[1]:.1f} Q{tr[0] - s * 16:.1f} {(tr[1] + tb[1]) / 2:.1f} {tb[0]:.1f} {tb[1]:.1f}" stroke="{SAND2}" stroke-width="{s * 4.5:.1f}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{tb[0]:.1f}" cy="{tb[1] + s * 12:.1f}" rx="{s * 6:.1f}" ry="{s * 15:.1f}" fill="{BROWN_D}"/>')
    o += f'<g id="{tail_id}">{tail}</g>' if tail_id else tail

    # ---- thân + cổ + đầu: một khối ----
    cid = f"{pid}B"
    xs = [a for a, b in T(outline)]; ys = [b for a, b in T(outline)]
    patches = _cells(min(xs), min(ys), max(xs), max(ys), 33 * s, rnd)
    sp = "".join(f'<path d="{closed(pl)}" fill="{BROWN}"/>' for pl in patches)
    o += f'<defs><clipPath id="{cid}"><path d="{d}"/></clipPath></defs><path d="{d}" fill="{SAND}"/><g clip-path="url(#{cid})">{sp}'
    # mặt trơn sáng hơn: che mảng ở đầu và mõm
    face = T([hd[0], hd[1], hd[2], hd[3], hd[4], hd[5], hd[6], hd[7], hd[8], nf[0]])
    o += f'<path d="{closed(face)}" fill="{SAND}"/>' + "</g>"
    o += f'<path d="{d}" fill="none" stroke="{BROWN_D}" stroke-width="{s * 2.6:.1f}" stroke-linejoin="round"/>'
    # đốm nhỏ trên mặt
    H = (lambda pts: T([SIM(q) for q in pts])) if SIM else (lambda pts: T(_bend(pts, bend)))
    for fx, fy in ((176, 462), (160, 446), (186, 444)):
        pt = H([(fx, fy)])[0]
        o += f'<ellipse cx="{pt[0]:.1f}" cy="{pt[1]:.1f}" rx="{s * 5:.1f}" ry="{s * 4:.1f}" fill="{BROWN}" fill-opacity="0.8"/>'
    # bờm ngắn dọc gáy
    mane = T(nb[::-1])
    o += f'<path d="{open_curve(mane[:-1])}" stroke="{BROWN_D}" stroke-width="{s * 7:.1f}" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    # sừng nhung, tai, mắt, mũi, miệng (theo đầu đã uốn)
    for bx in (150, 162):
        a, b = H([(bx, 474), (bx - 5, 504)])
        o += f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{SAND2}" stroke-width="{s * 7:.1f}" stroke-linecap="round"/><circle cx="{b[0]:.1f}" cy="{b[1]:.1f}" r="{s * 6:.1f}" fill="{BROWN_D}"/>'
    ear = H([(142, 466), (122, 476), (110, 474), (122, 466), (140, 458)])
    o += f'<path d="{closed(ear)}" fill="{SAND}" stroke="{BROWN_D}" stroke-width="{s * 2:.1f}"/>'
    e, n1, m1, m2 = H([(176, 455), (215, 437), (218, 424), (198, 424)])
    o += (f'<ellipse cx="{e[0]:.1f}" cy="{e[1]:.1f}" rx="{s * 6.5:.1f}" ry="{s * 6:.1f}" fill="{NAVY}"/><circle cx="{e[0] + s * 2:.1f}" cy="{e[1] - s * 2:.1f}" r="{s * 2:.1f}" fill="{W}"/>'
          f'<path d="M{e[0] - s * 7:.1f} {e[1] - s * 6:.1f} q{s * 7:.1f} {-s * 5:.1f} {s * 14:.1f} 0" stroke="{BROWN_D}" stroke-width="{s * 2:.1f}" fill="none" stroke-linecap="round"/>'
          f'<ellipse cx="{n1[0]:.1f}" cy="{n1[1]:.1f}" rx="{s * 3.5:.1f}" ry="{s * 2.5:.1f}" fill="{BROWN_D}"/>'
          f'<path d="M{m1[0]:.1f} {m1[1]:.1f} L{m2[0]:.1f} {m2[1]:.1f}" stroke="{BROWN_D}" stroke-width="{s * 2:.1f}" stroke-linecap="round"/>')
    # bảy đốt cổ dọc giữa cổ (từ vai lên đáy sọ)
    if dot_id:
        back = [(30, 330), (52, 360), (74, 395), (96, 428), (118, 455)]
        front = [(78, 276), (100, 318), (122, 362), (142, 398), (156, 420)]
        mid = [((a[0] + b[0]) / 2, (a[1] + b[1]) / 2) for a, b in zip(back, front)]
        if legs == "dang":
            mid = [(x, y - 45 * max(0.0, (x + 166) / 210)) for x, y in mid]
        mid = T(_bend(mid, bend))
        # nội suy 8 điểm đều dọc đường giữa
        L = [0.0]
        for i in range(1, len(mid)):
            L.append(L[-1] + _m.hypot(mid[i][0] - mid[i - 1][0], mid[i][1] - mid[i - 1][1]))
        def at(t):
            tt = t * L[-1]
            for i in range(1, len(mid)):
                if L[i] >= tt:
                    f = (tt - L[i - 1]) / (L[i] - L[i - 1])
                    return (mid[i - 1][0] + f * (mid[i][0] - mid[i - 1][0]), mid[i - 1][1] + f * (mid[i][1] - mid[i - 1][1]))
            return mid[-1]
        beads = ""
        for k in range(7):
            a, b = at(k / 7), at((k + 1) / 7)
            cx, cy = (a[0] + b[0]) / 2, (a[1] + b[1]) / 2
            ln = _m.hypot(b[0] - a[0], b[1] - a[1]) - 4
            ang = _m.degrees(_m.atan2(b[1] - a[1], b[0] - a[0]))
            beads += f'<rect x="{cx - ln / 2:.1f}" y="{cy - s * 8:.1f}" width="{ln:.1f}" height="{s * 16:.1f}" rx="{s * 7:.1f}" fill="{YB}" stroke="{W}" stroke-width="{s * 2.2:.1f}" transform="rotate({ang:.1f} {cx:.1f} {cy:.1f})"/>'
        o += f'<g id="{dot_id}">{beads}</g>'
    return o + "</g>"


def huou_pts(x0, y0, s, bend=0.0, legs="dung"):
    """Toạ độ SVG của vài mốc (dùng để đặt bộ xương, vòng tầm với)."""
    T = lambda pts: [(x0 + s * x, y0 - s * y) for x, y in pts]
    return {"vai": T([(12, 318)])[0], "dau": T(_bend([(170, 450)], bend))[0], "goc": T([PIV])[0]}
