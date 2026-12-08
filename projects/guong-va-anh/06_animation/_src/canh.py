"""Cảnh chân thật (asset kind=scene) cho 'Vì sao mặt bạn trong gương và trong ảnh lại khác nhau'.
Khung dọc 540×960. Bạn nhỏ hoạt hình có chi tiết lệch rõ một bên (ngôi tóc, nốt ruồi, lông mày, khoé miệng):
flip=True là hình trong gương (bản bạn quen), flip=False là chiều thật (người khác và máy ảnh thấy).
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



import math

LEAF_D, MOUNT = "#2F7A3A", "#6F879E"
SKY_2, BLUE_3 = "#3FA7E0", "#4A98D6"
VB = "0 0 540 960"
HR = 34


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'   # rỗng: cỡ gợn/chấm lấy từ motion


def cloud(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="22" fill="{W}"/>'
            f'<circle cx="-22" cy="-14" r="24" fill="{W}"/><circle cx="16" cy="-20" r="30" fill="{W}"/></g>')


def tree(x, y, s=1.0, c=LEAF):
    return (f'<g transform="translate({x} {y}) scale({s})"><rect x="-8" y="0" width="16" height="70" fill="{WOOD}"/>'
            f'<circle cx="0" cy="-20" r="46" fill="{c}"/><circle cx="-30" cy="6" r="30" fill="{c}"/><circle cx="30" cy="4" r="32" fill="{c}"/></g>')


def books(x, y, specs):
    out, xx = "", x
    for w_, h, c in specs:
        out += f'<rect x="{xx}" y="{y - h}" width="{w_}" height="{h}" rx="2" fill="{c}"/>'
        xx += w_ + 3
    return out


def plant(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-18 0 L18 0 L13 30 L-13 30Z" fill="{ORANGE}"/>'
            + "".join(f'<ellipse cx="{dx}" cy="{dy}" rx="9" ry="20" fill="{LEAF if k % 2 else LEAF_D}" transform="rotate({rot} {dx} {dy})"/>' for k, (dx, dy, rot) in enumerate(((-12, -14, -30), (0, -22, 0), (12, -14, 30), (-4, -8, -10))))
            + "</g>")




import math

LEAF_D = "#2F7A3A"
SKY_2, BLUE_3 = "#3FA7E0", "#4A98D6"
VB = "0 0 540 960"
CLIP = "#FFC907"    # kẹp tóc vàng một bên


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def cloud(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="48" ry="22" fill="{W}"/>'
            f'<circle cx="-16" cy="-12" r="20" fill="{W}"/><circle cx="14" cy="-18" r="24" fill="{W}"/></g>')


def bust(r, shirt=ORANGE, depth=2.6):
    """Cổ + vai áo dưới đầu bán kính r (toạ độ gốc ở tâm đầu)."""
    return (f'<rect x="{-r * 0.26:.1f}" y="{r * 0.8:.1f}" width="{r * 0.52:.1f}" height="{r * 0.6:.1f}" rx="{r * 0.15:.1f}" fill="{SAND_D}"/>'
            f'<path d="M{-r * 1.55:.1f} {r * depth:.1f} L{-r * 1.55:.1f} {r * 2.4:.1f} Q{-r * 1.5:.1f} {r * 1.45:.1f} {-r * 0.55:.1f} {r * 1.3:.1f} L{r * 0.55:.1f} {r * 1.3:.1f} '
            f'Q{r * 1.5:.1f} {r * 1.45:.1f} {r * 1.55:.1f} {r * 2.4:.1f} L{r * 1.55:.1f} {r * depth:.1f}Z" fill="{shirt}"/>'
            f'<path d="M{-r * 0.42:.1f} {r * 1.3:.1f} Q0 {r * 1.75:.1f} {r * 0.42:.1f} {r * 1.3:.1f}Z" fill="{SAND_D}"/>')


def kid(r, flip=False, mood="smile", shirt=ORANGE, body=True, depth=2.6):
    """Bạn nhỏ tóc ngắn rẽ ngôi lệch — vẽ ở chiều thật (flip=False):
    ngôi tóc bên trái ảnh, mái hất sang phải ảnh, kẹp tóc vàng bên trái ảnh, nốt ruồi má phải ảnh,
    lông mày trái ảnh cao hơn, khoé miệng trái ảnh nhếch lên. flip=True: hình trong gương (lật ngang cả khối)."""
    hair = WOOD_D
    back = (f'<path d="M{-r * 1.12:.1f} {-r * 0.15:.1f} Q{-r * 1.22:.1f} {r * 0.85:.1f} {-r * 0.82:.1f} {r * 0.9:.1f} L{r * 0.82:.1f} {r * 0.9:.1f} '
            f'Q{r * 1.22:.1f} {r * 0.85:.1f} {r * 1.12:.1f} {-r * 0.15:.1f}Z" fill="{hair}"/>')
    ears = "".join(f'<circle cx="{sx * r * 0.97:.1f}" cy="{r * 0.15:.1f}" r="{r * 0.2:.1f}" fill="{SKIN}"{OUT}/>' for sx in (-1, 1))
    skin = f'<circle cx="0" cy="0" r="{r}" fill="{SKIN}"{OUT}/>'
    px = -r * 0.38                                            # ngôi tóc
    front = (f'<path d="M{-r * 1.06:.1f} {r * 0.25:.1f} C{-r * 1.15:.1f} {-r * 1.45:.1f} {r * 1.15:.1f} {-r * 1.45:.1f} {r * 1.06:.1f} {r * 0.35:.1f} '
             f'Q{r * 0.98:.1f} {-r * 0.05:.1f} {r * 0.72:.1f} {-r * 0.12:.1f} '                      # mái dày phủ bên phải ảnh
             f'Q{r * 0.2:.1f} {-r * 0.32:.1f} {px + r * 0.08:.1f} {-r * 0.86:.1f} '                  # mép mái chéo lên ngôi
             f'Q{-r * 0.7:.1f} {-r * 0.55:.1f} {-r * 0.86:.1f} {r * 0.25:.1f}Z" fill="{hair}"/>'   # bên trái ảnh: tóc ôm sát, lộ trán
             f'<path d="M{px:.1f} {-r * 0.98:.1f} Q{px + r * 0.04:.1f} {-r * 0.9:.1f} {px + r * 0.1:.1f} {-r * 0.84:.1f}" stroke="{SKIN}" stroke-width="{r * 0.05:.1f}" fill="none" stroke-linecap="round"/>'
             f'<path d="M{px + r * 0.3:.1f} {-r * 0.78:.1f} Q{r * 0.3:.1f} {-r * 0.5:.1f} {r * 0.75:.1f} {-r * 0.4:.1f}" stroke="{DEEP}" stroke-opacity="0.25" stroke-width="{r * 0.035:.1f}" fill="none" stroke-linecap="round"/>'
             f'<rect x="{-r * 0.82:.1f} " y="{-r * 0.52:.1f}" width="{r * 0.34:.1f}" height="{r * 0.12:.1f}" rx="{r * 0.06:.1f}" fill="{CLIP}" transform="rotate(-28 {-r * 0.65:.1f} {-r * 0.46:.1f})"/>')
    ex, ey = r * 0.36, r * 0.12
    f = []
    for sx in (-1, 1):
        x = sx * ex
        f.append(f'<ellipse cx="{x + sx * r * 0.22:.1f}" cy="{r * 0.42:.1f}" rx="{r * 0.16:.1f}" ry="{r * 0.09:.1f}" fill="{ORANGE}" fill-opacity="0.3"/>')
        f.append(f'<ellipse cx="{x:.1f}" cy="{ey:.1f}" rx="{r * 0.12:.1f}" ry="{r * 0.16:.1f}" fill="{DEEP}"/>'
                 f'<circle cx="{x + r * 0.045:.1f}" cy="{ey - r * 0.06:.1f}" r="{r * 0.05:.1f}" fill="{W}"/>')
        lift = r * 0.09 if sx < 0 else 0                        # lông mày trái ảnh cao hơn
        f.append(f'<path d="M{x - r * 0.14:.1f} {-r * 0.14 - lift:.1f} Q{x:.1f} {-r * 0.25 - lift:.1f} {x + r * 0.14:.1f} {-r * 0.15 - lift:.1f}" stroke="{WOOD_D}" stroke-width="{r * 0.055:.1f}" fill="none" stroke-linecap="round"/>')
    f.append(f'<path d="M{-r * 0.05:.1f} {r * 0.32:.1f} Q0 {r * 0.37:.1f} {r * 0.05:.1f} {r * 0.32:.1f}" stroke="{SAND_D}" stroke-width="{r * 0.05:.1f}" fill="none" stroke-linecap="round"/>')
    f.append(f'<circle cx="{r * 0.48:.1f}" cy="{r * 0.5:.1f}" r="{r * 0.05:.1f}" fill="{WOOD_D}"/>')                       # nốt ruồi
    if mood == "smile":
        f.append(f'<path d="M{-r * 0.22:.1f} {r * 0.46:.1f} Q{-r * 0.02:.1f} {r * 0.7:.1f} {r * 0.18:.1f} {r * 0.55:.1f}" stroke="{WOOD_D}" stroke-width="{r * 0.07:.1f}" fill="none" stroke-linecap="round"/>')
    else:   # "flat": miệng thẳng hơi lệch
        f.append(f'<path d="M{-r * 0.16:.1f} {r * 0.56:.1f} Q0 {r * 0.6:.1f} {r * 0.16:.1f} {r * 0.6:.1f}" stroke="{WOOD_D}" stroke-width="{r * 0.065:.1f}" fill="none" stroke-linecap="round"/>')
    out = (bust(r, shirt, depth) if body else "") + back + ears + skin + front + "".join(f)
    return f'<g transform="scale(-1 1)">{out}</g>' if flip else out


def place(x, y, s, inner):
    return f'<g transform="translate({x} {y}) scale({s})">{inner}</g>'


def tiles(color=SKY):
    lines = "".join(f'<path d="M0 {y} L540 {y}" stroke="{W}" stroke-opacity="0.35" stroke-width="3"/>' for y in range(60, 960, 90))
    lines += "".join(f'<path d="M{x} 0 L{x} 960" stroke="{W}" stroke-opacity="0.35" stroke-width="3"/>' for x in range(45, 540, 90))
    return f'<rect width="540" height="960" fill="{color}"/>' + lines


def mirror(cx, cy, rx, ry, pre, kid_s, kid_dy=0):
    """Gương bầu dục khung gỗ, trong gương là bạn nhỏ (lật) trên nền phòng tắm nhạt."""
    clip = f'<defs><clipPath id="{pre}m"><ellipse cx="{cx}" cy="{cy}" rx="{rx}" ry="{ry}"/></clipPath></defs>'
    frame = (f'<ellipse cx="{cx}" cy="{cy + 8}" rx="{rx + 26}" ry="{ry + 26}" fill="{DEEP}" fill-opacity="0.18"/>'
             f'<ellipse cx="{cx}" cy="{cy}" rx="{rx + 22}" ry="{ry + 22}" fill="{WOOD}"/><ellipse cx="{cx}" cy="{cy}" rx="{rx + 8}" ry="{ry + 8}" fill="{WOOD_D}"/>')
    inside = (f'<g clip-path="url(#{pre}m)"><rect x="{cx - rx}" y="{cy - ry}" width="{2 * rx}" height="{2 * ry}" fill="{SKY}"/>'
              + "".join(f'<path d="M{cx - rx} {y} L{cx + rx} {y}" stroke="{W}" stroke-opacity="0.25" stroke-width="2"/>' for y in range(int(cy - ry) + 40, int(cy + ry), 70))
              + place(cx, cy + kid_dy, kid_s, kid(100, flip=True)) + "</g>")
    glint = (f'<g clip-path="url(#{pre}m)"><path d="M{cx - rx * 0.7:.0f} {cy - ry * 0.35:.0f} L{cx - rx * 0.25:.0f} {cy - ry * 0.8:.0f}" stroke="{W}" stroke-opacity="0.55" stroke-width="14" stroke-linecap="round"/>'
             f'<path d="M{cx - rx * 0.6:.0f} {cy - ry * 0.12:.0f} L{cx - rx * 0.3:.0f} {cy - ry * 0.42:.0f}" stroke="{W}" stroke-opacity="0.4" stroke-width="7" stroke-linecap="round"/></g>')
    return clip + frame + inside, glint


def polaroid(cx, cy, w, h, rot, pre, kid_s):
    """Tấm ảnh in viền trắng, trong ảnh là bạn nhỏ ở chiều thật trên nền trời ngoài sân."""
    pw, ph = w - 28, h - 90
    x0, y0 = cx - w / 2, cy - h / 2
    clip = f'<defs><clipPath id="{pre}p"><rect x="{x0 + 14}" y="{y0 + 14}" width="{pw}" height="{ph}"/></clipPath></defs>'
    body = (f'<rect x="{x0 + 6}" y="{y0 + 10}" width="{w}" height="{h}" rx="6" fill="{DEEP}" fill-opacity="0.2"/>'
            f'<rect x="{x0}" y="{y0}" width="{w}" height="{h}" rx="6" fill="{W}"/>'
            f'<g clip-path="url(#{pre}p)"><rect x="{x0 + 14}" y="{y0 + 14}" width="{pw}" height="{ph}" fill="{SKY_2}"/>'
            f'<rect x="{x0 + 14}" y="{y0 + 14 + ph * 0.72:.0f}" width="{pw}" height="{ph * 0.3:.0f}" fill="{LEAF_L}"/>'
            + cloud(x0 + 14 + pw * 0.8, y0 + 14 + ph * 0.18, 0.5 * w / 220)
            + place(cx, y0 + 14 + ph * 0.48, kid_s, kid(100, flip=False)) + "</g>")
    return f'<g transform="rotate({rot} {cx} {cy})">' + clip + body + "</g>"


def anh_bia():
    wall = tiles(SKY)
    m, gl = mirror(150, 470, 100, 135, "bm", 0.62, 10)
    ph = polaroid(380, 470, 190, 250, 5, "bp", 0.55)
    arrow = f'<path d="M232 600 Q265 640 300 600" stroke="{Y}" stroke-width="9" fill="none" stroke-linecap="round"/><path d="M290 588 L302 600 L286 608" stroke="{Y}" stroke-width="9" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    band = (f'<rect x="34" y="118" width="420" height="190" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="244" y="200" font-family="{FONT}" font-size="40" font-weight="800" text-anchor="middle" fill="{W}">GƯƠNG HAY ẢNH:</text>'
            f'<text x="244" y="270" font-family="{FONT}" font-size="36" font-weight="800" text-anchor="middle" fill="{Y}">ĐÂU LÀ MẶT THẬT?</text>')
    return svg(VB, g("picture", wall + m + gl + ph + arrow), g("title", band))


def guong():
    wall = tiles(SKY)
    m, gl = mirror(250, 440, 185, 260, "g", 1.25, 40)
    shelf = (f'<rect x="40" y="760" width="420" height="26" rx="10" fill="{WOOD}"/><rect x="40" y="786" width="420" height="10" fill="{WOOD_D}"/>'
             f'<rect x="90" y="700" width="44" height="60" rx="8" fill="{BLUE}"/><path d="M104 700 L98 650 M118 700 L124 655" stroke="{ORANGE}" stroke-width="8" stroke-linecap="round"/>'
             + plant(400, 730, 1.0))
    return svg(VB, g("wall", wall + shelf + m), g("glint", gl))


def anh():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="700" width="540" height="260" fill="{WOOD}"/><rect y="700" width="540" height="14" fill="{WOOD_D}"/>'
    ph = polaroid(250, 420, 360, 470, -3, "a", 1.0)
    hand = (f'<path d="M560 800 Q470 760 430 700" stroke="{ORANGE}" stroke-width="70" fill="none" stroke-linecap="round"/>'
            f'<circle cx="420" cy="676" r="44" fill="{SKIN}"{OUT}/><path d="M392 650 Q370 620 392 606" stroke="{SKIN}" stroke-width="26" fill="none" stroke-linecap="round"/>')
    return svg(VB, g("wall", wall), g("photo", ph + hand))


def guong_anh():
    wall = tiles(SKY) + f'<rect y="760" width="540" height="200" fill="{SAND_D}"/>'
    m, gl = mirror(150, 470, 110, 150, "ga", 0.7, 14)
    ph = polaroid(385, 470, 200, 265, 5, "gp", 0.58)
    return svg(VB, g("wall", wall + m), g("glint", gl), g("photo", ph))


def mat(flip):
    wall = f'<rect width="540" height="960" fill="{SKY}"/><circle cx="270" cy="470" r="250" fill="{W}" fill-opacity="0.18"/>'
    return svg(VB, g("wall", wall), g("face", place(270, 440, 1.6, kid(100, flip=flip, depth=3.4))))


def ban_be():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="760" width="540" height="200" fill="{SAND_D}"/>' + plant(470, 740, 1.2)
    fr_l = place(105, 500, 0.62, bust(100, BLUE, 8) + head(0, 0, 100, HAIR, "boy", "smile"))
    fr_r = place(435, 500, 0.62, bust(100, LEAF, 8) + head(0, 0, 100, HAIR, "girl", "smile"))
    me = place(270, 450, 0.8, kid(100, flip=False, depth=8))
    return svg(VB, g("wall", wall), g("friends", fr_l + fr_r), g("me", me))


S = {"A-ANH-BIA": anh_bia(), "A-GUONG": guong(), "A-ANH": anh(), "A-GUONG-ANH": guong_anh(),
     "A-MAT-GUONG": mat(True), "A-MAT-THAT": mat(False), "A-BAN-BE": ban_be()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-GUONG": ["wall", "glint"], "A-ANH": ["wall", "photo"], "A-GUONG-ANH": ["wall", "glint", "photo"],
          "A-MAT-GUONG": ["wall", "face"], "A-MAT-THAT": ["wall", "face"], "A-BAN-BE": ["wall", "friends", "me"]}
B = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
T = lambda layer, lo, p: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-GUONG": [T("glint", 0.2, 1.6)], "A-ANH": [B("photo", 6, 4, 1.8)], "A-GUONG-ANH": [T("glint", 0.2, 1.6), B("photo", 6, 0, 1.8)],
    "A-MAT-GUONG": [B("face", 6, 4, 2.0)], "A-MAT-THAT": [B("face", 6, 4, 2.0)], "A-BAN-BE": [B("friends", 6, 0, 1.4), B("me", 4, 0, 1.8)],
}
