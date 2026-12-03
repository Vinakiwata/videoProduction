"""Cảnh chân thật (asset kind=scene) cho 'Bạn chưa bao giờ nhìn thấy Mặt Trời của hiện tại'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình dễ thương.
Vùng chữ trên cùng (y 110–220) để trời trống; vật chính nằm trong y 220–730.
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


# ---------- cảnh ----------
def doi_chieu():
    base = hill_sky() + f'<path d="M0 600 Q270 520 540 600" fill="none"/>'
    sun = sun_disc(410, 300, 62)
    g_glow = glow(410, 300, 62)
    clouds = cloud(120, 250, 0.9) + cloud(300, 190, 0.7) + cloud(520, 420, 0.6)
    land = hills() + tree(70, 700)
    kb, ka, kh = figure(255, 452, 1.28, ORANGE, BLUE_D, HAIR, "girl", "floor", "lap", mood="smile")
    rays = "".join(f'<path d="M{410 - 40 * k} {340 + 10 * k} L{300 - 10 * k} {600 + 4 * k}" stroke="{Y}" stroke-width="{10 - 2 * k}" stroke-opacity="0.45" stroke-linecap="round"/>' for k in range(3))
    return svg(VB, g("sky", base), g("glow", g_glow), g("sun", sun), g("clouds", clouds), g("land", land), g("rays", rays), g("kid", kb, ka, kh))


def anh_bia():
    base = (f'<rect width="540" height="960" fill="{SKY_D}"/><rect y="300" width="540" height="240" fill="{ORANGE}" fill-opacity="0.55"/>'
            f'<rect y="470" width="540" height="160" fill="{SAND}"/>')
    sun = glow(380, 470, 105, Y) + sun_disc(380, 470, 105)
    land = hills()
    kb, ka, kh = figure(205, 470, 1.3, ORANGE, BLUE_D, HAIR, "girl", "floor", "wave", mood="open")
    ck = clock(470, 405, 44, 250, 120)
    band = (f'<rect x="20" y="118" width="500" height="210" rx="22" fill="{NAVY}" fill-opacity="0.94" stroke="{Y}" stroke-width="5"/>'
            f'<text x="270" y="178" font-family="{FONT}" font-size="36" font-weight="800" text-anchor="middle" fill="{W}">BẠN CHƯA TỪNG THẤY</text>'
            f'<text x="270" y="254" font-family="{FONT}" font-size="72" font-weight="800" text-anchor="middle" fill="{Y}">MẶT TRỜI</text>'
            f'<text x="270" y="306" font-family="{FONT}" font-size="42" font-weight="800" text-anchor="middle" fill="{W}">CỦA HIỆN TẠI</text>')
    return svg(VB, g("picture", base, sun, ck, land, kb, ka, kh), g("title", band))


def _space_bg(seed):
    avoid = lambda x, y: (x - 430) ** 2 + (y - 330) ** 2 < 180 ** 2 or (x - 140) ** 2 + (y - 610) ** 2 < 70 ** 2
    return f'<rect width="540" height="960" fill="{SPACE}"/>', stars(seed, 120, avoid=avoid)


def earth(cx=140, cy=610, r=58):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLUE}"/>'
            f'<path d="M{cx - 40} {cy - 30} Q{cx - 10} {cy - 50} {cx + 10} {cy - 30} Q{cx + 20} {cy - 5} {cx - 5} {cy + 5} Q{cx - 30} {cy + 10} {cx - 40} {cy - 30}Z" fill="{LEAF}"/>'
            f'<path d="M{cx + 15} {cy + 20} Q{cx + 40} {cy + 15} {cx + 45} {cy + 35} Q{cx + 30} {cy + 50} {cx + 15} {cy + 40}Z" fill="{LEAF}"/>'
            f'<path d="M{cx - 50} {cy + 10} Q{cx - 20} {cy + 25} {cx} {cy + 18}" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>'
            f'<path d="M{cx - r} {cy} A{r} {r} 0 0 0 {cx + r * 0.3:.1f} {cy + r * 0.95:.1f} Q{cx - r * 0.2:.1f} {cy + r * 0.2:.1f} {cx - r} {cy}Z" fill="{SPACE}" fill-opacity="0.35"/>')


def vu_tru(tat=False):
    bg, st = _space_bg(7)
    if tat:
        sun = f'<circle cx="430" cy="330" r="140" fill="none" stroke="{W}" stroke-opacity="0.5" stroke-width="5" stroke-dasharray="16 14"/>'
        return svg(VB, g("space", bg), g("stars", st), g("ghost", sun), g("earth", earth()))
    return svg(VB, g("space", bg), g("stars", st), g("glow", glow(430, 330, 140, ORANGE)), g("sun", sun_disc(430, 330, 140)), g("earth", earth()))


def ban_tay():
    bg = (f'<rect width="540" height="960" fill="{WOOD}"/>'
          + "".join(f'<path d="M0 {y} Q270 {y + 18} 540 {y - 6}" stroke="{WOOD_D}" stroke-width="5" fill="none" stroke-opacity="0.5"/>' for y in range(150, 960, 90)))
    sleeve = f'<path d="M150 960 L170 760 Q270 730 370 760 L390 960Z" fill="{ORANGE}"/><path d="M168 770 Q270 742 372 770" stroke="{W}" stroke-width="8" stroke-opacity="0.5" fill="none"/>'
    hand = f'<path d="M176 770 Q164 640 176 560 Q270 520 364 560 Q378 640 364 770Z" fill="{SKIN}"{OUT}/>'
    fingers, nails = "", ""
    for x, top, w in ((196, 400, 46), (246, 372, 48), (296, 388, 46), (342, 428, 40)):
        fingers += f'<rect x="{x - w / 2}" y="{top}" width="{w}" height="{600 - top}" rx="{w / 2}" fill="{SKIN}"{OUT}/>'
        fingers += f'<path d="M{x - w * 0.3} {top + 90} Q{x} {top + 82} {x + w * 0.3} {top + 90}" stroke="{SAND_D}" stroke-width="3" fill="none"/>'
        nails += f'<rect x="{x - w * 0.32}" y="{top + 8}" width="{w * 0.64}" height="{w * 0.78}" rx="{w * 0.3}" fill="{W}" fill-opacity="0.55"/>'
    thumb = f'<path d="M190 640 Q120 600 108 520 Q104 494 128 498 Q150 540 205 572Z" fill="{SKIN}"{OUT}/>'
    ring = f'<circle cx="246" cy="394" r="38" fill="none" stroke="{Y}" stroke-width="7"/>'
    rnd = random.Random(3)
    rain = "".join(f'<path data-flow="1" d="M{x:.0f} {rnd.uniform(90, 140):.0f} L{x:.0f} 960" fill="none" stroke="none"/>' for x in range(40, 540, 34))
    return svg(VB, g("table", bg), g("hand", sleeve, thumb, hand, fingers, nails), g("ring", ring), g("rain", rain))


def nui():
    sky = f'<rect width="540" height="960" fill="{SKY}"/>' + cloud(420, 210, 0.6)
    sun = glow(80, 200, 40) + sun_disc(80, 200, 40, False)
    mount = (f'<path d="M-20 960 L-20 520 L120 400 L210 440 L330 250 L440 380 L560 330 L560 960Z" fill="{MOUNT}"/>'
             f'<path d="M330 250 L372 300 L350 296 L330 318 L306 292 L292 300Z" fill="{W}"/>'
             + "".join(f'<path d="M-20 {y} Q270 {y - 30} 560 {y + 10}" stroke="{GREY_D}" stroke-width="4" stroke-opacity="0.4" fill="none"/>' for y in (520, 600, 760, 860))
             + f'<path d="M-20 900 Q270 860 560 890 L560 960 L-20 960Z" fill="{LEAF_D}"/>')
    lab = (f'<path d="M560 545 L380 545 L380 575 L560 575Z" fill="{GREY_D}"/>'
           f'<rect x="150" y="470" width="240" height="180" rx="40" fill="{GREY_D}"/>'
           f'<circle cx="270" cy="562" r="76" fill="{GREY_L}"/><circle cx="246" cy="536" r="22" fill="{W}" fill-opacity="0.6"/>'
           f'<rect x="200" y="630" width="140" height="14" rx="7" fill="{GREY}"/>')
    flash = "".join(f'<circle cx="{270 + dx}" cy="{562 + dy}" r="{r}" fill="{Y}"/>' for dx, dy, r in ((-20, 10, 8), (24, -18, 6), (8, 30, 5)))
    lines = "".join(f'<path data-flow="1" d="M{80 + dx} {200 + dy} L{270 + dx * 0.3:.0f} {562 + dy * 0.3:.0f}" fill="none" stroke="none"/>' for dx, dy in ((-10, 10), (10, -10), (0, 0), (20, 5)))
    trail = "".join(f'<path d="M{80 + dx} {200 + dy} L{270 + dx * 0.3:.0f} {562 + dy * 0.3:.0f}" stroke="{W}" stroke-width="2" stroke-opacity="0.35" stroke-dasharray="4 10"/>' for dx, dy in ((-10, 10), (10, -10), (0, 0), (20, 5)))
    return svg(VB, g("sky", sky), g("sun", sun), g("mount", mount, lab, trail), g("flash", flash), g("ghosts", lines))


def hoang_hon():
    sky = (f'<rect width="540" height="960" fill="{BLUE_D}"/><rect y="250" width="540" height="140" fill="{WALL_B}"/>'
           f'<rect y="380" width="540" height="130" fill="{ORANGE}" fill-opacity="0.85"/><rect y="500" width="540" height="60" fill="{SAND}"/>')
    sun = sun_disc(300, 505, 55, False)
    gl = glow(300, 505, 55, ORANGE)
    sea = f'<rect y="560" width="540" height="400" fill="{BLUE}"/><path d="M0 560 L540 560" stroke="{SAND}" stroke-width="3"/>'
    rnd = random.Random(5)
    glit = "".join(f'<rect x="{300 + rnd.uniform(-1, 1) * (20 + (y - 570) * 0.5):.0f}" y="{y}" width="{rnd.uniform(18, 46):.0f}" height="5" rx="2.5" fill="{Y}" fill-opacity="0.8"/>' for y in range(572, 760, 14))
    land = f'<path d="M0 720 Q160 690 300 740 Q420 780 540 770 L540 960 L0 960Z" fill="{LEAF_D}"/><path d="M0 800 Q200 770 540 840 L540 960 L0 960Z" fill="{LEAF}" fill-opacity="0.5"/>'
    kid = figure_back(120, 555, 1.12, ORANGE)
    return svg(VB, g("sky", sky), g("glow", gl), g("sun", sun), g("sea", sea), g("glitter", glit), g("land", land), g("kid", kid))


def troi_dem():
    avoid = lambda x, y: (x - 430) ** 2 + (y - 300) ** 2 < 75 ** 2
    bg = f'<rect width="540" height="960" fill="{SPACE}"/><rect y="560" width="540" height="200" fill="{BLUE_D}" fill-opacity="0.6"/>'
    st = stars(11, 110, 0, 640, avoid)
    moon = (f'<circle cx="430" cy="300" r="58" fill="{SAND}"/>' + "".join(f'<circle cx="{430 + dx}" cy="{300 + dy}" r="{r}" fill="{SAND_D}"/>' for dx, dy, r in ((-18, -14, 10), (16, 12, 13), (-6, 26, 6), (22, -22, 6))))
    mglow = f'<circle cx="430" cy="300" r="86" fill="{SAND}" fill-opacity="0.15"/>'
    land = (f'<path d="M0 690 Q150 640 300 670 Q430 700 540 660 L540 960 L0 960Z" fill="{LEAF_D}"/>'
            f'<path d="M0 820 Q240 780 540 820 L540 960 L0 960Z" fill="{LEAF}" fill-opacity="0.4"/>')
    kb, ka, kh = figure(200, 455, 1.28, ORANGE, BLUE_D, HAIR, "girl", "floor", "wave", mood="open")
    return svg(VB, g("sky", bg), g("stars", st), g("moon", mglow, moon), g("land", land), g("kid", kb, kh), g("arm", ka))


S = {"A-ANH-BIA": anh_bia(), "A-DOI-CHIEU": doi_chieu(), "A-VU-TRU": vu_tru(), "A-VU-TRU-TAT": vu_tru(True), "A-BAN-TAY": ban_tay(),
     "A-NUI-THI-NGHIEM": nui(), "A-HOANG-HON": hoang_hon(), "A-TROI-DEM": troi_dem()}
LAYERS = {"A-ANH-BIA": ["picture", "title"], "A-DOI-CHIEU": ["sky", "glow", "sun", "clouds", "land", "rays", "kid"],
          "A-VU-TRU": ["space", "stars", "glow", "sun", "earth"], "A-VU-TRU-TAT": ["space", "stars", "ghost", "earth"],
          "A-BAN-TAY": ["table", "hand", "ring", "rain"], "A-NUI-THI-NGHIEM": ["sky", "sun", "mount", "flash", "ghosts"],
          "A-HOANG-HON": ["sky", "glow", "sun", "sea", "glitter", "land", "kid"], "A-TROI-DEM": ["sky", "stars", "moon", "land", "kid", "arm"]}
MOTION = {
    "A-DOI-CHIEU": [{"layer": "glow", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.6},
                    {"layer": "clouds", "recipe": "bob", "amp": 3, "ax": 22, "period_s": 5.0},
                    {"layer": "rays", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 1.2}],
    "A-VU-TRU": [{"layer": "stars", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.4},
                 {"layer": "glow", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.8}],
    "A-VU-TRU-TAT": [{"layer": "stars", "recipe": "twinkle", "lo": 0.45, "hi": 1, "period_s": 1.4},
                     {"layer": "ghost", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 1.2}],
    "A-BAN-TAY": [{"layer": "rain", "recipe": "along", "path": "flow", "spacing": 70, "period_s": 0.45, "r": 3.5, "fade": 0.3, "opacity": 0.9, "stagger": 0.37},
                  {"layer": "ring", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.0}],
    "A-NUI-THI-NGHIEM": [{"layer": "ghosts", "recipe": "along", "path": "flow", "spacing": 60, "period_s": 0.5, "r": 4, "fade": 0.4, "stagger": 0.25},
                         {"layer": "flash", "recipe": "twinkle", "lo": 0.1, "hi": 1, "period_s": 0.7}],
    "A-HOANG-HON": [{"layer": "glow", "recipe": "twinkle", "lo": 0.5, "hi": 1, "period_s": 1.8},
                    {"layer": "glitter", "recipe": "twinkle", "lo": 0.35, "hi": 1, "period_s": 0.9}],
    "A-TROI-DEM": [{"layer": "stars", "recipe": "twinkle", "lo": 0.4, "hi": 1, "period_s": 1.3},
                   {"layer": "arm", "recipe": "bob", "amp": 5, "ax": 3, "period_s": 1.2}],
}
