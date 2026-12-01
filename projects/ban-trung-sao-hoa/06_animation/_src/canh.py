"""Cảnh chân thật (asset kind=scene) cho 'Hành tinh chạy 24 km/giây, sao tên lửa vẫn bắn trúng?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình dễ thương.
Vùng chữ trên cùng (y 110–220) để trời trống; vật chính nằm trong y 220–730. Sơ đồ quỹ đạo: Mặt Trời (270, 470), quỹ đạo Trái Đất r 140, Sao Hỏa r 215.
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


import math
import random

LEAF_D, MOUNT, SPACE = "#2F7A3A", "#6F879E", "#0A2A66"
VB = "0 0 540 960"


def stars(seed, n, y0=0, y1=960, avoid=None):
    rnd = random.Random(seed)
    out = []
    for _ in range(n):
        x, y = rnd.uniform(6, 534), rnd.uniform(y0, y1)
        if avoid and avoid(x, y):
            continue
        r = rnd.choice((1.4, 1.8, 2.4, 3.2))
        out.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{r}" fill="{W}" fill-opacity="{rnd.uniform(0.5, 1):.2f}"/>')
    return "".join(out)


def sun_disc(cx, cy, r, spots=True):
    s = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{Y}"/>'
    s += f'<circle cx="{cx}" cy="{cy}" r="{r * 0.82:.1f}" fill="{ORANGE}" fill-opacity="0.18"/>'
    if spots:
        s += "".join(f'<circle cx="{cx + dx * r:.1f}" cy="{cy + dy * r:.1f}" r="{rr * r:.1f}" fill="{ORANGE}" fill-opacity="0.35"/>'
                     for dx, dy, rr in ((-0.35, -0.2, 0.08), (0.25, 0.3, 0.06), (0.1, -0.45, 0.05)))
    return s


def glow(cx, cy, r, col=Y):
    return "".join(f'<circle cx="{cx}" cy="{cy}" r="{r * k:.1f}" fill="{col}" fill-opacity="{op}"/>' for k, op in ((1.9, 0.12), (1.5, 0.18), (1.22, 0.25)))


def cloud(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="0" rx="60" ry="22" fill="{W}"/>'
            f'<circle cx="-22" cy="-14" r="24" fill="{W}"/><circle cx="16" cy="-20" r="30" fill="{W}"/></g>')


def hill_sky(top=SKY_D, mid=SKY, low=SAND):
    return (f'<rect width="540" height="960" fill="{top}"/><rect y="330" width="540" height="300" fill="{mid}"/>'
            f'<rect y="540" width="540" height="120" fill="{low}" fill-opacity="0.8"/>')


def hills():
    return (f'<path d="M0 610 Q120 560 260 600 Q400 560 540 590 L540 960 L0 960Z" fill="{LEAF_L}"/>'
            f'<path d="M0 700 Q140 640 280 668 Q420 700 540 660 L540 960 L0 960Z" fill="{LEAF}"/>'
            f'<path d="M0 830 Q200 790 540 820 L540 960 L0 960Z" fill="{LEAF_D}"/>')


def tree(x, base):
    return (f'<rect x="{x - 9}" y="{base - 120}" width="18" height="120" rx="6" fill="{WOOD}"/>'
            f'<circle cx="{x}" cy="{base - 150}" r="52" fill="{LEAF_D}"/><circle cx="{x - 34}" cy="{base - 118}" r="36" fill="{LEAF_D}"/>'
            f'<circle cx="{x + 34}" cy="{base - 120}" r="38" fill="{LEAF_D}"/>')


def figure_back(cx, top, s, shirt, hair=HAIR):
    """Bạn nhỏ ngồi xếp bằng, nhìn từ sau lưng (tóc hai búi)."""
    hr, sw, tl = 34, 32, 72
    y0, yw = 2 * hr + 6, 2 * hr + 6 + tl
    T = f'translate({cx} {top}) scale({s})'
    body = (f'<ellipse cx="0" cy="{yw + 14}" rx="{sw * 1.7:.1f}" ry="24" fill="{BLUE_D}"/>'
            f'<path d="M{-sw} {y0 + 16} Q{-sw} {y0} {-sw + 16} {y0} L{sw - 16} {y0} Q{sw} {y0} {sw} {y0 + 16} L{sw + 6} {yw + 4} L{-sw - 6} {yw + 4}Z" fill="{shirt}"/>'
            + "".join(f'<path d="M{sx * (sw - 6)} {y0 + 10} Q{sx * (sw + 10)} {y0 + 40} {sx * (sw + 8)} {yw - 4}" stroke="{shirt}" stroke-width="16" fill="none" stroke-linecap="round"/>' for sx in (-1, 1))
            + f'<rect x="-9" y="{2 * hr - 8}" width="18" height="16" rx="6" fill="{SAND_D}"/>')
    hd = (f'<circle cx="0" cy="{hr}" r="{hr}" fill="{hair}"/>'
          + "".join(f'<circle cx="{sx * hr * 0.97:.1f}" cy="{hr * 1.15:.1f}" r="{hr * 0.2:.1f}" fill="{SKIN}"{OUT}/>' for sx in (-1, 1))
          + "".join(f'<circle cx="{sx * hr * 1.1:.1f}" cy="{hr * 0.45:.1f}" r="{hr * 0.34:.1f}" fill="{hair}"/>'
                    f'<circle cx="{sx * hr * 0.9:.1f}" cy="{hr * 0.58:.1f}" r="{hr * 0.11:.1f}" fill="{Y}"/>' for sx in (-1, 1))
          + f'<path d="M0 {hr * 0.1:.1f} L0 {hr * 1.2:.1f}" stroke="{WOOD}" stroke-width="2" stroke-opacity="0.6"/>')
    return f'<g transform="{T}">' + body + hd + "</g>"


def clock(cx, cy, r, h_ang=250, m_ang=120):
    def hand(a, L, w):
        x, y = cx + L * math.sin(math.radians(a)), cy - L * math.cos(math.radians(a))
        return f'<path d="M{cx} {cy} L{x:.1f} {y:.1f}" stroke="{SPACE}" stroke-width="{w}" stroke-linecap="round"/>'
    ticks = "".join(f'<circle cx="{cx + r * 0.78 * math.sin(math.radians(k * 30)):.1f}" cy="{cy - r * 0.78 * math.cos(math.radians(k * 30)):.1f}" r="{r * 0.05:.1f}" fill="{SPACE}"/>' for k in range(12))
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{W}" stroke="{SPACE}" stroke-width="{r * 0.1:.1f}"/>' + ticks
            + hand(h_ang, r * 0.45, r * 0.12) + hand(m_ang, r * 0.68, r * 0.08) + f'<circle cx="{cx}" cy="{cy}" r="{r * 0.08:.1f}" fill="{ORANGE}"/>')


# ---------- hình học hệ Mặt Trời (dùng chung cho lớp phủ trong ve_hinh.py) ----------
SX, SY, RE, RM = 270, 470, 140, 215
MARS = "#FF7A2F"


def pol(r, deg):
    """Điểm trên quỹ đạo, góc tính ngược chiều kim đồng hồ (trục y hướng lên)."""
    return SX + r * math.cos(math.radians(deg)), SY - r * math.sin(math.radians(deg))


def earth_disc(cx, cy, r):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{BLUE}"/>'
            f'<path d="M{cx - r * 0.6:.1f} {cy - r * 0.4:.1f} Q{cx - r * 0.1:.1f} {cy - r * 0.8:.1f} {cx + r * 0.2:.1f} {cy - r * 0.4:.1f} Q{cx + r * 0.3:.1f} {cy:.1f} {cx - r * 0.2:.1f} {cy + r * 0.1:.1f}Z" fill="{LEAF}"/>'
            f'<path d="M{cx + r * 0.2:.1f} {cy + r * 0.3:.1f} Q{cx + r * 0.6:.1f} {cy + r * 0.2:.1f} {cx + r * 0.6:.1f} {cy + r * 0.55:.1f}Z" fill="{LEAF}"/>'
            f'<path d="M{cx - r * 0.8:.1f} {cy + r * 0.2:.1f} Q{cx - r * 0.3:.1f} {cy + r * 0.45:.1f} {cx + r * 0.1:.1f} {cy + r * 0.3:.1f}" stroke="{W}" stroke-width="{r * 0.12:.1f}" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>')


def mars_disc(cx, cy, r):
    return (f'<circle cx="{cx:.1f}" cy="{cy:.1f}" r="{r}" fill="{MARS}"/>'
            f'<ellipse cx="{cx - r * 0.25:.1f}" cy="{cy - r * 0.2:.1f}" rx="{r * 0.3:.1f}" ry="{r * 0.18:.1f}" fill="{WOOD}" fill-opacity="0.45"/>'
            f'<ellipse cx="{cx + r * 0.3:.1f}" cy="{cy + r * 0.3:.1f}" rx="{r * 0.22:.1f}" ry="{r * 0.14:.1f}" fill="{WOOD}" fill-opacity="0.45"/>'
            f'<path d="M{cx - r * 0.4:.1f} {cy - r * 0.85:.1f} Q{cx:.1f} {cy - r * 1.02:.1f} {cx + r * 0.4:.1f} {cy - r * 0.85:.1f}" stroke="{W}" stroke-width="{r * 0.14:.1f}" fill="none" stroke-linecap="round"/>')


def rocket(cx, base, s=1.0, flame=False):
    T = f'translate({cx} {base}) scale({s})'
    out = (f'<path d="M-22 0 L-22 -150 Q-22 -205 0 -235 Q22 -205 22 -150 L22 0Z" fill="{W}"/>'
           f'<rect x="-22" y="-120" width="44" height="16" fill="{MARS}"/><rect x="-22" y="-60" width="44" height="12" fill="{MARS}"/>'
           f'<circle cx="0" cy="-170" r="10" fill="{SKY_D}" stroke="{GREY_L}" stroke-width="4"/>'
           f'<path d="M-22 -40 L-46 6 L-22 0Z" fill="{MARS}"/><path d="M22 -40 L46 6 L22 0Z" fill="{MARS}"/>'
           f'<path d="M0 -235 Q12 -215 22 -180 L-22 -180 Q-12 -215 0 -235Z" fill="{MARS}"/>')
    if flame:
        out += f'<path d="M-14 4 Q0 70 14 4Z" fill="{Y}"/><path d="M-8 4 Q0 40 8 4Z" fill="{W}"/>'
    return f'<g transform="{T}">{out}</g>'


# ---------- cảnh ----------
def _space(seed, n=130):
    return f'<rect width="540" height="960" fill="{SPACE}"/>', stars(seed, n)


def orbits():
    return (f'<circle cx="{SX}" cy="{SY}" r="{RE}" fill="none" stroke="{SKY}" stroke-width="3" stroke-opacity="0.55"/>'
            f'<circle cx="{SX}" cy="{SY}" r="{RM}" fill="none" stroke="{MARS}" stroke-width="3" stroke-opacity="0.5"/>')


def he_mat_troi():
    bg, st = _space(21)
    ex, ey = pol(RE, 200)
    mx, my = pol(RM, 250)
    return svg(VB, g("space", bg), g("stars", st), g("orbits", orbits()), g("glow", glow(SX, SY, 42, ORANGE)),
               g("sun", sun_disc(SX, SY, 42)), g("earth", earth_disc(ex, ey, 22)), g("mars", mars_disc(mx, my, 18)))


def he_hohmann():
    bg, st = _space(21)
    ex, ey = pol(RE, 180)
    return svg(VB, g("space", bg), g("stars", st), g("orbits", orbits()), g("glow", glow(SX, SY, 42, ORANGE)),
               g("sun", sun_disc(SX, SY, 42)), g("earth", earth_disc(ex, ey, 22)))


def anh_bia():
    bg, st = _space(5, 110)
    mars = mars_disc(330, 470, 92)
    streak = "".join(f'<path d="M{150 - k * 10} {420 + k * 30} L{226} {420 + k * 30}" stroke="{W}" stroke-width="{8 - k}" stroke-linecap="round" stroke-opacity="{0.8 - k * 0.12}"/>' for k in range(4))
    target = "".join(f'<circle cx="330" cy="470" r="{r}" fill="none" stroke="{Y}" stroke-width="5" stroke-opacity="0.9"/>' for r in (30, 58))
    path = f'<path d="M150 640 Q170 520 260 500" stroke="{W}" stroke-width="5" fill="none" stroke-dasharray="4 12" stroke-linecap="round"/>'
    rk = f'<g transform="rotate(35 150 650)">{rocket(150, 690, 0.55, True)}</g>'
    band = (f'<rect x="20" y="118" width="500" height="210" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="270" y="200" font-family="{FONT}" font-size="70" font-weight="800" text-anchor="middle" fill="{Y}">24 KM/GIÂY</text>'
            f'<text x="270" y="254" font-family="{FONT}" font-size="40" font-weight="800" text-anchor="middle" fill="{W}">SAO TÊN LỬA</text>'
            f'<text x="270" y="304" font-family="{FONT}" font-size="40" font-weight="800" text-anchor="middle" fill="{W}">VẪN BẮN TRÚNG?</text>')
    return svg(VB, g("picture", bg, st, streak, mars, target, path, rk), g("title", band))


def be_phong():
    sky = (f'<rect width="540" height="960" fill="{SKY_D}"/><rect y="360" width="540" height="200" fill="{SKY}"/>'
           f'<rect y="500" width="540" height="90" fill="{SAND}"/><rect y="560" width="540" height="40" fill="{ORANGE}" fill-opacity="0.35"/>')
    sea = f'<rect y="590" width="540" height="80" fill="{BLUE}"/>'
    ground = f'<rect y="660" width="540" height="300" fill="{GREY_L}"/><rect y="660" width="540" height="14" fill="{GREY}"/>'
    tower = (f'<rect x="320" y="250" width="40" height="420" fill="{GREY}"/>'
             + "".join(f'<path d="M320 {y} L360 {y + 40} M360 {y} L320 {y + 40}" stroke="{GREY_D}" stroke-width="4"/>' for y in range(260, 650, 40))
             + f'<rect x="250" y="380" width="70" height="10" fill="{GREY_D}"/><rect x="250" y="500" width="70" height="10" fill="{GREY_D}"/>')
    rk = rocket(250, 660, 1.6)
    pad = f'<rect x="170" y="650" width="160" height="22" rx="6" fill="{GREY_D}"/>'
    steam = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}" fill-opacity="0.85"/>' for x, y, r in ((190, 660, 34), (230, 676, 30), (285, 670, 36), (320, 682, 28), (160, 684, 26)))
    clouds = cloud(110, 260, 0.8) + cloud(460, 210, 0.6)
    return svg(VB, g("sky", sky, sea), g("clouds", clouds), g("pad", ground, tower, pad, rk), g("steam", steam))


def xe_khach():
    wall = f'<rect width="540" height="960" fill="{BLUE_D}"/><rect y="700" width="540" height="260" fill="{GREY_D}"/>'
    win = f'<rect x="40" y="250" width="460" height="230" rx="24" fill="{SKY}"/>'
    clip = '<defs><clipPath id="cuaso"><rect x="40" y="250" width="460" height="230" rx="24"/></clipPath></defs>'
    trees = ""
    for k in range(10):
        x = 60 + k * 108
        trees += (f'<rect x="{x - 6}" y="380" width="12" height="80" fill="{WOOD}"/><circle cx="{x}" cy="370" r="40" fill="{LEAF if k % 2 else LEAF_D}"/>'
                  f'<rect x="{x + 50}" y="300" width="7" height="170" fill="{GREY}"/>')
    ground = f'<rect x="0" y="440" width="1160" height="50" fill="{LEAF_L}"/>'
    frame = (f'<rect x="40" y="250" width="460" height="230" rx="24" fill="none" stroke="{GREY_L}" stroke-width="12"/>'
             f'<rect x="264" y="250" width="12" height="230" fill="{GREY_L}"/>')
    seats = (f'<path d="M30 560 Q30 520 70 520 L120 520 L120 760 L30 760Z" fill="{ORANGE}"/><path d="M510 560 Q510 520 470 520 L420 520 L420 760 L510 760Z" fill="{ORANGE}"/>'
             f'<rect x="20" y="640" width="200" height="40" rx="12" fill="{ORANGE}"/><rect x="320" y="640" width="200" height="40" rx="12" fill="{ORANGE}"/>')
    ab, aa, ah = figure(140, 470, 1.15, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood="open")
    bb, ba, bh = figure(400, 470, 1.15, LEAF, BLUE_D, HAIR, "boy", "sofa", "lap", mood="smile")
    ball = f'<circle cx="270" cy="560" r="20" fill="{W}"/><path d="M252 552 Q270 566 288 552" stroke="{ORANGE}" stroke-width="5" fill="none"/>'
    return svg(VB, g("bus", wall, clip, win), f'<g clip-path="url(#cuaso)">' + g("outside", ground, trees) + "</g>",
               g("frame", frame, seats), g("kids", ab, aa, ah, bb, ba, bh), g("ball", ball))


def san_bong():
    sky = f'<rect width="540" height="960" fill="{SKY}"/>' + cloud(120, 230, 0.7) + cloud(430, 180, 0.5)
    field = (f'<rect y="360" width="540" height="600" fill="{LEAF}"/>'
             + "".join(f'<rect y="{360 + k * 90}" width="540" height="45" fill="{LEAF_L}" fill-opacity="0.6"/>' for k in range(7))
             + f'<path d="M0 360 L540 360" stroke="{W}" stroke-width="5"/><rect x="380" y="290" width="120" height="70" fill="none" stroke="{W}" stroke-width="6"/>')
    ab, aa, ah = figure(120, 470, 1.05, ORANGE, BLUE_D, HAIR, "girl", "sofa", "reach", mood="open")
    rb, ra, rh = figure(400, 440, 1.0, BLUE, LEAF_D, HAIR, "boy", "sofa", "wave", mood="open")
    arc = "M190 520 Q290 320 400 400"
    path = f'<path d="{arc}" stroke="{W}" stroke-width="5" fill="none" stroke-dasharray="10 12" stroke-linecap="round"/>'
    target = f'<path d="M388 388 L412 412 M412 388 L388 412" stroke="{Y}" stroke-width="8" stroke-linecap="round"/>'
    return svg(VB, g("sky", sky), g("field", field, path, target), g("passer", ab, aa, ah), g("runner", rb, ra, rh),
               g("ball", f'<path data-flow="1" d="{arc}" fill="none" stroke="none"/>'))


def ang_ten():
    sky = (f'<rect width="540" height="960" fill="{BLUE_D}"/><rect y="300" width="540" height="200" fill="{WALL_B}"/>'
           f'<rect y="460" width="540" height="160" fill="{ORANGE}" fill-opacity="0.75"/><rect y="580" width="540" height="60" fill="{SAND}"/>')
    hills_ = f'<path d="M0 640 Q140 590 280 620 Q420 650 540 600 L540 960 L0 960Z" fill="{LEAF_D}"/>'

    def dish(cx, base, s):
        return (f'<g transform="translate({cx} {base}) scale({s})">'
                f'<path d="M-14 0 L-30 -110 L30 -110 L14 0Z" fill="{GREY}"/>'
                f'<path d="M-110 -170 Q0 -40 110 -170 Q0 -110 -110 -170Z" fill="{W}"/><path d="M-110 -170 Q0 -110 110 -170" stroke="{GREY_L}" stroke-width="6" fill="none"/>'
                f'<path d="M0 -120 L0 -220" stroke="{GREY_D}" stroke-width="6"/><circle cx="0" cy="-224" r="10" fill="{GREY_D}"/></g>')
    dishes = dish(110, 690, 0.6) + dish(420, 700, 0.7) + dish(260, 720, 1.15)
    waves = "".join(f'<path data-flow="1" d="M{260 + dx} 470 L{300 + dx * 2} 110" fill="none" stroke="none"/>' for dx in (-20, 0, 20))
    return svg(VB, g("sky", sky), g("land", hills_, dishes), g("waves", waves))


def sao_hoa_mat():
    sky = f'<rect width="540" height="960" fill="{SAND}"/><rect y="0" width="540" height="300" fill="{SAND_D}" fill-opacity="0.5"/>'
    sun = f'<circle cx="440" cy="250" r="20" fill="{W}" fill-opacity="0.85"/>'
    ground = (f'<path d="M0 520 Q150 490 300 510 Q430 525 540 500 L540 960 L0 960Z" fill="{MARS}"/>'
              f'<path d="M0 640 Q270 600 540 650 L540 960 L0 960Z" fill="{WOOD}" fill-opacity="0.35"/>')
    crater = (f'<ellipse cx="270" cy="610" rx="210" ry="70" fill="{WOOD}" fill-opacity="0.55"/>'
              f'<ellipse cx="270" cy="620" rx="180" ry="52" fill="{WOOD_D}" fill-opacity="0.55"/>'
              f'<path d="M60 600 Q270 520 480 600" stroke="{SAND_D}" stroke-width="10" fill="none" stroke-linecap="round"/>')
    rocks = "".join(f'<ellipse cx="{x}" cy="{y}" rx="{r}" ry="{r * 0.6:.1f}" fill="{WOOD_D}"/>' for x, y, r in ((60, 760, 18), (480, 780, 24), (130, 860, 14), (420, 700, 10)))
    rover = (f'<g transform="translate(120 548)">'
             f'<rect x="-50" y="-30" width="100" height="30" rx="6" fill="{W}"/><rect x="-12" y="-80" width="8" height="50" fill="{GREY_L}"/>'
             f'<rect x="-24" y="-96" width="32" height="18" rx="4" fill="{W}"/><circle cx="-14" cy="-87" r="5" fill="{SPACE}"/>'
             + "".join(f'<circle cx="{x}" cy="8" r="12" fill="{GREY_D}"/>' for x in (-40, 0, 40)) + '</g>')
    dust = f'<ellipse cx="150" cy="520" rx="90" ry="14" fill="{SAND}" fill-opacity="0.5"/><ellipse cx="420" cy="500" rx="70" ry="10" fill="{SAND}" fill-opacity="0.5"/>'
    return svg(VB, g("sky", sky, sun), g("ground", ground, crater, rocks, rover), g("dust", dust))


S = {"A-ANH-BIA": anh_bia(), "A-HE-MAT-TROI": he_mat_troi(), "A-HE-HOHMANN": he_hohmann(), "A-BE-PHONG": be_phong(),
     "A-XE-KHACH": xe_khach(), "A-SAN-BONG": san_bong(), "A-ANG-TEN": ang_ten(), "A-SAO-HOA-MAT": sao_hoa_mat()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-HE-MAT-TROI": ["space", "stars", "orbits", "glow", "sun", "earth", "mars"],
          "A-HE-HOHMANN": ["space", "stars", "orbits", "glow", "sun", "earth"], "A-BE-PHONG": ["sky", "clouds", "pad", "steam"],
          "A-XE-KHACH": ["bus", "outside", "frame", "kids", "ball"], "A-SAN-BONG": ["sky", "field", "passer", "runner", "ball"],
          "A-ANG-TEN": ["sky", "land", "waves"], "A-SAO-HOA-MAT": ["sky", "ground", "dust"]}
MOTION = {
    "A-HE-MAT-TROI": [{"layer": "earth", "recipe": "rotate", "center": [SX, SY], "period_s": -12.0},
                      {"layer": "mars", "recipe": "rotate", "center": [SX, SY], "period_s": -22.6},
                      {"layer": "stars", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.4},
                      {"layer": "glow", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.8}],
    "A-HE-HOHMANN": [{"layer": "stars", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.4},
                     {"layer": "glow", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.8}],
    "A-BE-PHONG": [{"layer": "steam", "recipe": "bob", "amp": 6, "ax": 8, "period_s": 1.6},
                   {"layer": "clouds", "recipe": "bob", "amp": 3, "ax": 20, "period_s": 5.0}],
    "A-XE-KHACH": [{"layer": "outside", "recipe": "rise", "dx": -540, "dy": 0.01, "period_s": 1.4},
                   {"layer": "ball", "recipe": "bob", "amp": 40, "ax": 90, "period_s": 1.2},
                   {"layer": "kids", "recipe": "bob", "amp": 2, "ax": 0, "period_s": 0.5}],
    "A-SAN-BONG": [{"layer": "ball", "recipe": "along", "path": "flow", "count": 1, "period_s": 1.4, "r": 16, "color": W, "fade": 0.05},
                   {"layer": "runner", "recipe": "bob", "amp": 8, "ax": 6, "period_s": 0.5}],
    "A-ANG-TEN": [{"layer": "waves", "recipe": "along", "path": "flow", "spacing": 70, "period_s": 0.7, "shape": "ripple", "size": 26, "width": 5, "fade": 0.4, "opacity": 0.9}],
    "A-SAO-HOA-MAT": [{"layer": "dust", "recipe": "bob", "amp": 3, "ax": 24, "period_s": 3.0}],
}
