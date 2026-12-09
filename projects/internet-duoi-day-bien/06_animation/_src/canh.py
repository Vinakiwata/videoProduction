"""Cảnh chân thật (asset kind=scene) cho 'Tin nhắn của bạn chạy qua đáy đại dương' (hàm người chép từ các video trước).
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


def stand_kid(cx, foot, s, mood="smile", spine=False):
    """Bạn nhỏ đứng thẳng, tay buông, nhìn thẳng (≈ 5 đầu). Toạ độ riêng: chân ở 0, đỉnh đầu ở -340."""
    r = 34
    legs = "".join(f'<rect x="{sx * 16 - 12}" y="-152" width="24" height="142" rx="11" fill="{BLUE_D}"/>'
                   f'<ellipse cx="{sx * 18}" cy="-6" rx="20" ry="10" fill="{W}"/>' for sx in (-1, 1))
    shorts = f'<rect x="-36" y="-170" width="72" height="50" rx="16" fill="{BLUE_D}"/>'
    torso = f'<path d="M-33 -246 Q-33 -264 -17 -264 L17 -264 Q33 -264 33 -246 L36 -160 Q36 -150 26 -150 L-26 -150 Q-36 -150 -36 -160Z" fill="{ORANGE}"/>'
    collar = f'<path d="M-14 -264 Q0 -250 14 -264Z" fill="{SAND_D}"/>'
    arms = "".join(f'<path d="M{sx * 40} -196 Q{sx * 45} -170 {sx * 44} -146" stroke="{SKIN}" stroke-width="19" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{sx * 33} -252 Q{sx * 44} -230 {sx * 42} -196" stroke="{ORANGE}" stroke-width="21" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{sx * 44} -150 C{sx * 52} -146 {sx * 51} -128 {sx * 45} -124 C{sx * 38} -122 {sx * 36} -134 {sx * 38} -146Z" fill="{SKIN}"/>' for sx in (-1, 1))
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


# ================= Cáp đáy biển =================
SEA_T, SEA_B, SEABED, SEABED_D, CABLE, CABLE_D = "#3FA7E0", "#145A9E", "#E3BC78", "#8A5A2B", "#5E5E66", "#B4B4BC"
GLOW = Y


def phone(x, y, s=1.0, rot=0, screen="photo"):
    w, h = 64 * s, 118 * s
    scr = ""
    if screen == "photo":
        scr = (f'<rect x="{-w / 2 + 6 * s:.0f}" y="{-h / 2 + 12 * s:.0f}" width="{w - 12 * s:.0f}" height="{h - 26 * s:.0f}" rx="{4 * s:.0f}" fill="{SKY}"/>'
               f'<circle cx="{8 * s:.0f}" cy="{-24 * s:.0f}" r="{8 * s:.0f}" fill="{Y}"/>'
               f'<path d="M{-w / 2 + 6 * s:.0f} {20 * s:.0f} L{-8 * s:.0f} {-4 * s:.0f} L{10 * s:.0f} {20 * s:.0f}Z" fill="{LEAF}"/>')
    elif screen == "spin":
        scr = (f'<rect x="{-w / 2 + 6 * s:.0f}" y="{-h / 2 + 12 * s:.0f}" width="{w - 12 * s:.0f}" height="{h - 26 * s:.0f}" rx="{4 * s:.0f}" fill="{W}"/>'
               f'<circle cx="0" cy="0" r="{14 * s:.0f}" stroke="{GREY_L}" stroke-width="{5 * s:.0f}" fill="none"/>'
               f'<path d="M0 {-14 * s:.0f} A{14 * s:.0f} {14 * s:.0f} 0 0 1 {14 * s:.0f} 0" stroke="{BLUE}" stroke-width="{5 * s:.0f}" fill="none" stroke-linecap="round"/>')
    return (f'<g transform="translate({x} {y}) rotate({rot})"><rect x="{-w / 2:.0f}" y="{-h / 2:.0f}" width="{w:.0f}" height="{h:.0f}" rx="{10 * s:.0f}" fill="{DEEP}"/>{scr}</g>')


def msg_bubble(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -26 Q-40 -40 -26 -40 L26 -40 Q40 -40 40 -26 L40 6 Q40 20 26 20 L-6 20 L-22 36 L-18 20 L-26 20 Q-40 20 -40 6Z" fill="{W}"/>'
            f'<rect x="-24" y="-28" width="48" height="34" rx="4" fill="{SKY}"/><circle cx="10" cy="-18" r="5" fill="{Y}"/><path d="M-24 6 L-8 -10 L6 6Z" fill="{LEAF}"/></g>')


def fish(x, y, s=1.0, col=Y, flip=False):
    t = f'translate({x} {y}) scale({-s if flip else s} {s})'
    return f'<g transform="{t}"><ellipse cx="0" cy="0" rx="22" ry="12" fill="{col}"/><path d="M18 0 L34 -12 L34 12Z" fill="{col}"/><circle cx="-10" cy="-3" r="3" fill="{DEEP}"/></g>'


def cable_path(y0, amp=40):
    return f"M-20 {y0} C140 {y0 - amp} 300 {y0 + amp} 560 {y0 - 10}"


def cable(y0, thick=150, amp=40, broken=False):
    d = cable_path(y0, amp)
    dots = "".join(f'<circle r="{thick * 0.07:.0f}" fill="{W}"><animateMotion dur="1s" path="{d}" keyPoints="{k / 6:.2f};{k / 6:.2f}" keyTimes="0;1"/></circle>' for k in range(0))
    body = (f'<path d="{d}" stroke="{W}" stroke-opacity="0.18" stroke-width="{thick + 44}" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{GREY_D}" stroke-width="{thick}" fill="none" stroke-linecap="round"/>'
            f'<path d="{d}" stroke="{GREY}" stroke-width="{thick * 0.7:.0f}" fill="none" stroke-linecap="round" transform="translate(0 {-thick * 0.08:.0f})"/>'
            f'<path d="{d}" stroke="{CABLE_D}" stroke-width="{thick * 0.16:.0f}" fill="none" stroke-linecap="round" transform="translate(0 {-thick * 0.26:.0f})"/>')
    rings = "".join(f'<path d="{d}" stroke="{GREY_D}" stroke-opacity="0.5" stroke-width="{thick * 0.72:.0f}" stroke-dasharray="6 54" stroke-dashoffset="{k}" fill="none"/>' for k in (0,))
    body += rings
    if broken:
        body = (f'<defs><clipPath id="cut"><rect x="-40" y="0" width="290" height="960"/><rect x="330" y="0" width="300" height="960"/></clipPath></defs>'
                f'<g clip-path="url(#cut)">{body}</g>'
                f'<ellipse cx="250" cy="{y0 + 2}" rx="{thick * 0.14:.0f}" ry="{thick * 0.5:.0f}" fill="{CABLE_D}"/><ellipse cx="330" cy="{y0 - 4}" rx="{thick * 0.14:.0f}" ry="{thick * 0.5:.0f}" fill="{CABLE_D}"/>'
                + "".join(f'<circle cx="{cx}" cy="{y0 + dy}" r="{thick * 0.05:.0f}" fill="{Y}"/>' for cx in (250, 330) for dy in (-14, 0, 14)))
    return body


def pulses(y0, amp=40, thick=150):
    """Xung ánh sáng: chấm trắng đặt dọc đường cáp (nhấp nháy bằng twinkle)."""
    import math as _m
    out = []
    for k in range(7):
        s = (k + 0.5) / 7
        x = -20 + 580 * s
        y = y0 - 10 * s + amp * (-(1 - s) ** 2 * s * 3 + (1 - s) * s * s * 3)
        out.append(f'<circle cx="{x:.0f}" cy="{y + thick * 0.05:.0f}" r="{thick * 0.13:.0f}" fill="{Y}" fill-opacity="0.45"/><circle cx="{x:.0f}" cy="{y + thick * 0.05:.0f}" r="{thick * 0.06:.0f}" fill="{W}"/>')
    return "".join(out)


def ocean(surface=300, bed=800, shore=True):
    sky = f'<rect width="540" height="{surface}" fill="{SKY}"/>'
    sea = (f'<rect y="{surface}" width="540" height="{960 - surface}" fill="{SEA_B}"/>'
           + "".join(f'<path d="M{x} {surface} L{x + 70} {surface} L{x - 30} {bed} L{x - 90} {bed}Z" fill="{W}" fill-opacity="0.07"/>' for x in (90, 260, 430))
           + f'<path d="M0 {surface} L540 {surface} L540 {surface + 120} Q270 {surface + 150} 0 {surface + 120}Z" fill="{SEA_T}" fill-opacity="0.45"/>'
           f'<path d="M0 {surface} Q67 {surface - 10} 135 {surface} T270 {surface} T405 {surface} T540 {surface}" stroke="{W}" stroke-width="6" fill="none"/>')
    floor = f'<path d="M0 {bed} Q140 {bed - 30} 270 {bed} T540 {bed - 10} L540 960 L0 960Z" fill="{SEABED}"/><path d="M0 {bed + 60} Q160 {bed + 40} 300 {bed + 70} T540 {bed + 60} L540 960 L0 960Z" fill="{SEABED_D}" fill-opacity="0.35"/>'
    land = ""
    if shore:
        land = f'<path d="M0 {surface - 40} L190 {surface - 40} Q230 {surface - 38} 250 {surface + 16} L0 {surface + 16}Z" fill="{SAND}"/>'
    return sky + sea + floor + land


def bien_cap():
    """Khung 0: bạn nhỏ trên bờ cầm điện thoại, dưới đáy biển sợi cáp lớn phát sáng."""
    base = ocean(330, 800)
    kid = stand_kid(110, 300, 0.78, "smile")
    ph = phone(150, 168, 0.5, 10)
    bub = msg_bubble(240, 110, 0.9)
    fishes = fish(400, 430, 1.1) + fish(150, 470, 0.9, ORANGE, True) + fish(330, 780, 0.8, W)
    weed = "".join(f'<path d="M{x} 830 Q{x - 14} 790 {x} 760 Q{x + 14} 730 {x} 700" stroke="{LEAF}" stroke-width="10" fill="none" stroke-linecap="round"/>' for x in (60, 470, 500))
    return svg(VB, g("sea", base, weed), g("cable", cable(640, 190, 60), pulses(640, 60, 190)), g("kid", kid, ph), g("fx", bub, fishes))


def gui_anh(mode="gui"):
    """Cận mặt bạn nhỏ giơ điện thoại gửi ảnh; bong bóng tin nhắn bay lên."""
    wall = f'<rect width="540" height="960" fill="{WALL}"/><rect y="820" width="540" height="140" fill="{WOOD}"/>'
    cx, cy, r = 230, 560, 140
    body = (f'<path d="M30 960 Q40 {cy + 140} {cx} {cy + 140} Q420 {cy + 140} 430 960Z" fill="{ORANGE}"/>'
            f'<rect x="{cx - 34}" y="{cy + 100}" width="68" height="50" rx="14" fill="{SAND_D}"/>')
    mood = {"gui": "smile", "cham": "open", "hoi": "smile"}[mode]
    hd = head(cx, cy, r, HAIR, "boy", mood)
    arm = (f'<path d="M470 960 Q520 760 {cx + 220} {cy - 10}" stroke="{ORANGE}" stroke-width="54" fill="none" stroke-linecap="round"/>'
           f'<circle cx="{cx + 214}" cy="{cy - 4}" r="30" fill="{SKIN}"{OUT}/>')
    ph = phone(cx + 214, cy - 70, 1.0, 8, "spin" if mode == "cham" else "photo")
    fx = ""
    if mode == "gui":
        fx = msg_bubble(cx + 120, cy - 250, 1.0) + sparkle(cx + 230, cy - 330, 0.8)
    elif mode == "hoi":
        fx = sparkle(cx + 120, cy - 230, 0.9) + sparkle(cx - 130, cy - 150, 0.7, W)
    else:
        fx = "".join(f'<circle cx="{cx + 120 + k * 34}" cy="{cy - 250}" r="10" fill="{GREY_D}"/>' for k in range(3))
    return svg(VB, g("room", wall), g("kid", body, hd, arm, ph), g("fx", fx))


def vuon_ong():
    """Bạn nhỏ trong vườn cầm ống nước tưới cây, đặt cạnh khúc cáp biển cùng cỡ."""
    sky = f'<rect width="540" height="960" fill="{SKY}"/><rect y="560" width="540" height="400" fill="{LEAF_L}"/><rect y="560" width="540" height="14" fill="{LEAF}"/>'
    bush = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{LEAF}"/>' for x, y, r in ((40, 560, 60), (110, 545, 50), (470, 555, 66)))
    kid = stand_kid(150, 640, 0.95, "smile")
    hose = (f'<path d="M190 520 Q260 560 280 660 Q300 700 420 700 L540 700" stroke="{LEAF_D}" stroke-width="30" fill="none" stroke-linecap="round"/>'
            f'<rect x="180" y="505" width="26" height="34" rx="6" fill="{ORANGE}"/>')
    cab = (f'<rect x="320" y="625" width="230" height="32" rx="16" fill="{GREY_D}"/><rect x="320" y="629" width="230" height="8" rx="4" fill="{CABLE_D}" fill-opacity="0.8"/>'
           f'<ellipse cx="320" cy="641" rx="11" ry="16" fill="{CABLE_D}"/><circle cx="320" cy="641" r="5" fill="{Y}"/>')
    drops = "".join(f'<path d="M{x} {y} c6 9 6 15 0 17 c-6 -2 -6 -8 0 -17Z" fill="{ICE}"/>' for x, y in ((206, 470), (226, 450), (244, 476)))
    return svg(VB, g("yard", sky, bush), g("kid", kid, hose, cab), g("fx", drops))


def cap_dut():
    base = ocean(150, 800, shore=False)
    sp = sparkle(268, 640, 1.6) + sparkle(312, 610, 1.1, W) + sparkle(296, 690, 0.9)
    fishes = fish(110, 400, 1.0) + fish(420, 470, 0.9, ORANGE, True)
    return svg(VB, g("sea", base), g("cable", cable(640, 150, 30, broken=True)), g("fx", sp, fishes))


def tau_sua():
    base = ocean(380, 820, shore=False)
    hull = f'<path d="M80 330 L470 330 L430 420 L120 420Z" fill="{ORANGE}"/><rect x="110" y="250" width="150" height="80" rx="8" fill="{W}"/>'
    win = "".join(f'<rect x="{x}" y="270" width="26" height="22" rx="4" fill="{SKY_D}"/>' for x in (126, 168, 210))
    crane = (f'<path d="M380 330 L380 220 L470 170" stroke="{Y}" stroke-width="16" fill="none" stroke-linejoin="round" stroke-linecap="round"/>'
             f'<path d="M470 170 L470 300" stroke="{DEEP}" stroke-width="4"/>')
    line = f'<path d="M470 300 Q480 520 380 640 Q320 720 200 740 L-20 760" stroke="{CABLE}" stroke-width="22" fill="none" stroke-linecap="round"/>'
    return svg(VB, g("sea", base), g("ship", hull, win, crane, line), g("fx", fish(150, 560, 0.9) + fish(300, 500, 0.8, W, True)))


S = {"A-BIEN-CAP": bien_cap(), "A-GUI-ANH": gui_anh("gui"), "A-GUI-HOI": gui_anh("hoi"), "A-MANG-CHAM": gui_anh("cham"),
     "A-VUON-ONG": vuon_ong(), "A-CAP-DUT": cap_dut(), "A-TAU-SUA": tau_sua()}
LAYERS = {k: (["sea", "cable", "kid", "fx"] if k == "A-BIEN-CAP" else ["sea", "cable", "fx"] if k == "A-CAP-DUT" else ["sea", "ship", "fx"] if k == "A-TAU-SUA"
              else ["yard", "kid", "fx"] if k == "A-VUON-ONG" else ["room", "kid", "fx"]) for k in S}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {"A-BIEN-CAP": [_B("fx", 14, 10, 1.4), _B("kid", 4, 0, 2.0), _T("cable", 0.8, 1.0)],
          "A-GUI-ANH": [_B("fx", 22, 0, 1.0), _B("kid", 4, 0, 2.0)],
          "A-GUI-HOI": [_T("fx", 0.3, 0.9), _B("kid", 4, 0, 2.0)],
          "A-MANG-CHAM": [_T("fx", 0.2, 0.6), _B("kid", 3, 0, 2.4)],
          "A-VUON-ONG": [_B("fx", 18, 0, 0.8), _B("kid", 3, 0, 2.2)],
          "A-CAP-DUT": [_T("fx", 0.15, 0.5), _B("cable", 4, 0, 1.6)],
          "A-TAU-SUA": [_B("ship", 8, 0, 2.0), _B("fx", 10, 14, 1.6)]}
