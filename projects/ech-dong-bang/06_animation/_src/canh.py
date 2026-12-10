"""Cảnh (asset kind=scene) cho "Có loài ếch đóng băng cả mùa đông rồi sống lại". Khung 540×960. Ếch gỗ theo bản chủ dự án duyệt (ech.py)."""
import sys
sys.dont_write_bytecode = True
W, Y, NAVY = "#FFFFFF", "#FFC907", "#0B3D91"
SKY, SKY_D, WALL_B, SAND, SAND_D = "#8AA6CF", "#4A98D6", "#5B7DB1", "#F2D49B", "#E3BC78"
WOOD, WOOD_D, ORANGE, LEAF_L, LEAF = "#8A5A2B", "#6B4A2E", "#FF7A2F", "#7CC36A", "#5AA84C"
GREY_L, GREY, GREY_D, BLUE, BLUE_D = "#B4B4BC", "#8C8C94", "#5E5E66", "#1F7FC4", "#145A9E"
SKIN, HAIR = SAND, WOOD_D
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


DEEP = "#0A2A66"   # mắt, tóc đậm
OUT = f' stroke="{DEEP}" stroke-opacity="0.3" stroke-width="2.5"'   # viền mảnh cho da


def face(cx, cy, r, mood="smile"):
    """Mặt kiểu hoạt hình thiếu nhi: mắt to có đốm sáng, lông mày, mũi nhỏ, má hồng, miệng cười."""
    ex, ey = r * 0.36, cy + r * 0.12
    out = []
    for sx in (-1, 1):
        x = cx + sx * ex
        out.append(f'<ellipse cx="{x + sx * r * 0.22:.1f}" cy="{cy + r * 0.42:.1f}" rx="{r * 0.16:.1f}" ry="{r * 0.09:.1f}" fill="{ORANGE}" fill-opacity="0.35"/>')
        if mood == "sleep":
            out.append(f'<path d="M{x - r * 0.13:.1f} {ey:.1f} Q{x:.1f} {ey + r * 0.12:.1f} {x + r * 0.13:.1f} {ey:.1f}" stroke="{DEEP}" stroke-width="{r * 0.06:.1f}" fill="none" stroke-linecap="round"/>')
        else:
            out.append(f'<ellipse cx="{x:.1f}" cy="{ey:.1f}" rx="{r * 0.12:.1f}" ry="{r * 0.16:.1f}" fill="{DEEP}"/>'
                       f'<circle cx="{x + r * 0.045:.1f}" cy="{ey - r * 0.06:.1f}" r="{r * 0.05:.1f}" fill="{W}"/>'
                       f'<circle cx="{x - r * 0.04:.1f}" cy="{ey + r * 0.07:.1f}" r="{r * 0.022:.1f}" fill="{W}"/>')
            out.append(f'<path d="M{x - r * 0.13:.1f} {cy - r * 0.16:.1f} Q{x:.1f} {cy - r * 0.25:.1f} {x + r * 0.13:.1f} {cy - r * 0.16:.1f}" stroke="{WOOD_D}" stroke-width="{r * 0.05:.1f}" fill="none" stroke-linecap="round"/>')
    out.append(f'<path d="M{cx - r * 0.05:.1f} {cy + r * 0.32:.1f} Q{cx:.1f} {cy + r * 0.37:.1f} {cx + r * 0.05:.1f} {cy + r * 0.32:.1f}" stroke="{SAND_D}" stroke-width="{r * 0.05:.1f}" fill="none" stroke-linecap="round"/>')
    if mood == "open":
        out.append(f'<path d="M{cx - r * 0.17:.1f} {cy + r * 0.47:.1f} Q{cx:.1f} {cy + r * 0.5:.1f} {cx + r * 0.17:.1f} {cy + r * 0.47:.1f} Q{cx + r * 0.12:.1f} {cy + r * 0.72:.1f} {cx:.1f} {cy + r * 0.72:.1f} Q{cx - r * 0.12:.1f} {cy + r * 0.72:.1f} {cx - r * 0.17:.1f} {cy + r * 0.47:.1f}Z" fill="{WOOD_D}"/>'
                   f'<ellipse cx="{cx:.1f}" cy="{cy + r * 0.65:.1f}" rx="{r * 0.08:.1f}" ry="{r * 0.05:.1f}" fill="{ORANGE}"/>')
    elif mood == "sleep":
        out.append(f'<ellipse cx="{cx:.1f}" cy="{cy + r * 0.55:.1f}" rx="{r * 0.06:.1f}" ry="{r * 0.05:.1f}" fill="{WOOD_D}"/>')
    else:
        out.append(f'<path d="M{cx - r * 0.18:.1f} {cy + r * 0.5:.1f} Q{cx:.1f} {cy + r * 0.68:.1f} {cx + r * 0.18:.1f} {cy + r * 0.5:.1f}" stroke="{WOOD_D}" stroke-width="{r * 0.07:.1f}" fill="none" stroke-linecap="round"/>')
    return "".join(out)


def hair_back(cx, cy, r, style, hair):
    if style == "mom":     # tóc dài xoã qua vai
        return (f'<path d="M{cx - r * 1.08:.1f} {cy:.1f} Q{cx - r * 1.25:.1f} {cy + r * 1.5:.1f} {cx - r * 1.2:.1f} {cy + r * 2.1:.1f} '
                f'Q{cx:.1f} {cy + r * 2.35:.1f} {cx + r * 1.2:.1f} {cy + r * 2.1:.1f} Q{cx + r * 1.25:.1f} {cy + r * 1.5:.1f} {cx + r * 1.08:.1f} {cy:.1f}Z" fill="{hair}"/>')
    if style == "girl":    # tóc ngắn bob + hai búi
        return (f'<path d="M{cx - r * 1.12:.1f} {cy - r * 0.1:.1f} Q{cx - r * 1.2:.1f} {cy + r * 0.8:.1f} {cx - r * 0.8:.1f} {cy + r * 0.85:.1f} L{cx + r * 0.8:.1f} {cy + r * 0.85:.1f} '
                f'Q{cx + r * 1.2:.1f} {cy + r * 0.8:.1f} {cx + r * 1.12:.1f} {cy - r * 0.1:.1f}Z" fill="{hair}"/>'
                + "".join(f'<circle cx="{cx + sx * r * 1.18:.1f}" cy="{cy - r * 0.55:.1f}" r="{r * 0.34:.1f}" fill="{hair}"/>'
                          f'<circle cx="{cx + sx * r * 0.98:.1f}" cy="{cy - r * 0.42:.1f}" r="{r * 0.11:.1f}" fill="{Y}"/>' for sx in (-1, 1)))
    return ""


def hair_front(cx, cy, r, style, hair):
    if style == "boy":
        return (f'<path d="M{cx - r * 1.03:.1f} {cy + r * 0.1:.1f} C{cx - r * 1.1:.1f} {cy - r * 1.42:.1f} {cx + r * 1.1:.1f} {cy - r * 1.42:.1f} {cx + r * 1.03:.1f} {cy + r * 0.1:.1f} '
                f'Q{cx + r * 0.95:.1f} {cy - r * 0.3:.1f} {cx + r * 0.6:.1f} {cy - r * 0.38:.1f} Q{cx + r * 0.42:.1f} {cy - r * 0.22:.1f} {cx + r * 0.25:.1f} {cy - r * 0.42:.1f} '
                f'Q{cx:.1f} {cy - r * 0.2:.1f} {cx - r * 0.2:.1f} {cy - r * 0.45:.1f} Q{cx - r * 0.45:.1f} {cy - r * 0.25:.1f} {cx - r * 0.65:.1f} {cy - r * 0.4:.1f} '
                f'Q{cx - r * 0.95:.1f} {cy - r * 0.3:.1f} {cx - r * 1.03:.1f} {cy + r * 0.1:.1f}Z" fill="{hair}"/>'
                f'<path d="M{cx + r * 0.05:.1f} {cy - r * 1.0:.1f} Q{cx + r * 0.2:.1f} {cy - r * 1.35:.1f} {cx + r * 0.45:.1f} {cy - r * 1.25:.1f}" stroke="{hair}" stroke-width="{r * 0.12:.1f}" fill="none" stroke-linecap="round"/>')
    if style == "girl":
        return (f'<path d="M{cx - r * 1.04:.1f} {cy + r * 0.05:.1f} C{cx - r * 1.1:.1f} {cy - r * 1.42:.1f} {cx + r * 1.1:.1f} {cy - r * 1.42:.1f} {cx + r * 1.04:.1f} {cy + r * 0.05:.1f} '
                f'Q{cx + r * 0.9:.1f} {cy - r * 0.3:.1f} {cx + r * 0.7:.1f} {cy - r * 0.32:.1f} '
                + "".join(f'Q{cx + (k - 0.5) * r * 0.28:.1f} {cy - r * 0.18:.1f} {cx + (k - 1) * r * 0.28:.1f} {cy - r * 0.32:.1f} ' for k in range(3, -3, -1))
                + f'Q{cx - r * 0.9:.1f} {cy - r * 0.3:.1f} {cx - r * 1.04:.1f} {cy + r * 0.05:.1f}Z" fill="{hair}"/>')
    if style == "mom":     # rẽ ngôi lệch, mái vuốt sang một bên
        return (f'<path d="M{cx - r * 1.06:.1f} {cy + r * 0.45:.1f} C{cx - r * 1.25:.1f} {cy - r * 1.5:.1f} {cx + r * 1.2:.1f} {cy - r * 1.55:.1f} {cx + r * 1.06:.1f} {cy + r * 0.3:.1f} '
                f'Q{cx + r * 0.85:.1f} {cy - r * 0.45:.1f} {cx + r * 0.1:.1f} {cy - r * 0.6:.1f} Q{cx - r * 0.55:.1f} {cy - r * 0.3:.1f} {cx - r * 0.82:.1f} {cy + r * 0.45:.1f}Z" fill="{hair}"/>')
    if style == "baby":    # vài sợi tóc tơ + lọn xoăn
        return (f'<path d="M{cx - r * 0.75:.1f} {cy - r * 0.55:.1f} A{r * 1.0:.1f} {r * 1.0:.1f} 0 0 1 {cx + r * 0.75:.1f} {cy - r * 0.55:.1f} Q{cx:.1f} {cy - r * 0.7:.1f} {cx - r * 0.75:.1f} {cy - r * 0.55:.1f}Z" fill="{hair}" fill-opacity="0.85"/>'
                f'<path d="M{cx - r * 0.05:.1f} {cy - r * 0.95:.1f} Q{cx + r * 0.1:.1f} {cy - r * 1.35:.1f} {cx + r * 0.35:.1f} {cy - r * 1.2:.1f} Q{cx + r * 0.5:.1f} {cy - r * 1.05:.1f} {cx + r * 0.3:.1f} {cy - r * 0.98:.1f}" stroke="{hair}" stroke-width="{r * 0.1:.1f}" fill="none" stroke-linecap="round"/>')
    return ""


def head(cx, cy, r, hair=HAIR, style="boy", mood="smile", back=True):
    ears = "".join(f'<circle cx="{cx + sx * r * 0.97:.1f}" cy="{cy + r * 0.15:.1f}" r="{r * 0.2:.1f}" fill="{SKIN}"{OUT}/>'
                   f'<circle cx="{cx + sx * r * 0.99:.1f}" cy="{cy + r * 0.15:.1f}" r="{r * 0.1:.1f}" fill="{SAND_D}"/>' for sx in (-1, 1))
    return ((hair_back(cx, cy, r, style, hair) if back else "") + ears + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}"{OUT}/>'
            + hair_front(cx, cy, r, style, hair) + face(cx, cy, r, mood))


def figure(cx, top, s, shirt, pants=BLUE_D, hair=HAIR, style="boy", pose="sofa", arm="lap", adult=False, shoes=W, mood="smile"):
    """Người ngồi nhìn thẳng, vẽ ở toạ độ riêng rồi đặt bằng translate/scale.
    pose: sofa (chân buông) | floor (ngồi xếp bằng). arm (tay phải): lap | wave | reach | phone; ear = cả hai tay bịt tai (vẽ tay sau đầu).
    Trả về (thân + tay trái, tay phải, đầu)."""
    hr, tl, sw = (28, 100, 38) if adult else (34, 72, 32)
    y0 = 2 * hr + 6                       # vai
    yw = y0 + tl                          # hông
    aw = sw * 0.5                          # độ dày tay
    T = f'translate({cx} {top}) scale({s})'
    neck = f'<rect x="{-hr * 0.28:.1f}" y="{2 * hr - 10:.1f}" width="{hr * 0.56:.1f}" height="18" rx="6" fill="{SAND_D}"/>'
    torso = (f'<path d="M{-sw} {y0 + 16} Q{-sw} {y0} {-sw + 16} {y0} L{sw - 16} {y0} Q{sw} {y0} {sw} {y0 + 16} '
             f'L{sw + 4} {yw - 6} Q{sw + 4} {yw + 4} {sw - 6} {yw + 4} L{-sw + 6} {yw + 4} Q{-sw - 4} {yw + 4} {-sw - 4} {yw - 6}Z" fill="{shirt}"/>'
             f'<path d="M{-hr * 0.42:.1f} {y0} Q0 {y0 + hr * 0.5:.1f} {hr * 0.42:.1f} {y0}Z" fill="{SAND_D}"/>')
    if pose == "sofa":
        ll = 78 if adult else 46
        legs = (f'<rect x="{-sw - 2}" y="{yw - 10}" width="{2 * sw + 4}" height="34" rx="14" fill="{pants}"/>'
                + "".join(f'<rect x="{sx * sw * 0.5 - sw * 0.24:.1f}" y="{yw + 10}" width="{sw * 0.48:.1f}" height="{ll}" rx="{sw * 0.2:.1f}" fill="{pants}"/>'
                          f'<ellipse cx="{sx * sw * 0.5 + sx * 3:.1f}" cy="{yw + 12 + ll:.1f}" rx="{sw * 0.36:.1f}" ry="{sw * 0.2:.1f}" fill="{shoes}"/>' for sx in (-1, 1)))
        lap_y = yw + 6
    else:   # xếp bằng
        legs = (f'<ellipse cx="0" cy="{yw + 14}" rx="{sw * 1.7:.1f}" ry="26" fill="{pants}"/>'
                + "".join(f'<ellipse cx="{sx * sw * 0.55:.1f}" cy="{yw + 30}" rx="{sw * 0.34:.1f}" ry="{sw * 0.2:.1f}" fill="{shoes}"/>' for sx in (-1, 1)))
        lap_y = yw + 2

    def arm_path(sx, kind):
        x0, y_0 = sx * (sw - aw * 0.45), y0 + aw * 0.6
        if kind == "wave":
            pts = [(x0, y_0), (sx * (sw + 24), y0 - 6), (sx * (sw + 30), y0 - 52)]
        elif kind == "phone":
            pts = [(x0, y_0), (sx * (sw + 30), y0 + 40), (sx * (sw + 40), y0 - 4)]
        elif kind == "ear":
            pts = [(x0, y_0), (sx * (sw + 30), y0 + 14), (sx * hr * 1.02, hr * 1.12)]
        elif kind == "reach":
            pts = [(x0, y_0), (sx * (sw + 26), y0 + tl * 0.45), (sx * (sw + 64), y0 + tl * 0.5)]
        else:
            pts = [(x0, y_0), (sx * (sw + 4), y0 + tl * 0.55), (sx * sw * 0.42, lap_y)]
        (a, b), (c, d), (e, f) = pts
        hand = f'<circle cx="{e:.1f}" cy="{f:.1f}" r="{aw * 0.62:.1f}" fill="{SKIN}"{OUT}/>'
        if kind == "phone":   # điện thoại màn hình sáng có sóng âm
            ph = (f'<rect x="{e - 19:.1f}" y="{f - 66:.1f}" width="38" height="68" rx="7" fill="{DEEP}"/>'
                  f'<rect x="{e - 15:.1f}" y="{f - 60:.1f}" width="30" height="54" rx="3" fill="{BLUE}"/>'
                  + "".join(f'<rect x="{e - 11 + k * 5:.1f}" y="{f - 33 - hh / 2:.1f}" width="3" height="{hh}" rx="1.5" fill="{W}"/>' for k, hh in enumerate((6, 14, 22, 12, 18))))
            hand = ph + hand
        if kind == "wave":   # bàn tay xoè: 3 ngón
            fingers = [f'M{e:.1f} {f - 4:.1f} L{e + dx:.1f} {f - 22:.1f}' for dx in (-11, -4, 4, 11)]
            hand = (f'<path d="{" ".join(fingers)}" stroke="{DEEP}" stroke-opacity="0.3" stroke-width="{aw * 0.3 + 5:.1f}" stroke-linecap="round"/>'
                    f'<circle cx="{e:.1f}" cy="{f - 4:.1f}" r="{aw * 0.75:.1f}" fill="{SKIN}"{OUT}/>'
                    f'<path d="{" ".join(fingers)}" stroke="{SKIN}" stroke-width="{aw * 0.3:.1f}" stroke-linecap="round"/>')
        return (f'<path d="M{a:.1f} {b:.1f} Q{c:.1f} {d:.1f} {e:.1f} {f:.1f}" stroke="{DEEP}" stroke-opacity="0.22" stroke-width="{aw + 5:.1f}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{a:.1f} {b:.1f} Q{c:.1f} {d:.1f} {e:.1f} {f:.1f}" stroke="{shirt}" stroke-width="{aw:.1f}" fill="none" stroke-linecap="round"/>'
                + hand)

    left = "ear" if arm == "ear" else "lap"
    body = f'<g transform="{T}">' + hair_back(0, hr, hr, style, hair) + legs + torso + neck + (arm_path(-1, left) if left == "lap" else "") + "</g>"
    arm_r = f'<g transform="{T}">' + arm_path(1, arm) + (arm_path(-1, left) if left == "ear" else "") + "</g>"
    hd = f'<g transform="{T}">' + head(0, hr, hr, hair, style, mood, back=False) + "</g>"
    return body, arm_r, hd



import random

LEAF_D, MOUNT = "#2F7A3A", "#6F879E"
VB = "0 0 540 960"
KID_X, KID_TOP, KID_S = 230, 400, 1.6          # bạn nhỏ ngồi trên giường
HR = 34                                         # bán kính đầu (toạ độ riêng)


import math

VB = "0 0 540 960"
HR = 34
TILE, TILE_L = "#8AA6CF", "#B4B4BC"


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def tiles(top=0, bottom=960, c=TILE, line="#FFFFFF"):
    out = f'<rect x="0" y="{top}" width="540" height="{bottom - top}" fill="{c}"/>'
    out += "".join(f'<path d="M0 {y} L540 {y}" stroke="{line}" stroke-opacity="0.35" stroke-width="3"/>' for y in range(top + 60, bottom, 60))
    out += "".join(f'<path d="M{x} {top} L{x} {bottom}" stroke="{line}" stroke-opacity="0.35" stroke-width="3"/>' for x in range(60, 540, 60))
    return out


def bubbles_foam(y, seed=3, n=26, rmin=14, rmax=34, x0=60, x1=480):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{y + r.uniform(-18, 18):.0f}" r="{r.uniform(rmin, rmax):.0f}" fill="{W}"/>' for _ in range(n))


def rise_bubbles(seed, n, y0, y1):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(40, 500):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(5, 12):.0f}" fill="none" stroke="{W}" stroke-width="3" stroke-opacity="0.8"/>' for _ in range(n))


def _finger_outline(x0, y0, x1, y1, w, bend):
    """Ngón tay mềm: gốc rộng, thon dần, đầu tròn, hơi cong (bend = độ cong ngang)."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    hw0, hw1 = w * 0.56, w * 0.44
    P = lambda s, o: (x0 + ux * s + nx * (o + bend * math.sin(math.pi * s / L)), y0 + uy * s + ny * (o + bend * math.sin(math.pi * s / L)))
    a0, a1, a2 = P(0, -hw0), P(L * 0.5, -hw0 * 0.95), P(L - hw1, -hw1)
    b0, b1, b2 = P(0, hw0), P(L * 0.5, hw0 * 0.95), P(L - hw1, hw1)
    tip = P(L + hw1 * 0.15, 0)
    f = lambda q: f"{q[0]:.1f} {q[1]:.1f}"
    return (f"M{f(a0)} Q{f(a1)} {f(a2)} Q{f(P(L, -hw1 * 0.9))} {f(tip)} Q{f(P(L, hw1 * 0.9))} {f(b2)} Q{f(b1)} {f(b0)} Z")


def finger(x0, y0, x1, y1, w, wrinkled=False, skin=SKIN, nerve=False, bend=0.0):
    d = _finger_outline(x0, y0, x1, y1, w, bend)
    out = (f'<path d="{d}" fill="{DEEP}" fill-opacity="0.22" transform="translate(3 5)"/>'
           f'<path d="{d}" fill="{skin}" stroke="{WOOD}" stroke-opacity="0.35" stroke-width="2.5" stroke-linejoin="round"/>')
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    # nếp khớp ngón mảnh, mờ
    for s in (0.38, 0.66):
        cx, cy = x0 + ux * L * s + nx * bend * math.sin(math.pi * s), y0 + uy * L * s + ny * bend * math.sin(math.pi * s)
        out += (f'<path d="M{cx - nx * w * 0.22:.1f} {cy - ny * w * 0.22:.1f} Q{cx + ux * 3:.1f} {cy + uy * 3:.1f} {cx + nx * w * 0.22:.1f} {cy + ny * w * 0.22:.1f}" '
                f'stroke="{WOOD}" stroke-opacity="0.3" stroke-width="2" fill="none" stroke-linecap="round"/>')
    if wrinkled:
        for k in range(4):
            s = L - w * 0.15 - k * w * 0.26
            cx, cy = x0 + ux * s + nx * bend * math.sin(math.pi * s / L), y0 + uy * s + ny * bend * math.sin(math.pi * s / L)
            r = w * (0.34 - 0.03 * k)
            out += (f'<path d="M{cx - nx * r:.1f} {cy - ny * r:.1f} C{cx - nx * r * 0.4 + ux * w * 0.14:.1f} {cy - ny * r * 0.4 + uy * w * 0.14:.1f} '
                    f'{cx + nx * r * 0.4 - ux * w * 0.04:.1f} {cy + ny * r * 0.4 - uy * w * 0.04:.1f} {cx + nx * r:.1f} {cy + ny * r:.1f}" '
                    f'stroke="{WOOD}" stroke-opacity="0.7" stroke-width="{w * 0.065:.1f}" fill="none" stroke-linecap="round"/>')
    return out


SKIN_S = "#E3BC78"  # bóng da (scene_colors)


def _taper(x, y, w, L, a, tip=0.88, curl=0.0):
    """Ngón thon: gốc rộng w, đầu hẹp tip·w, đầu tròn; hơi cong (curl) — toạ độ quay quanh gốc (x, y)."""
    hb, ht = w / 2, w * tip / 2
    d = (f"M{-hb:.1f} 0 C{-hb:.1f} {-L * 0.45:.1f} {-ht - 1 + curl:.1f} {-L * 0.7:.1f} {-ht + curl:.1f} {-L + ht:.1f} "
         f"A{ht:.1f} {ht:.1f} 0 0 1 {ht + curl:.1f} {-L + ht:.1f} C{ht + 1 + curl:.1f} {-L * 0.7:.1f} {hb:.1f} {-L * 0.45:.1f} {hb:.1f} 0Z")
    return d, f"translate({x} {y}) rotate({a})"


def hand(cx, cy, s, wrinkled=False, nerve_cut=False, flip=False, rot=0):
    """Bàn tay tự nhiên kiểu hoạt hình: ngón thon có khớp, độ dài khác nhau, xoè nhẹ; gò ngón cái; ngón cái 2 đốt chếch ra."""
    fx = -1 if flip else 1
    # (gốc x, gốc y, bề rộng, dài, góc, cong)
    FG = ((-35, 30, 30, 102, -10, -2), (-11, 20, 31, 122, -3, -1), (14, 20, 30, 116, 4, 1), (37, 32, 26, 90, 11, 2))
    TH = (-40, 104, 34, 94, -46, 5)

    def shapes(col, dy=0):
        palm = (f'<path d="M-50 {28 + dy} C-58 62 -64 92 -60 116 C-56 140 -46 150 -36 156 L36 156 '
                f'C46 146 54 120 54 90 C54 66 52 44 48 {26 + dy} C30 {10 + dy} -30 {10 + dy} -50 {28 + dy}Z" fill="{col}"/>'
                f'<path d="M-38 {146 + dy} C-37 162 -37 172 -37 190 L37 190 C37 172 37 162 36 {146 + dy}Z" fill="{col}"/>')
        out = ""
        for x, y, w, L, a, c in FG + (TH,):
            d, tr = _taper(x, y + dy, w, L, a, curl=c)
            out += f'<path d="{d}" fill="{col}" transform="{tr}"/>'
        return out + palm

    det = ""
    for x, y, w, L, a, c in FG:
        tr = f"translate({x} {y}) rotate({a})"
        for f in (0.42, 0.7):  # nếp khớp rất nhạt
            yy = -L * f
            det += f'<path d="M{-w * 0.22:.1f} {yy:.1f} Q0 {yy + 3:.1f} {w * 0.22:.1f} {yy:.1f}" stroke="{SKIN_S}" stroke-width="2.2" fill="none" stroke-linecap="round" transform="{tr}"/>'
        if wrinkled:
            for k in range(3):
                yy = -L + w * 0.75 + k * 8
                det += f'<path d="M{-w * 0.26:.1f} {yy:.1f} Q0 {yy + 4:.1f} {w * 0.26:.1f} {yy:.1f}" stroke="{SKIN_S}" stroke-width="2.6" fill="none" stroke-linecap="round" transform="{tr}"/>'
    x, y, w, L, a, c = TH
    tr = f"translate({x} {y}) rotate({a})"
    det += f'<path d="M{-w * 0.22:.1f} {-L * 0.5:.1f} Q0 {-L * 0.5 + 3:.1f} {w * 0.22:.1f} {-L * 0.5:.1f}" stroke="{SKIN_S}" stroke-width="2.2" fill="none" stroke-linecap="round" transform="{tr}"/>'
    if wrinkled:
        for k in range(3):
            yy = -L + w * 0.75 + k * 8
            det += f'<path d="M{-w * 0.24:.1f} {yy:.1f} Q0 {yy + 4:.1f} {w * 0.24:.1f} {yy:.1f}" stroke="{SKIN_S}" stroke-width="2.6" fill="none" stroke-linecap="round" transform="{tr}"/>'
    # gò ngón cái + một đường chỉ tay mờ cho có khối
    det += f'<path d="M-30 64 C-34 96 -30 122 -14 140" stroke="{SKIN_S}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'
    nerve = ""
    if nerve_cut:
        nerve = (f'<path d="M4 182 L4 146" stroke="{Y}" stroke-width="8" stroke-dasharray="2 14" fill="none" stroke-linecap="round"/>'
                 f'<path d="M4 126 C2 90 -6 40 -10 -60" stroke="#8C8C94" stroke-width="6" stroke-dasharray="2 14" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>')
    body = f'<g opacity="0.3">{shapes(DEEP, 7)}</g>' + shapes(SKIN) + det + nerve
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s * fx} {s})">{body}</g>'


import random  # noqa: E402

KID_TUB = (250, 330, 2.1)


SKY_T, SKY_M = "#1F7FC4", "#3FA7E0"
GRASS, GRASS_D, TREE_D = "#7CC36A", "#5AA84C", "#2F7A3A"
GROUND = 700


def puff(cx, cy, s, op=1.0, col=W):
    """Mây tích: chân phẳng, ngọn bông tròn; vẽ quanh (cx, cy) là giữa chân mây."""
    cs = ((-120, -10, 52), (-70, -50, 64), (-5, -80, 78), (70, -48, 62), (120, -8, 48), (0, -20, 70))
    body = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' for x, y, r in cs)
    base = f'<rect x="-160" y="-30" width="320" height="40" rx="20" fill="{col}"/>'
    shade = ""
    return f'<g transform="translate({cx} {cy}) scale({s})" opacity="{op}">{body}{base}{shade}</g>'


def elephant(x, y, s, body=GREY, dark=GREY_D, op=1.0, face_r=True):
    """Voi hoạt hình đứng nghiêng, quay phải."""
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">'
            f'<rect x="-30" y="-6" width="14" height="36" rx="6" fill="{dark}"/><rect x="16" y="-6" width="14" height="36" rx="6" fill="{dark}"/>'
            f'<ellipse cx="0" cy="-12" rx="44" ry="30" fill="{body}"/>'
            f'<rect x="-22" y="0" width="14" height="32" rx="6" fill="{body}"/><rect x="24" y="0" width="14" height="32" rx="6" fill="{body}"/>'
            f'<circle cx="42" cy="-26" r="22" fill="{body}"/>'
            f'<path d="M56 -18 C70 -4 66 14 58 22" stroke="{body}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="32" cy="-26" rx="12" ry="17" fill="{dark}" fill-opacity="0.6"/>'
            f'<circle cx="50" cy="-31" r="3" fill="{DEEP}"/>'
            f'<path d="M-44 -16 Q-54 -10 -50 0" stroke="{dark}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def sky_yard():
    sky = (f'<rect width="540" height="960" fill="{SKY_T}"/><rect y="300" width="540" height="420" fill="{SKY_M}"/>'
           f'<rect y="520" width="540" height="200" fill="{SKY_D}" fill-opacity="0.5"/>')
    hill = f'<path d="M0 640 C120 600 240 610 330 630 C420 650 480 620 540 610 L540 720 L0 720Z" fill="{GRASS_D}"/>'
    ground = f'<rect y="{GROUND}" width="540" height="260" fill="{GRASS}"/>'
    tree = (f'<rect x="452" y="560" width="18" height="150" rx="8" fill="{WOOD_D}"/>'
            f'<circle cx="461" cy="540" r="52" fill="{TREE_D}"/><circle cx="430" cy="570" r="34" fill="{GRASS_D}"/><circle cx="492" cy="566" r="32" fill="{GRASS_D}"/>')
    tufts = "".join(f'<path d="M{x} {y} l6 -14 l6 14" stroke="{GRASS_D}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((60, 800), (140, 880), (380, 820), (470, 900), (300, 930)))
    return sky + hill + ground + tree + tufts


WALL, WALL_D = "#8AA6CF", "#5B7DB1"
NIGHT = "#0A2A66"
CH_X = 300          # thước đo trên tường
FOOT = 780          # mặt sàn


def stand_kid(cx, foot, s, mood="smile", spine=False, arms=(-1, 1)):
    """Bạn nhỏ đứng thẳng, tay buông, nhìn thẳng (≈ 5 đầu). Toạ độ riêng: chân ở 0, đỉnh đầu ở -340."""
    r = 34
    legs = "".join(f'<rect x="{sx * 16 - 12}" y="-152" width="24" height="142" rx="11" fill="{BLUE_D}"/>'
                   f'<ellipse cx="{sx * 18}" cy="-6" rx="20" ry="10" fill="{W}"/>' for sx in (-1, 1))
    shorts = f'<rect x="-36" y="-170" width="72" height="50" rx="16" fill="{BLUE_D}"/>'
    torso = f'<path d="M-33 -246 Q-33 -264 -17 -264 L17 -264 Q33 -264 33 -246 L36 -160 Q36 -150 26 -150 L-26 -150 Q-36 -150 -36 -160Z" fill="{ORANGE}"/>'
    collar = f'<path d="M-14 -264 Q0 -250 14 -264Z" fill="{SAND_D}"/>'
    arms = "".join(f'<path d="M{sx * 40} -196 Q{sx * 45} -170 {sx * 44} -146" stroke="{SKIN}" stroke-width="19" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{sx * 33} -252 Q{sx * 44} -230 {sx * 42} -196" stroke="{ORANGE}" stroke-width="21" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{sx * 44} -150 C{sx * 52} -146 {sx * 51} -128 {sx * 45} -124 C{sx * 38} -122 {sx * 36} -134 {sx * 38} -146Z" fill="{SKIN}"/>' for sx in arms)
    neck = f'<rect x="-9" y="-278" width="18" height="18" rx="6" fill="{SAND_D}"/>'
    hd = head(0, -306, r, HAIR, "girl", mood)
    sp = ""
    if spine:
        sp = f'<rect x="-14" y="-262" width="28" height="104" rx="10" fill="{NIGHT}" fill-opacity="0.55"/>'
        for k in range(6):
            y = -258 + k * 17
            sp += f'<rect x="-11" y="{y}" width="22" height="11" rx="4" fill="{W}"/>'
            sp += f'<rect x="-10" y="{y + 11}" width="20" height="5" rx="2.5" fill="{Y}"/>'
    return f'<g transform="translate({cx} {foot}) scale({s})">{legs}{shorts}{torso}{collar}{neck}{arms}{sp}{hd}</g>'


def chart(marks=()):
    ticks = "".join(f'<path d="M{CH_X} {y} L{CH_X + (26 if k % 5 == 0 else 14)} {y}" stroke="{WALL_D}" stroke-width="3" stroke-linecap="round"/>'
                    for k, y in enumerate(range(FOOT, 160, -16)))
    strip = f'<rect x="{CH_X - 6}" y="150" width="44" height="{FOOT - 150}" rx="8" fill="{W}"/>'
    mk = "".join(f'<rect x="{CH_X - 100}" y="{y - 4}" width="160" height="8" rx="4" fill="{c}"/>' for y, c in marks)
    return strip + ticks + mk


def room(night=False):
    wall = f'<rect width="540" height="960" fill="{WALL}"/><rect y="{FOOT}" width="540" height="180" fill="{WOOD}"/><rect y="{FOOT}" width="540" height="14" fill="{WOOD_D}"/>'
    if night:
        win = (f'<rect x="380" y="260" width="130" height="170" rx="12" fill="{NIGHT}" stroke="{W}" stroke-width="10"/>'
               f'<path d="M462 300 A26 26 0 1 1 440 344 A20 20 0 1 0 462 300Z" fill="{W}"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{W}"/>' for x, y in ((404, 300), (420, 390), (480, 400))))
        shade = f'<rect width="540" height="960" fill="{NIGHT}" fill-opacity="0.28"/>'
    else:
        win = (f'<rect x="380" y="260" width="130" height="170" rx="12" fill="{SKY_M}" stroke="{W}" stroke-width="10"/>'
               f'<circle cx="445" cy="320" r="30" fill="{Y}"/><path d="M380 430 L250 {FOOT} L420 {FOOT} L510 430Z" fill="{W}" fill-opacity="0.12"/>')
        shade = ""
    return wall + win, shade


STEEL, STEEL_D, ICE = "#B4B4BC", "#8C8C94", "#3FA7E0"


def spoon(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="34" ry="48" fill="{STEEL}"/><ellipse cx="-8" cy="-10" rx="12" ry="20" fill="{W}" fill-opacity="0.5"/>'
            f'<rect x="-8" y="40" width="16" height="170" rx="8" fill="{STEEL}"/><rect x="-3" y="60" width="4" height="140" rx="2" fill="{W}" fill-opacity="0.5"/></g>')


def sticks(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-14 -40 L-8 220" stroke="{SAND}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M14 -40 L8 220" stroke="{SAND}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M-12 160 L-8 220 M12 160 L8 220" stroke="{SAND_D}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M-13 -30 L-12 10 M13 -30 L12 10" stroke="{ORANGE}" stroke-width="15" stroke-linecap="round"/></g>')


def kitchen_wall():
    return tiles(0, 620) + f'<rect y="560" width="540" height="40" fill="{WALL_D}"/>'


def table_front(items=True):
    top = f'<rect y="600" width="540" height="70" fill="{SAND_D}"/><rect y="670" width="540" height="290" fill="{WOOD}"/><rect y="670" width="540" height="12" fill="{WOOD_D}"/>'
    it = (spoon(170, 622, 0.45, -90) + sticks(380, 628, 0.45, -90)) if items else ""
    return top + it


def ban_an(mood="open"):
    body, arm, hd = figure(270, 300, 1.7, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood=mood)
    return svg(VB, g("room", kitchen_wall()), g("kid", body, arm, hd), g("table", table_front()))


def wood_top():
    planks = "".join(f'<rect x="0" y="{y}" width="540" height="118" fill="{WOOD if k % 2 else "#94643A"}"/><path d="M0 {y} L540 {y}" stroke="{WOOD_D}" stroke-width="4"/>'
                     for k, y in enumerate(range(0, 960, 120)))
    return planks.replace("#94643A", WOOD_D) if False else f'<rect width="540" height="960" fill="{WOOD}"/>' + "".join(f'<path d="M0 {y} L540 {y}" stroke="{WOOD_D}" stroke-width="4" stroke-opacity="0.6"/>' for y in range(120, 960, 120))


def cham_tay(mode="lanh"):
    items = spoon(150, 400, 1.0, 0) + sticks(392, 370, 1.0, 0)
    hands = hand(150, 690, 1.0) + hand(392, 690, 1.0, flip=True)
    sleeves = "".join(f'<rect x="{x - 52}" y="862" width="104" height="120" rx="30" fill="{ORANGE}"/>' for x in (150, 392))
    fx = ""
    if mode == "lanh":
        fx = "".join(f'<path d="M{x} {y} q14 -12 28 0" stroke="{ICE}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((70, 370), (205, 360), (60, 490), (215, 480), (100, 300)))
    if mode == "am":
        fx = "".join(f'<path d="M{x} 560 L{x} 520" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/><path d="M{x - 12} 532 L{x} 516 L{x + 12} 532" stroke="{ORANGE}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (138, 380))
    return svg(VB, g("table", wood_top(), items), g("fx", fx), g("hands", hands, sleeves))


def therm(x, y):
    return (f'<rect x="{x - 14}" y="{y}" width="28" height="220" rx="14" fill="{W}"/><circle cx="{x}" cy="{y + 230}" r="26" fill="{ORANGE}"/>'
            f'<rect x="{x - 6}" y="{y + 110}" width="12" height="120" rx="6" fill="{ORANGE}"/>'
            + "".join(f'<path d="M{x + 14} {y + 20 + k * 20} L{x + 26} {y + 20 + k * 20}" stroke="{WALL_D}" stroke-width="3"/>' for k in range(10)))


def nhiet_ke():
    items = spoon(150, 360, 1.0, 0) + sticks(392, 330, 1.0, 0) + therm(250, 380) + therm(480, 380)
    line = f'<path d="M210 490 L520 490" stroke="{W}" stroke-width="5" stroke-dasharray="12 10"/>'
    return svg(VB, g("table", wood_top(), items), g("fx", line), g("hands", ""))


def nang_nong():
    sky = f'<rect width="540" height="960" fill="{SKY_M}"/><circle cx="420" cy="180" r="70" fill="{Y}"/>'
    rays = "".join(f'<path d="M{420 + 90 * math.cos(math.radians(a)):.0f} {180 + 90 * math.sin(math.radians(a)):.0f} L{420 + 120 * math.cos(math.radians(a)):.0f} {180 + 120 * math.sin(math.radians(a)):.0f}" stroke="{Y}" stroke-width="10" stroke-linecap="round"/>' for a in range(0, 360, 30))
    ground = f'<rect y="700" width="540" height="260" fill="{GRASS}"/>'
    tbl = (f'<rect x="40" y="560" width="460" height="40" rx="10" fill="{WOOD}"/><rect x="70" y="600" width="24" height="200" fill="{WOOD_D}"/><rect x="446" y="600" width="24" height="200" fill="{WOOD_D}"/>')
    it = spoon(180, 540, 0.5, -90) + sticks(370, 546, 0.5, -90)
    heat = "".join(f'<path d="M{x} 500 C{x - 12} 470 {x + 12} 450 {x} 420 C{x - 12} 390 {x + 12} 370 {x} 340" stroke="{ORANGE}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (130, 180, 230))
    return svg(VB, g("sky", sky, rays, ground), g("table", tbl, it), g("heat", heat))


SOFA, SOFA_D, RUG = "#1F7FC4", "#145A9E", "#E3BC78"


def feather(x0, y0, x1, y1, w=26):
    """Lông vũ trắng từ gốc (x0,y0) tới ngọn (x1,y1)."""
    L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return (f'<g transform="translate({x0} {y0}) rotate({a:.1f})">'
            f'<path d="M0 0 C{L * 0.3:.0f} {-w:.0f} {L * 0.8:.0f} {-w * 0.8:.0f} {L:.0f} 0 C{L * 0.8:.0f} {w * 0.8:.0f} {L * 0.3:.0f} {w:.0f} 0 0Z" fill="{W}"/>'
            f'<path d="M-14 0 L{L * 0.95:.0f} 0" stroke="{GREY}" stroke-width="3" stroke-linecap="round"/></g>')


def living():
    wall = f'<rect width="540" height="960" fill="{WALL}"/><rect y="760" width="540" height="200" fill="{WOOD}"/><rect y="760" width="540" height="12" fill="{WOOD_D}"/>'
    frame = f'<rect x="70" y="200" width="130" height="100" rx="8" fill="{W}"/><path d="M84 286 L120 240 L150 270 L170 250 L188 286Z" fill="{GRASS_D}"/><circle cx="170" cy="225" r="12" fill="{Y}"/>'
    plant = f'<rect x="440" y="640" width="60" height="70" rx="12" fill="{ORANGE}"/><circle cx="470" cy="610" r="40" fill="{GRASS_D}"/><circle cx="450" cy="580" r="28" fill="{GRASS}"/>'
    sofa_back = f'<rect x="20" y="430" width="500" height="200" rx="40" fill="{SOFA_D}"/>'
    sofa_front = (f'<rect x="10" y="590" width="520" height="110" rx="34" fill="{SOFA}"/><rect x="0" y="520" width="70" height="190" rx="30" fill="{SOFA}"/>'
                  f'<rect x="470" y="520" width="70" height="190" rx="30" fill="{SOFA}"/><rect x="40" y="700" width="30" height="60" fill="{WOOD_D}"/><rect x="470" y="700" width="30" height="60" fill="{WOOD_D}"/>')
    return wall + frame + plant + sofa_back, sofa_front


def sofa(mode="tu"):
    back, front = living()
    s = 1.5
    if mode == "tu":
        kx, top = 250, 330
        body, arm, hd = figure(kx, top, s, ORANGE, BLUE_D, HAIR, "girl", "sofa", "reach", mood="smile")
        hx, hy = kx + 96 * s, top + 110 * s
        fe = feather(hx, hy, kx + 14, top + 66 * s, 22)
        kids = body + hd + arm + fe
        extra = ""
    else:
        kx, top = 170, 330
        body, arm, hd = figure(kx, top, s, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood="open")
        fx_, ftop = 390, 320
        body2, arm2, hd2 = figure(fx_, ftop, s, LEAF, BLUE_D, WOOD_D, "boy", "sofa", "reach", mood="smile")
        # bạn ngồi bên phải, tay vươn sang trái
        body2 = f'<g transform="translate({2 * fx_} 0) scale(-1 1)">{body2}{arm2}</g>'
        hx, hy = fx_ - 96 * s, ftop + 110 * s
        fe = feather(hx, hy, kx + 30, top + 80 * s, 22)
        laugh = "".join(f'<path d="M{x} {y} q10 -14 20 0" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((90, 360), (110, 330), (250, 340)))
        kids = body + arm + hd + body2 + hd2 + fe
        extra = laugh
    return svg(VB, g("room", back, front), g("kid", kids), g("fx", extra), g("sofa", ""))


def long_tay():
    bg = f'<rect width="540" height="960" fill="{SOFA_D}"/><rect y="0" width="540" height="960" fill="{SOFA}" fill-opacity="0.5"/>'
    hnd = hand(270, 640, 1.6) + f'<rect x="206" y="890" width="128" height="120" rx="34" fill="{ORANGE}"/>'
    fe = feather(80, 420, 420, 560, 40)
    return svg(VB, g("room", bg), g("kid", hnd), g("fx", fe), g("sofa", ""))


def can_canh(mode):
    """Cận một bàn tay: đầu ngón đặt lên thìa (sắt) hoặc đũa (gỗ) nằm ngang; chấm hơi ấm cam."""
    hx, hy, s = 270, 760, 1.7
    tip_y = hy - 122 * s + 10          # đỉnh ngón giữa
    if mode == "sat":
        item = spoon(470, tip_y + 28, 1.3, 90)
    elif mode == "go":
        item = sticks(470, tip_y + 28, 1.3, 90)
    else:
        item = ""
    hnd = hand(hx, hy, s) + f'<rect x="{hx - 64}" y="{hy + 175 * s - 30:.0f}" width="128" height="200" rx="34" fill="{ORANGE}"/>'
    glow = lambda cx, cy, r, op: f'<circle cx="{cx}" cy="{cy:.0f}" r="{r}" fill="{ORANGE}" fill-opacity="{op}"/>'
    wave = lambda x, y0: f'<path d="M{x} {y0:.0f} c-10 -20 10 -30 0 -50 c-10 -20 10 -30 0 -50" stroke="{ORANGE}" stroke-width="8" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>'
    if mode == "sat":     # hơi ấm chạy dọc thìa đi mất, đầu ngón lạnh
        dots = "".join(glow(x, tip_y + 28, 9, 0.8) for x in range(320, 540, 45))
        dots += "".join(f'<path d="M{x} {y:.0f} q12 -10 24 0" stroke="{ICE}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((200, tip_y - 50), (300, tip_y - 60), (250, tip_y - 100)))
    elif mode == "go":    # hơi ấm ở yên: quầng ấm quanh đầu ngón
        dots = glow(270, tip_y + 60, 110, 0.18) + glow(270, tip_y + 60, 70, 0.18)
    else:                 # da mất nhiệt: hơi ấm bốc khỏi đầu ngón
        dots = glow(270, tip_y + 60, 90, 0.15) + wave(240, tip_y - 20) + wave(300, tip_y - 40)
    return svg(VB, g("table", wood_top(), item), g("hands", hnd), g("dots", dots))


def robot_lab():
    bg = f'<rect width="540" height="960" fill="{WALL}"/><rect y="700" width="540" height="260" fill="{SAND_D}"/><rect y="700" width="540" height="14" fill="{WOOD}"/>'
    hnd = hand(330, 700, 1.25) + f'<rect x="282" y="916" width="96" height="80" rx="28" fill="{ORANGE}"/>'
    base = f'<rect x="20" y="600" width="150" height="110" rx="24" fill="{STEEL_D}"/>'
    arm = (f'<path d="M95 600 L95 330 L300 300 L330 700" stroke="{STEEL}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="28" fill="{STEEL_D}"/><circle cx="{x}" cy="{y}" r="10" fill="{ICE}"/>' for x, y in ((95, 330), (300, 300))))
    foam = f'<rect x="295" y="700" width="70" height="56" rx="18" fill="{Y}"/>'
    lamp = f'<circle cx="60" cy="640" r="12" fill="{LEAF}"/>'
    return svg(VB, g("room", bg, base, lamp, arm), g("kid", hnd), g("fx", foam), g("sofa", ""))




def sparkle(x, y, s=1.0, col=Y):
    return f'<path d="M{x} {y - 22 * s:.0f} L{x + 6 * s:.0f} {y - 6 * s:.0f} L{x + 22 * s:.0f} {y} L{x + 6 * s:.0f} {y + 6 * s:.0f} L{x} {y + 22 * s:.0f} L{x - 6 * s:.0f} {y + 6 * s:.0f} L{x - 22 * s:.0f} {y} L{x - 6 * s:.0f} {y - 6 * s:.0f}Z" fill="{col}"/>'









# ================= Ếch gỗ đóng băng =================
import ech  # noqa: E402
from ech import frog, taper, leaves_bed  # noqa: E402
BROWN = "#5E270E"
SNOWSKY = "#8AA6CF"
ICE_B = "#3FA7E0"


def snow_flakes(n=40, y1=560, seed=1):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(0, 540):.0f}" cy="{r.uniform(0, y1):.0f}" r="{r.uniform(1.5, 4):.1f}" fill="{W}"/>' for _ in range(n))


def snow_ground(y=560):
    return (f'<rect y="{y}" width="540" height="{960 - y}" fill="{W}"/>'
            f'<path d="M0 {y} Q120 {y - 18} 260 {y} T540 {y - 6} L540 {y + 20} L0 {y + 20}Z" fill="{W}"/>'
            f'<path d="M0 {y + 60} Q160 {y + 44} 300 {y + 66} T540 {y + 56}" stroke="{GREY_L}" stroke-width="4" fill="none" stroke-opacity="0.6"/>')


def pine(x, y, s=1.0, snow=True):
    o = f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="-20" width="16" height="40" fill="{WOOD_D}"/>'
    for k, (w, yy) in enumerate(((120, -20), (96, -90), (70, -150), (44, -200))):
        o += f'<path d="M{-w / 2} {yy} L0 {yy - 90} L{w / 2} {yy}Z" fill="{TREE_D}"/>'
        if snow:
            o += f'<path d="M{-w / 2 + 8} {yy - 6} Q0 {yy - 30} {w / 2 - 8} {yy - 6} L{w / 4} {yy - 50} L0 {yy - 82} L{-w / 4} {yy - 50}Z" fill="{W}" fill-opacity="0.85"/>'
    return o + "</g>"


def winter_bg(sky=SNOWSKY, ground=560, trees=True):
    o = f'<rect width="540" height="960" fill="{sky}"/>'
    if trees:
        o += "".join(pine(x, ground - 6, s, True) for x, s in ((40, 0.9), (150, 0.7), (420, 0.85), (510, 0.65)))
    return o + snow_ground(ground) + snow_flakes()


def frog_leap(x, y, s=1.0):
    """Ếch gỗ đang bật nhảy sang phải: thân duỗi chéo, chân sau duỗi thẳng ra sau, chân trước đưa tới trước."""
    body, shade, dark, light = SAND_D, WOOD, WOOD_D, SAND
    o = f'<g transform="translate({x} {y}) scale({s}) rotate(-18)">'
    # chân sau duỗi: đùi → cẳng → bàn chân dài có màng
    o += f'<path d="{taper(-50, 10, -140, 44, 54, 34, -8)}" fill="{body}" stroke="{shade}" stroke-width="2" stroke-opacity="0.6"/>'
    o += f'<path d="{taper(-140, 44, -236, 34, 32, 20, 6)}" fill="{body}" stroke="{shade}" stroke-width="2" stroke-opacity="0.6"/>'
    o += f'<path d="{taper(-236, 34, -300, 42, 18, 12, 0)}" fill="{body}" stroke="{shade}" stroke-width="2" stroke-opacity="0.6"/>'
    for k, (tx, ty) in enumerate(((-348, 26), (-356, 44), (-346, 62))):
        o += f'<path d="{taper(-298, 42, tx, ty, 8, 5, 0)}" fill="{body}"/><circle cx="{tx}" cy="{ty}" r="3.5" fill="{body}"/>'
    o += f'<path d="M-300 42 L-348 26 L-356 44 L-346 62Z" fill="{shade}" fill-opacity="0.4"/>'
    o += "".join(f'<path d="M{-100 - k * 40} {20 + k * 6} l6 -22" stroke="{dark}" stroke-width="7" stroke-linecap="round" stroke-opacity="0.75"/>' for k in range(4))
    # thân thuôn
    B = "M-90 34 C-110 -14 -60 -56 0 -60 C60 -64 120 -48 160 -20 C178 -8 178 12 160 18 C120 42 60 56 0 56 C-56 56 -84 50 -90 34Z"
    o += f'<path d="{B}" fill="{body}"/>'
    o += f'<path d="M-76 32 C-20 44 80 40 150 18 C110 40 40 50 -10 50 C-50 50 -72 44 -76 32Z" fill="{shade}" fill-opacity="0.3"/>'
    o += f'<path d="M-70 -14 C-20 -40 60 -44 130 -32" stroke="{light}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    # chân trước duỗi tới trước
    o += f'<path d="{taper(90, 24, 160, 66, 20, 14, -4)}" fill="{body}" stroke="{shade}" stroke-width="2" stroke-opacity="0.6"/>'
    o += "".join(f'<path d="{taper(160, 66, tx, ty, 7, 5, 0)}" fill="{body}"/><circle cx="{tx}" cy="{ty}" r="3" fill="{body}"/>' for tx, ty in ((180, 64), (182, 76), (174, 86)))
    # mặt nạ, mắt
    o += f'<path d="M172 -8 C146 -22 116 -28 94 -26 C76 -24 64 -14 60 0 C68 10 82 8 96 0 C120 -6 146 -4 170 0Z" fill="{BROWN}"/>'
    o += f'<path d="M168 6 C146 14 110 18 84 16" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += f'<circle cx="112" cy="-34" r="16" fill="{body}"/><circle cx="114" cy="-34" r="11" fill="{SAND}" stroke="{shade}" stroke-width="2"/>'
    o += f'<ellipse cx="115" cy="-34" rx="7" ry="4" fill="{DEEP}"/><circle cx="118" cy="-37" r="2.3" fill="{W}"/>'
    return o + "</g>"


def ech_bang():
    return svg(VB, g("bg", winter_bg()), g("leaves", leaves_bed(600, 3)), g("frog", frog(270, 560, 1.05, True)), g("fx", sparkle(430, 420, 0.8, W) + sparkle(110, 470, 0.6, W)))


def ech_nhay():
    melt = f'<ellipse cx="200" cy="700" rx="160" ry="30" fill="{SKY_D}" fill-opacity="0.5"/>'
    return svg(VB, g("bg", winter_bg("#8AA6CF", 600, True), melt), g("leaves", leaves_bed(640, 4)), g("frog", frog(270, 560, 1.0)), g("fx", sparkle(130, 380, 0.8) + sparkle(460, 560, 0.6)))


def rung_tuyet():
    o = winter_bg(ground=640)
    o += "".join(pine(x, 640, s, True) for x, s in ((90, 1.2), (470, 1.3)))
    kid = stand_kid(400, 940, 0.95, "open")
    coat = ""
    return svg(VB, g("bg", o, leaves_bed(680, 6)), g("frog", frog(170, 650, 0.55)), g("kid", kid))


def thermo(x, y, val, h=420):
    """Nhiệt kế đứng: vạch 0 và các vạch âm, cột đỏ cam tụt xuống tới val (độ C, 0 → −50)."""
    top, bot = y - h, y
    frac = min(1, -val / 50)
    yv = top + 40 + frac * (h - 120)
    o = (f'<rect x="{x - 34}" y="{top - 20}" width="68" height="{h + 40}" rx="34" fill="{W}"/>'
         f'<rect x="{x - 14}" y="{top}" width="28" height="{h - 60}" rx="14" fill="{GREY_L}"/>'
         f'<circle cx="{x}" cy="{bot - 30}" r="30" fill="{ICE_B}"/>'
         f'<rect x="{x - 10}" y="{yv:.0f}" width="20" height="{bot - 30 - yv:.0f}" fill="{ICE_B}"/>')
    for k in range(6):
        ty = top + 40 + k * (h - 120) / 5
        o += f'<path d="M{x + 18} {ty:.0f} l20 0" stroke="{GREY_D}" stroke-width="4"/>'
    return o


def nhiet_ke(val=-45):
    return svg(VB, g("bg", winter_bg()), g("thermo", thermo(270, 700, val)), g("fx", snow_flakes(30, 960, 7)))


def mat_cat_ho():
    """Mặt cắt hồ mùa đông: lớp tuyết, lớp băng, nước sẫm; ếch thường nằm dưới đáy bùn."""
    o = (f'<rect width="540" height="960" fill="{SNOWSKY}"/>' + "".join(pine(x, 300, s) for x, s in ((60, 0.7), (480, 0.8)))
         + f'<rect y="300" width="540" height="40" fill="{W}"/><rect y="340" width="540" height="70" fill="{ICE_B}" fill-opacity="0.6"/>'
         + f'<path d="M0 360 L540 360" stroke="{W}" stroke-width="4" stroke-opacity="0.6"/>'
         + f'<rect y="410" width="540" height="390" fill="{BLUE_D}"/><path d="M0 800 Q160 780 300 800 T540 790 L540 960 L0 960Z" fill="{WOOD_D}"/>')
    green = frog(270, 760, 0.6).replace(SAND_D, LEAF).replace(f'"{SAND}"', f'"{LEAF_L}"')
    return svg(VB, g("bg", o), g("frog", green), g("fx", "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="none" stroke="{W}" stroke-width="2" stroke-opacity="0.6"/>' for x, y in ((320, 700), (330, 640), (316, 580)))))


def mat_cat_dat(frozen=False):
    """Mặt cắt nền rừng mùa đông: tuyết dày ở trên, lớp lá khô, ếch gỗ nằm dưới lá, đất nâu bên dưới."""
    o = (f'<rect width="540" height="960" fill="{SNOWSKY}"/>' + "".join(pine(x, 380, s) for x, s in ((80, 0.8), (460, 0.9)))
         + snow_flakes(30, 380, 9)
         + f'<rect y="380" width="540" height="200" fill="{W}"/><path d="M0 560 L540 560" stroke="{GREY_L}" stroke-width="4"/>'
         + f'<rect y="580" width="540" height="140" fill="{WOOD}" fill-opacity="0.35"/><rect y="720" width="540" height="240" fill="{WOOD_D}"/>')
    return svg(VB, g("bg", o, leaves_bed(600, 8)), g("frog", frog(270, 610, 0.75, frozen)), g("fx", leaves_bed(690, 12)))


BODY_SIL = ("M-130 82 C-152 44 -142 -8 -102 -34 C-82 -48 -60 -48 -40 -46 C0 -50 50 -64 92 -72 "
            "C132 -78 170 -62 184 -38 C188 -28 182 -20 172 -14 C150 0 130 10 112 22 C100 36 88 50 72 60 C54 72 36 86 18 96 "
            "L-20 98 C-80 100 -120 96 -130 82Z")


def frog_xray(stage=1):
    """Mặt cắt con ếch (đầu quay phải) trên nền xanh đậm: viền thân, tim cam, gan nâu, mạch máu.
    stage 1: băng phủ da và lan theo mạch; 2: băng bao quanh cơ quan; 3: gan toả hạt đường vàng khắp mạch."""
    o = f'<rect width="540" height="960" fill="{NAVY}"/>' + "".join(f'<circle cx="{(k * 97) % 540}" cy="{(k * 151) % 960}" r="{1 + k % 3}" fill="{W}" fill-opacity="0.4"/>' for k in range(40))
    fr = f'<g transform="translate(250 470) scale(1.45)">'
    fr += f'<g opacity="0.45">{frog(0, 0, 1.0)}</g>' + f'<path d="{BODY_SIL}" fill="none" stroke="{SAND_D}" stroke-width="3"/>'
    vessels = "M40 30 C0 20 -60 20 -110 40 M40 30 C60 0 100 -20 150 -30 M40 30 C30 60 -20 80 -80 84 M-20 26 C-40 0 -80 -20 -110 -10"
    fr += f'<path d="{vessels}" stroke="{ORANGE}" stroke-width="5" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'
    fr += f'<path d="M-10 40 C-30 20 -70 26 -80 48 C-70 70 -20 70 -10 40Z" fill="{WOOD}"/>'    # gan
    fr += f'<path d="M40 22 C30 10 18 18 22 30 C26 42 40 50 40 50 C40 50 54 42 58 30 C62 18 50 10 40 22Z" fill="{ORANGE}"/>'   # tim
    ice = ""
    if stage >= 1:
        ice += f'<path d="{BODY_SIL}" fill="none" stroke="{W}" stroke-width="10" stroke-opacity="0.85" stroke-dasharray="3 8" stroke-linecap="round"/>'
        ice += f'<path d="{vessels}" stroke="{W}" stroke-width="3" fill="none" stroke-dasharray="2 10" stroke-linecap="round" stroke-opacity="0.9"/>'
    if stage >= 2:
        ice += f'<ellipse cx="-46" cy="48" rx="50" ry="34" fill="{W}" fill-opacity="0.35"/><circle cx="40" cy="30" r="30" fill="{W}" fill-opacity="0.35"/>'
        ice += "".join(f'<path d="M{cx} {cy} l{9 * math.cos(a):.1f} {9 * math.sin(a):.1f}" stroke="{W}" stroke-width="2.5" stroke-linecap="round"/>' for cx, cy in ((-90, 40), (0, 70), (80, 50), (-40, 0)) for a in [k * math.pi / 3 for k in range(6)])
    sugar = ""
    if stage >= 3:
        r = random.Random(4)
        sugar = "".join(f'<circle cx="{r.uniform(-120, 160):.0f}" cy="{r.uniform(-40, 90):.0f}" r="{r.uniform(3, 6):.1f}" fill="{Y}"/>' for _ in range(40))
    fr += "</g>"
    ice = f'<g transform="translate(250 470) scale(1.45)">{ice}</g>'
    sugar = f'<g transform="translate(250 470) scale(1.45)">{sugar}</g>'
    return svg(VB, g("bg", o), g("frog", fr), g("ice", ice), g("sugar", sugar))


def mat_ech():
    """Cận đầu ếch gỗ đông cứng: mắt to chuyển trắng đục, sương băng phủ."""
    o = f'<rect width="540" height="960" fill="{SNOWSKY}"/>' + snow_flakes(40, 960, 13)
    hd = f'<g transform="translate(-30 600) scale(2.7)">' + frog(0, 0, 1.0, True) + "</g>"
    return svg(VB, g("bg", o), g("frog", hd), g("fx", sparkle(420, 300, 0.9, W)))


def duong():
    """Bàn bếp: bên trái núi đường viên (ếch, gấp ~100 lần), bên phải vài viên (người); ếch nhỏ ngồi cạnh núi đường, bạn nhỏ đứng sau bàn."""
    wall = f'<rect width="540" height="960" fill="{WALL}"/>'
    kid = stand_kid(430, 900, 0.95, "open")
    table = f'<rect y="640" width="540" height="320" fill="{WOOD}"/><rect y="640" width="540" height="14" fill="{WOOD_D}"/>'
    plates = f'<ellipse cx="200" cy="660" rx="130" ry="26" fill="{W}"/><ellipse cx="420" cy="660" rx="70" ry="18" fill="{W}"/>'
    cubes = ""
    for row in range(8):
        n = 8 - row
        for k in range(n):
            cx = 200 - n * 15 + k * 30 + 15; cy = 650 - row * 26
            cubes += f'<rect x="{cx - 13}" y="{cy - 24}" width="26" height="24" rx="3" fill="{W}" stroke="{GREY_L}" stroke-width="2"/>'
    cubes += "".join(f'<rect x="{x - 13}" y="626" width="26" height="24" rx="3" fill="{W}" stroke="{GREY_L}" stroke-width="2"/>' for x in (405, 435))
    fr = frog(60, 610, 0.32)
    return svg(VB, g("bg", wall), g("kid", kid), g("table", table, plates), g("cubes", cubes, fr))


def lich():
    """Tờ lịch lớn lật từ tháng 10 tới tháng 4; ếch đông cứng nằm dưới tuyết phía dưới."""
    o = winter_bg(ground=640, trees=False)
    cal = (f'<rect x="120" y="260" width="300" height="300" rx="16" fill="{W}"/><rect x="120" y="260" width="300" height="70" rx="16" fill="{ORANGE}"/>'
           f'<rect x="120" y="300" width="300" height="30" fill="{ORANGE}"/>'
           + "".join(f'<circle cx="{170 + k * 50}" cy="262" r="8" fill="{GREY_D}"/>' for k in range(5))
           + "".join(f'<rect x="{146 + (k % 6) * 42}" y="{350 + (k // 6) * 40}" width="30" height="26" rx="4" fill="{GREY_L}"/>' for k in range(24)))
    pages = "".join(f'<rect x="{120 + k * 6}" y="{560 - k * 4}" width="300" height="10" rx="4" fill="{W}" fill-opacity="{0.9 - k * 0.12:.2f}"/>' for k in range(6))
    return svg(VB, g("bg", o), g("cal", cal, pages), g("frog", frog(270, 700, 0.6, True)))


def ngay_dem():
    """Nửa trên ban ngày (nắng nhạt, ếch hơi tan), nửa dưới ban đêm (trăng, ếch đông lại); hạt đường tăng dần."""
    day = f'<rect width="540" height="480" fill="{SKY}"/><circle cx="440" cy="120" r="50" fill="{Y}"/>' + snow_ground(380).replace('height="580"', 'height="100"')
    night = f'<rect y="480" width="540" height="480" fill="{NIGHT}"/><circle cx="440" cy="600" r="40" fill="{W}"/><circle cx="458" cy="590" r="36" fill="{NIGHT}"/>'
    night += f'<rect y="860" width="540" height="100" fill="{W}"/>'
    f1 = frog(240, 330, 0.6)
    f2 = frog(240, 810, 0.6, True)
    r = random.Random(2)
    sug = "".join(f'<circle cx="{240 + r.uniform(-60, 80):.0f}" cy="{y0 + r.uniform(-40, 40):.0f}" r="5" fill="{Y}"/>' for y0, n in ((320, 6), (800, 16)) for _ in range(n))
    return svg(VB, g("bg", day, night), g("frog", f1, f2), g("sugar", sug))


def xuan():
    """Mùa xuân: nắng ấm, tuyết tan thành vũng, cỏ non nhú; con ếch hé mắt."""
    o = (f'<rect width="540" height="960" fill="{SKY_M}"/><circle cx="430" cy="200" r="70" fill="{Y}"/>'
         + "".join(f'<path d="M430 200 l{110 * math.cos(a):.0f} {110 * math.sin(a):.0f}" stroke="{Y}" stroke-width="8" stroke-linecap="round" stroke-opacity="0.6"/>' for a in [k * math.pi / 6 for k in range(12)])
         + f'<rect y="600" width="540" height="360" fill="{GRASS}"/><path d="M60 640 Q200 600 300 650 Q220 700 80 680Z" fill="{W}"/>'
         + f'<ellipse cx="400" cy="720" rx="110" ry="24" fill="{SKY_D}" fill-opacity="0.7"/>'
         + "".join(f'<path d="M{x} 640 q4 -20 8 0" fill="{LEAF_D}"/>' for x in range(10, 540, 24)))
    return svg(VB, g("bg", o, leaves_bed(650, 14)), g("frog", frog(250, 620, 0.9)), g("fx", sparkle(120, 420, 0.8)))


def vung_nuoc():
    """Vũng nước tuyết tan trong rừng xuân: hai con ếch gỗ, chùm trứng ếch tròn trong."""
    o = f'<rect width="540" height="960" fill="{SKY_M}"/>' + "".join(pine(x, 520, s, False) for x, s in ((60, 0.9), (480, 1.0)))
    o += f'<rect y="520" width="540" height="440" fill="{GRASS}"/><ellipse cx="270" cy="700" rx="240" ry="110" fill="{SKY_D}"/><ellipse cx="270" cy="700" rx="240" ry="110" fill="none" stroke="{WOOD_D}" stroke-width="8"/>'
    eggs = "".join(f'<circle cx="{220 + (k % 6) * 16 + (k // 6) * 8}" cy="{700 + (k // 6) * 14}" r="9" fill="{W}" fill-opacity="0.75"/><circle cx="{220 + (k % 6) * 16 + (k // 6) * 8}" cy="{700 + (k // 6) * 14}" r="3" fill="{DEEP}"/>' for k in range(18))
    return svg(VB, g("bg", o), g("eggs", eggs), g("frog", frog(130, 600, 0.45) + frog(420, 620, 0.42)))


def ech_vui():
    o = (f'<rect width="540" height="960" fill="{SKY_M}"/><circle cx="440" cy="160" r="60" fill="{Y}"/>' + f'<rect y="640" width="540" height="320" fill="{GRASS}"/>'
         + "".join(f'<path d="M{x} 640 q4 -20 8 0" fill="{LEAF_D}"/>' for x in range(10, 540, 24)))
    return svg(VB, g("bg", o), g("frog", frog(330, 560, 0.7)), g("kid", stand_kid(130, 940, 0.95, "smile")))


def ha_ma():
    """Hà mã ngâm mình dưới sông nhìn nghiêng quay phải: lưng gù và đầu to nổi trên mặt nước, mõm rộng vuông,
    lỗ mũi, mắt và tai nhỏ nhô cao trên đỉnh đầu; da xám ánh hồng loáng những giọt chất lỏng đỏ cam."""
    o = (f'<rect width="540" height="960" fill="{SKY_M}"/><rect y="440" width="540" height="140" fill="{GRASS_D}"/>'
         + f'<rect y="560" width="540" height="400" fill="{BLUE_D}"/>')
    HP, HPD, PINK = GREY, GREY_D, SAND_D
    h = '<g transform="translate(220 590) scale(0.82)">'
    h += f'<path d="M-250 0 C-250 -90 -170 -140 -60 -140 C20 -140 70 -120 100 -90 L120 0Z" fill="{HP}"/>'                    # lưng gù
    h += (f'<path d="M80 -100 C100 -150 160 -170 200 -150 C230 -136 250 -120 280 -118 C310 -116 320 -96 318 -70 '
          f'C316 -40 300 -14 270 -6 L90 0Z" fill="{HP}"/>')                                                                       # đầu + mõm vuông
    h += f'<path d="M210 -60 C250 -64 300 -60 316 -50 C312 -24 296 -10 270 -6 L210 -8Z" fill="{PINK}" fill-opacity="0.55"/>'   # má hồng
    h += f'<path d="M230 -40 Q270 -30 312 -40" stroke="{HPD}" stroke-width="4" fill="none" stroke-linecap="round"/>'           # miệng
    h += f'<ellipse cx="300" cy="-112" rx="8" ry="5" fill="{HPD}"/><ellipse cx="278" cy="-118" rx="8" ry="5" fill="{HPD}"/>'   # lỗ mũi
    h += f'<path d="M160 -150 C164 -176 196 -176 200 -152Z" fill="{HP}"/><circle cx="182" cy="-156" r="7" fill="{DEEP}"/><circle cx="184" cy="-158" r="2" fill="{W}"/>'   # mắt nhô
    h += f'<ellipse cx="140" cy="-166" rx="10" ry="16" fill="{HP}" transform="rotate(-20 140 -166)"/><ellipse cx="140" cy="-166" rx="5" ry="9" fill="{PINK}" transform="rotate(-20 140 -166)"/>'
    h += f'<path d="M-220 -70 C-140 -120 -20 -126 80 -100" stroke="{W}" stroke-opacity="0.25" stroke-width="16" fill="none" stroke-linecap="round"/>'
    r = random.Random(6)
    drops = [(r.uniform(-210, 300), r.uniform(-140, -20)) for _ in range(30)]
    h += "".join(f'<path d="M{x:.0f} {y - 8:.0f} q6 10 0 14 q-6 -4 0 -14Z" fill="{ORANGE}"/>' for x, y in drops[:22])
    h += "".join(f'<path d="M{x:.0f} {y - 8:.0f} q6 10 0 14 q-6 -4 0 -14Z" fill="{BROWN}" fill-opacity="0.8"/>' for x, y in drops[22:])
    h += "</g>"
    waves = "".join(f'<path d="M{x} 580 q30 -12 60 0" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x in (-10, 120, 330, 470))
    return svg(VB, g("bg", o), g("hippo", h), g("fx", waves))


S = {"A-ECH-BANG": ech_bang(), "A-ECH-NHAY": ech_nhay(), "A-RUNG-TUYET": rung_tuyet(), "A-NHIET-KE": nhiet_ke(-45), "A-NHIET-KE2": nhiet_ke(-34),
     "A-HO": mat_cat_ho(), "A-DAT-LA": mat_cat_dat(), "A-XRAY-1": frog_xray(1), "A-XRAY-2": frog_xray(2), "A-XRAY-3": frog_xray(3),
     "A-MAT-ECH": mat_ech(), "A-DUONG": duong(), "A-LICH": lich(), "A-NGAY-DEM": ngay_dem(), "A-XUAN": xuan(), "A-VUNG-NUOC": vung_nuoc(),
     "A-ECH-VUI": ech_vui(), "A-HA-MA": ha_ma()}
import re as _re  # noqa: E402
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {"A-ECH-BANG": [_B("frog", 8, 0, 2.6), _T("fx", 0.2, 0.8)], "A-ECH-NHAY": [_B("frog", 60, 40, 0.9), _T("fx", 0.2, 0.7)],
          "A-RUNG-TUYET": [_B("kid", 4, 0, 2.0), _B("frog", 6, 0, 1.8)], "A-NHIET-KE": [_B("thermo", 10, 0, 1.6), _T("fx", 0.3, 0.9)],
          "A-NHIET-KE2": [_B("thermo", 10, 0, 1.6), _T("fx", 0.3, 0.9)], "A-HO": [_B("frog", 6, 0, 2.2), _T("fx", 0.2, 0.8)],
          "A-DAT-LA": [_B("frog", 8, 0, 2.2), _B("fx", 4, 6, 2.0)], "A-XRAY-1": [_T("ice", 0.3, 0.8), _B("frog", 6, 0, 2.2)],
          "A-XRAY-2": [_T("ice", 0.4, 1.0), _B("frog", 6, 0, 2.2)], "A-XRAY-3": [_T("sugar", 0.2, 0.6), _B("frog", 6, 0, 2.2)],
          "A-MAT-ECH": [_B("frog", 8, 0, 2.4), _T("fx", 0.2, 0.8)], "A-DUONG": [_B("cubes", 10, 0, 1.6), _B("kid", 4, 0, 2.0)],
          "A-LICH": [_B("cal", 12, 0, 1.6), _B("frog", 4, 0, 2.4)], "A-NGAY-DEM": [_T("sugar", 0.2, 0.7), _B("frog", 6, 0, 2.0)],
          "A-XUAN": [_B("frog", 10, 0, 1.8), _T("fx", 0.2, 0.8)], "A-VUNG-NUOC": [_T("eggs", 0.5, 1.2), _B("frog", 8, 0, 1.6)],
          "A-ECH-VUI": [_B("frog", 50, 30, 0.9), _B("kid", 6, 3, 1.2)], "A-HA-MA": [_B("hippo", 8, 0, 2.4), _B("fx", 6, 20, 1.6)]}
