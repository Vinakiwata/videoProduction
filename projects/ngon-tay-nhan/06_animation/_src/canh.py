"""Cảnh chân thật (asset kind=scene) cho 'Ngón tay nhăn khi ngâm nước' (hàm người chép từ giong-ghi-am qua ao-giac-am-thanh).
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình dễ thương.
Vùng chữ trên cùng (y 110–220) để trống; vật chính nằm trong y 220–730. Bạn nhỏ trong phòng ngủ: KID_X, KID_TOP, KID_S (lớp phủ dùng chung).
"""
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


def hand(cx, cy, s, wrinkled=False, nerve_cut=False, flip=False):
    """Bàn tay mở mềm mại: lòng bàn tay là khối cong liền, ngón thon hơi cong, ngón cái chếch."""
    fx = -1 if flip else 1
    pd = ("M-62 0 C-70 50 -72 100 -55 135 C-45 160 -38 175 -36 215 L36 215 C38 175 46 158 56 132 "
          "C70 96 70 46 64 0 C40 -14 -40 -14 -62 0 Z")
    palm = (f'<path d="{pd}" fill="{DEEP}" fill-opacity="0.22" transform="translate(4 6)"/>'
            f'<path d="{pd}" fill="{SKIN}" stroke="{WOOD}" stroke-opacity="0.35" stroke-width="2.5"/>'
            f'<path d="M-30 70 C-10 95 20 98 42 80" stroke="{WOOD}" stroke-opacity="0.25" stroke-width="3" fill="none" stroke-linecap="round"/>'
            f'<path d="M-40 105 C-20 120 0 125 18 118" stroke="{WOOD}" stroke-opacity="0.2" stroke-width="3" fill="none" stroke-linecap="round"/>')
    fingers = "".join(finger(dx, 22, dx + tilt, -L, wd, wrinkled, bend=bd)
                      for dx, L, tilt, wd, bd in ((-44, 100, -14, 31, -3), (-15, 126, -4, 33, -2), (15, 120, 6, 33, 2), (43, 94, 16, 29, 4)))
    thumb = finger(-40, 120, -108, 40, 40, wrinkled, bend=-6)
    nerve = ""
    if nerve_cut:
        nerve = (f'<path d="M0 210 C2 170 -6 130 -10 80 C-14 20 -16 -40 -16 -100" stroke="{Y}" stroke-width="7" stroke-dasharray="14 10" fill="none" stroke-linecap="round"/>'
                 f'<path d="M-14 160 L14 146 M-14 146 L14 160" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/>')
    return f'<g transform="translate({cx} {cy}) scale({s * fx} {s})">{thumb}{fingers}{palm}{nerve}</g>'


import random  # noqa: E402

KID_TUB = (250, 330, 2.1)


def bathroom():
    wall = tiles(0, 700)
    floor_ = f'<rect y="700" width="540" height="260" fill="{TILE_L}"/>'
    mirror = f'<rect x="330" y="200" width="150" height="190" rx="70" fill="{SKY}" stroke="{W}" stroke-width="10"/><path d="M360 260 L400 230 M370 300 L430 250" stroke="{W}" stroke-width="8" stroke-linecap="round" stroke-opacity="0.7"/>'
    shelf = (f'<rect x="40" y="300" width="150" height="12" rx="6" fill="{WOOD}"/>'
             f'<rect x="56" y="240" width="34" height="60" rx="10" fill="{ORANGE}"/><rect x="100" y="258" width="28" height="42" rx="8" fill="{LEAF}"/><rect x="138" y="250" width="30" height="50" rx="9" fill="{BLUE}"/>')
    return wall + floor_ + mirror + shelf


def tub_front():
    return (f'<rect x="20" y="600" width="500" height="200" rx="40" fill="{W}"/>'
            f'<rect x="20" y="600" width="500" height="26" rx="13" fill="{GREY_L}"/>'
            f'<rect x="60" y="800" width="40" height="40" rx="12" fill="{GREY}"/><rect x="440" y="800" width="40" height="40" rx="12" fill="{GREY}"/>')


def bon_tam():
    body, arms, hd = figure(KID_TUB[0], KID_TUB[1], KID_TUB[2], ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood="open")
    hx, hy = KID_TUB[0] + 140, KID_TUB[1] + 40
    raised = hand(hx, hy, 0.8, wrinkled=True, flip=True)
    arm = f'<path d="M{KID_TUB[0] + 60} {KID_TUB[1] + 200} Q{hx + 10} {hy + 220} {hx} {hy + 150}" stroke="{SKIN}" stroke-width="44" fill="none" stroke-linecap="round"/>'
    foam = bubbles_foam(605, seed=4) + bubbles_foam(585, seed=7, n=14, rmin=10, rmax=24)
    return svg(VB, g("room", bathroom()), g("kid", body, hd), g("hand", arm, raised), g("tub", tub_front(), foam),
               g("bub", rise_bubbles(5, 12, 0, 600) + rise_bubbles(6, 12, 960, 1560)))


def tay_gan():
    room = tiles(0, 960) + f'<rect width="540" height="960" fill="{DEEP}" fill-opacity="0.3"/>'
    left = hand(150, 520, 1.2, wrinkled=True)
    right = hand(395, 520, 1.2, wrinkled=False, nerve_cut=True, flip=True)
    drops = "".join(f'<path d="M{x} {y} q-9 16 0 22 q9 -6 0 -22Z" fill="{W}" fill-opacity="0.85"/>' for x, y in ((120, 310), (190, 290), (420, 330), (470, 290), (80, 700)))
    return svg(VB, g("room", room), g("hands", left, right), g("drops", drops))


S = {"A-BON-TAM": bon_tam(), "A-TAY-GAN": tay_gan()}
LAYERS = {"A-BON-TAM": ["room", "kid", "hand", "tub", "bub"], "A-TAY-GAN": ["room", "hands", "drops"]}
MOTION = {
    "A-BON-TAM": [{"layer": "hand", "recipe": "bob", "amp": 7, "ax": 5, "period_s": 2.4},
                  {"layer": "kid", "recipe": "bob", "amp": 3, "ax": 0, "period_s": 3.2},
                  {"layer": "bub", "recipe": "rise", "dx": 0, "dy": -600, "period_s": 6.0}],
    "A-TAY-GAN": [{"layer": "hands", "recipe": "bob", "amp": 6, "ax": 2, "period_s": 2.8},
                  {"layer": "drops", "recipe": "fall", "dx": 0, "dy": 960, "period_s": 3.0}],
}
