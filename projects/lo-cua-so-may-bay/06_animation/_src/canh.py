"""Cảnh chân thật (asset kind=scene) cho 'Cửa sổ máy bay có một lỗ thủng, và nó giúp bạn an toàn'.
Khung dọc 540×960. Cửa sổ máy bay nhìn từ trong khoang: vách khoang màu kem, ô cửa bo tròn, mây trôi ngoài kia,
lỗ nhỏ ở mép dưới tấm kính. Bạn nhỏ vẽ bằng figure().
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


# ---------- cửa sổ máy bay nhìn từ trong ----------
def window(cx, cy, w, h, hole_r, pre, fog=False):
    rx = w * 0.42
    x, y = cx - w / 2, cy - h / 2
    clip = f'<defs><clipPath id="{pre}c"><rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}"/></clipPath></defs>'
    frame = (f'<rect x="{x - 26}" y="{y - 26}" width="{w + 52}" height="{h + 52}" rx="{rx + 22}" fill="{GREY_L}"/>'
             f'<rect x="{x - 10}" y="{y - 10}" width="{w + 20}" height="{h + 20}" rx="{rx + 8}" fill="{GREY}"/>')
    sky = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{SKY_2}"/><rect x="{x}" y="{y + h * 0.62}" width="{w}" height="{h * 0.38}" fill="{SKY}"/>'
    clouds = "".join(cloud(cx + dx, cy + dy, s) for dx, dy, s in ((-w * 0.6, -h * 0.2, 0.5), (w * 0.15, h * 0.1, 0.65), (w * 0.8, -h * 0.25, 0.45), (-w * 0.1, h * 0.35, 0.55), (w * 1.3, h * 0.25, 0.5)))
    shade = f'<rect x="{x}" y="{y}" width="{w}" height="{h * 0.16}" fill="{GREY_L}"/><rect x="{cx - 22}" y="{y + h * 0.16 - 10}" width="44" height="10" rx="5" fill="{GREY}"/>'
    glare = f'<path d="M{x + w * 0.2} {y + h * 0.3} L{x + w * 0.4} {y + h * 0.2}" stroke="{W}" stroke-opacity="0.5" stroke-width="10" stroke-linecap="round"/>'
    hole = f'<circle cx="{cx}" cy="{y + h - h * 0.07:.0f}" r="{hole_r}" fill="{DEEP}"/>'
    fogl = f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{W}" fill-opacity="0.75"/>' if fog else ""
    return clip, frame, sky, clouds, shade, glare, hole, fogl, f"url(#{pre}c)"


def cabin(pre, w=230, h=330, cy=420, hole_r=4, fog=False):
    wall = (f'<rect width="540" height="960" fill="{SAND}"/><path d="M0 0 Q270 60 540 0 L540 960 L0 960Z" fill="{SAND}"/>'
            f'<rect y="760" width="540" height="200" fill="{SAND_D}"/><path d="M0 120 Q270 160 540 120" stroke="{SAND_D}" stroke-width="6" fill="none"/>')
    clip, frame, sky, clouds, shade, glare, hole, fogl, cp = window(243, cy, w, h, hole_r, pre, fog)
    parts = [g("wall", wall + clip + frame + f'<g clip-path="{cp}">{sky}</g>'), g("clouds", f'<g clip-path="{cp}">{clouds}</g>'),
             g("pane", f'<g clip-path="{cp}">{shade}{glare}</g>' + hole)]
    if fog:
        parts.append(g("fog", f'<g clip-path="{cp}">{fogl}</g>'))
    return svg(VB, *parts)


HOLE_GAN = (243, round(400 - 520 / 2 + 520 - 520 * 0.07))   # lỗ trong cảnh cận: cy 400, h 520 → y 624


# ---------- máy bay giữa trời cao ----------
def plane(x, y, s, col):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-90 0 Q-90 -14 -70 -14 L80 -14 Q110 -12 120 0 Q110 12 80 14 L-70 14 Q-90 14 -90 0Z" fill="{col}"/>'
            f'<path d="M-10 -10 L-40 -70 L-20 -70 L30 -10Z" fill="{col}"/><path d="M-10 10 L-40 70 L-20 70 L30 10Z" fill="{col}"/>'
            f'<path d="M-80 -10 L-95 -40 L-80 -40 L-60 -10Z" fill="{col}"/></g>')


def bau_troi():
    sky = f'<rect width="540" height="960" fill="{BLUE_D}"/><rect y="300" width="540" height="660" fill="{BLUE}"/><rect y="600" width="540" height="360" fill="{SKY}"/>'
    ground = (f'<rect y="840" width="540" height="120" fill="{LEAF_L}"/><path d="M0 840 L80 800 L150 840 L260 790 L360 840 L460 805 L540 840Z" fill="{LEAF}"/>'
              f'<path d="M100 900 Q270 870 440 920" stroke="{BLUE_3}" stroke-width="10" fill="none"/>')
    clouds = cloud(100, 700, 0.6) + cloud(400, 740, 0.5) + cloud(260, 780, 0.4)
    trail = f'<path d="M0 330 L150 330" stroke="{W}" stroke-opacity="0.6" stroke-width="8" stroke-linecap="round"/>'
    return svg(VB, g("sky", sky, ground), g("clouds", clouds), g("plane", trail, plane(250, 330, 0.9, W)))


# ---------- ngọn núi 2 400 m ----------
def nui():
    sky = f'<rect width="540" height="960" fill="{SKY_2}"/>'
    mt = (f'<path d="M-40 820 L250 300 L560 820Z" fill="{GREY}"/><path d="M250 300 L190 410 L225 395 L250 420 L280 395 L315 410Z" fill="{W}"/>'
          f'<path d="M-40 820 L120 600 L260 820Z" fill="{GREY_D}"/><rect y="800" width="540" height="160" fill="{LEAF}"/>'
          + tree(60, 820, 0.8, LEAF_D) + tree(480, 830, 0.7, LEAF_D))
    flag = f'<path d="M250 300 L250 220" stroke="{WOOD_D}" stroke-width="6"/><path d="M250 222 L300 238 L250 254Z" fill="{ORANGE}"/>'
    return svg(VB, g("sky", sky), g("clouds", cloud(110, 260, 0.5) + cloud(430, 330, 0.45)), g("mt", mt), g("flag", flag))


# ---------- bạn nhỏ cạnh cửa sổ máy bay ----------
def hanh_khach():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="760" width="540" height="200" fill="{SAND_D}"/>'
    clip, frame, sky, clouds, shade, glare, hole, fogl, cp = window(335, 360, 170, 250, 6, "hk")
    seat = f'<rect x="40" y="330" width="250" height="460" rx="60" fill="{BLUE_D}"/><rect x="60" y="300" width="210" height="110" rx="40" fill="{BLUE}"/>'
    body, arm, hd = figure(170, 380, 1.6, ORANGE, BLUE_D, HAIR, "girl", "sofa", "reach", mood="smile")
    return svg(VB, g("wall", wall + clip + frame + f'<g clip-path="{cp}">{sky}</g>'), g("clouds", f'<g clip-path="{cp}">{clouds}</g>'),
               g("pane", f'<g clip-path="{cp}">{shade}{glare}</g>' + hole), g("seat", seat), g("kid", body, hd), g("arm", arm))


# ---------- ảnh bìa: cửa sổ cận + kính lúp soi lỗ ----------
def anh_bia():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="800" width="540" height="160" fill="{SAND_D}"/>'
    clip, frame, sky, clouds, shade, glare, hole, fogl, cp = window(190, 525, 270, 390, 7, "bia")
    hy = round(525 - 195 + 390 - 390 * 0.07)
    lens = (f'<path d="M{190 + 50} {hy + 50} L{190 + 120} {hy + 120}" stroke="{WOOD_D}" stroke-width="22" stroke-linecap="round"/>'
            f'<circle cx="190" cy="{hy}" r="62" fill="{W}" fill-opacity="0.25" stroke="{Y}" stroke-width="12"/>'
            f'<circle cx="190" cy="{hy}" r="16" fill="{DEEP}"/>')
    band = (f'<rect x="34" y="118" width="420" height="190" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="244" y="200" font-family="{FONT}" font-size="42" font-weight="800" text-anchor="middle" fill="{W}">CỬA SỔ MÁY BAY</text>'
            f'<text x="244" y="272" font-family="{FONT}" font-size="54" font-weight="800" text-anchor="middle" fill="{Y}">BỊ THỦNG?</text>')
    return svg(VB, g("picture", wall + clip + frame + f'<g clip-path="{cp}">{sky}{clouds}{shade}{glare}</g>' + lens), g("title", band))


S = {"A-ANH-BIA": anh_bia(), "A-CUA-SO": cabin("a"), "A-CUA-SO-GAN": cabin("b", 360, 520, 400, 8), "A-CUA-SO-SUONG": cabin("c", 360, 520, 400, 8, fog=True),
     "A-BAU-TROI": bau_troi(), "A-NUI": nui(), "A-HANH-KHACH": hanh_khach()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-CUA-SO": ["wall", "clouds", "pane"], "A-CUA-SO-GAN": ["wall", "clouds", "pane"], "A-CUA-SO-SUONG": ["wall", "clouds", "pane", "fog"],
          "A-BAU-TROI": ["sky", "clouds", "plane"], "A-NUI": ["sky", "clouds", "mt", "flag"], "A-HANH-KHACH": ["wall", "clouds", "pane", "seat", "kid", "arm"]}
B = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
T = lambda layer, lo, p: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-CUA-SO": [B("clouds", 4, 60, 3.0)], "A-CUA-SO-GAN": [B("clouds", 4, 80, 3.0)], "A-CUA-SO-SUONG": [B("clouds", 4, 80, 3.0), T("fog", 0.0, 3.0)],
    "A-BAU-TROI": [B("plane", 10, 6, 2.0), B("clouds", 0, 40, 3.0)], "A-NUI": [B("clouds", 2, 40, 3.0), B("flag", 3, 4, 0.8)],
    "A-HANH-KHACH": [B("clouds", 3, 40, 3.0), B("arm", 6, 6, 1.0), B("kid", 3, 0, 1.6)],
}
