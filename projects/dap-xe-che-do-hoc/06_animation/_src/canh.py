"""Cảnh chân thật (asset kind=scene) cho 'Đạp xe 20 phút, não bạn bật chế độ học'.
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




# ---------- bạn nhỏ đạp xe trong công viên ----------
RW, FW, WY, WR = 130, 365, 700, 76          # bánh sau, bánh trước, tâm y, bán kính
BB = (248, 705)                              # trục giữa (đùi đĩa)
SEAT, HEADT = (210, 555), (348, 572)


def wheel(cx, cy, r):
    spokes = "".join(f'<path d="M{cx} {cy} L{cx + r * 0.86 * math.cos(math.radians(a)):.1f} {cy + r * 0.86 * math.sin(math.radians(a)):.1f}" stroke="{GREY_L}" stroke-width="4"/>' for a in range(0, 360, 30))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{DEEP}" stroke-width="14"/>'
            f'<circle cx="{cx}" cy="{cy}" r="{r - 9}" fill="none" stroke="{GREY_L}" stroke-width="4"/>' + spokes
            + f'<path d="M{cx} {cy - r * 0.86:.1f} L{cx} {cy - r * 0.5:.1f}" stroke="{Y}" stroke-width="6"/>'       # vạch màu để thấy bánh quay
            + f'<circle cx="{cx}" cy="{cy}" r="10" fill="{GREY_D}"/>')


def bike_frame():
    c = ORANGE
    t = lambda a, b_, w=12: f'<path d="M{a[0]} {a[1]} L{b_[0]} {b_[1]}" stroke="{c}" stroke-width="{w}" stroke-linecap="round"/>'
    return (t(BB, SEAT) + t(SEAT, HEADT) + t(BB, HEADT) + t(BB, (RW, WY)) + t(SEAT, (RW, WY), 9) + t(HEADT, (FW, WY), 11)
            + f'<path d="M{HEADT[0]} {HEADT[1]} L{HEADT[0] - 4} {HEADT[1] - 40} L{HEADT[0] + 30} {HEADT[1] - 46}" stroke="{GREY_D}" stroke-width="10" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            + f'<ellipse cx="{SEAT[0] - 6}" cy="{SEAT[1] - 8}" rx="30" ry="10" fill="{DEEP}"/>')


def rider():
    hip, sh, hand = (212, 535), (285, 438), (376, 528)
    knee = (290, 590)
    legs = (f'<path d="M{hip[0]} {hip[1]} L{knee[0]} {knee[1]} L{BB[0] + 18} {BB[1] - 8}" stroke="{BLUE_D}" stroke-width="30" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
            f'<ellipse cx="{BB[0] + 26}" cy="{BB[1] - 4}" rx="22" ry="10" fill="{W}"/>')
    back_leg = (f'<path d="M{hip[0]} {hip[1]} L{knee[0] - 40} {knee[1] + 10} L{BB[0] - 22} {BB[1] + 18}" stroke="{BLUE}" stroke-width="26" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    torso = f'<path d="M{hip[0]} {hip[1]} Q{hip[0] + 20} {hip[1] - 70} {sh[0]} {sh[1]}" stroke="{ORANGE}" stroke-width="58" fill="none" stroke-linecap="round"/>'
    arm = (f'<path d="M{sh[0]} {sh[1] + 6} L{sh[0] + 50} {sh[1] + 50}" stroke="{ORANGE}" stroke-width="24" stroke-linecap="round"/>'
           f'<path d="M{sh[0] + 50} {sh[1] + 50} L{hand[0]} {hand[1]}" stroke="{SKIN}" stroke-width="18" stroke-linecap="round"/>'
           f'<circle cx="{hand[0]}" cy="{hand[1]}" r="12" fill="{SKIN}"{OUT}/>')
    hx, hy, hr = sh[0] + 22, sh[1] - 74, 62
    head = place(hx, hy, hr / 100, kid(100, body=False))
    helmet = (f'<path d="M{hx - 1.1 * hr:.0f} {hy - 0.3 * hr:.0f} Q{hx} {hy - 1.75 * hr:.0f} {hx + 1.1 * hr:.0f} {hy - 0.3 * hr:.0f} Z" fill="{Y}"/>'
              f'<path d="M{hx - 1.1 * hr:.0f} {hy - 0.3 * hr:.0f} L{hx + 1.1 * hr:.0f} {hy - 0.3 * hr:.0f}" stroke="{DEEP}" stroke-opacity="0.35" stroke-width="5"/>'
              f'<path d="M{hx - 0.3 * hr:.0f} {hy - 0.95 * hr:.0f} L{hx + 0.3 * hr:.0f} {hy - 0.95 * hr:.0f}" stroke="{W}" stroke-opacity="0.6" stroke-width="6" stroke-linecap="round"/>')
    return back_leg, legs, torso + arm + head + helmet


def park(trees_layer=True):
    sky = f'<rect width="540" height="960" fill="{SKY_2}"/>' + cloud(110, 170, 0.8) + cloud(420, 120, 0.6)
    hills = (f'<path d="M0 600 Q140 470 290 560 Q410 480 540 560 L540 760 L0 760Z" fill="{LEAF_L}"/>'
             f'<path d="M0 650 Q200 590 540 640 L540 760 L0 760Z" fill="{LEAF}"/>')
    trees = "".join(tree(x, 610, 0.8, LEAF_D if k % 2 else LEAF) for k, x in enumerate(range(45, 540, 90)))
    road = (f'<rect y="745" width="540" height="215" fill="{GREY_D}"/><rect y="745" width="540" height="14" fill="{GREY_L}"/>')
    lane = "".join(f'<rect x="{x}" y="850" width="60" height="12" rx="6" fill="{W}"/>' for x in range(0, 540, 120))
    return sky + hills, trees, road, lane


def dap_xe():
    bg, trees, road, lane = park()
    back_leg, legs, upper = rider()
    crank = f'<g><path d="M{BB[0]} {BB[1] - 30} L{BB[0]} {BB[1] + 30}" stroke="{GREY_D}" stroke-width="9" stroke-linecap="round"/><circle cx="{BB[0]}" cy="{BB[1]}" r="18" fill="{GREY_L}"/></g>'
    shadow = f'<ellipse cx="248" cy="782" rx="190" ry="12" fill="{DEEP}" fill-opacity="0.25"/>'
    return svg(VB, g("bg", bg), g("trees", trees), road, g("lane", lane), shadow,
               g("wheelR", wheel(RW, WY, WR)), g("wheelF", wheel(FW, WY, WR)), back_leg, bike_frame(), g("crank", crank),
               g("rider", legs + upper))


# ---------- bạn nhỏ ngồi học ----------
def hoc_bai():
    wall = (f'<rect width="540" height="960" fill="{SAND}"/>'
            f'<rect x="300" y="180" width="200" height="230" rx="10" fill="{WOOD}"/><rect x="314" y="194" width="172" height="202" fill="{SKY_2}"/>'
            + cloud(400, 260, 0.5) + f'<path d="M400 194 L400 396 M314 295 L486 295" stroke="{WOOD}" stroke-width="8"/>')
    me = place(250, 470, 0.9, kid(100, depth=3.0))
    desk = (f'<rect x="0" y="650" width="540" height="40" fill="{WOOD}"/><rect x="0" y="690" width="540" height="270" fill="{WOOD_D}"/>'
            f'<path d="M150 655 Q200 630 250 650 Q300 630 350 655 L350 672 Q300 652 250 668 Q200 652 150 672Z" fill="{W}"/>'
            f'<path d="M250 650 L250 668" stroke="{GREY_L}" stroke-width="3"/>'
            + "".join(f'<path d="M{x} {y} L{x + 70} {y - 8}" stroke="{GREY_L}" stroke-width="3"/>' for x, y in ((165, 655), (165, 662), (270, 650), (270, 657)))
            + f'<rect x="380" y="640" width="90" height="10" rx="5" fill="{Y}" transform="rotate(-12 425 645)"/>')
    lamp = (f'<path d="M50 650 L50 540 L80 490" stroke="{GREY_D}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<rect x="20" y="644" width="60" height="12" rx="6" fill="{GREY_D}"/>'
            f'<path d="M60 465 L125 490 L95 530 Z" fill="{Y}"/>')
    glow = f'<path d="M108 512 L170 650 L80 650 Z" fill="{Y}" fill-opacity="0.25"/>'
    return svg(VB, g("wall", wall), g("kid", me), desk, lamp, g("glow", glow))


S = {"A-DAP-XE": dap_xe(), "A-HOC-BAI": hoc_bai()}
LAYERS = {"A-DAP-XE": ["bg", "trees", "lane", "wheelR", "wheelF", "crank", "rider"], "A-HOC-BAI": ["wall", "kid", "glow"]}
MOTION = {
    "A-DAP-XE": [{"layer": "trees", "recipe": "rise", "dx": -540, "dy": 0, "period_s": 6.0},
                 {"layer": "lane", "recipe": "rise", "dx": -120, "dy": 0, "period_s": 0.5},
                 {"layer": "wheelR", "recipe": "rotate", "center": [RW, WY], "period_s": 0.9},
                 {"layer": "wheelF", "recipe": "rotate", "center": [FW, WY], "period_s": 0.9},
                 {"layer": "crank", "recipe": "rotate", "center": list(BB), "period_s": 0.9},
                 {"layer": "rider", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 0.45}],
    "A-HOC-BAI": [{"layer": "kid", "recipe": "bob", "amp": 5, "ax": 0, "period_s": 2.0},
                  {"layer": "glow", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.6}],
}
