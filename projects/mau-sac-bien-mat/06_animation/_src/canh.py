"""Cảnh chân thật (asset kind=scene) cho 'Nhìn chằm chằm 20 giây, màu sắc sẽ biến mất'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng.
Hình thử (A-HINH-THU) là phong cảnh hoàng hôn bị nhoè mạnh, màu nhạt, chấm nhìn FIX đứng yên ở giữa vùng an toàn;
bản xám (A-HINH-XAM) cùng bố cục. Lớp phủ dùng chung toạ độ FIX.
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

FIX = (243, 420)                    # chấm nhìn: x 45 %, y 43,75 % của khung


def fix_dot():
    x, y = FIX
    return f'<circle cx="{x}" cy="{y}" r="17" fill="{W}"/><circle cx="{x}" cy="{y}" r="11" fill="{DEEP}"/>'


def palm_soft(x, y, s, c):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 Q14 -80 22 -170" stroke="{WOOD_D}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            + "".join(f'<ellipse cx="{22 + dx}" cy="{-170 + dy}" rx="70" ry="22" fill="{c}" transform="rotate({rot} {22 + dx} {-170 + dy})"/>'
                      for dx, dy, rot in ((-50, 10, 20), (50, 10, -20), (-30, -20, -25), (34, -22, 25), (0, -30, 90)))
            + "</g>")


def beach(cols, blur, pre="b"):
    """Bãi biển hoàng hôn. cols: dict màu; blur: 0 = sắc nét, khác 0 = nhoè.
    Bản nhoè dựng bằng dải chuyển màu (không dùng bộ lọc nhoè: Chrome vẽ bộ lọc lớn theo từng ô, dễ lộ ô vuông)."""
    c = cols
    if not blur:
        return (f'<rect width="540" height="960" fill="{c["sky2"]}"/>'
                f'<rect width="540" height="230" fill="{c["sky1"]}"/>'
                f'<circle cx="380" cy="360" r="78" fill="{c["sun"]}"/>'
                f'<ellipse cx="120" cy="250" rx="110" ry="34" fill="{c["cloud"]}"/><ellipse cx="420" cy="170" rx="90" ry="28" fill="{c["cloud"]}"/>'
                f'<rect y="440" width="540" height="230" fill="{c["sea1"]}"/><rect y="560" width="540" height="110" fill="{c["sea2"]}"/>'
                f'<ellipse cx="380" cy="470" rx="120" ry="14" fill="{c["sun"]}"/>'
                f'<path d="M-20 660 Q270 610 560 660 L560 960 L-20 960Z" fill="{c["sand"]}"/>'
                f'<path d="M-20 820 Q270 780 560 830 L560 960 L-20 960Z" fill="{c["sand2"]}"/>'
                + palm_soft(40, 760, 1.5, c["leaf"]) + palm_soft(500, 800, 1.3, c["leaf2"]))
    stops = ((0, "sky1"), (0.16, "sky1"), (0.4, "sky2"), (0.47, "sea1"), (0.6, "sea2"), (0.72, "sand"), (1, "sand2"))
    rad = lambda id_, col, op=1: (f'<radialGradient id="{pre}{id_}"><stop offset="0" stop-color="{col}" stop-opacity="{op}"/>'
                                  f'<stop offset="0.45" stop-color="{col}" stop-opacity="{op * 0.6:.2f}"/><stop offset="1" stop-color="{col}" stop-opacity="0"/></radialGradient>')
    defs = ('<defs><linearGradient id="' + pre + 'sky" x1="0" y1="0" x2="0" y2="1">'
            + "".join(f'<stop offset="{o}" stop-color="{c[k]}"/>' for o, k in stops) + '</linearGradient>'
            + rad("sun", c["sun"]) + rad("cl", c["cloud"], 0.8) + rad("lf", c["leaf"]) + rad("lf2", c["leaf2"]) + rad("sea", c["sea2"], 0.7) + '</defs>')
    return (defs + f'<rect width="540" height="960" fill="url(#{pre}sky)"/>'
            f'<ellipse cx="380" cy="360" rx="190" ry="170" fill="url(#{pre}sun)"/>'
            f'<ellipse cx="120" cy="250" rx="200" ry="90" fill="url(#{pre}cl)"/><ellipse cx="420" cy="170" rx="170" ry="80" fill="url(#{pre}cl)"/>'
            f'<ellipse cx="200" cy="600" rx="300" ry="70" fill="url(#{pre}sea)"/>'
            f'<ellipse cx="40" cy="640" rx="200" ry="240" fill="url(#{pre}lf)"/><ellipse cx="510" cy="690" rx="180" ry="220" fill="url(#{pre}lf2)"/>'
            f'<rect width="540" height="960" fill="{W}" fill-opacity="{c.get("veil", 0)}"/>')


COLOR = {"sky1": ORANGE, "sky2": SAND, "sun": SAND, "cloud": SKY, "sea1": BLUE_3, "sea2": BLUE, "sand": SAND_D, "sand2": SAND, "leaf": LEAF, "leaf2": LEAF_L, "veil": 0.28}
GREYS = {"sky1": GREY_L, "sky2": GREY_L, "sun": GREY_L, "cloud": GREY_L, "sea1": GREY, "sea2": GREY, "sand": GREY_L, "sand2": GREY_L, "leaf": GREY, "leaf2": GREY, "veil": 0.35}
SHARP = {"sky1": ORANGE, "sky2": SAND, "sun": "#FFC907", "cloud": W, "sea1": BLUE_3, "sea2": BLUE, "sand": SAND_D, "sand2": SAND, "leaf": LEAF_D, "leaf2": LEAF}


def hinh_thu():
    return svg(VB, g("img", beach(COLOR, 34)), g("dot", fix_dot()))


def hinh_xam():
    return svg(VB, g("img", beach(GREYS, 34, "x")), g("dot", fix_dot()))


# ---------- ảnh bìa: nửa màu, nửa xám ----------
def anh_bia():
    clip = ('<defs><clipPath id="trai"><rect width="243" height="960"/></clipPath>'
            '<clipPath id="phai"><rect x="243" width="297" height="960"/></clipPath></defs>')
    pic = (f'<g clip-path="url(#trai)">{beach(COLOR, 34, "ba")}</g>'
           f'<g clip-path="url(#phai)">{beach(GREYS, 34, "bb")}</g>'
           f'<rect x="240" y="0" width="6" height="960" fill="{W}"/>' + fix_dot())
    band = (f'<rect x="34" y="118" width="420" height="200" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="244" y="204" font-family="{FONT}" font-size="48" font-weight="800" text-anchor="middle" fill="{W}">NHÌN 20 GIÂY,</text>'
            f'<text x="244" y="280" font-family="{FONT}" font-size="48" font-weight="800" text-anchor="middle" fill="{Y}">MÀU BIẾN MẤT?</text>')
    return svg(VB, g("picture", clip, pic), g("title", band))


# ---------- cầm điện thoại gần hơn ----------
def cam_gan():
    room = (f'<rect width="540" height="960" fill="{SKY}"/><rect y="700" width="540" height="260" fill="{WOOD}"/>'
            f'<rect x="330" y="250" width="160" height="200" rx="10" fill="{W}"/><rect x="342" y="262" width="136" height="176" rx="6" fill="{SKY_2}"/>'
            + cloud(400, 360, 0.45) + plant(80, 670, 1.4))
    body, arm, hd = figure(220, 380, 1.9, ORANGE, BLUE_D, HAIR, "girl", "sofa", "phone", mood="open")
    return svg(VB, g("room", room), g("kid", body, hd), g("arm", arm))


# ---------- mẩu giấy trên cánh tay ----------
def pill(x, y, length, w, ang):
    """Ngón tay: hình viên thuốc gốc tại (x, y), dài length, quay ang độ."""
    return f'<rect x="{x}" y="{y - w / 2:.1f}" width="{length}" height="{w}" rx="{w / 2:.1f}" transform="rotate({ang} {x} {y})"/>'


def forearm_hand():
    """Cẳng tay trái đặt ngang bàn, úp lòng bàn tay, nhìn từ trên xuống: cẳng tay thon dần về cổ tay,
    mu bàn tay, ngón cái chếch lên, bốn ngón dài ngắn khác nhau. Vẽ viền một lượt rồi tô một lượt để liền khối."""
    arm = 'M-30 512 C120 516 250 534 330 548 L330 616 C250 626 120 642 -30 652Z'
    back = 'M318 548 C350 538 400 534 432 540 C446 556 448 612 434 630 C400 638 350 634 318 616Z'
    thumb = pill(352, 552, 70, 26, -38)
    fingers = (pill(424, 548, 70, 21, -6) + pill(428, 570, 80, 22, 0) + pill(428, 592, 74, 21, 4) + pill(422, 614, 58, 18, 10))
    shapes = f'<path d="{arm}"/><path d="{back}"/>{thumb}{fingers}'
    outline = f'<g fill="none" stroke="{DEEP}" stroke-opacity="0.35" stroke-width="6" stroke-linejoin="round">{shapes}</g>'
    # khối da: tô màu đậm cả hình, rồi tô màu da lệch lên 8 px trong khuôn hình → mép dưới đậm theo đúng đường viền
    fill = (f'<defs><clipPath id="tay">{shapes}</clipPath></defs><g fill="{SAND_D}">{shapes}</g>'
            f'<g clip-path="url(#tay)"><g fill="{SKIN}" transform="translate(0 -8)">{shapes}</g></g>')
    shade = ""
    nails = "".join(f'<ellipse cx="{x}" cy="{y}" rx="7" ry="6" fill="{W}" fill-opacity="0.45"/>' for x, y in ((483, 541), (497, 570), (491, 597), (469, 624), (402, 512)))
    knuckles = "".join(f'<path d="M{x} {y - 6} q4 6 0 12" stroke="{SAND_D}" stroke-width="3" fill="none" stroke-linecap="round"/>' for x, y in ((452, 546), (456, 570), (454, 593), (446, 615)))
    sleeve = (f'<path d="M-30 500 L96 508 L104 660 L-30 668Z" fill="{ORANGE}"/>'
              f'<path d="M86 506 L100 507 L108 660 L94 661Z" fill="{WOOD}" fill-opacity="0.25"/>')
    return outline + fill + shade + nails + knuckles + sleeve


def canh_tay():
    table = (f'<rect width="540" height="960" fill="{SKY}"/><rect y="380" width="540" height="580" fill="{WOOD}"/><rect y="380" width="540" height="16" fill="{WOOD_D}"/>'
             + "".join(f'<path d="M0 {y} Q270 {y + 14} 540 {y}" stroke="{WOOD_D}" stroke-opacity="0.35" stroke-width="3" fill="none"/>' for y in (470, 730, 840)))
    shadow = (f'<g fill="{DEEP}" fill-opacity="0.18" transform="translate(8 16)"><path d="M-30 512 C120 516 250 534 330 548 L330 616 C250 626 120 642 -30 652Z"/>'
              f'<path d="M318 548 C350 538 400 534 432 540 C470 556 500 600 480 628 C400 638 350 634 318 616Z"/></g>')
    paper = f'<g transform="rotate(-6 200 578)"><rect x="168" y="556" width="64" height="44" rx="3" fill="{W}"/><path d="M178 571 L220 571 M178 583 L210 583" stroke="{GREY_L}" stroke-width="4"/></g>'
    feel = "".join(f'<ellipse cx="200" cy="578" rx="{58 + k * 28}" ry="{40 + k * 20}" fill="none" stroke="{Y}" stroke-width="6" stroke-opacity="{0.95 - k * 0.25:.2f}"/>' for k in range(3))
    return svg(VB, g("table", table, shadow, forearm_hand()), g("paper", paper), g("feel", feel))


# ---------- bãi biển sắc nét, bạn nhỏ nhìn quanh ----------
def bai_bien():
    base = beach(SHARP, 0)
    waves = "".join(f'<path d="M{x} {y} q20 -10 40 0" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round"/>' for x, y in ((60, 500), (200, 530), (330, 600), (120, 620), (440, 520)))
    body, arm, hd = figure(160, 540, 1.35, ORANGE, BLUE_D, HAIR, "girl", "sofa", "wave", mood="smile")
    return svg(VB, g("land", base), g("waves", waves), g("kid", body, arm, hd))


S = {"A-HINH-THU": hinh_thu(), "A-HINH-XAM": hinh_xam(), "A-ANH-BIA": anh_bia(), "A-CAM-GAN": cam_gan(), "A-CANH-TAY": canh_tay(), "A-BAI-BIEN": bai_bien()}
LAYERS = {"A-HINH-THU": ["img", "dot"], "A-HINH-XAM": ["img", "dot"], "A-ANH-BIA": ["picture", "title"], "A-CAM-GAN": ["room", "kid", "arm"],
          "A-CANH-TAY": ["table", "paper", "feel"], "A-BAI-BIEN": ["land", "waves", "kid"]}
MOTION = {
    "A-CAM-GAN": [{"layer": "arm", "recipe": "bob", "amp": 10, "ax": 26, "period_s": 1.6}, {"layer": "kid", "recipe": "bob", "amp": 3, "ax": 0, "period_s": 1.6}],
    "A-CANH-TAY": [{"layer": "feel", "recipe": "twinkle", "lo": 0.0, "hi": 1, "period_s": 1.2}, {"layer": "paper", "recipe": "bob", "amp": 3, "ax": 0, "period_s": 1.2}],
    "A-BAI-BIEN": [{"layer": "waves", "recipe": "bob", "amp": 3, "ax": 18, "period_s": 1.4}, {"layer": "kid", "recipe": "bob", "amp": 4, "ax": 10, "period_s": 1.6}],
}
