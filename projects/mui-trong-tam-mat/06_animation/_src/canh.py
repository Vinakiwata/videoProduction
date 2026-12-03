"""Cảnh chân thật (asset kind=scene) cho 'Mũi bạn luôn trong tầm mắt, nhưng bạn không thấy nó'.
Khung dọc 540×960. Góc nhìn từ mắt (POV) là một căn phòng sắc nét; mũi là khối màu da nhoè (dải chuyển màu, không bộ lọc nhoè)
ở mép dưới trái (mắt phải mở) hoặc mép dưới phải (mắt trái mở). Bạn nhỏ vẽ bằng figure(); mood "wink" = nhắm mắt trái.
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
        if mood == "sleep" or (mood == "wink" and sx == -1):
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


# ---------- góc nhìn từ mắt: căn phòng ----------
def room(wide=False):
    x0, w = (-80, 700) if wide else (0, 540)
    out = (f'<rect x="{x0}" width="{w}" height="960" fill="{SKY}"/>'
           f'<rect x="{x0}" y="690" width="{w}" height="270" fill="{WOOD}"/><rect x="{x0}" y="690" width="{w}" height="14" fill="{WOOD_D}"/>')
    # cửa sổ
    out += (f'<rect x="300" y="200" width="190" height="230" rx="10" fill="{SKY_2}"/>' + cloud(360, 290, 0.5)
            + f'<rect x="300" y="200" width="190" height="230" rx="10" fill="none" stroke="{W}" stroke-width="12"/><rect x="389" y="200" width="12" height="230" fill="{W}"/>')
    # kệ sách
    out += (f'<rect x="40" y="240" width="200" height="14" fill="{WOOD_D}"/><rect x="40" y="380" width="200" height="14" fill="{WOOD_D}"/>'
            + books(52, 240, ((22, 70, BLUE), (18, 60, ORANGE), (26, 80, LEAF), (20, 64, SAND_D), (24, 74, BLUE_D)))
            + books(60, 380, ((26, 76, LEAF_D), (20, 60, ORANGE), (22, 70, BLUE), (18, 56, WOOD))))
    # bàn, đèn, cây
    out += (f'<rect x="120" y="560" width="300" height="20" rx="6" fill="{WOOD_D}"/><rect x="140" y="580" width="16" height="110" fill="{WOOD_D}"/><rect x="384" y="580" width="16" height="110" fill="{WOOD_D}"/>'
            f'<path d="M330 560 L330 470 L370 440" stroke="{GREY_D}" stroke-width="8" fill="none" stroke-linecap="round"/><path d="M350 430 L400 420 L392 462Z" fill="{ORANGE}"/>'
            f'<rect x="170" y="520" width="90" height="40" rx="4" fill="{BLUE_D}"/><rect x="176" y="526" width="78" height="28" rx="2" fill="{SKY_2}"/>'
            + plant(470, 690, 1.6) + (plant(-40, 690, 1.4) + plant(600, 690, 1.3) if wide else ""))
    return out


def nose_blob(side, op=1.0, pre="n"):
    """Mũi nhìn từ mắt: khối nhoè hình nêm ở góc dưới phía trong; mép mũi chạy chéo từ ngang tầm mắt ở rìa xuống dần vào giữa, to dần về phía dưới.
    side 'L' (mắt phải mở, mũi ở mép trái) hoặc 'R' (mắt trái mở, mũi ở mép phải). Dựng bằng chuỗi elip chuyển màu, không bộ lọc nhoè."""
    gid = f"{pre}{side}"
    defs = (f'<defs><radialGradient id="{gid}"><stop offset="0" stop-color="{SKIN}" stop-opacity="{op}"/>'
            f'<stop offset="0.5" stop-color="{SKIN}" stop-opacity="{op * 0.85:.2f}"/><stop offset="1" stop-color="{SKIN}" stop-opacity="0"/></radialGradient>'
            f'<radialGradient id="{gid}d"><stop offset="0" stop-color="{SAND_D}" stop-opacity="{op * 0.8:.2f}"/><stop offset="1" stop-color="{SAND_D}" stop-opacity="0"/></radialGradient></defs>')
    out = ""
    for k in range(9):
        t = k / 8
        x, y, r = -50 + 170 * t, 430 + 560 * t, 60 + 150 * t
        x = x if side == "L" else 540 - x
        out += f'<ellipse cx="{x:.0f}" cy="{y:.0f}" rx="{r:.0f}" ry="{r * 1.15:.0f}" fill="url(#{gid})"/>'
    xs = -40 if side == "L" else 580
    out += f'<ellipse cx="{xs}" cy="920" rx="170" ry="240" fill="url(#{gid}d)"/>'
    return defs + out


def pov(nose=None, wide=False, ball=False, pre="p"):
    parts = [g("world", room(wide))]
    if ball:
        parts.append(g("ball", f'<circle cx="250" cy="330" r="34" fill="{ORANGE}"/><path d="M220 318 Q250 300 280 318 M220 342 Q250 360 280 342" stroke="{W}" stroke-width="5" fill="none"/>'
                               f'<circle cx="250" cy="330" r="56" fill="none" stroke="{Y}" stroke-width="7"/>'))
    if nose in ("L", "R"):
        parts.append(g("nose", nose_blob(nose, 1.0, pre)))
    elif nose == "faint":
        parts.append(g("nose", nose_blob("L", 0.45, pre) + nose_blob("R", 0.45, pre)))
    return svg(VB, *parts)


# ---------- ảnh bìa ----------
def anh_bia():
    band = (f'<rect x="34" y="118" width="420" height="200" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="244" y="204" font-family="{FONT}" font-size="50" font-weight="800" text-anchor="middle" fill="{W}">MŨI LUÔN</text>'
            f'<text x="244" y="280" font-family="{FONT}" font-size="42" font-weight="800" text-anchor="middle" fill="{Y}">TRONG TẦM MẮT?</text>')
    ring = f'<ellipse cx="243" cy="760" rx="150" ry="120" fill="none" stroke="{Y}" stroke-width="8" stroke-dasharray="22 16"/>'
    return svg(VB, g("picture", room(), nose_blob("L", 0.6, "a"), nose_blob("R", 0.6, "a"), ring), g("title", band))


# ---------- bạn nhỏ nhắm một mắt / đeo kính ----------
KX, KTOP, KS = 243, 300, 2.6


def kid_room():
    return (f'<rect width="540" height="960" fill="{SKY}"/><rect y="760" width="540" height="200" fill="{WOOD}"/>'
            f'<rect x="330" y="160" width="170" height="200" rx="10" fill="{SKY_2}"/>' + cloud(390, 240, 0.45)
            + f'<rect x="330" y="160" width="170" height="200" rx="10" fill="none" stroke="{W}" stroke-width="10"/>' + plant(70, 760, 1.5))


def nham_mat():
    body, arm, hd = figure(KX, KTOP, KS, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood="wink")
    return svg(VB, g("room", kid_room()), g("kid", body, arm, hd))


def glasses():
    hr = 34
    ey = KTOP + KS * (hr + 0.12 * hr)
    r = KS * hr * 0.24
    xs = [KX + sx * KS * 0.36 * hr for sx in (-1, 1)]
    lens = "".join(f'<circle cx="{x:.1f}" cy="{ey:.1f}" r="{r:.1f}" fill="{W}" fill-opacity="0.15" stroke="{DEEP}" stroke-width="7"/>' for x in xs)
    bridge = f'<path d="M{xs[0] + r:.1f} {ey:.1f} Q{KX} {ey - 10:.1f} {xs[1] - r:.1f} {ey:.1f}" stroke="{DEEP}" stroke-width="7" fill="none"/>'
    arms = "".join(f'<path d="M{x + sx * r:.1f} {ey:.1f} L{KX + sx * KS * hr * 0.98:.1f} {ey - 6:.1f}" stroke="{DEEP}" stroke-width="7"/>' for x, sx in zip(xs, (-1, 1)))
    return lens + bridge + arms


def kinh():
    body, arm, hd = figure(KX, KTOP, KS, BLUE, BLUE_D, HAIR, "boy", "sofa", "lap", mood="smile")
    return svg(VB, g("room", kid_room()), g("kid", body, arm, hd), g("glasses", glasses()))


S = {"A-ANH-BIA": anh_bia(), "A-POV": pov(), "A-POV-TRAI": pov("L", pre="t"), "A-POV-PHAI": pov("R", pre="f"),
     "A-POV-TROI": pov("L", wide=True, pre="w"), "A-POV-LAP": pov("L", pre="l"), "A-POV-BONG": pov(ball=True), "A-POV-MO": pov("faint", pre="m"),
     "A-NHAM-MAT": nham_mat(), "A-KINH": kinh()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-POV": ["world"], "A-POV-TRAI": ["world", "nose"], "A-POV-PHAI": ["world", "nose"],
          "A-POV-TROI": ["world", "nose"], "A-POV-LAP": ["world", "nose"], "A-POV-BONG": ["world", "ball"], "A-POV-MO": ["world", "nose"],
          "A-NHAM-MAT": ["room", "kid"], "A-KINH": ["room", "kid", "glasses"]}
B = lambda layer, amp, ax, p: {"layer": layer, "recipe": "bob", "amp": amp, "ax": ax, "period_s": p}
T = lambda layer, lo, p: {"layer": layer, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {
    "A-POV": [B("world", 6, 10, 2.4)], "A-POV-TRAI": [B("world", 6, 10, 2.4), T("nose", 0.75, 1.2)], "A-POV-PHAI": [B("world", 6, 10, 2.4), T("nose", 0.75, 1.2)],
    "A-POV-TROI": [B("world", 0, 70, 2.4)], "A-POV-LAP": [T("nose", 0.0, 2.4)], "A-POV-BONG": [B("ball", 60, 140, 2.0)],
    "A-POV-MO": [T("nose", 0.3, 1.4)], "A-NHAM-MAT": [B("kid", 6, 0, 1.4)], "A-KINH": [T("glasses", 0.1, 2.4), B("kid", 4, 0, 1.6)],
}


# ---------- ngón tay sát mũi: nhoè, tách đôi ----------
def finger(cx, op, gid):
    return (f'<defs><linearGradient id="{gid}" x1="0" x2="1"><stop offset="0" stop-color="{SKIN}" stop-opacity="0"/>'
            f'<stop offset="0.3" stop-color="{SKIN}" stop-opacity="{op}"/><stop offset="0.7" stop-color="{SKIN}" stop-opacity="{op}"/>'
            f'<stop offset="1" stop-color="{SKIN}" stop-opacity="0"/></linearGradient></defs>'
            f'<rect x="{cx - 70}" y="380" width="140" height="640" rx="70" fill="url(#{gid})"/>'
            f'<ellipse cx="{cx}" cy="420" rx="40" ry="30" fill="{W}" fill-opacity="{op * 0.25:.2f}"/>')


def ngon_tay():
    return svg(VB, g("world", room()), g("noses", nose_blob("L", 0.45, "g") + nose_blob("R", 0.45, "g")),
               g("fingerL", finger(200, 0.78, "fa")), g("fingerR", finger(290, 0.78, "fb")))


# ---------- nếu não không giấu: vết mờ đặc giữa khung ----------
def pov_chan():
    blob = (f'<defs><radialGradient id="ch"><stop offset="0" stop-color="{SKIN}"/><stop offset="0.6" stop-color="{SKIN}" stop-opacity="0.95"/>'
            f'<stop offset="1" stop-color="{SKIN}" stop-opacity="0"/></radialGradient></defs>'
            f'<ellipse cx="270" cy="900" rx="330" ry="420" fill="url(#ch)"/>')
    return svg(VB, g("world", room()), g("nose", nose_blob("L", 1.0, "c") + nose_blob("R", 1.0, "c") + blob))


S.update({"A-NGON-TAY": ngon_tay(), "A-POV-CHAN": pov_chan()})
LAYERS.update({"A-NGON-TAY": ["world", "noses", "fingerL", "fingerR"], "A-POV-CHAN": ["world", "nose"]})
MOTION.update({"A-NGON-TAY": [B("fingerL", 0, 16, 1.2), B("fingerR", 0, 16, 1.2), B("world", 4, 6, 2.4)],
               "A-POV-CHAN": [B("world", 6, 10, 2.4), T("nose", 0.8, 1.2)]})
