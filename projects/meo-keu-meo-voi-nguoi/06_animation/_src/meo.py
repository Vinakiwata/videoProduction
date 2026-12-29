"""Mèo nhà vẽ phẳng có khối. Thân, đầu, đuôi là đường cong liền (Catmull-Rom), toạ độ gốc ở giữa đáy, y hướng lên.
Dáng: ngoi (ngồi nghiêng, đầu 3/4), keu (ngồi, ngửa đầu, há miệng), nam (nằm khoanh), con (mèo con ngồi, đầu to).
Màu: cam (mướp cam), xam (mướp xám), trang (trắng đốm nâu)."""
import math

ORG, ORG_D, SAND, BROWN, BROWN_D = "#FF7A2F", "#8A5A2B", "#F2D49B", "#8A5A2B", "#6B4A2E"
GR1, GR2, GR3, W, NAVY, PINK = "#B4B4BC", "#8C8C94", "#5E5E66", "#FFFFFF", "#0A2A66", "#E0362B"
EYE, MOUTH = "#7CC36A", "#A8231B"
COAT = {"cam": (ORG, ORG_D, SAND), "xam": (GR1, GR3, W), "trang": (W, GR2, W)}
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def _cr(pts, closed=True):
    n = len(pts)
    d = f"M{pts[0][0]:.1f} {pts[0][1]:.1f}"
    rng = range(n) if closed else range(n - 1)
    for i in rng:
        p0 = pts[(i - 1) % n] if (closed or i > 0) else pts[0]
        p1, p2 = pts[i], pts[(i + 1) % n]
        p3 = pts[(i + 2) % n] if (closed or i + 2 < n) else pts[-1]
        c1 = (p1[0] + (p2[0] - p0[0]) / 6, p1[1] + (p2[1] - p0[1]) / 6)
        c2 = (p2[0] - (p3[0] - p1[0]) / 6, p2[1] - (p3[1] - p1[1]) / 6)
        d += f" C{c1[0]:.1f} {c1[1]:.1f} {c2[0]:.1f} {c2[1]:.1f} {p2[0]:.1f} {p2[1]:.1f}"
    return d + ("Z" if closed else "")


def _T(x0, y0, s, flip):
    return lambda p: (x0 + (-p[0] if flip else p[0]) * s, y0 - p[1] * s)


def _g(gid, body):
    return f'<g id="{gid}">{body}</g>' if gid else body


def head(T, s, coat, mood="tinh", tilt=0, flip=False, cxy=(45, 238)):
    """Đầu tròn hơi dẹt, hai tai tam giác bo, mõm sáng, mắt hạnh nhân, mũi hồng, ria. mood: tinh | keu | nheo | nham."""
    c, cd, cl = COAT[coat]
    hx, hy = cxy
    def R(p):
        a = math.radians(tilt)
        x, y = p[0] - hx, p[1] - hy
        return T((hx + x * math.cos(a) - y * math.sin(a), hy + x * math.sin(a) + y * math.cos(a)))
    P = lambda pts: [R(p) for p in pts]
    o = ""
    dx0, dy0 = hx - 45, hy - 238
    for ear in tuple(tuple((x + dx0, y + dy0) for x, y in e) for e in (((-8, 262), (0, 322), (38, 284)), ((52, 284), (90, 322), (98, 262)))):
        e = P(ear)
        o += f'<path d="M{e[0][0]:.1f} {e[0][1]:.1f} Q{e[1][0]:.1f} {e[1][1]:.1f} {e[1][0]:.1f} {e[1][1]:.1f} L{e[2][0]:.1f} {e[2][1]:.1f}Z" fill="{c}" stroke="{cd}" stroke-width="{3 * s:.1f}"{RC}/>'
        ei = P(((ear[0][0] * 0.6 + ear[1][0] * 0.4 + 4, ear[0][1] * 0.6 + ear[1][1] * 0.4), ear[1], (ear[2][0] * 0.6 + ear[1][0] * 0.4 - 4, ear[2][1] * 0.6 + ear[1][1] * 0.4)))
        o += f'<path d="M{ei[0][0]:.1f} {ei[0][1]:.1f} L{ei[1][0]:.1f} {ei[1][1] + 8 * s:.1f} L{ei[2][0]:.1f} {ei[2][1]:.1f}Z" fill="{PINK}" fill-opacity="0.45"/>'
    hp = P([(hx + 62 * math.cos(t), hy + 52 * math.sin(t) - (6 if math.sin(t) < 0 else 0)) for t in [k * math.pi / 8 for k in range(16)]])
    o += f'<path d="{_cr(hp)}" fill="{c}" stroke="{cd}" stroke-width="{3 * s:.1f}"/>'
    if coat != "trang":   # vằn trán
        for dx in (-14, 0, 14):
            a, b = R((hx + dx, hy + 50)), R((hx + dx * 0.8, hy + 30))
            o += f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{cd}" stroke-width="{6 * s:.1f}"{RC}/>'
    else:
        e = R((hx + 30, hy + 22)); o += f'<ellipse cx="{e[0]:.1f}" cy="{e[1]:.1f}" rx="{24 * s:.1f}" ry="{20 * s:.1f}" fill="{BROWN}" fill-opacity="0.8"/>'
    m = R((hx, hy - 22))
    o += f'<ellipse cx="{m[0]:.1f}" cy="{m[1]:.1f}" rx="{30 * s:.1f}" ry="{20 * s:.1f}" fill="{cl}" fill-opacity="0.95"/>'
    for ex in (-24, 24):
        e = R((hx + ex, hy + 4))
        if mood in ("nheo", "nham"):
            k = 0.5 if mood == "nheo" else 0.0
            o += (f'<path d="M{e[0] - 13 * s:.1f} {e[1]:.1f} Q{e[0]:.1f} {e[1] + (8 - 10 * k) * s:.1f} {e[0] + 13 * s:.1f} {e[1]:.1f}" stroke="{NAVY}" stroke-width="{4.5 * s:.1f}" fill="none"{RC}/>')
            if mood == "nheo":
                o += f'<path d="M{e[0] - 11 * s:.1f} {e[1] - 1 * s:.1f} Q{e[0]:.1f} {e[1] - 6 * s:.1f} {e[0] + 11 * s:.1f} {e[1] - 1 * s:.1f}" stroke="{NAVY}" stroke-width="{3 * s:.1f}" fill="none"{RC}/>'
        else:
            o += (f'<ellipse cx="{e[0]:.1f}" cy="{e[1]:.1f}" rx="{12 * s:.1f}" ry="{14 * s:.1f}" fill="{EYE}" stroke="{NAVY}" stroke-width="{2.5 * s:.1f}"/>'
                  f'<ellipse cx="{e[0] + (-2 if flip else 2) * s:.1f}" cy="{e[1]:.1f}" rx="{4.5 * s:.1f}" ry="{11 * s:.1f}" fill="{NAVY}"/>'
                  f'<circle cx="{e[0] + (-4 if flip else 4) * s:.1f}" cy="{e[1] - 5 * s:.1f}" r="{3 * s:.1f}" fill="{W}"/>')
    n = R((hx, hy - 12))
    o += f'<path d="M{n[0] - 7 * s:.1f} {n[1] - 3 * s:.1f} L{n[0] + 7 * s:.1f} {n[1] - 3 * s:.1f} L{n[0]:.1f} {n[1] + 5 * s:.1f}Z" fill="{PINK}" fill-opacity="0.7" stroke="{BROWN_D}" stroke-width="{1.5 * s:.1f}"{RC}/>'
    if mood == "keu":
        mo = R((hx, hy - 30))
        o += (f'<ellipse cx="{mo[0]:.1f}" cy="{mo[1]:.1f}" rx="{13 * s:.1f}" ry="{14 * s:.1f}" fill="{MOUTH}"/>'
              f'<ellipse cx="{mo[0]:.1f}" cy="{mo[1] + 7 * s:.1f}" rx="{8 * s:.1f}" ry="{5 * s:.1f}" fill="{PINK}" fill-opacity="0.8"/>')
    else:
        a = R((hx, hy - 17))
        o += f'<path d="M{a[0] - 10 * s:.1f} {a[1] + 6 * s:.1f} Q{a[0] - 5 * s:.1f} {a[1] + 11 * s:.1f} {a[0]:.1f} {a[1] + 4 * s:.1f} Q{a[0] + 5 * s:.1f} {a[1] + 11 * s:.1f} {a[0] + 10 * s:.1f} {a[1] + 6 * s:.1f}" stroke="{BROWN_D}" stroke-width="{2.5 * s:.1f}" fill="none"{RC}/>'
    for sgn in (-1, 1):
        for k, dy in enumerate((-4, -12)):
            a, b = R((hx + sgn * 26, hy - 16 + dy * 0.3)), R((hx + sgn * 78, hy - 10 + dy))
            o += f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{W if coat != "trang" else GR2}" stroke-width="{2 * s:.1f}" stroke-opacity="0.9"{RC}/>'
    return o


def meo(x0, y0, s=1.0, pose="ngoi", coat="cam", flip=False, mood=None, tail_id=None, head_id=None, tilt=None, shadow=True, tail="cuon", hiss=False):
    """Mèo ngồi nghiêng (mặt về phải; flip=True quay trái). Đuôi ở lớp tail_id (xoay quanh gốc đuôi), đầu ở lớp head_id."""
    c, cd, cl = COAT[coat]
    T = _T(x0, y0, s, flip)
    if pose == "con":
        return meo(x0, y0, s * 0.62, "ngoi", coat, flip, mood or "tinh", tail_id, head_id, tilt, shadow)
    if pose == "nam":
        return meo_nam(x0, y0, s, coat, flip, mood or "nham", tail_id, head_id)
    mood = mood or ("keu" if pose == "keu" else "tinh")
    tilt = tilt if tilt is not None else (14 if pose == "keu" else 0)
    o = ""
    if shadow:
        o += f'<ellipse cx="{x0 + (-20 if flip else 20) * s:.1f}" cy="{y0 + 2 * s:.1f}" rx="{120 * s:.1f}" ry="{14 * s:.1f}" fill="{NAVY}" fill-opacity="0.22"/>'
    tail_pts = [(-92, 34), (-150, 26), (-162, -4), (-110, -6), (-40, -2), (20, 4), (64, 12)] if tail == "cuon" else [(-96, 40), (-124, 110), (-126, 200), (-112, 262), (-96, 276)]
    tp = [T(p) for p in tail_pts]
    tail = (f'<path d="{_cr(tp, False)}" stroke="{cd}" stroke-width="{26 * s:.1f}" fill="none"{RC}/>'
            f'<path d="{_cr(tp, False)}" stroke="{c}" stroke-width="{20 * s:.1f}" fill="none"{RC}/>')
    if coat != "trang":
        for k in range(1, len(tp), 2):
            p = tp[k]; tail += f'<circle cx="{p[0]:.1f}" cy="{p[1]:.1f}" r="{8 * s:.1f}" fill="{cd}" fill-opacity="0.7"/>'
    o += _g(tail_id, tail)
    body = [(30, 196), (56, 160), (66, 110), (64, 40), (70, 6), (56, -1), (34, 2), (24, 30), (6, 26), (-30, 0), (-80, 0),
            (-108, 30), (-112, 80), (-96, 130), (-64, 170), (-24, 196)]
    bp = [T(p) for p in body]
    o += f'<path d="{_cr(bp)}" fill="{c}" stroke="{cd}" stroke-width="{3.5 * s:.1f}"/>'
    ch = [T(p) for p in ((40, 186), (58, 150), (60, 100), (44, 70), (26, 110), (24, 160))]
    o += f'<path d="{_cr(ch)}" fill="{cl}" fill-opacity="0.9"/>'
    if coat != "trang":
        for a, b in (((-60, 168), (-40, 130)), ((-86, 132), (-56, 112)), ((-104, 86), (-70, 76))):
            A, B = T(a), T(b)
            o += f'<path d="M{A[0]:.1f} {A[1]:.1f} Q{(A[0] + B[0]) / 2:.1f} {(A[1] + B[1]) / 2 - 6 * s:.1f} {B[0]:.1f} {B[1]:.1f}" stroke="{cd}" stroke-width="{8 * s:.1f}" fill="none"{RC}/>'
    else:
        e = T((-60, 110)); o += f'<ellipse cx="{e[0]:.1f}" cy="{e[1]:.1f}" rx="{30 * s:.1f}" ry="{24 * s:.1f}" fill="{BROWN}" fill-opacity="0.8"/>'
    hl = T((-70, 40)); o += f'<path d="M{hl[0]:.1f} {hl[1]:.1f} q{(14 if flip else -14) * s:.1f} {-30 * s:.1f} {(-4 if flip else 4) * s:.1f} {-58 * s:.1f}" stroke="{cd}" stroke-width="{3 * s:.1f}" fill="none"{RC}/>'
    l1, l2 = T((40, 96)), T((44, 6))
    o += f'<path d="M{l1[0]:.1f} {l1[1]:.1f} L{l2[0]:.1f} {l2[1]:.1f}" stroke="{cd}" stroke-width="{3 * s:.1f}" stroke-opacity="0.8"{RC}/>'
    for px in (34, 60):
        p = T((px, 3)); o += f'<ellipse cx="{p[0]:.1f}" cy="{p[1] - 4 * s:.1f}" rx="{13 * s:.1f}" ry="{8 * s:.1f}" fill="{cl}" stroke="{cd}" stroke-width="{2.5 * s:.1f}"/>'
    if hiss:   # lông dựng dọc sống lưng
        for k in range(9):
            a = T((-104 + k * 14, 150 + k * 6)); b = T((-110 + k * 14, 176 + k * 6))
            o += f'<path d="M{a[0]:.1f} {a[1]:.1f} L{b[0]:.1f} {b[1]:.1f}" stroke="{cd}" stroke-width="{5 * s:.1f}"{RC}/>'
    o += _g(head_id, head(T, s, coat, mood, tilt, flip))
    return o


def meo_nam(x0, y0, s=1.0, coat="cam", flip=False, mood="nham", tail_id=None, head_id=None, lift=0):
    """Mèo nằm khoanh (dáng ổ bánh mì), đầu ở phía phải; lift>0 nhổm đầu lên."""
    c, cd, cl = COAT[coat]
    T = _T(x0, y0, s, flip)
    o = f'<ellipse cx="{x0:.1f}" cy="{y0 + 2 * s:.1f}" rx="{150 * s:.1f}" ry="{14 * s:.1f}" fill="{NAVY}" fill-opacity="0.22"/>'
    tp = [T(p) for p in ((-120, 30), (-160, 20), (-150, -2), (-60, -2), (40, 2))]
    o += _g(tail_id, f'<path d="{_cr(tp, False)}" stroke="{cd}" stroke-width="{24 * s:.1f}" fill="none"{RC}/><path d="{_cr(tp, False)}" stroke="{c}" stroke-width="{18 * s:.1f}" fill="none"{RC}/>')
    body = [(70, 100), (20, 112), (-50, 108), (-110, 90), (-140, 50), (-130, 10), (-80, 0), (20, 0), (90, 4), (110, 30), (100, 70)]
    o += f'<path d="{_cr([T(p) for p in body])}" fill="{c}" stroke="{cd}" stroke-width="{3.5 * s:.1f}"/>'
    if coat != "trang":
        for a, b in (((-30, 110), (-20, 70)), ((-70, 102), (-56, 64)), ((-108, 84), (-90, 50))):
            A, B = T(a), T(b); o += f'<path d="M{A[0]:.1f} {A[1]:.1f} L{B[0]:.1f} {B[1]:.1f}" stroke="{cd}" stroke-width="{8 * s:.1f}"{RC}/>'
    for px in (70, 100):
        p = T((px, 3)); o += f'<ellipse cx="{p[0]:.1f}" cy="{p[1] - 5 * s:.1f}" rx="{15 * s:.1f}" ry="{8 * s:.1f}" fill="{cl}" stroke="{cd}" stroke-width="{2.5 * s:.1f}"/>'
    o += _g(head_id, head(T, s, coat, mood, 0, flip, cxy=(95, 92 + lift)))
    return o
