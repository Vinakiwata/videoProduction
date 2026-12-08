"""Cảnh chân thật (asset kind=scene) cho 'Não bạn sẽ nghe thấy một câu không hề có thật' (hàm người, mặt, tóc chép từ giong-ghi-am).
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


LEAF_D = "#2F7A3A"
VB = "0 0 540 960"
HR = 34


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def bedroom():
    wall = f'<rect width="540" height="960" fill="{WALL_B}"/><rect y="700" width="540" height="260" fill="{WOOD_D}"/>'
    win = (f'<rect x="330" y="240" width="170" height="190" rx="14" fill="{DEEP}"/>'
           f'<circle cx="440" cy="300" r="26" fill="{SAND}"/><circle cx="452" cy="292" r="22" fill="{DEEP}"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="2.4" fill="{W}"/>' for x, y in ((360, 280), (395, 340), (470, 380), (372, 400), (420, 262)))
           + f'<rect x="330" y="240" width="170" height="190" rx="14" fill="none" stroke="{W}" stroke-width="10"/>'
           f'<rect x="410" y="240" width="10" height="190" fill="{W}"/>')
    shelf = (f'<rect x="30" y="250" width="150" height="12" fill="{WOOD}"/><rect x="30" y="330" width="150" height="12" fill="{WOOD}"/>'
             + "".join(f'<rect x="{x}" y="{262 - h}" width="16" height="{h}" fill="{c}"/>' for x, h, c in ((40, 50, ORANGE), (58, 42, LEAF), (76, 54, BLUE), (96, 38, SAND_D), (118, 48, LEAF_D)))
             + "".join(f'<rect x="{x}" y="{330 - h}" width="16" height="{h}" fill="{c}"/>' for x, h, c in ((44, 44, BLUE), (62, 52, SAND_D), (82, 40, ORANGE), (130, 46, LEAF))))
    bed = (f'<rect x="20" y="590" width="500" height="150" rx="18" fill="{WOOD}"/>'
           f'<rect x="20" y="560" width="500" height="70" rx="22" fill="{BLUE}"/>'
           f'<rect x="20" y="520" width="40" height="230" rx="10" fill="{WOOD_D}"/><rect x="480" y="520" width="40" height="230" rx="10" fill="{WOOD_D}"/>'
           f'<ellipse cx="420" cy="555" rx="62" ry="22" fill="{W}"/>')
    return wall + win + shelf + bed


def headphones(hx, hy, r):
    """Tai nghe chụp tai: vòng đầu xanh đậm, hai chụp cam có đệm."""
    return (f'<path d="M{hx - r * 1.08:.1f} {hy + r * 0.05:.1f} Q{hx:.1f} {hy - r * 1.8:.1f} {hx + r * 1.08:.1f} {hy + r * 0.05:.1f}" '
            f'stroke="{DEEP}" stroke-width="{r * 0.22:.1f}" fill="none" stroke-linecap="round"/>'
            + "".join(f'<rect x="{hx + sx * r * 1.08 - r * 0.3:.1f}" y="{hy - r * 0.42:.1f}" width="{r * 0.6:.1f}" height="{r * 0.95:.1f}" rx="{r * 0.25:.1f}" fill="{ORANGE}"/>'
                      f'<rect x="{hx + sx * r * 1.08 - r * 0.3 + (r * 0.36 if sx < 0 else 0):.1f}" y="{hy - r * 0.3:.1f}" width="{r * 0.24:.1f}" height="{r * 0.7:.1f}" rx="{r * 0.1:.1f}" fill="{DEEP}" fill-opacity="0.35"/>' for sx in (-1, 1)))


def phone_screen(e, f):
    return (f'<rect x="{e - 19:.1f}" y="{f - 66:.1f}" width="38" height="68" rx="7" fill="{DEEP}"/>'
            f'<rect x="{e - 15:.1f}" y="{f - 60:.1f}" width="30" height="54" rx="3" fill="{BLUE}"/>')


def girl(cx, top, s, arm, mood):
    """Bạn nhỏ đeo tai nghe. Trả về (thân, tay, đầu+tai nghe), toạ độ tâm đầu, bán kính đầu (toạ độ cảnh)."""
    body, arms, hd = figure(cx, top, s, ORANGE, BLUE_D, HAIR, "girl", "sofa", arm, mood=mood)
    hx, hy, r = cx, top + HR * s, HR * s
    return body, arms, hd + headphones(hx, hy, r), (hx, hy, r)


KID = (230, 360, 2.0)            # cảnh rộng: bạn nhỏ ngồi trên giường
KID_CLOSE = (250, 200, 4.6)      # cảnh gần: đầu và tai nghe chiếm giữa khung, tay giữ tai nghe
PHONE = (230 + 72 * 2.0, 360 + 37 * 2.0)   # giữa màn hình điện thoại trong cảnh rộng


def waves_path(x0, y0, x1, y1, bend=-60):
    mx, my = (x0 + x1) / 2 + bend, (y0 + y1) / 2 - 40
    return f"M{x0:.0f} {y0:.0f} Q{mx:.0f} {my:.0f} {x1:.0f} {y1:.0f}"


def phong():
    body, arms, hd, (hx, hy, r) = girl(*KID, "phone", "open")
    blanket = f'<path d="M60 680 Q230 640 420 680 L420 760 L60 760Z" fill="{BLUE_D}"/>'
    px, py = PHONE
    bars = "".join(f'<rect x="{px - 11 + k * 5:.1f}" y="{py - hh / 2:.1f}" width="3" height="{hh}" rx="1.5" fill="{W}"/>' for k, hh in enumerate((6, 14, 22, 12, 18)))
    ear = (hx + r * 1.1, hy)
    return svg(VB, g("room", bedroom()), g("kid", body, blanket, arms, bars, hd),
               g("waves", flow(waves_path(px, py - 40, ear[0] + 20, ear[1] - 10, 30))))


def phong_gan():
    room = bedroom()
    body, arms, hd, (hx, hy, r) = girl(*KID_CLOSE, "ear", "open")
    notes = "".join(f'<g transform="translate({x} {y}) scale(1.4)"><circle cx="0" cy="0" r="9" fill="{W}"/><rect x="6" y="-34" width="5" height="34" fill="{W}"/>'
                    f'<path d="M11 -34 Q24 -28 20 -16" stroke="{W}" stroke-width="5" fill="none"/></g>' for x, y in ((70, 300), (470, 260), (480, 470)))
    return svg(VB, g("room", room, f'<rect width="540" height="960" fill="{DEEP}" fill-opacity="0.25"/>'), g("kid", body, hd, arms), g("notes", notes))


def bit_tai():
    body, arms, hd, (hx, hy, r) = girl(*KID, "ear", "open")
    blanket = f'<path d="M60 680 Q230 640 420 680 L420 760 L60 760Z" fill="{BLUE_D}"/>'
    rings = "".join(f'<circle cx="{hx}" cy="{hy}" r="{rr}" fill="none" stroke="{c}" stroke-width="7" stroke-opacity="{op}" stroke-dasharray="18 14" stroke-linecap="round"/>'
                    for rr, c, op in ((96, Y, 0.95), (120, ORANGE, 0.8), (144, Y, 0.6)))
    return svg(VB, g("room", bedroom()), g("kid", body, blanket, hd, arms), g("rings", rings))


S = {"A-PHONG": phong(), "A-PHONG-GAN": phong_gan(), "A-BIT-TAI": bit_tai()}
LAYERS = {"A-PHONG": ["room", "kid", "waves"], "A-PHONG-GAN": ["room", "kid", "notes"], "A-BIT-TAI": ["room", "kid", "rings"]}
RIP = {"recipe": "along", "path": "flow", "spacing": 56, "period_s": 0.6, "shape": "ripple", "size": 22, "width": 7, "fade": 0.3, "opacity": 1, "color": W}
MOTION = {
    "A-PHONG": [dict(RIP, layer="waves"), {"layer": "kid", "recipe": "bob", "amp": 6, "ax": 0, "period_s": 1.2}],
    "A-PHONG-GAN": [{"layer": "kid", "recipe": "bob", "amp": 10, "ax": 0, "period_s": 1.0},
                    {"layer": "notes", "recipe": "bob", "amp": 16, "ax": 8, "period_s": 1.4}],
    "A-BIT-TAI": [{"layer": "rings", "recipe": "twinkle", "lo": 0.15, "hi": 1, "period_s": 0.5},
                  {"layer": "kid", "recipe": "bob", "amp": 5, "ax": 4, "period_s": 0.6}],
}
