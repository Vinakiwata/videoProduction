"""Cảnh chân thật (asset kind=scene) cho 'Mắt bạn có một lỗ thủng, và não đang giấu nó đi'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình dễ thương.
Vùng chữ trên cùng (y 110–230) để trống; vật chính nằm trong y 230–730. Lớp phủ dùng chung toạ độ: mắt bạn nhỏ EYE_R, chỗ mù POV_SPOT, hai mẩu giấy PAPER_L/PAPER_R.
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
KID_X, KID_TOP, KID_S = 230, 400, 1.7           # bạn nhỏ ngồi sau bàn học
EYE_R = (KID_X + 0.36 * HR * KID_S, KID_TOP + (HR + 0.12 * HR) * KID_S)   # mắt bên phải người xem
POV_SPOT = (392, 468, 74)                       # chỗ mù trong khung cảnh nhìn (x, y, r)
PAPER_L, PAPER_R, PAPER_RAD = (275, 372), (445, 400), 38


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


# ---------- phòng học: bạn nhỏ nhìn thẳng ----------
def phong_nhin():
    wall = f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{WOOD_D}"/>'
    win_bg = f'<rect x="330" y="230" width="180" height="200" rx="12" fill="{SKY_2}"/>' + cloud(380, 280, 0.45)
    outside = tree(450, 360, 0.75, LEAF) + tree(370, 380, 0.6, LEAF_D)
    win_fr = (f'<rect x="330" y="230" width="180" height="200" rx="12" fill="none" stroke="{W}" stroke-width="10"/>'
              f'<rect x="415" y="230" width="10" height="200" fill="{W}"/><rect x="330" y="325" width="180" height="10" fill="{W}"/>')
    shelf = (f'<rect x="30" y="300" width="160" height="12" fill="{WOOD}"/>'
             + books(40, 300, ((16, 54, ORANGE), (14, 46, LEAF), (18, 58, BLUE), (14, 40, SAND_D), (16, 50, LEAF_D)))
             + plant(160, 270, 0.9))
    body, arms, hd = figure(KID_X, KID_TOP, KID_S, LEAF, BLUE_D, HAIR, "boy", "sofa", "lap", mood="smile")
    desk = (f'<rect x="0" y="600" width="540" height="34" rx="8" fill="{WOOD}"/><rect x="0" y="634" width="540" height="70" fill="{WOOD_D}"/>'
            f'<rect x="60" y="572" width="90" height="30" rx="4" fill="{W}"/><rect x="66" y="576" width="78" height="22" rx="2" fill="{SAND}"/>'
            f'<rect x="400" y="556" width="34" height="46" rx="6" fill="{ORANGE}"/>'
            + "".join(f'<rect x="{406 + k * 9}" y="{528 + k * 4}" width="5" height="34" rx="2" fill="{c}"/>' for k, c in enumerate((BLUE, Y, LEAF))))
    return svg(VB, g("room", wall, win_bg), g("outside", outside), g("frame", win_fr, shelf), g("kid", body, hd, arms), g("desk", desk))


# ---------- khung cảnh bạn nhỏ nhìn (góc nhìn thứ nhất) ----------
def khung_nhin():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="720" width="540" height="240" fill="{WOOD_D}"/>'
    sky = f'<rect x="40" y="230" width="270" height="360" rx="14" fill="{SKY_2}"/><rect x="40" y="480" width="270" height="110" fill="{LEAF_L}"/>'
    clouds = cloud(110, 290, 0.6) + cloud(240, 330, 0.45)
    trees = tree(90, 470, 0.9, LEAF_D) + tree(200, 490, 0.7, LEAF) + tree(280, 480, 0.8, LEAF_D)
    frame = (f'<rect x="40" y="230" width="270" height="360" rx="14" fill="none" stroke="{W}" stroke-width="12"/>'
             f'<rect x="169" y="230" width="12" height="360" fill="{W}"/><rect x="40" y="404" width="270" height="12" fill="{W}"/>')
    curtain = (f'<path d="M300 210 Q330 360 304 520 Q318 600 350 620 L370 620 Q350 420 372 210Z" fill="{ORANGE}"/>'
               f'<rect x="28" y="206" width="360" height="12" rx="6" fill="{WOOD}"/>')
    cx, cy = 460, 290
    clock = f'<circle cx="{cx}" cy="{cy}" r="52" fill="{W}" stroke="{WOOD}" stroke-width="8"/>' + "".join(
        f'<circle cx="{cx + 40 * math.cos(math.radians(a)):.1f}" cy="{cy + 40 * math.sin(math.radians(a)):.1f}" r="3.5" fill="{WOOD_D}"/>' for a in range(0, 360, 30))
    hands = f'<path d="M{cx} {cy} L{cx} {cy - 38}" stroke="{ORANGE}" stroke-width="5" stroke-linecap="round"/><circle cx="{cx}" cy="{cy}" r="6" fill="{WOOD_D}"/>'
    hour = f'<path d="M{cx} {cy} L{cx + 24} {cy + 8}" stroke="{WOOD_D}" stroke-width="7" stroke-linecap="round"/>'
    shelf = (f'<rect x="350" y="430" width="170" height="12" fill="{WOOD}"/><rect x="350" y="540" width="170" height="12" fill="{WOOD}"/>'
             + books(358, 430, ((16, 56, BLUE), (14, 48, ORANGE), (18, 60, LEAF), (14, 44, BLUE_D)))
             + plant(480, 400, 0.9)
             + books(358, 540, ((18, 52, LEAF_D), (14, 46, SAND_D), (16, 58, ORANGE)))
             + f'<rect x="440" y="500" width="60" height="40" rx="6" fill="{BLUE}"/><circle cx="470" cy="520" r="12" fill="{W}"/>')
    desk = (f'<rect x="0" y="680" width="540" height="40" rx="8" fill="{WOOD}"/>'
            f'<rect x="120" y="636" width="36" height="46" rx="6" fill="{BLUE}"/>'
            + "".join(f'<rect x="{126 + k * 9}" y="{608 + k * 4}" width="5" height="34" rx="2" fill="{c}"/>' for k, c in enumerate((ORANGE, Y, LEAF)))
            + f'<rect x="250" y="650" width="150" height="30" rx="4" fill="{W}"/><rect x="258" y="655" width="134" height="20" rx="2" fill="{SKY}"/>')
    return svg(VB, g("room", wall, sky), g("clouds", clouds), g("trees", trees), g("frame", frame, shelf, clock, hour),
               g("hands", hands), g("curtain", curtain), g("desk", desk))


# ---------- bầu trời đêm ----------
def bau_troi():
    sky = f'<rect width="540" height="960" fill="{DEEP}"/><rect y="560" width="540" height="400" fill="{BLUE_D}"/>'
    stars = "".join(f'<circle cx="{(k * 97) % 520 + 10}" cy="{(k * 61) % 380 + 230}" r="{2 + k % 3}" fill="{W}"/>' for k in range(30))
    moon = f'<circle cx="80" cy="270" r="24" fill="{SAND}"/><circle cx="72" cy="264" r="5" fill="{SAND_D}"/>'
    hills = (f'<path d="M0 680 Q140 600 300 650 Q420 690 540 630 L540 960 L0 960Z" fill="{MOUNT}"/>'
             f'<path d="M0 740 Q200 680 540 730 L540 960 L0 960Z" fill="{LEAF_D}"/>'
             + "".join(f'<path d="M{x} {y} L{x - 18} {y + 44} L{x + 18} {y + 44}Z" fill="{DEEP}"/>' for x, y in ((420, 640), (448, 630), (476, 644))))
    house = (f'<rect x="300" y="690" width="70" height="50" fill="{WOOD}"/><path d="M290 692 L335 656 L380 692Z" fill="{WOOD_D}"/>'
             f'<rect x="316" y="704" width="20" height="18" fill="{Y}"/>')
    body, arms, hd = figure(150, 670, 0.9, ORANGE, BLUE_D, HAIR, "girl", "floor", "lap", mood="open")
    return svg(VB, g("sky", sky), g("stars", stars), g("moon", moon), g("land", hills, house), g("kid", body, hd, arms))


# ---------- phòng xưa (Mariotte, không có người) ----------
def phong_xua():
    wall = f'<rect width="540" height="960" fill="{GREY_L}"/>' + "".join(
        f'<rect x="{(c * 90 + (45 if r % 2 else 0)) - 45}" y="{200 + r * 50}" width="86" height="46" rx="4" fill="{SAND}" fill-opacity="0.45"/>' for r in range(10) for c in range(8))
    win = (f'<path d="M50 470 L50 300 Q50 230 110 230 Q170 230 170 300 L170 470Z" fill="{SKY}"/>'
           + "".join(f'<rect x="{x}" y="230" width="7" height="240" fill="{WOOD_D}"/>' for x in (88, 128))
           + f'<path d="M50 470 L50 300 Q50 230 110 230 Q170 230 170 300 L170 470Z" fill="none" stroke="{WOOD_D}" stroke-width="10"/>')
    table = (f'<rect x="20" y="600" width="500" height="28" rx="6" fill="{WOOD}"/><rect x="40" y="628" width="24" height="200" fill="{WOOD_D}"/>'
             f'<rect x="476" y="628" width="24" height="200" fill="{WOOD_D}"/><rect y="830" width="540" height="130" fill="{WOOD_D}"/>')
    things = (f'<rect x="300" y="560" width="120" height="40" rx="4" fill="{ORANGE}"/><rect x="306" y="528" width="104" height="32" rx="4" fill="{BLUE_D}"/>'
              f'<path d="M150 598 L260 590 L262 600 L150 600Z" fill="{SAND}"/>'
              f'<path d="M180 590 Q230 520 250 480 Q240 540 196 592Z" fill="{W}"/><path d="M196 592 L250 482" stroke="{GREY}" stroke-width="2"/>'
              f'<rect x="440" y="520" width="34" height="80" rx="4" fill="{SAND}"/><rect x="430" y="596" width="54" height="8" rx="3" fill="{GREY_D}"/>')
    glow = f'<circle cx="457" cy="500" r="160" fill="{Y}" fill-opacity="0.22"/><circle cx="457" cy="500" r="95" fill="{Y}" fill-opacity="0.28"/>'
    flame = f'<path d="M457 470 Q446 492 452 506 Q457 514 462 506 Q468 492 457 470Z" fill="{ORANGE}"/><path d="M457 486 Q452 498 455 506 Q457 510 459 506 Q462 498 457 486Z" fill="{Y}"/>'
    return svg(VB, g("room", wall, win, table, things), g("glow", glow), g("flame", flame))


# ---------- đại sảnh cung điện (không có người) ----------
def cung_dien():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="560" width="540" height="90" fill="{SAND_D}"/>'
    floor = f'<rect y="650" width="540" height="310" fill="{WOOD}"/>' + "".join(
        f'<rect x="{c * 60}" y="{650 + r * 50}" width="60" height="50" fill="{SAND_D}"/>' for r in range(7) for c in range(9) if (r + c) % 2 == 0)
    frames = "".join(f'<rect x="{x}" y="280" width="90" height="120" rx="6" fill="{BLUE_D}" stroke="{Y}" stroke-width="10"/><path d="M{x + 10} {380} Q{x + 45} {320} {x + 80} {380}" fill="{LEAF_D}"/>' for x in (120, 330))
    papers = "".join(f'<circle cx="{x}" cy="{y}" r="22" fill="{W}"/>' for x, y in ((235, 470), (330, 484)))
    curt = (f'<path d="M0 200 L110 200 Q70 450 120 700 L0 700Z" fill="{ORANGE}"/><path d="M540 200 L430 200 Q470 450 420 700 L540 700Z" fill="{ORANGE}"/>'
            f'<path d="M30 200 Q20 450 50 700" stroke="{WOOD}" stroke-width="6" stroke-opacity="0.4" fill="none"/><path d="M510 200 Q520 450 490 700" stroke="{WOOD}" stroke-width="6" stroke-opacity="0.4" fill="none"/>'
            f'<rect y="190" width="540" height="22" fill="{Y}"/>')
    ch_x = 270
    chand = (f'<path d="M{ch_x} 212 L{ch_x} 250" stroke="{Y}" stroke-width="5"/><path d="M{ch_x - 70} 262 Q{ch_x} 300 {ch_x + 70} 262" stroke="{Y}" stroke-width="8" fill="none"/>'
             + "".join(f'<rect x="{ch_x + dx - 4}" y="238" width="8" height="26" fill="{W}"/>' for dx in (-60, -30, 0, 30, 60)))
    lights = "".join(f'<circle cx="{ch_x + dx}" cy="232" r="9" fill="{Y}"/><circle cx="{ch_x + dx}" cy="232" r="20" fill="{Y}" fill-opacity="0.3"/>' for dx in (-60, -30, 0, 30, 60))
    return svg(VB, g("hall", wall, floor, frames, papers, curt, chand), g("lights", lights))


# ---------- đáy biển có bạch tuộc ----------
def day_bien():
    water = f'<rect width="540" height="960" fill="{BLUE_D}"/><rect y="0" width="540" height="400" fill="{BLUE}"/><rect y="0" width="540" height="200" fill="{BLUE_3}"/>'
    rays = "".join(f'<path d="M{x} 0 L{x + 60} 0 L{x + 180} 800 L{x + 120} 800Z" fill="{W}" fill-opacity="0.10"/>' for x in (40, 230, 400))
    sand = f'<path d="M0 800 Q270 760 540 800 L540 960 L0 960Z" fill="{SAND}"/><ellipse cx="190" cy="800" rx="130" ry="44" fill="{GREY_D}"/><ellipse cx="460" cy="810" rx="70" ry="30" fill="{GREY}"/>'
    weed = "".join(f'<path d="M{x} 820 Q{x - 20} {760} {x} {700} Q{x + 20} {650} {x} {600}" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>' for x, c in ((420, LEAF), (450, LEAF_D), (490, LEAF), (60, LEAF_D)))
    ox, oy = 190, 680
    tent = "".join(f'<path d="M{ox + dx} {oy + 40} Q{ox + dx * 2.2} {oy + 90} {ox + dx * 2.8 + 12} {oy + 78}" stroke="{ORANGE}" stroke-width="18" fill="none" stroke-linecap="round"/>' for dx in (-45, -28, -12, 4, 18, 34, 48))
    octo = (tent + f'<ellipse cx="{ox}" cy="{oy}" rx="78" ry="70" fill="{ORANGE}"/>'
            + "".join(f'<circle cx="{ox + sx * 28}" cy="{oy + 6}" r="20" fill="{W}"/><circle cx="{ox + sx * 28 + 4}" cy="{oy + 10}" r="10" fill="{DEEP}"/><circle cx="{ox + sx * 28 + 7}" cy="{oy + 5}" r="3.5" fill="{W}"/>' for sx in (-1, 1))
            + f'<path d="M{ox - 10} {oy + 36} Q{ox} {oy + 44} {ox + 10} {oy + 36}" stroke="{WOOD_D}" stroke-width="4" fill="none" stroke-linecap="round"/>'
            + "".join(f'<circle cx="{ox + dx}" cy="{oy - 30 + dy}" r="7" fill="{SAND}" fill-opacity="0.6"/>' for dx, dy in ((-30, 0), (20, -14), (40, 8))))
    bubbles = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{W}" stroke-width="3"/>' for x, y, r in ((260, 560, 10), (280, 470, 7), (250, 380, 12), (470, 520, 8), (110, 420, 9), (300, 300, 6), (120, 600, 7)))
    return svg(VB, g("water", water), g("rays", rays), g("bed", sand), g("weed", weed), g("octo", octo), g("bubbles", bubbles))


# ---------- ảnh bìa ----------
def anh_bia():
    bg = f'<rect width="540" height="960" fill="{SAND}"/><rect y="640" width="540" height="320" fill="{SAND_D}"/>'
    ex, ey = 270, 470
    eye = (f'<path d="M{ex - 200} {ey} Q{ex} {ey - 190} {ex + 200} {ey} Q{ex} {ey + 170} {ex - 200} {ey}Z" fill="{W}" stroke="{DEEP}" stroke-width="10"/>'
           f'<circle cx="{ex}" cy="{ey}" r="98" fill="{BLUE}"/><circle cx="{ex}" cy="{ey}" r="66" fill="{BLUE_D}"/><circle cx="{ex}" cy="{ey}" r="44" fill="{DEEP}"/>'
           f'<circle cx="{ex + 30}" cy="{ey - 32}" r="20" fill="{W}"/><circle cx="{ex - 26}" cy="{ey + 30}" r="8" fill="{W}"/>'
           + "".join(f'<path d="M{ex + dx} {ey - 100 - abs(dx) * 0.1 + abs(dx) ** 2 / 800:.1f} l{dx * 0.12:.1f} -40" stroke="{DEEP}" stroke-width="9" stroke-linecap="round"/>' for dx in (-140, -90, -40, 10, 60, 110, 150)))
    mx, my, mr = 270, 770, 88
    retina = (f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="{ORANGE}"/>'
              + "".join(f'<path d="M{mx - 24} {my} Q{mx - 24 + 60 * math.cos(math.radians(a))} {my + 40 * math.sin(math.radians(a))} {mx - 24 + 100 * math.cos(math.radians(a)):.1f} {my + 90 * math.sin(math.radians(a)):.1f}" stroke="{WOOD}" stroke-width="5" fill="none"/>' for a in (-60, -20, 20, 60, 150, 200))
              + f'<circle cx="{mx - 24}" cy="{my}" r="24" fill="{SAND}"/>'
              + f'<circle cx="{mx}" cy="{my}" r="{mr}" fill="none" stroke="{Y}" stroke-width="14"/><path d="M{mx + 64} {my + 62} L{mx + 120} {my + 118}" stroke="{Y}" stroke-width="20" stroke-linecap="round"/>')
    band = (f'<rect x="34" y="118" width="420" height="200" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'   # trong vùng an toàn x 33–453
            f'<text x="244" y="204" font-family="{FONT}" font-size="52" font-weight="800" text-anchor="middle" fill="{W}">MẮT BẠN CÓ</text>'
            f'<text x="244" y="280" font-family="{FONT}" font-size="43" font-weight="800" text-anchor="middle" fill="{Y}">MỘT LỖ THỦNG?</text>')
    return svg(VB, g("picture", bg, eye, retina), g("title", band))


S = {"A-ANH-BIA": anh_bia(), "A-PHONG-NHIN": phong_nhin(), "A-KHUNG-NHIN": khung_nhin(), "A-BAU-TROI": bau_troi(),
     "A-PHONG-XUA": phong_xua(), "A-CUNG-DIEN": cung_dien(), "A-DAY-BIEN": day_bien()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-PHONG-NHIN": ["room", "outside", "frame", "kid", "desk"],
          "A-KHUNG-NHIN": ["room", "clouds", "trees", "frame", "hands", "curtain", "desk"],
          "A-BAU-TROI": ["sky", "stars", "moon", "land", "kid"], "A-PHONG-XUA": ["room", "glow", "flame"],
          "A-CUNG-DIEN": ["hall", "lights"], "A-DAY-BIEN": ["water", "rays", "bed", "weed", "octo", "bubbles"]}
MOTION = {
    "A-PHONG-NHIN": [{"layer": "outside", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 2.0},
                     {"layer": "kid", "recipe": "bob", "amp": 5, "ax": 0, "period_s": 1.4}],
    "A-KHUNG-NHIN": [{"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 26, "period_s": 4.0},
                     {"layer": "trees", "recipe": "bob", "amp": 3, "ax": 8, "period_s": 1.6},
                     {"layer": "curtain", "recipe": "bob", "amp": 2, "ax": 10, "period_s": 1.8},
                     {"layer": "hands", "recipe": "rotate", "center": [460, 290], "period_s": 6.0}],
    "A-BAU-TROI": [{"layer": "stars", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.9},
                   {"layer": "kid", "recipe": "bob", "amp": 3, "ax": 0, "period_s": 1.6}],
    "A-PHONG-XUA": [{"layer": "glow", "recipe": "twinkle", "lo": 0.0, "hi": 1, "period_s": 0.5},
                    {"layer": "flame", "recipe": "bob", "amp": 6, "ax": 4, "period_s": 0.4}],
    "A-CUNG-DIEN": [{"layer": "lights", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.7}],
    "A-DAY-BIEN": [{"layer": "rays", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 1.2},
                   {"layer": "weed", "recipe": "bob", "amp": 2, "ax": 12, "period_s": 1.8},
                   {"layer": "octo", "recipe": "bob", "amp": 12, "ax": 0, "period_s": 1.6},
                   {"layer": "bubbles", "recipe": "rise", "dx": 0, "dy": -400, "period_s": 4.0}],
}
