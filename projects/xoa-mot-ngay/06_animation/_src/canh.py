"""Cảnh chân thật (asset kind=scene) cho 'Có nước từng xóa mất 1 ngày khỏi lịch'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình dễ thương.
Vùng chữ trên cùng (y 110–230) để trống; vật chính nằm trong y 230–730. Lớp phủ phòng ngủ dùng chung toạ độ: đầu bạn nhỏ HEAD_C, lịch tường CAL, cửa sổ WIN; tháp đồng hồ TOWER.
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
KID_X, KID_TOP, KID_S = 210, 430, 1.6          # bạn nhỏ ngồi trên giường
HEAD_C = (KID_X, KID_TOP + HR * KID_S)
CAL = (380, 240, 130, 160)                      # lịch tường x, y, w, h
WIN = (40, 230, 170, 190)
TOWER = 270


def wall_cal(x, y, w, h):
    return (f'<rect x="{x + 4}" y="{y + 6}" width="{w}" height="{h}" rx="8" fill="{DEEP}" fill-opacity="0.2"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{W}"/><rect x="{x}" y="{y}" width="{w}" height="{h * 0.24:.0f}" rx="8" fill="{ORANGE}"/>'
            + "".join(f'<circle cx="{x + w * (k + 1) / 5:.0f}" cy="{y}" r="5" fill="{GREY_D}"/>' for k in range(4))
            + "".join(f'<rect x="{x + 12 + c * (w - 24) / 4:.0f}" y="{y + h * 0.34 + r * (h * 0.6) / 4:.0f}" width="{(w - 24) / 4 - 6:.0f}" height="{h * 0.6 / 4 - 6:.0f}" rx="2" fill="{SKY}" fill-opacity="0.6"/>' for r in range(4) for c in range(4)))


def bedroom(night):
    wall = WALL_B if night else SKY
    x, y, w, h = WIN
    sky = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{DEEP}"/><circle cx="{x + 120}" cy="{y + 60}" r="24" fill="{SAND}"/><circle cx="{x + 131}" cy="{y + 52}" r="20" fill="{DEEP}"/>'
           + "".join(f'<circle cx="{x + dx}" cy="{y + dy}" r="2.5" fill="{W}"/>' for dx, dy in ((30, 40), (60, 120), (140, 150), (40, 160), (90, 30)))) if night else (
           f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{SKY_2}"/><circle cx="{x + 120}" cy="{y + 60}" r="28" fill="{Y}"/>' + cloud(x + 60, y + 120, 0.45))
    frame = (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="none" stroke="{W}" stroke-width="10"/>'
             f'<rect x="{x + w / 2 - 5:.0f}" y="{y}" width="10" height="{h}" fill="{W}"/>')
    bed = (f'<rect y="700" width="540" height="260" fill="{WOOD_D}"/>'
           f'<rect x="20" y="610" width="500" height="130" rx="18" fill="{WOOD}"/>'
           f'<rect x="20" y="580" width="500" height="70" rx="22" fill="{BLUE}"/>'
           f'<rect x="20" y="540" width="40" height="220" rx="10" fill="{WOOD_D}"/><rect x="480" y="540" width="40" height="220" rx="10" fill="{WOOD_D}"/>'
           f'<ellipse cx="400" cy="575" rx="60" ry="22" fill="{W}"/>')
    lamp = (f'<rect x="440" y="470" width="60" height="70" rx="6" fill="{WOOD}"/><path d="M450 440 L490 440 L500 470 L440 470Z" fill="{Y if night else SAND}"/>'
            + (f'<circle cx="470" cy="455" r="60" fill="{Y}" fill-opacity="0.18"/>' if night else ""))
    return f'<rect width="540" height="960" fill="{wall}"/>' + sky + frame + wall_cal(*CAL) + bed + lamp


def kid(mood):
    body, arms, hd = figure(KID_X, KID_TOP, KID_S, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood=mood)
    blanket = f'<path d="M60 670 Q210 630 360 670 L360 760 L60 760Z" fill="{BLUE_D}"/>'
    return body + arms + hd, blanket


def phong_ngu():
    k, bl = kid("sleep")
    return svg(VB, g("room", bedroom(True)), g("kid", k, bl))


def phong_sang():
    k, bl = kid("open")
    return svg(VB, g("room", bedroom(False)), g("kid", k, bl))


# ---------- ảnh bìa ----------
def anh_bia():
    bg = f'<rect width="540" height="960" fill="{SAND}"/><rect y="760" width="540" height="200" fill="{SAND_D}"/>'
    page = lambda x, y, w, h, rot, num, fs: (
        f'<g transform="rotate({rot} {x + w / 2} {y + h / 2})"><rect x="{x + 6}" y="{y + 8}" width="{w}" height="{h}" rx="12" fill="{WOOD_D}" fill-opacity="0.25"/>'
        f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="12" fill="{W}"/><rect x="{x}" y="{y}" width="{w}" height="{h * 0.22:.0f}" rx="12" fill="{ORANGE}"/>'
        + "".join(f'<circle cx="{x + w * (k + 1) / 5:.0f}" cy="{y}" r="7" fill="{GREY_D}"/>' for k in range(4))
        + f'<text x="{x + w / 2}" y="{y + h * 0.78:.0f}" font-family="{FONT}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{DEEP}">{num}</text></g>')
    pages = page(36, 380, 130, 150, -14, "29", 80) + page(380, 360, 130, 150, 12, "31", 80) + page(150, 420, 240, 280, 0, "30", 150)
    cross = f'<path d="M180 470 L360 680 M360 470 L180 680" stroke="{ORANGE}" stroke-width="26" stroke-linecap="round"/>'
    band = (f'<rect x="34" y="118" width="420" height="200" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="244" y="204" font-family="{FONT}" font-size="50" font-weight="800" text-anchor="middle" fill="{W}">CÓ NƯỚC XÓA</text>'
            f'<text x="244" y="280" font-family="{FONT}" font-size="50" font-weight="800" text-anchor="middle" fill="{Y}">MẤT 1 NGÀY?</text>')
    return svg(VB, g("picture", bg, pages, cross), g("title", band))


# ---------- đảo Samoa ----------
def fale(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-50 0 Q0 -60 50 0Z" fill="{SAND_D}"/><path d="M-50 0 Q0 -60 50 0" stroke="{WOOD}" stroke-width="4" fill="none"/>'
            + "".join(f'<rect x="{dx - 3}" y="0" width="6" height="34" fill="{WOOD_D}"/>' for dx in (-40, -14, 14, 40)) + f'<rect x="-48" y="32" width="96" height="6" fill="{WOOD}"/></g>')


def palm(x, y, s=1.0, lean=12):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q{lean} -60 {lean * 1.6:.0f} -120" stroke="{WOOD}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            + "".join(f'<path d="M{lean * 1.6:.0f} -120 Q{lean * 1.6 + dx * 0.6:.0f} {-140 + dy} {lean * 1.6 + dx:.0f} {-110 + dy}" stroke="{c}" stroke-width="12" fill="none" stroke-linecap="round"/>'
                      for dx, dy, c in ((-60, 10, LEAF_D), (60, 10, LEAF_D), (-40, -20, LEAF), (45, -24, LEAF), (0, -40, LEAF_D)))
            + f'<circle cx="{lean * 1.6 - 4:.0f}" cy="-114" r="6" fill="{WOOD_D}"/></g>')


def dao_samoa():
    sky = f'<rect width="540" height="960" fill="{SKY_2}"/>'
    clouds = cloud(100, 270, 0.6) + cloud(420, 240, 0.5)
    island = (f'<path d="M-20 600 Q120 380 250 300 Q300 270 350 320 Q470 430 560 600Z" fill="{LEAF_D}"/>'
              f'<path d="M40 600 Q160 470 260 420 Q350 450 470 600Z" fill="{LEAF}"/>'
              f'<path d="M230 310 Q260 290 290 300 L282 330 Q258 320 236 336Z" fill="{MOUNT}"/>')
    sea = f'<rect y="600" width="540" height="360" fill="{BLUE}"/><path d="M0 590 Q270 560 540 590 L540 640 L0 640Z" fill="{SAND}"/>'
    huts = fale(150, 575, 0.8) + fale(380, 580, 0.9)
    palms = palm(60, 600, 1.0) + palm(260, 600, 0.9, -10) + palm(490, 605, 1.1, -14)
    canoe = f'<path d="M300 760 Q360 790 440 760 L430 776 Q360 800 310 776Z" fill="{WOOD}"/><path d="M370 720 L370 770" stroke="{WOOD_D}" stroke-width="4"/>'
    waves = "".join(f'<path d="M{x} {y} q15 -8 30 0 q15 8 30 0" stroke="{W}" stroke-width="4" fill="none" stroke-opacity="0.7"/>' for x, y in ((40, 690), (200, 720), (100, 820), (330, 860), (440, 700), (250, 900)))
    return svg(VB, g("sky", sky), g("clouds", clouds), g("land", island, sea, huts), g("palms", palms), g("canoe", canoe), g("waves", waves))


# ---------- quảng trường tháp đồng hồ ----------
def thap_dong_ho():
    sky = f'<rect width="540" height="960" fill="{DEEP}"/>' + "".join(f'<circle cx="{(k * 89) % 520 + 10}" cy="{(k * 53) % 300 + 230}" r="{1.5 + k % 2}" fill="{W}"/>' for k in range(24))
    ground = f'<rect y="700" width="540" height="260" fill="{GREY_D}"/><rect y="690" width="540" height="20" fill="{GREY}"/>'
    t = TOWER
    tower = (f'<rect x="{t - 50}" y="330" width="100" height="370" fill="{W}"/><rect x="{t - 60}" y="680" width="120" height="24" fill="{GREY_L}"/>'
             f'<path d="M{t - 58} 330 L{t} 230 L{t + 58} 330Z" fill="{ORANGE}"/><rect x="{t - 58}" y="324" width="116" height="14" fill="{GREY_L}"/>'
             f'<circle cx="{t}" cy="400" r="40" fill="{SAND}" stroke="{GREY}" stroke-width="6"/><circle cx="{t}" cy="400" r="70" fill="{Y}" fill-opacity="0.15"/>'
             + "".join(f'<rect x="{t - 30 + k * 22}" y="{480 + r * 70}" width="14" height="40" rx="7" fill="{SKY}"/>' for k in range(3) for r in range(3)))
    hands = f'<path d="M{t} 400 L{t} 366" stroke="{DEEP}" stroke-width="6" stroke-linecap="round"/><path d="M{t} 400 L{t + 2} 376" stroke="{DEEP}" stroke-width="8" stroke-linecap="round"/>'
    second = f'<path d="M{t} 400 L{t} 368" stroke="{ORANGE}" stroke-width="3" stroke-linecap="round"/><circle cx="{t}" cy="400" r="5" fill="{DEEP}"/>'
    palms = palm(70, 700, 1.2) + palm(470, 700, 1.2, -12)
    crowd = ""
    for cx, shirt, hair, style, arm in ((80, BLUE, HAIR, "boy", "wave"), (200, ORANGE, HAIR, "girl", "wave"), (340, LEAF, HAIR, "boy", "lap"), (460, Y, HAIR, "girl", "wave")):
        bd, ar, hd = figure(cx, 640, 0.95, shirt, BLUE_D, hair, style, "sofa", arm, mood="smile")
        crowd += bd + ar + hd
    return svg(VB, g("sky", sky), g("tower", ground, tower, hands), g("second", second), g("palms", palms), g("crowd", crowd))


# ---------- bến cảng container ----------
def ben_cang():
    sky = f'<rect width="540" height="960" fill="{SKY_2}"/>'
    clouds = cloud(120, 260, 0.6) + cloud(400, 300, 0.45)
    sea = f'<rect y="560" width="540" height="400" fill="{BLUE}"/>'
    dock = f'<rect x="0" y="700" width="540" height="260" fill="{GREY}"/><rect x="0" y="700" width="540" height="14" fill="{GREY_D}"/>'
    cols = (ORANGE, BLUE_D, LEAF, Y, WOOD, SKY_D)
    ship = (f'<path d="M40 560 L500 560 L470 640 L70 640Z" fill="{BLUE_D}"/><rect x="420" y="470" width="60" height="90" fill="{W}"/><rect x="430" y="480" width="40" height="14" fill="{SKY}"/>'
            + "".join(f'<rect x="{70 + c * 56}" y="{514 - r * 44}" width="52" height="40" fill="{cols[(r * 3 + c) % 6]}"/>' for r in range(2) for c in range(6)))
    crane = (f'<path d="M110 700 L110 300 L380 300" stroke="{ORANGE}" stroke-width="14" fill="none"/><path d="M110 340 L170 300" stroke="{ORANGE}" stroke-width="8"/>'
             f'<rect x="90" y="690" width="40" height="16" fill="{GREY_D}"/>')
    hook = f'<path d="M300 300 L300 410" stroke="{GREY_D}" stroke-width="4"/><rect x="270" y="410" width="60" height="40" fill="{LEAF}"/>'
    stacks = "".join(f'<rect x="{300 + c * 62}" y="{660 - r * 44}" width="58" height="40" fill="{cols[(r + c * 2) % 6]}"/>' for r in range(2) for c in range(4))
    return svg(VB, g("sky", sky), g("clouds", clouds), g("sea", sea), g("ship", ship), g("port", dock, stacks, crane), g("hook", hook))


# ---------- cửa hàng ----------
def cua_hang():
    wall = f'<rect width="540" height="960" fill="{SAND}"/><rect y="760" width="540" height="200" fill="{WOOD_D}"/>'
    cols = (ORANGE, LEAF, BLUE, Y, SKY_D, WOOD)
    shelves = "".join(f'<rect x="30" y="{300 + r * 90}" width="480" height="10" fill="{WOOD}"/>' + "".join(
        f'<rect x="{40 + k * 40}" y="{300 + r * 90 - 44 + (k % 3) * 6}" width="32" height="{44 - (k % 3) * 6}" rx="4" fill="{cols[(k + r) % 6]}"/>' for k in range(12)) for r in range(3))
    fan = f'<path d="M270 200 L270 236" stroke="{GREY_D}" stroke-width="5"/>'
    blades = f'<g><ellipse cx="220" cy="240" rx="50" ry="8" fill="{WOOD_D}"/><ellipse cx="320" cy="240" rx="50" ry="8" fill="{WOOD_D}"/><circle cx="270" cy="240" r="10" fill="{GREY_D}"/></g>'
    owner = figure(150, 470, 1.4, BLUE, BLUE_D, HAIR, "boy", "sofa", "reach", adult=True, mood="smile")
    staff = figure(390, 470, 1.4, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood="smile")
    counter = f'<rect x="0" y="640" width="540" height="40" rx="6" fill="{WOOD}"/><rect x="0" y="680" width="540" height="90" fill="{WOOD_D}"/>'
    env = f'<g><rect x="258" y="560" width="76" height="50" rx="5" fill="{W}"/><path d="M258 562 L296 590 L334 562" stroke="{GREY}" stroke-width="3" fill="none"/></g>'
    return svg(VB, g("room", wall, shelves, fan), g("fan", blades), g("people", owner[0], owner[2], owner[1], staff[0], staff[1], staff[2]), g("counter", counter), g("envelope", env))


# ---------- sinh nhật ----------
def sinh_nhat():
    wall = f'<rect width="540" height="960" fill="{SAND_D}"/><rect y="740" width="540" height="220" fill="{WOOD_D}"/>'
    bunting = f'<path d="M0 230 Q270 290 540 230" stroke="{W}" stroke-width="3" fill="none"/>' + "".join(
        f'<path d="M{x} {230 + 60 * (1 - ((x - 270) / 270) ** 2) * 0.9:.0f} l24 0 l-12 30Z" fill="{c}"/>' for x, c in zip(range(20, 520, 46), (ORANGE, LEAF, BLUE, Y) * 3))
    balloons = "".join(f'<path d="M{x} {y + 46} Q{x - 10} {y + 120} {x + 6} {y + 190}" stroke="{W}" stroke-width="2" fill="none"/><ellipse cx="{x}" cy="{y}" rx="34" ry="44" fill="{c}"/>'
                       for x, y, c in ((70, 330, ORANGE), (130, 300, BLUE), (470, 320, LEAF)))
    table = f'<rect x="20" y="640" width="500" height="26" rx="6" fill="{WOOD}"/><rect x="60" y="666" width="18" height="90" fill="{WOOD}"/><rect x="462" y="666" width="18" height="90" fill="{WOOD}"/>'
    cake = (f'<rect x="300" y="560" width="160" height="80" rx="10" fill="{ORANGE}"/><rect x="320" y="510" width="120" height="56" rx="10" fill="{W}"/>'
            f'<path d="M300 575 q20 14 40 0 q20 14 40 0 q20 14 40 0 q20 14 40 0" stroke="{W}" stroke-width="8" fill="none"/>'
            + "".join(f'<rect x="{350 + k * 26}" y="474" width="10" height="38" rx="3" fill="{BLUE if k % 2 else Y}"/>' for k in range(3)))
    flames = "".join(f'<path d="M{355 + k * 26} 456 Q{348 + k * 26} 468 {355 + k * 26} 474 Q{362 + k * 26} 468 {355 + k * 26} 456Z" fill="{ORANGE}"/>' for k in range(3))
    body, arms, hd = figure(150, 450, 1.4, LEAF, BLUE_D, HAIR, "boy", "sofa", "lap", mood="open")
    cal = wall_cal(400, 330, 110, 130)
    return svg(VB, g("room", wall, bunting, cal), g("balloons", balloons), g("kid", body, arms, hd), g("table", table, cake), g("flames", flames))


# ---------- bến cảng xưa ----------
def ben_cang_xua():
    sky = f'<rect width="540" height="960" fill="{ORANGE}"/><rect y="400" width="540" height="200" fill="{SAND}"/><circle cx="380" cy="520" r="60" fill="{Y}"/>'
    hills = f'<path d="M0 560 Q120 440 260 520 Q380 450 540 540 L540 600 L0 600Z" fill="{LEAF_D}"/>'
    sea = f'<rect y="590" width="540" height="370" fill="{BLUE_D}"/>'
    glints = "".join(f'<path d="M{x} {y} l40 0" stroke="{Y}" stroke-width="4" stroke-linecap="round" stroke-opacity="0.8"/>' for x, y in ((330, 640), (390, 680), (300, 720), (420, 760), (350, 820)))
    ship = (f'<path d="M260 650 L500 650 L470 710 L290 710Z" fill="{WOOD_D}"/><rect x="290" y="636" width="190" height="16" fill="{WOOD}"/>'
            f'<path d="M340 640 L340 360 M430 640 L430 400" stroke="{WOOD_D}" stroke-width="8"/>'
            f'<path d="M346 380 Q410 450 346 600Z" fill="{W}"/><path d="M436 420 Q490 480 436 610Z" fill="{W}"/><path d="M334 380 Q280 470 334 610Z" fill="{W}" fill-opacity="0.9"/>')
    pier = (f'<rect x="0" y="700" width="260" height="26" fill="{WOOD}"/>' + "".join(f'<rect x="{x}" y="726" width="14" height="120" fill="{WOOD_D}"/>' for x in (20, 110, 200))
            + "".join(f'<rect x="{x}" y="{y}" width="50" height="44" fill="{WOOD}" stroke="{WOOD_D}" stroke-width="4"/>' for x, y in ((30, 656), (84, 656), (56, 612)))
            + f'<ellipse cx="170" cy="684" rx="30" ry="18" fill="{SAND_D}"/>')
    palms = palm(60, 560, 1.0) + palm(220, 560, 0.8, -10)
    return svg(VB, g("sky", sky, hills), g("palms", palms), g("sea", sea), g("glints", glints), g("ship", ship), g("pier", pier))


S = {"A-ANH-BIA": anh_bia(), "A-PHONG-NGU": phong_ngu(), "A-PHONG-SANG": phong_sang(), "A-DAO-SAMOA": dao_samoa(),
     "A-THAP-DONG-HO": thap_dong_ho(), "A-BEN-CANG": ben_cang(), "A-CUA-HANG": cua_hang(), "A-SINH-NHAT": sinh_nhat(), "A-BEN-CANG-XUA": ben_cang_xua()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-PHONG-NGU": ["room", "kid"], "A-PHONG-SANG": ["room", "kid"],
          "A-DAO-SAMOA": ["sky", "clouds", "land", "palms", "canoe", "waves"], "A-THAP-DONG-HO": ["sky", "tower", "second", "palms", "crowd"],
          "A-BEN-CANG": ["sky", "clouds", "sea", "ship", "port", "hook"], "A-CUA-HANG": ["room", "fan", "people", "counter", "envelope"],
          "A-SINH-NHAT": ["room", "balloons", "kid", "table", "flames"], "A-BEN-CANG-XUA": ["sky", "palms", "sea", "glints", "ship", "pier"]}
MOTION = {
    "A-PHONG-NGU": [{"layer": "kid", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 2.0}],
    "A-PHONG-SANG": [{"layer": "kid", "recipe": "bob", "amp": 5, "ax": 0, "period_s": 1.2}],
    "A-DAO-SAMOA": [{"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 24, "period_s": 4.0}, {"layer": "palms", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 1.8},
                    {"layer": "canoe", "recipe": "bob", "amp": 8, "ax": 10, "period_s": 1.6}, {"layer": "waves", "recipe": "bob", "amp": 4, "ax": 16, "period_s": 1.2}],
    "A-THAP-DONG-HO": [{"layer": "second", "recipe": "rotate", "center": [TOWER, 400], "period_s": 2.0}, {"layer": "crowd", "recipe": "bob", "amp": 8, "ax": 0, "period_s": 0.7},
                       {"layer": "palms", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 1.8}],
    "A-BEN-CANG": [{"layer": "ship", "recipe": "bob", "amp": 6, "ax": 4, "period_s": 2.0}, {"layer": "hook", "recipe": "bob", "amp": 24, "ax": 0, "period_s": 2.4},
                   {"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 24, "period_s": 4.0}],
    "A-CUA-HANG": [{"layer": "fan", "recipe": "bob", "amp": 0, "ax": 14, "period_s": 0.5}, {"layer": "people", "recipe": "bob", "amp": 5, "ax": 0, "period_s": 1.2},
                   {"layer": "envelope", "recipe": "bob", "amp": 10, "ax": 8, "period_s": 0.9}],
    "A-SINH-NHAT": [{"layer": "balloons", "recipe": "bob", "amp": 12, "ax": 6, "period_s": 2.0}, {"layer": "flames", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.4},
                    {"layer": "kid", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 1.4}],
    "A-BEN-CANG-XUA": [{"layer": "ship", "recipe": "bob", "amp": 8, "ax": 6, "period_s": 2.0}, {"layer": "glints", "recipe": "twinkle", "lo": 0.1, "hi": 1, "period_s": 0.6},
                       {"layer": "palms", "recipe": "bob", "amp": 2, "ax": 6, "period_s": 1.8}],
}


# ---------- hai nơi: trưa và nửa đêm ----------
def hai_noi():
    day = (f'<rect width="540" height="480" fill="{SKY_2}"/>' + cloud(110, 270, 0.5)
           + f'<rect y="420" width="540" height="60" fill="{LEAF_L}"/>'
           + f'<rect x="80" y="330" width="120" height="90" fill="{SAND}"/><path d="M66 334 L140 280 L214 334Z" fill="{ORANGE}"/><rect x="124" y="370" width="30" height="50" fill="{WOOD}"/>'
           + tree(480, 420, 0.7, LEAF_D))
    sun = f'<circle cx="420" cy="290" r="38" fill="{Y}"/>' + "".join(
        f'<path d="M{420 + 50 * math.cos(math.radians(a)):.0f} {290 + 50 * math.sin(math.radians(a)):.0f} L{420 + 70 * math.cos(math.radians(a)):.0f} {290 + 70 * math.sin(math.radians(a)):.0f}" stroke="{Y}" stroke-width="7" stroke-linecap="round"/>' for a in range(0, 360, 45))
    night = (f'<rect y="480" width="540" height="480" fill="{DEEP}"/>' + f'<rect y="880" width="540" height="80" fill="{BLUE_D}"/>'
             + f'<circle cx="430" cy="570" r="30" fill="{SAND}"/><circle cx="443" cy="560" r="26" fill="{DEEP}"/>'
             + f'<rect x="60" y="760" width="150" height="120" fill="{WOOD_D}"/><path d="M46 764 L135 700 L224 764Z" fill="{WOOD}"/><rect x="90" y="790" width="40" height="34" fill="{Y}"/>')
    stars = "".join(f'<circle cx="{(k * 83) % 520 + 10}" cy="{(k * 47) % 200 + 510}" r="{1.5 + k % 2}" fill="{W}"/>' for k in range(18))
    k1 = figure(300, 290, 0.8, ORANGE, BLUE_D, HAIR, "girl", "sofa", "wave", mood="smile")
    k2 = figure(350, 700, 0.9, BLUE, BLUE_D, HAIR, "boy", "sofa", "lap", mood="sleep")
    line = f'<rect y="476" width="540" height="8" fill="{W}"/>'
    return svg(VB, g("day", day), g("sun", sun), g("kid1", k1[0], k1[2], k1[1]), g("night", night), g("stars", stars), g("kid2", k2[0], k2[1], k2[2]), g("line", line))


# ---------- đài thiên văn (không người) ----------
def dai_thien_van():
    sky = f'<rect width="540" height="960" fill="{SKY_2}"/>'
    clouds = cloud(110, 280, 0.55) + cloud(430, 250, 0.45)
    hill = f'<path d="M-20 600 Q270 520 560 600 L560 960 L-20 960Z" fill="{LEAF_L}"/><path d="M-20 760 Q270 700 560 760 L560 960 L-20 960Z" fill="{LEAF}"/>'
    trees = tree(60, 560, 0.9, LEAF_D) + tree(490, 570, 0.8, LEAF_D)
    bld = (f'<rect x="140" y="430" width="260" height="170" fill="{WOOD}"/><rect x="130" y="420" width="280" height="16" fill="{SAND_D}"/>'
           + "".join(f'<rect x="{165 + k * 56}" y="470" width="30" height="50" rx="14" fill="{SAND}"/>' for k in range(4))
           + f'<rect x="250" y="540" width="40" height="60" fill="{WOOD_D}"/>'
           + f'<path d="M270 420 A70 70 0 0 1 410 420Z" fill="{GREY_L}"/><path d="M330 352 L338 352 L345 420 L323 420Z" fill="{GREY}"/>'
           + f'<rect x="166" y="330" width="40" height="90" fill="{WOOD_D}"/><path d="M186 330 L186 270" stroke="{GREY_D}" stroke-width="6"/>')
    ball = f'<circle cx="186" cy="262" r="20" fill="{ORANGE}"/>'
    line = f'<path d="M262 600 L238 960 L262 960 L282 600Z" fill="{Y}"/>'
    return svg(VB, g("sky", sky), g("clouds", clouds), g("land", hill, trees, bld), g("ball", ball), g("line", line))


S.update({"A-HAI-NOI": hai_noi(), "A-DAI-THIEN-VAN": dai_thien_van()})
LAYERS.update({"A-HAI-NOI": ["day", "sun", "kid1", "night", "stars", "kid2", "line"], "A-DAI-THIEN-VAN": ["sky", "clouds", "land", "ball", "line"]})
MOTION.update({
    "A-HAI-NOI": [{"layer": "sun", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 0.8}, {"layer": "kid1", "recipe": "bob", "amp": 8, "ax": 0, "period_s": 0.8},
                  {"layer": "stars", "recipe": "twinkle", "lo": 0.2, "hi": 1, "period_s": 0.9}, {"layer": "kid2", "recipe": "bob", "amp": 4, "ax": 0, "period_s": 2.0}],
    "A-DAI-THIEN-VAN": [{"layer": "clouds", "recipe": "bob", "amp": 2, "ax": 24, "period_s": 4.0}, {"layer": "ball", "recipe": "bob", "amp": 30, "ax": 0, "period_s": 2.0},
                        {"layer": "line", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 0.8}],
})
