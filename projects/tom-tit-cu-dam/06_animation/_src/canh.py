"""Cảnh chân thật (asset kind=scene) cho 'Tôm tít đấm vỡ được cả kính bể cá' (hàm người, bàn tay chép từ các video trước).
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




# ================= Tôm tít =================
WATER, WATER_D, SANDB, CORAL, CORAL2, SHELL_C = "#3FA7E0", "#1F7FC4", "#F2D49B", "#FF7A2F", "#2F7A3A", "#E3BC78"
MS_BODY, MS_BODY2, MS_TAIL, MS_LEG = "#3E9B4F", "#7CC36A", "#0078E0", "#FD8305"


def mantis(x, y, s=1.0, punch=False, flip=False, rot=None):
    """Tôm tít công nhìn từ trên xuống (đầu hướng lên trước khi xoay), theo hình thật:
    vảy râu cam như mái chèo, mắt to trên cuống có dải giữa, giáp đầu xanh lá có đốm, hai càng đấm gập
    sát hai bên đầu kiểu bọ ngựa (punch: duỗi thẳng ra trước), chân cam, 6 đốt bụng xanh viền vàng,
    đuôi quạt xanh lam viền cam. rot: góc xoay (mặc định -90 = quay trái; flip: quay phải)."""
    if rot is None:
        rot = 90 if flip else -90
    G1, G2, SPOT, EYE = "#3E9B4F", "#7CC36A", "#2F7A3A", "#1F7FC4"
    RED, PINK = ORANGE, ORANGE
    parts = []
    # râu và vảy râu
    parts.append(f'<path d="M-14 -250 Q-60 -360 -40 -470 M14 -250 Q60 -360 40 -470" stroke="{PINK}" stroke-width="5" fill="none" stroke-linecap="round"/>')
    parts.append("".join(f'<ellipse cx="{sx * 62}" cy="-300" rx="22" ry="52" fill="{ORANGE}" transform="rotate({sx * 28} {sx * 62} -300)"/>'
                         f'<path d="M{sx * 50} -262 L{sx * 74} -338" stroke="{Y}" stroke-width="4" stroke-linecap="round" transform="rotate({sx * 28} {sx * 62} -300)"/>' for sx in (-1, 1)))
    # mắt trên cuống
    parts.append("".join(f'<path d="M{sx * 14} -240 L{sx * 30} -282" stroke="{G1}" stroke-width="16" stroke-linecap="round"/>'
                         f'<ellipse cx="{sx * 34}" cy="-296" rx="24" ry="22" fill="{EYE}"/>'
                         f'<path d="M{sx * 34 - 22} -296 Q{sx * 34} -290 {sx * 34 + 22} -296" stroke="{Y}" stroke-width="5" fill="none"/>'
                         f'<circle cx="{sx * 34 - 6}" cy="-304" r="5" fill="{W}"/>' for sx in (-1, 1)))
    # càng đấm
    if punch:
        parts.append("".join(f'<path d="M{sx * 40} -150 L{sx * 70} -230 L{sx * 30} -400" stroke="{RED}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                             f'<ellipse cx="{sx * 28}" cy="-412" rx="24" ry="30" fill="{Y}"/><ellipse cx="{sx * 28}" cy="-418" rx="10" ry="12" fill="{W}" fill-opacity="0.6"/>' for sx in (-1, 1)))
    else:
        parts.append("".join(f'<path d="M{sx * 40} -150 L{sx * 96} -200 L{sx * 70} -120" stroke="{RED}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
                             f'<ellipse cx="{sx * 96}" cy="-206" rx="22" ry="26" fill="{Y}"/>' for sx in (-1, 1)))
    # chân bò
    parts.append("".join(f'<path d="M{sx * 50} {ly} q{sx * 50} 10 {sx * 70} 40" stroke="{RED}" stroke-width="9" fill="none" stroke-linecap="round"/>' for sx in (-1, 1) for ly in (-90, -65, -40)))
    # giáp đầu có đốm
    parts.append(f'<path d="M-30 -250 Q0 -262 30 -250 L58 -110 Q0 -92 -58 -110Z" fill="{G1}"/>'
                 f'<path d="M-30 -250 Q0 -262 30 -250 L36 -220 Q0 -230 -36 -220Z" fill="{G2}"/>'
                 + "".join(f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SPOT}"/>' for cx, cy, r in ((-22, -190, 7), (18, -176, 8), (-8, -150, 6), (30, -140, 5), (-34, -130, 5), (6, -120, 5))))
    # ngực và 6 đốt bụng
    for k in range(7):
        y0 = -104 + k * 46
        w = 62 + min(k, 4) * 8
        col = G2 if k % 2 else G1
        parts.append(f'<rect x="{-w}" y="{y0}" width="{2 * w}" height="50" rx="26" fill="{col}"/>'
                     f'<path d="M{-w + 8} {y0 + 44} L{w - 8} {y0 + 44}" stroke="{Y}" stroke-width="5" stroke-linecap="round"/>'
                     f'<path d="M{-w} {y0 + 24} l-14 10 M{w} {y0 + 24} l14 10" stroke="{G1}" stroke-width="8" stroke-linecap="round"/>')
    # đuôi quạt
    ty = -104 + 7 * 46
    parts.append("".join(f'<path d="M{sx * 30} {ty} Q{sx * 120} {ty + 40} {sx * 110} {ty + 110} Q{sx * 60} {ty + 100} {sx * 20} {ty + 40}Z" fill="{MS_TAIL}"/>'
                         f'<path d="M{sx * 120} {ty + 40} Q{sx * 124} {ty + 80} {sx * 110} {ty + 110}" stroke="{RED}" stroke-width="10" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))
                 + f'<path d="M-40 {ty} L40 {ty} Q46 {ty + 70} 0 {ty + 104} Q-46 {ty + 70} -40 {ty}Z" fill="{G1}"/>'
                 + "".join(f'<circle cx="{cx}" cy="{ty + cy}" r="7" fill="{Y}"/>' for cx, cy in ((-14, 30), (14, 30), (0, 60))))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{"".join(parts)}</g>'


def tank_inside():
    water = f'<rect width="540" height="960" fill="{WATER}"/><rect width="540" height="960" fill="{W}" fill-opacity="0.12"/>'
    rays = "".join(f'<path d="M{x} 0 L{x + 60} 0 L{x - 40} 760 L{x - 100} 760Z" fill="{W}" fill-opacity="0.08"/>' for x in (120, 300, 470))
    sand = f'<path d="M0 760 Q140 730 270 760 T540 750 L540 960 L0 960Z" fill="{SANDB}"/>'
    coral = (f'<path d="M430 760 L430 650 M430 700 L470 640 M430 690 L395 630" stroke="{CORAL2}" stroke-width="22" stroke-linecap="round" fill="none"/>'
             f'<path d="M60 770 Q70 700 110 690 Q150 700 150 770Z" fill="{CORAL}"/>')
    bubbles = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="4" stroke-opacity="0.8"/>' for x, y, r in ((470, 300, 10), (490, 250, 7), (460, 210, 5)))
    return water + rays + sand + coral, bubbles


def cracks(x, y, n=9, L=170, seed=3):
    import random as _r
    r = _r.Random(seed)
    out = []
    for k in range(n):
        a = -math.pi / 2 + math.pi * k / (n - 1) + r.uniform(-0.15, 0.15)
        x1, y1 = x + L * 0.5 * math.cos(a), y + L * 0.5 * math.sin(a)
        x2, y2 = x + L * math.cos(a + r.uniform(-0.2, 0.2)), y + L * math.sin(a + r.uniform(-0.2, 0.2))
        out.append(f'<path d="M{x} {y} L{x1:.0f} {y1:.0f} L{x2:.0f} {y2:.0f}" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    return "".join(out) + f'<circle cx="{x}" cy="{y}" r="16" fill="{W}"/>'


def be_nut():
    base, bub = tank_inside()
    glass = f'<rect x="0" y="0" width="34" height="960" fill="{W}" fill-opacity="0.35"/>'
    sh = mantis(330, 520, 0.6, punch=True)
    return svg(VB, g("tank", base, glass), g("shrimp", sh), g("fx", cracks(40, 560), bub))


def ban_tay():
    """Bàn tay bạn nhỏ áp lên kính bể, cạnh con tôm tít dài đúng bằng bàn tay."""
    base, bub = tank_inside()
    sh = mantis(390, 470, 0.3)
    sleeve = f'<path d="M150 600 Q140 780 110 1000" stroke="{ORANGE}" stroke-width="86" fill="none" stroke-linecap="round"/>'
    hd = hand(150, 470, 1.0, rot=0)
    kid = head(420, 900, 120, HAIR, "girl", "open")
    bar = (f'<path d="M80 300 L230 300 M80 286 L80 314 M230 286 L230 314" stroke="{W}" stroke-width="6" stroke-linecap="round"/>'
           f'<path d="M290 300 L510 300 M290 286 L290 314 M510 286 L510 314" stroke="{W}" stroke-width="6" stroke-linecap="round"/>')
    return svg(VB, g("tank", base), g("shrimp", sh), g("kid", sleeve, hd, kid), g("fx", bub))


def snail(x, y, s=1.0, broken=False):
    if broken:
        shards = "".join(f'<path d="M{x + dx} {y + dy} l{14 * s:.0f} {-10 * s:.0f} l{6 * s:.0f} {16 * s:.0f}Z" fill="{SHELL_C}"/>' for dx, dy in ((-50, -40), (40, -50), (-70, 10), (60, 0), (0, -70), (30, 30)))
        return shards + f'<path d="M{x - 40 * s} {y + 20 * s} Q{x} {y - 10 * s} {x + 40 * s} {y + 20 * s}Z" fill="{SHELL_C}"/>'
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-60 40 Q-70 -50 0 -70 Q70 -50 60 40Z" fill="{SHELL_C}"/>'
            + "".join(f'<path d="M-50 {yy} Q0 {yy - 20} 50 {yy}" stroke="{WOOD}" stroke-opacity="0.5" stroke-width="7" fill="none" stroke-linecap="round"/>' for yy in (-30, -5, 20))
            + '</g>')


def ran_san(broken=False):
    base, bub = tank_inside()
    rock = f'<path d="M-20 760 Q60 640 200 650 Q300 660 330 760Z" fill="{GREY}"/>'
    sh = mantis(385, 600, 0.38, punch=broken)
    sn = snail(140, 610, 1.0, broken)
    fx = (sparkle(150, 560, 1.4) + sparkle(110, 600, 0.8, W)) if broken else ""
    return svg(VB, g("tank", base, rock), g("shrimp", sh, sn), g("fx", fx, bub))


def phong_be(mode="vo"):
    wall = f'<rect width="540" height="960" fill="{WALL}"/><rect y="700" width="540" height="260" fill="{WOOD}"/>'
    tank = (f'<rect x="40" y="300" width="380" height="300" rx="10" fill="{WATER}"/><rect x="40" y="300" width="380" height="40" fill="{W}" fill-opacity="0.4"/>'
            f'<path d="M40 560 Q150 540 230 560 T420 550 L420 600 L40 600Z" fill="{SANDB}"/><rect x="30" y="600" width="400" height="22" rx="6" fill="{DEEP}"/>'
            f'<rect x="60" y="622" width="22" height="80" fill="{DEEP}"/><rect x="378" y="622" width="22" height="80" fill="{DEEP}"/>')
    sh = mantis(250, 470, 0.25, punch=(mode == "vo"))
    kid = stand_kid(470, 900, 0.95, "open" if mode == "vo" else "smile")
    fx = ""
    if mode == "vo":
        fx = (cracks(110, 470, 8, 110)
              + f'<path d="M50 470 Q-10 520 -20 640" stroke="{WATER_D}" stroke-width="22" fill="none" stroke-linecap="round"/>'
              + "".join(f'<circle cx="{x}" cy="{y}" r="8" fill="{WATER_D}"/>' for x, y in ((20, 520), (10, 580), (-5, 620))))
    else:
        fx = "".join(f'<circle cx="{x}" cy="{y}" r="7" fill="none" stroke="{W}" stroke-width="3"/>' for x, y in ((330, 380), (340, 350), (325, 325)))
    return svg(VB, g("room", wall, tank), g("shrimp", sh), g("kid", kid), g("fx", fx))


S = {"A-BE-NUT": be_nut(), "A-BAN-TAY": ban_tay(), "A-RAN-SAN": ran_san(False), "A-VO-OC": ran_san(True),
     "A-BE-VO": phong_be("vo"), "A-BE-VAY": phong_be("vay")}
LAYERS = {"A-BE-NUT": ["tank", "shrimp", "fx"], "A-BAN-TAY": ["tank", "shrimp", "kid", "fx"], "A-RAN-SAN": ["tank", "shrimp", "fx"],
          "A-VO-OC": ["tank", "shrimp", "fx"], "A-BE-VO": ["room", "shrimp", "kid", "fx"], "A-BE-VAY": ["room", "shrimp", "kid", "fx"]}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {"A-BE-NUT": [_B("shrimp", 14, 18, 0.7), _T("fx", 0.4, 0.5)],
          "A-BAN-TAY": [_B("shrimp", 12, 10, 1.6), _B("fx", 14, 0, 1.2)],
          "A-RAN-SAN": [_B("shrimp", 10, 8, 1.4), _B("fx", 14, 0, 1.2)],
          "A-VO-OC": [_T("fx", 0.2, 0.5), _B("shrimp", 12, 18, 0.7)],
          "A-BE-VO": [_T("fx", 0.3, 0.5), _B("kid", 4, 0, 1.0)],
          "A-BE-VAY": [_B("kid", 6, 4, 1.0), _B("fx", 12, 0, 1.2)]}
