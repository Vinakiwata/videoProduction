"""Cảnh chân thật (asset kind=scene) cho 'Vì sao bạn không nhớ gì về lúc mình còn là em bé?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình chung chung.
Vùng chữ trên cùng (y 110–220) để trống tường; vật chính nằm trong y 220–730.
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
    pose: sofa (chân buông) | floor (ngồi xếp bằng). arm (tay phải): lap | wave | reach.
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
        elif kind == "reach":
            pts = [(x0, y_0), (sx * (sw + 26), y0 + tl * 0.45), (sx * (sw + 64), y0 + tl * 0.5)]
        else:
            pts = [(x0, y_0), (sx * (sw + 4), y0 + tl * 0.55), (sx * sw * 0.42, lap_y)]
        (a, b), (c, d), (e, f) = pts
        hand = f'<circle cx="{e:.1f}" cy="{f:.1f}" r="{aw * 0.62:.1f}" fill="{SKIN}"{OUT}/>'
        if kind == "wave":   # bàn tay xoè: 3 ngón
            fingers = [f'M{e:.1f} {f - 4:.1f} L{e + dx:.1f} {f - 22:.1f}' for dx in (-11, -4, 4, 11)]
            hand = (f'<path d="{" ".join(fingers)}" stroke="{DEEP}" stroke-opacity="0.3" stroke-width="{aw * 0.3 + 5:.1f}" stroke-linecap="round"/>'
                    f'<circle cx="{e:.1f}" cy="{f - 4:.1f}" r="{aw * 0.75:.1f}" fill="{SKIN}"{OUT}/>'
                    f'<path d="{" ".join(fingers)}" stroke="{SKIN}" stroke-width="{aw * 0.3:.1f}" stroke-linecap="round"/>')
        return (f'<path d="M{a:.1f} {b:.1f} Q{c:.1f} {d:.1f} {e:.1f} {f:.1f}" stroke="{DEEP}" stroke-opacity="0.22" stroke-width="{aw + 5:.1f}" fill="none" stroke-linecap="round"/>'
                f'<path d="M{a:.1f} {b:.1f} Q{c:.1f} {d:.1f} {e:.1f} {f:.1f}" stroke="{shirt}" stroke-width="{aw:.1f}" fill="none" stroke-linecap="round"/>'
                + hand)

    body = f'<g transform="{T}">' + hair_back(0, hr, hr, style, hair) + legs + torso + neck + arm_path(-1, "lap") + "</g>"
    arm_r = f'<g transform="{T}">' + arm_path(1, arm) + "</g>"
    hd = f'<g transform="{T}">' + head(0, hr, hr, hair, style, mood, back=False) + "</g>"
    return body, arm_r, hd


def baby_lying(hx, hy, r, suit, hair=HAIR, mood="smile"):
    """Em bé nằm ngửa nhìn nghiêng thân, mặt quay ra người xem. Trả về (thân + đầu, chân)."""
    body = (f'<path d="M{hx + r * 0.7:.1f} {hy - r * 0.55:.1f} Q{hx + r * 2.6:.1f} {hy - r * 1.25:.1f} {hx + r * 4.4:.1f} {hy - r * 0.3:.1f} '
            f'Q{hx + r * 4.7:.1f} {hy + r * 0.6:.1f} {hx + r * 4.0:.1f} {hy + r * 0.75:.1f} L{hx + r * 0.8:.1f} {hy + r * 0.75:.1f} Q{hx + r * 0.4:.1f} {hy + r * 0.2:.1f} {hx + r * 0.7:.1f} {hy - r * 0.55:.1f}Z" fill="{suit}"/>'
            f'<circle cx="{hx + r * 2.5:.1f}" cy="{hy - r * 0.35:.1f}" r="{r * 0.28:.1f}" fill="{Y}"/>'
            # tay giơ lên với đồ chơi
            f'<path d="M{hx + r * 1.4:.1f} {hy - r * 0.6:.1f} Q{hx + r * 1.3:.1f} {hy - r * 1.4:.1f} {hx + r * 1.9:.1f} {hy - r * 1.85:.1f}" stroke="{suit}" stroke-width="{r * 0.5:.1f}" fill="none" stroke-linecap="round"/>'
            f'<circle cx="{hx + r * 1.98:.1f}" cy="{hy - r * 1.95:.1f}" r="{r * 0.3:.1f}" fill="{SKIN}"{OUT}/>')
    hd = head(hx, hy, r, hair, "baby", mood)
    fx, fy = hx + r * 4.0, hy - r * 0.2       # hông
    legs = (f'<path d="M{fx:.1f} {fy:.1f} Q{fx + r * 0.3:.1f} {fy - r * 1.4:.1f} {fx + r * 1.35:.1f} {fy - r * 1.4:.1f}" stroke="{suit}" stroke-width="{r * 0.62:.1f}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{fx + r * 1.62:.1f}" cy="{fy - r * 1.42:.1f}" rx="{r * 0.36:.1f}" ry="{r * 0.26:.1f}" fill="{SKIN}"{OUT}/>'
            f'<path d="M{fx:.1f} {fy + r * 0.3:.1f} Q{fx + r * 0.9:.1f} {fy - r * 0.6:.1f} {fx + r * 1.55:.1f} {fy - r * 0.15:.1f}" stroke="{suit}" stroke-width="{r * 0.62:.1f}" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="{fx + r * 1.8:.1f}" cy="{fy - r * 0.08:.1f}" rx="{r * 0.36:.1f}" ry="{r * 0.26:.1f}" fill="{SKIN}"{OUT}/>')
    return body + hd, legs, (fx + r * 1.62, fy - r * 1.42)


def room(wall, floor, floor_y=640):
    return (f'<rect x="0" y="0" width="540" height="{floor_y}" fill="{wall}"/>'
            f'<rect x="0" y="{floor_y}" width="540" height="{960 - floor_y}" fill="{floor}"/>'
            f'<rect x="0" y="{floor_y}" width="540" height="14" fill="{WOOD_D}"/>'
            + "".join(f'<path d="M0 {y} L540 {y}" stroke="{WOOD_D}" stroke-width="3" stroke-opacity="0.5"/>' for y in range(floor_y + 70, 960, 70)))


def window(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{SKY_D}"/>'
            f'<ellipse cx="{x + w * 0.35}" cy="{y + h * 0.35}" rx="{w * 0.18}" ry="{h * 0.08}" fill="{W}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{W}" stroke-width="10"/>'
            f'<path d="M{x + w / 2} {y} L{x + w / 2} {y + h} M{x} {y + h / 2} L{x + w} {y + h / 2}" stroke="{W}" stroke-width="7"/>')


S = {}

# ---------- phòng em bé: nôi, bé nằm, đồ chơi treo nối dây vào chân ----------
def nursery():
    base = room(SKY, WOOD)
    win = window(340, 240, 150, 150)
    crib_back = (f'<rect x="80" y="430" width="380" height="20" rx="8" fill="{SAND_D}"/>'
                 + "".join(f'<rect x="{x}" y="430" width="12" height="190" fill="{SAND_D}"/>' for x in range(96, 450, 36)))
    mattress = f'<rect x="86" y="560" width="368" height="40" rx="14" fill="{W}"/>'
    crib_front = (f'<rect x="70" y="600" width="400" height="22" rx="8" fill="{WOOD}"/>'
                  f'<rect x="70" y="410" width="18" height="250" rx="6" fill="{WOOD}"/><rect x="452" y="410" width="18" height="250" rx="6" fill="{WOOD}"/>')
    baby, legs, foot = baby_lying(150, 528, 36, ORANGE, HAIR, "open")
    legs += f'<path d="M{foot[0]:.1f} {foot[1] - 6:.1f} L330 328" stroke="{Y}" stroke-width="6" stroke-linecap="round"/>'
    mobile = (f'<path d="M452 420 L452 300 Q452 286 438 286 L200 286" stroke="{WOOD}" stroke-width="10" fill="none" stroke-linecap="round"/>'
              + "".join(f'<path d="M{x} 286 L{x} {y}" stroke="{W}" stroke-width="3"/>' for x, y in ((230, 340), (290, 330), (350, 345)))
              + f'<circle cx="230" cy="356" r="20" fill="{LEAF_L}"/><path d="M290 316 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3z" fill="{Y}"/>'
              f'<rect x="334" y="345" width="32" height="32" rx="8" fill="{SKY_D}"/>')
    return svg("0 0 540 960", g("room", base, win, crib_back, mattress), g("baby", baby), g("legs", legs), g("mobile", mobile), g("crib", crib_front))


S["A-PHONG-BE"] = nursery()

# ---------- phòng chụp não ----------
def scanner():
    base = room(GREY_L, GREY)
    lamp = f'<rect x="60" y="250" width="70" height="20" rx="10" fill="{SKY_D}"/><rect x="410" y="250" width="70" height="20" rx="10" fill="{SKY_D}"/>'
    machine = (f'<rect x="150" y="360" width="340" height="360" rx="60" fill="{W}"/>'
               f'<circle cx="320" cy="540" r="112" fill="{GREY_D}"/><circle cx="320" cy="540" r="96" fill="{GREY}"/>')
    bed = f'<rect x="40" y="590" width="330" height="34" rx="14" fill="{SAND_D}"/><rect x="70" y="624" width="24" height="96" fill="{GREY_D}"/>'
    blanket = (f'<path d="M120 600 Q120 552 170 548 L300 548 Q312 576 300 604Z" fill="{BLUE}"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="5" fill="{W}" fill-opacity="0.7"/>' for x, y in ((160, 566), (200, 584), (240, 562), (275, 586))))
    baby = (blanket + head(332, 562, 34, HAIR, "baby", "smile")
            + f'<path d="M296 548 A38 38 0 0 1 368 548" stroke="{ORANGE}" stroke-width="9" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="298" cy="568" rx="11" ry="15" fill="{ORANGE}"/><ellipse cx="366" cy="568" rx="11" ry="15" fill="{ORANGE}"/>')
    screen = (f'<rect x="250" y="430" width="140" height="60" rx="8" fill="{NAVY}"/>')
    fish = f'<ellipse cx="315" cy="460" rx="26" ry="14" fill="{Y}"/><path d="M341 460 l16 -12 0 24z" fill="{Y}"/><circle cx="304" cy="456" r="3" fill="{NAVY}"/>'
    return svg("0 0 540 960", g("room", base, lamp, machine, bed), g("baby", baby), g("screen", screen), g("fish", fish))


S["A-PHONG-CHUP-NAO"] = scanner()

# ---------- phòng khách: mẹ và bé kể chuyện ----------
def living():
    base = room(LEAF_L, WOOD)
    pic = (f'<rect x="300" y="250" width="160" height="130" rx="6" fill="{W}"/><rect x="312" y="262" width="136" height="106" fill="{SKY}"/>'
           f'<path d="M370 360 L378 300 L388 290 L400 296 L392 306 L386 360Z" fill="{Y}"/><circle cx="380" cy="320" r="4" fill="{WOOD}"/>'
           f'<circle cx="384" cy="340" r="5" fill="{WOOD}"/><rect x="340" y="336" width="60" height="24" rx="10" fill="{Y}"/>')
    sofa = (f'<rect x="40" y="470" width="460" height="90" rx="30" fill="{BLUE}"/><rect x="30" y="540" width="480" height="110" rx="30" fill="{BLUE_D}"/>')
    mom_b, mom_arm, mom_h = figure(165, 352, 1.12, SKY_D, GREY_D, HAIR, "mom", "sofa", "lap", adult=True, shoes=WOOD_D)
    kid_b, kid_arm, kid_h = figure(355, 410, 0.92, ORANGE, LEAF, HAIR, "girl", "sofa", "wave", shoes=W, mood="open")
    table = (f'<rect x="380" y="700" width="140" height="18" rx="6" fill="{WOOD_D}"/><rect x="396" y="718" width="14" height="80" fill="{WOOD_D}"/><rect x="490" y="718" width="14" height="80" fill="{WOOD_D}"/>'
             f'<rect x="410" y="664" width="80" height="36" rx="8" fill="{GREY_D}"/><circle cx="432" cy="682" r="9" fill="{GREY_L}"/><circle cx="470" cy="682" r="5" fill="{ORANGE}"/>')
    return svg("0 0 540 960", g("room", base, pic, sofa, table), g("people", mom_b, mom_arm, mom_h, kid_b, kid_h), g("wave", kid_arm))


S["A-PHONG-KHACH"] = living()

# ---------- góc chơi: bé và đồ chơi lạ ----------
def play():
    base = room(SKY, WOOD)
    shelf = (f'<rect x="40" y="300" width="200" height="14" rx="5" fill="{WOOD}"/>'
             f'<rect x="60" y="250" width="40" height="50" rx="8" fill="{ORANGE}"/><circle cx="140" cy="276" r="24" fill="{LEAF_L}"/><rect x="178" y="262" width="44" height="38" rx="6" fill="{Y}"/>')
    rug = f'<ellipse cx="270" cy="760" rx="250" ry="70" fill="{ORANGE}"/><ellipse cx="270" cy="760" rx="200" ry="50" fill="none" stroke="{SAND}" stroke-width="8"/>'
    kid_b, kid_arm, kid_h = figure(150, 470, 1.05, LEAF, BLUE_D, HAIR, "boy", "floor", "reach", mood="open")
    box = (f'<rect x="270" y="560" width="210" height="170" rx="18" fill="{SKY_D}"/><rect x="290" y="580" width="170" height="60" rx="10" fill="{BLUE_D}"/>'
           f'<path d="M440 560 L470 500" stroke="{GREY_D}" stroke-width="12" stroke-linecap="round"/><circle cx="472" cy="496" r="16" fill="{ORANGE}"/>'
           f'<rect x="300" y="660" width="70" height="50" rx="25" fill="{GREY_D}"/>')
    lights = "".join(f'<circle cx="{x}" cy="610" r="14" fill="{c}"/>' for x, c in ((315, Y), (355, LEAF_L), (395, W), (435, ORANGE)))
    return svg("0 0 540 960", g("room", base, shelf, rug, box), g("kid", kid_b, kid_arm, kid_h), g("lights", lights))


S["A-BE-CHOI"] = play()

# ---------- thư viện ----------
def library():
    wall = f'<rect x="0" y="0" width="540" height="960" fill="{WOOD_D}"/>'
    cols = [BLUE, ORANGE, LEAF, Y, SKY_D, GREY_L, SAND_D, BLUE_D]
    shelves, books, moving = [], [], []
    for row, y in enumerate((250, 400, 550)):
        shelves.append(f'<rect x="20" y="{y + 110}" width="500" height="16" rx="4" fill="{WOOD}"/>')
        x = 30
        k = row * 3
        while x < 500:
            w = 22 + (k * 7) % 16
            h = 80 + (k * 13) % 28
            el = f'<rect x="{x}" y="{y + 110 - h}" width="{w}" height="{h}" rx="3" fill="{cols[k % len(cols)]}"/>'
            (moving if k % 5 == 2 else books).append(el)
            x += w + 4
            k += 1
    lamp = f'<path d="M270 0 L270 120" stroke="{GREY_D}" stroke-width="4"/><path d="M220 160 Q270 100 320 160Z" fill="{Y}"/><ellipse cx="270" cy="200" rx="120" ry="40" fill="{Y}" fill-opacity="0.15"/>'
    desk = (f'<rect x="0" y="720" width="540" height="240" fill="{WOOD}"/><rect x="0" y="720" width="540" height="16" fill="{SAND_D}"/>'
            f'<path d="M150 770 L270 790 L390 770 L390 860 L270 880 L150 860Z" fill="{W}"/><path d="M270 790 L270 880" stroke="{GREY_L}" stroke-width="4"/>'
            + "".join(f'<path d="M{x1} {y} L{x2} {y + 4}" stroke="{GREY}" stroke-width="3"/>' for x1, x2, y in ((170, 255, 805), (170, 255, 825), (285, 370, 800), (285, 340, 820)))
            + f'<path d="M340 840 L420 760" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/>')
    return svg("0 0 540 960", g("room", wall, *shelves, *books, lamp, desk), g("moving", *moving))


S["A-THU-VIEN"] = library()

# ---------- ảnh bìa ----------
def cover():
    base = room(SAND, WOOD, 700)
    frames = []
    for (x, y, sz, op) in ((80, 400, 90, 0.9), (380, 380, 100, 0.8), (300, 520, 70, 0.55), (420, 600, 60, 0.35), (60, 560, 64, 0.5)):
        frames.append(f'<g opacity="{op}"><rect x="{x}" y="{y}" width="{sz}" height="{sz * 0.8:.0f}" rx="6" fill="{W}"/>'
                      f'<rect x="{x + 8}" y="{y + 8}" width="{sz - 16}" height="{sz * 0.8 - 16:.0f}" fill="{SKY}"/></g>')
    kid_b, kid_arm, kid_h = figure(185, 452, 1.28, ORANGE, BLUE_D, HAIR, "girl", "floor", "lap")
    bx, by = 268, 648     # gấu bông ngồi sát lòng bé, tránh chỗ Khỉ
    bear = (f'<ellipse cx="{bx}" cy="{by + 30}" rx="40" ry="36" fill="{WOOD}"{OUT}/>'
            + "".join(f'<circle cx="{bx + sx * 26}" cy="{by - 30}" r="11" fill="{WOOD}"/><circle cx="{bx + sx * 26}" cy="{by - 30}" r="5" fill="{SAND_D}"/>' for sx in (-1, 1))
            + f'<circle cx="{bx}" cy="{by - 8}" r="30" fill="{WOOD}"{OUT}/><ellipse cx="{bx}" cy="{by + 2}" rx="13" ry="10" fill="{SAND_D}"/>'
            f'<ellipse cx="{bx}" cy="{by - 2}" rx="5" ry="4" fill="{DEEP}"/><circle cx="{bx - 11}" cy="{by - 14}" r="3.5" fill="{DEEP}"/><circle cx="{bx + 11}" cy="{by - 14}" r="3.5" fill="{DEEP}"/>'
            f'<ellipse cx="{bx}" cy="{by + 38}" rx="20" ry="16" fill="{SAND_D}"/>'
            + "".join(f'<ellipse cx="{bx + sx * 30}" cy="{by + 60}" rx="14" ry="10" fill="{WOOD}"{OUT}/>' for sx in (-1, 1)))
    q = (f'<path d="M410 440 Q410 410 440 410 Q470 410 470 438 Q470 456 446 466 L446 486" stroke="{Y}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<circle cx="446" cy="516" r="11" fill="{Y}"/>')
    band = (f'<rect x="0" y="118" width="540" height="210" fill="{NAVY}" fill-opacity="0.94"/>'
            f'<rect x="0" y="118" width="540" height="6" fill="{Y}"/><rect x="0" y="322" width="540" height="6" fill="{Y}"/>')
    tx = 243
    text = "".join(f'<text x="{tx}" y="{y}" font-family="{FONT}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{col}" '
                   f'stroke="{NAVY}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
                   for s, y, fs, col, sw in (("VÌ SAO BẠN", 182, 44, W, 8), ("KHÔNG NHỚ", 246, 60, Y, 10), ("LÚC LÀ EM BÉ?", 306, 46, W, 8)))
    return svg("0 0 540 960", g("picture", base, *frames, kid_b, kid_arm, kid_h, bear, q, band), g("title", text))


S["A-ANH-BIA"] = cover()

LAYERS = {"A-PHONG-BE": ["room", "baby", "legs", "mobile", "crib"], "A-PHONG-CHUP-NAO": ["room", "baby", "screen", "fish"],
          "A-PHONG-KHACH": ["room", "people", "wave"], "A-BE-CHOI": ["room", "kid", "lights"],
          "A-THU-VIEN": ["room", "moving"], "A-ANH-BIA": ["picture", "title"]}
MOTION = {"A-PHONG-BE": [{"layer": "legs", "recipe": "bob", "amp": 8, "ax": 4, "period_s": 0.8},
                         {"layer": "mobile", "recipe": "bob", "amp": 3, "ax": 8, "period_s": 0.8}],
          "A-PHONG-CHUP-NAO": [{"layer": "fish", "recipe": "bob", "amp": 2, "ax": 10, "period_s": 1.6},
                               {"layer": "baby", "recipe": "bob", "amp": 1.5, "ax": 0, "period_s": 2.4}],
          "A-PHONG-KHACH": [{"layer": "wave", "recipe": "bob", "amp": 6, "ax": 3, "period_s": 0.9}],
          "A-BE-CHOI": [{"layer": "lights", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.8},
                        {"layer": "kid", "recipe": "bob", "amp": 2, "ax": 0, "period_s": 1.6}],
          "A-THU-VIEN": [{"layer": "moving", "recipe": "bob", "amp": 3, "ax": 14, "period_s": 1.6}]}
