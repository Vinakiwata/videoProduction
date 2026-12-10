"""Cảnh chân thật (asset kind=scene) cho "Gấu túi có vân tay giống hệt người" (hàm người, bàn tay chép từ các video trước).
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors. Vùng chữ trên cùng (y 110–220) để trống; vật chính trong y 220–730.
Gấu túi và bàn tay vẽ theo bản chủ dự án duyệt 10/12/2026 (gau_tui_hinh_duyet_2); vân tay sinh bằng fp.py (vân móc, vân xoáy như vân người).
"""
import sys
sys.dont_write_bytecode = True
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


import math

VB = "0 0 540 960"
HR = 34
TILE, TILE_L = "#8AA6CF", "#B4B4BC"


def flow(d):
    return f'<path data-flow="" d="{d}" fill="none" stroke="none"/>'


def tiles(top=0, bottom=960, c=TILE, line="#FFFFFF"):
    out = f'<rect x="0" y="{top}" width="540" height="{bottom - top}" fill="{c}"/>'
    out += "".join(f'<path d="M0 {y} L540 {y}" stroke="{line}" stroke-opacity="0.35" stroke-width="3"/>' for y in range(top + 60, bottom, 60))
    out += "".join(f'<path d="M{x} {top} L{x} {bottom}" stroke="{line}" stroke-opacity="0.35" stroke-width="3"/>' for x in range(60, 540, 60))
    return out


def bubbles_foam(y, seed=3, n=26, rmin=14, rmax=34, x0=60, x1=480):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(x0, x1):.0f}" cy="{y + r.uniform(-18, 18):.0f}" r="{r.uniform(rmin, rmax):.0f}" fill="{W}"/>' for _ in range(n))


def rise_bubbles(seed, n, y0, y1):
    r = random.Random(seed)
    return "".join(f'<circle cx="{r.uniform(40, 500):.0f}" cy="{r.uniform(y0, y1):.0f}" r="{r.uniform(5, 12):.0f}" fill="none" stroke="{W}" stroke-width="3" stroke-opacity="0.8"/>' for _ in range(n))


def _finger_outline(x0, y0, x1, y1, w, bend):
    """Ngón tay mềm: gốc rộng, thon dần, đầu tròn, hơi cong (bend = độ cong ngang)."""
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    hw0, hw1 = w * 0.56, w * 0.44
    P = lambda s, o: (x0 + ux * s + nx * (o + bend * math.sin(math.pi * s / L)), y0 + uy * s + ny * (o + bend * math.sin(math.pi * s / L)))
    a0, a1, a2 = P(0, -hw0), P(L * 0.5, -hw0 * 0.95), P(L - hw1, -hw1)
    b0, b1, b2 = P(0, hw0), P(L * 0.5, hw0 * 0.95), P(L - hw1, hw1)
    tip = P(L + hw1 * 0.15, 0)
    f = lambda q: f"{q[0]:.1f} {q[1]:.1f}"
    return (f"M{f(a0)} Q{f(a1)} {f(a2)} Q{f(P(L, -hw1 * 0.9))} {f(tip)} Q{f(P(L, hw1 * 0.9))} {f(b2)} Q{f(b1)} {f(b0)} Z")


def finger(x0, y0, x1, y1, w, wrinkled=False, skin=SKIN, nerve=False, bend=0.0):
    d = _finger_outline(x0, y0, x1, y1, w, bend)
    out = (f'<path d="{d}" fill="{DEEP}" fill-opacity="0.22" transform="translate(3 5)"/>'
           f'<path d="{d}" fill="{skin}" stroke="{WOOD}" stroke-opacity="0.35" stroke-width="2.5" stroke-linejoin="round"/>')
    L = math.hypot(x1 - x0, y1 - y0)
    ux, uy = (x1 - x0) / L, (y1 - y0) / L
    nx, ny = -uy, ux
    # nếp khớp ngón mảnh, mờ
    for s in (0.38, 0.66):
        cx, cy = x0 + ux * L * s + nx * bend * math.sin(math.pi * s), y0 + uy * L * s + ny * bend * math.sin(math.pi * s)
        out += (f'<path d="M{cx - nx * w * 0.22:.1f} {cy - ny * w * 0.22:.1f} Q{cx + ux * 3:.1f} {cy + uy * 3:.1f} {cx + nx * w * 0.22:.1f} {cy + ny * w * 0.22:.1f}" '
                f'stroke="{WOOD}" stroke-opacity="0.3" stroke-width="2" fill="none" stroke-linecap="round"/>')
    if wrinkled:
        for k in range(4):
            s = L - w * 0.15 - k * w * 0.26
            cx, cy = x0 + ux * s + nx * bend * math.sin(math.pi * s / L), y0 + uy * s + ny * bend * math.sin(math.pi * s / L)
            r = w * (0.34 - 0.03 * k)
            out += (f'<path d="M{cx - nx * r:.1f} {cy - ny * r:.1f} C{cx - nx * r * 0.4 + ux * w * 0.14:.1f} {cy - ny * r * 0.4 + uy * w * 0.14:.1f} '
                    f'{cx + nx * r * 0.4 - ux * w * 0.04:.1f} {cy + ny * r * 0.4 - uy * w * 0.04:.1f} {cx + nx * r:.1f} {cy + ny * r:.1f}" '
                    f'stroke="{WOOD}" stroke-opacity="0.7" stroke-width="{w * 0.065:.1f}" fill="none" stroke-linecap="round"/>')
    return out


SKIN_S = "#E3BC78"  # bóng da (scene_colors)


def _taper(x, y, w, L, a, tip=0.88, curl=0.0):
    """Ngón thon: gốc rộng w, đầu hẹp tip·w, đầu tròn; hơi cong (curl) — toạ độ quay quanh gốc (x, y)."""
    hb, ht = w / 2, w * tip / 2
    d = (f"M{-hb:.1f} 0 C{-hb:.1f} {-L * 0.45:.1f} {-ht - 1 + curl:.1f} {-L * 0.7:.1f} {-ht + curl:.1f} {-L + ht:.1f} "
         f"A{ht:.1f} {ht:.1f} 0 0 1 {ht + curl:.1f} {-L + ht:.1f} C{ht + 1 + curl:.1f} {-L * 0.7:.1f} {hb:.1f} {-L * 0.45:.1f} {hb:.1f} 0Z")
    return d, f"translate({x} {y}) rotate({a})"


def hand(cx, cy, s, wrinkled=False, nerve_cut=False, flip=False, rot=0):
    """Bàn tay tự nhiên kiểu hoạt hình: ngón thon có khớp, độ dài khác nhau, xoè nhẹ; gò ngón cái; ngón cái 2 đốt chếch ra."""
    fx = -1 if flip else 1
    # (gốc x, gốc y, bề rộng, dài, góc, cong)
    FG = ((-35, 30, 30, 102, -10, -2), (-11, 20, 31, 122, -3, -1), (14, 20, 30, 116, 4, 1), (37, 32, 26, 90, 11, 2))
    TH = (-40, 104, 34, 94, -46, 5)

    def shapes(col, dy=0):
        palm = (f'<path d="M-50 {28 + dy} C-58 62 -64 92 -60 116 C-56 140 -46 150 -36 156 L36 156 '
                f'C46 146 54 120 54 90 C54 66 52 44 48 {26 + dy} C30 {10 + dy} -30 {10 + dy} -50 {28 + dy}Z" fill="{col}"/>'
                f'<path d="M-38 {146 + dy} C-37 162 -37 172 -37 190 L37 190 C37 172 37 162 36 {146 + dy}Z" fill="{col}"/>')
        out = ""
        for x, y, w, L, a, c in FG + (TH,):
            d, tr = _taper(x, y + dy, w, L, a, curl=c)
            out += f'<path d="{d}" fill="{col}" transform="{tr}"/>'
        return out + palm

    det = ""
    for x, y, w, L, a, c in FG:
        tr = f"translate({x} {y}) rotate({a})"
        for f in (0.42, 0.7):  # nếp khớp rất nhạt
            yy = -L * f
            det += f'<path d="M{-w * 0.22:.1f} {yy:.1f} Q0 {yy + 3:.1f} {w * 0.22:.1f} {yy:.1f}" stroke="{SKIN_S}" stroke-width="2.2" fill="none" stroke-linecap="round" transform="{tr}"/>'
        if wrinkled:
            for k in range(3):
                yy = -L + w * 0.75 + k * 8
                det += f'<path d="M{-w * 0.26:.1f} {yy:.1f} Q0 {yy + 4:.1f} {w * 0.26:.1f} {yy:.1f}" stroke="{SKIN_S}" stroke-width="2.6" fill="none" stroke-linecap="round" transform="{tr}"/>'
    x, y, w, L, a, c = TH
    tr = f"translate({x} {y}) rotate({a})"
    det += f'<path d="M{-w * 0.22:.1f} {-L * 0.5:.1f} Q0 {-L * 0.5 + 3:.1f} {w * 0.22:.1f} {-L * 0.5:.1f}" stroke="{SKIN_S}" stroke-width="2.2" fill="none" stroke-linecap="round" transform="{tr}"/>'
    if wrinkled:
        for k in range(3):
            yy = -L + w * 0.75 + k * 8
            det += f'<path d="M{-w * 0.24:.1f} {yy:.1f} Q0 {yy + 4:.1f} {w * 0.24:.1f} {yy:.1f}" stroke="{SKIN_S}" stroke-width="2.6" fill="none" stroke-linecap="round" transform="{tr}"/>'
    # gò ngón cái + một đường chỉ tay mờ cho có khối
    det += f'<path d="M-30 64 C-34 96 -30 122 -14 140" stroke="{SKIN_S}" stroke-width="2.6" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'
    nerve = ""
    if nerve_cut:
        nerve = (f'<path d="M4 182 L4 146" stroke="{Y}" stroke-width="8" stroke-dasharray="2 14" fill="none" stroke-linecap="round"/>'
                 f'<path d="M4 126 C2 90 -6 40 -10 -60" stroke="#8C8C94" stroke-width="6" stroke-dasharray="2 14" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>')
    body = f'<g opacity="0.3">{shapes(DEEP, 7)}</g>' + shapes(SKIN) + det + nerve
    return f'<g transform="translate({cx} {cy}) rotate({rot}) scale({s * fx} {s})">{body}</g>'


import random  # noqa: E402

KID_TUB = (250, 330, 2.1)


SKY_T, SKY_M = "#1F7FC4", "#3FA7E0"
GRASS, GRASS_D, TREE_D = "#7CC36A", "#5AA84C", "#2F7A3A"
GROUND = 700


def puff(cx, cy, s, op=1.0, col=W):
    """Mây tích: chân phẳng, ngọn bông tròn; vẽ quanh (cx, cy) là giữa chân mây."""
    cs = ((-120, -10, 52), (-70, -50, 64), (-5, -80, 78), (70, -48, 62), (120, -8, 48), (0, -20, 70))
    body = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/>' for x, y, r in cs)
    base = f'<rect x="-160" y="-30" width="320" height="40" rx="20" fill="{col}"/>'
    shade = ""
    return f'<g transform="translate({cx} {cy}) scale({s})" opacity="{op}">{body}{base}{shade}</g>'


def elephant(x, y, s, body=GREY, dark=GREY_D, op=1.0, face_r=True):
    """Voi hoạt hình đứng nghiêng, quay phải."""
    return (f'<g transform="translate({x} {y}) scale({s})" opacity="{op}">'
            f'<rect x="-30" y="-6" width="14" height="36" rx="6" fill="{dark}"/><rect x="16" y="-6" width="14" height="36" rx="6" fill="{dark}"/>'
            f'<ellipse cx="0" cy="-12" rx="44" ry="30" fill="{body}"/>'
            f'<rect x="-22" y="0" width="14" height="32" rx="6" fill="{body}"/><rect x="24" y="0" width="14" height="32" rx="6" fill="{body}"/>'
            f'<circle cx="42" cy="-26" r="22" fill="{body}"/>'
            f'<path d="M56 -18 C70 -4 66 14 58 22" stroke="{body}" stroke-width="10" fill="none" stroke-linecap="round"/>'
            f'<ellipse cx="32" cy="-26" rx="12" ry="17" fill="{dark}" fill-opacity="0.6"/>'
            f'<circle cx="50" cy="-31" r="3" fill="{DEEP}"/>'
            f'<path d="M-44 -16 Q-54 -10 -50 0" stroke="{dark}" stroke-width="4" fill="none" stroke-linecap="round"/></g>')


def sky_yard():
    sky = (f'<rect width="540" height="960" fill="{SKY_T}"/><rect y="300" width="540" height="420" fill="{SKY_M}"/>'
           f'<rect y="520" width="540" height="200" fill="{SKY_D}" fill-opacity="0.5"/>')
    hill = f'<path d="M0 640 C120 600 240 610 330 630 C420 650 480 620 540 610 L540 720 L0 720Z" fill="{GRASS_D}"/>'
    ground = f'<rect y="{GROUND}" width="540" height="260" fill="{GRASS}"/>'
    tree = (f'<rect x="452" y="560" width="18" height="150" rx="8" fill="{WOOD_D}"/>'
            f'<circle cx="461" cy="540" r="52" fill="{TREE_D}"/><circle cx="430" cy="570" r="34" fill="{GRASS_D}"/><circle cx="492" cy="566" r="32" fill="{GRASS_D}"/>')
    tufts = "".join(f'<path d="M{x} {y} l6 -14 l6 14" stroke="{GRASS_D}" stroke-width="4" fill="none" stroke-linecap="round"/>' for x, y in ((60, 800), (140, 880), (380, 820), (470, 900), (300, 930)))
    return sky + hill + ground + tree + tufts


WALL, WALL_D = "#8AA6CF", "#5B7DB1"
NIGHT = "#0A2A66"
CH_X = 300          # thước đo trên tường
FOOT = 780          # mặt sàn


def stand_kid(cx, foot, s, mood="smile", spine=False, arms=(-1, 1)):
    """Bạn nhỏ đứng thẳng, tay buông, nhìn thẳng (≈ 5 đầu). Toạ độ riêng: chân ở 0, đỉnh đầu ở -340."""
    r = 34
    legs = "".join(f'<rect x="{sx * 16 - 12}" y="-152" width="24" height="142" rx="11" fill="{BLUE_D}"/>'
                   f'<ellipse cx="{sx * 18}" cy="-6" rx="20" ry="10" fill="{W}"/>' for sx in (-1, 1))
    shorts = f'<rect x="-36" y="-170" width="72" height="50" rx="16" fill="{BLUE_D}"/>'
    torso = f'<path d="M-33 -246 Q-33 -264 -17 -264 L17 -264 Q33 -264 33 -246 L36 -160 Q36 -150 26 -150 L-26 -150 Q-36 -150 -36 -160Z" fill="{ORANGE}"/>'
    collar = f'<path d="M-14 -264 Q0 -250 14 -264Z" fill="{SAND_D}"/>'
    arms = "".join(f'<path d="M{sx * 40} -196 Q{sx * 45} -170 {sx * 44} -146" stroke="{SKIN}" stroke-width="19" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{sx * 33} -252 Q{sx * 44} -230 {sx * 42} -196" stroke="{ORANGE}" stroke-width="21" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{sx * 44} -150 C{sx * 52} -146 {sx * 51} -128 {sx * 45} -124 C{sx * 38} -122 {sx * 36} -134 {sx * 38} -146Z" fill="{SKIN}"/>' for sx in arms)
    neck = f'<rect x="-9" y="-278" width="18" height="18" rx="6" fill="{SAND_D}"/>'
    hd = head(0, -306, r, HAIR, "girl", mood)
    sp = ""
    if spine:
        sp = f'<rect x="-14" y="-262" width="28" height="104" rx="10" fill="{NIGHT}" fill-opacity="0.55"/>'
        for k in range(6):
            y = -258 + k * 17
            sp += f'<rect x="-11" y="{y}" width="22" height="11" rx="4" fill="{W}"/>'
            sp += f'<rect x="-10" y="{y + 11}" width="20" height="5" rx="2.5" fill="{Y}"/>'
    return f'<g transform="translate({cx} {foot}) scale({s})">{legs}{shorts}{torso}{collar}{neck}{arms}{sp}{hd}</g>'


def chart(marks=()):
    ticks = "".join(f'<path d="M{CH_X} {y} L{CH_X + (26 if k % 5 == 0 else 14)} {y}" stroke="{WALL_D}" stroke-width="3" stroke-linecap="round"/>'
                    for k, y in enumerate(range(FOOT, 160, -16)))
    strip = f'<rect x="{CH_X - 6}" y="150" width="44" height="{FOOT - 150}" rx="8" fill="{W}"/>'
    mk = "".join(f'<rect x="{CH_X - 100}" y="{y - 4}" width="160" height="8" rx="4" fill="{c}"/>' for y, c in marks)
    return strip + ticks + mk


def room(night=False):
    wall = f'<rect width="540" height="960" fill="{WALL}"/><rect y="{FOOT}" width="540" height="180" fill="{WOOD}"/><rect y="{FOOT}" width="540" height="14" fill="{WOOD_D}"/>'
    if night:
        win = (f'<rect x="380" y="260" width="130" height="170" rx="12" fill="{NIGHT}" stroke="{W}" stroke-width="10"/>'
               f'<path d="M462 300 A26 26 0 1 1 440 344 A20 20 0 1 0 462 300Z" fill="{W}"/>'
               + "".join(f'<circle cx="{x}" cy="{y}" r="3" fill="{W}"/>' for x, y in ((404, 300), (420, 390), (480, 400))))
        shade = f'<rect width="540" height="960" fill="{NIGHT}" fill-opacity="0.28"/>'
    else:
        win = (f'<rect x="380" y="260" width="130" height="170" rx="12" fill="{SKY_M}" stroke="{W}" stroke-width="10"/>'
               f'<circle cx="445" cy="320" r="30" fill="{Y}"/><path d="M380 430 L250 {FOOT} L420 {FOOT} L510 430Z" fill="{W}" fill-opacity="0.12"/>')
        shade = ""
    return wall + win, shade


STEEL, STEEL_D, ICE = "#B4B4BC", "#8C8C94", "#3FA7E0"


def spoon(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<ellipse cx="0" cy="0" rx="34" ry="48" fill="{STEEL}"/><ellipse cx="-8" cy="-10" rx="12" ry="20" fill="{W}" fill-opacity="0.5"/>'
            f'<rect x="-8" y="40" width="16" height="170" rx="8" fill="{STEEL}"/><rect x="-3" y="60" width="4" height="140" rx="2" fill="{W}" fill-opacity="0.5"/></g>')


def sticks(x, y, s=1.0, rot=0):
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
            f'<path d="M-14 -40 L-8 220" stroke="{SAND}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M14 -40 L8 220" stroke="{SAND}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M-12 160 L-8 220 M12 160 L8 220" stroke="{SAND_D}" stroke-width="15" stroke-linecap="round"/>'
            f'<path d="M-13 -30 L-12 10 M13 -30 L12 10" stroke="{ORANGE}" stroke-width="15" stroke-linecap="round"/></g>')


def kitchen_wall():
    return tiles(0, 620) + f'<rect y="560" width="540" height="40" fill="{WALL_D}"/>'


def table_front(items=True):
    top = f'<rect y="600" width="540" height="70" fill="{SAND_D}"/><rect y="670" width="540" height="290" fill="{WOOD}"/><rect y="670" width="540" height="12" fill="{WOOD_D}"/>'
    it = (spoon(170, 622, 0.45, -90) + sticks(380, 628, 0.45, -90)) if items else ""
    return top + it


def ban_an(mood="open"):
    body, arm, hd = figure(270, 300, 1.7, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood=mood)
    return svg(VB, g("room", kitchen_wall()), g("kid", body, arm, hd), g("table", table_front()))


def wood_top():
    planks = "".join(f'<rect x="0" y="{y}" width="540" height="118" fill="{WOOD if k % 2 else "#94643A"}"/><path d="M0 {y} L540 {y}" stroke="{WOOD_D}" stroke-width="4"/>'
                     for k, y in enumerate(range(0, 960, 120)))
    return planks.replace("#94643A", WOOD_D) if False else f'<rect width="540" height="960" fill="{WOOD}"/>' + "".join(f'<path d="M0 {y} L540 {y}" stroke="{WOOD_D}" stroke-width="4" stroke-opacity="0.6"/>' for y in range(120, 960, 120))


def cham_tay(mode="lanh"):
    items = spoon(150, 400, 1.0, 0) + sticks(392, 370, 1.0, 0)
    hands = hand(150, 690, 1.0) + hand(392, 690, 1.0, flip=True)
    sleeves = "".join(f'<rect x="{x - 52}" y="862" width="104" height="120" rx="30" fill="{ORANGE}"/>' for x in (150, 392))
    fx = ""
    if mode == "lanh":
        fx = "".join(f'<path d="M{x} {y} q14 -12 28 0" stroke="{ICE}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((70, 370), (205, 360), (60, 490), (215, 480), (100, 300)))
    if mode == "am":
        fx = "".join(f'<path d="M{x} 560 L{x} 520" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/><path d="M{x - 12} 532 L{x} 516 L{x + 12} 532" stroke="{ORANGE}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (138, 380))
    return svg(VB, g("table", wood_top(), items), g("fx", fx), g("hands", hands, sleeves))


def therm(x, y):
    return (f'<rect x="{x - 14}" y="{y}" width="28" height="220" rx="14" fill="{W}"/><circle cx="{x}" cy="{y + 230}" r="26" fill="{ORANGE}"/>'
            f'<rect x="{x - 6}" y="{y + 110}" width="12" height="120" rx="6" fill="{ORANGE}"/>'
            + "".join(f'<path d="M{x + 14} {y + 20 + k * 20} L{x + 26} {y + 20 + k * 20}" stroke="{WALL_D}" stroke-width="3"/>' for k in range(10)))


def nhiet_ke():
    items = spoon(150, 360, 1.0, 0) + sticks(392, 330, 1.0, 0) + therm(250, 380) + therm(480, 380)
    line = f'<path d="M210 490 L520 490" stroke="{W}" stroke-width="5" stroke-dasharray="12 10"/>'
    return svg(VB, g("table", wood_top(), items), g("fx", line), g("hands", ""))


def nang_nong():
    sky = f'<rect width="540" height="960" fill="{SKY_M}"/><circle cx="420" cy="180" r="70" fill="{Y}"/>'
    rays = "".join(f'<path d="M{420 + 90 * math.cos(math.radians(a)):.0f} {180 + 90 * math.sin(math.radians(a)):.0f} L{420 + 120 * math.cos(math.radians(a)):.0f} {180 + 120 * math.sin(math.radians(a)):.0f}" stroke="{Y}" stroke-width="10" stroke-linecap="round"/>' for a in range(0, 360, 30))
    ground = f'<rect y="700" width="540" height="260" fill="{GRASS}"/>'
    tbl = (f'<rect x="40" y="560" width="460" height="40" rx="10" fill="{WOOD}"/><rect x="70" y="600" width="24" height="200" fill="{WOOD_D}"/><rect x="446" y="600" width="24" height="200" fill="{WOOD_D}"/>')
    it = spoon(180, 540, 0.5, -90) + sticks(370, 546, 0.5, -90)
    heat = "".join(f'<path d="M{x} 500 C{x - 12} 470 {x + 12} 450 {x} 420 C{x - 12} 390 {x + 12} 370 {x} 340" stroke="{ORANGE}" stroke-width="8" fill="none" stroke-linecap="round"/>' for x in (130, 180, 230))
    return svg(VB, g("sky", sky, rays, ground), g("table", tbl, it), g("heat", heat))


SOFA, SOFA_D, RUG = "#1F7FC4", "#145A9E", "#E3BC78"


def feather(x0, y0, x1, y1, w=26):
    """Lông vũ trắng từ gốc (x0,y0) tới ngọn (x1,y1)."""
    L = math.hypot(x1 - x0, y1 - y0); a = math.degrees(math.atan2(y1 - y0, x1 - x0))
    return (f'<g transform="translate({x0} {y0}) rotate({a:.1f})">'
            f'<path d="M0 0 C{L * 0.3:.0f} {-w:.0f} {L * 0.8:.0f} {-w * 0.8:.0f} {L:.0f} 0 C{L * 0.8:.0f} {w * 0.8:.0f} {L * 0.3:.0f} {w:.0f} 0 0Z" fill="{W}"/>'
            f'<path d="M-14 0 L{L * 0.95:.0f} 0" stroke="{GREY}" stroke-width="3" stroke-linecap="round"/></g>')


def living():
    wall = f'<rect width="540" height="960" fill="{WALL}"/><rect y="760" width="540" height="200" fill="{WOOD}"/><rect y="760" width="540" height="12" fill="{WOOD_D}"/>'
    frame = f'<rect x="70" y="200" width="130" height="100" rx="8" fill="{W}"/><path d="M84 286 L120 240 L150 270 L170 250 L188 286Z" fill="{GRASS_D}"/><circle cx="170" cy="225" r="12" fill="{Y}"/>'
    plant = f'<rect x="440" y="640" width="60" height="70" rx="12" fill="{ORANGE}"/><circle cx="470" cy="610" r="40" fill="{GRASS_D}"/><circle cx="450" cy="580" r="28" fill="{GRASS}"/>'
    sofa_back = f'<rect x="20" y="430" width="500" height="200" rx="40" fill="{SOFA_D}"/>'
    sofa_front = (f'<rect x="10" y="590" width="520" height="110" rx="34" fill="{SOFA}"/><rect x="0" y="520" width="70" height="190" rx="30" fill="{SOFA}"/>'
                  f'<rect x="470" y="520" width="70" height="190" rx="30" fill="{SOFA}"/><rect x="40" y="700" width="30" height="60" fill="{WOOD_D}"/><rect x="470" y="700" width="30" height="60" fill="{WOOD_D}"/>')
    return wall + frame + plant + sofa_back, sofa_front


def sofa(mode="tu"):
    back, front = living()
    s = 1.5
    if mode == "tu":
        kx, top = 250, 330
        body, arm, hd = figure(kx, top, s, ORANGE, BLUE_D, HAIR, "girl", "sofa", "reach", mood="smile")
        hx, hy = kx + 96 * s, top + 110 * s
        fe = feather(hx, hy, kx + 14, top + 66 * s, 22)
        kids = body + hd + arm + fe
        extra = ""
    else:
        kx, top = 170, 330
        body, arm, hd = figure(kx, top, s, ORANGE, BLUE_D, HAIR, "girl", "sofa", "lap", mood="open")
        fx_, ftop = 390, 320
        body2, arm2, hd2 = figure(fx_, ftop, s, LEAF, BLUE_D, WOOD_D, "boy", "sofa", "reach", mood="smile")
        # bạn ngồi bên phải, tay vươn sang trái
        body2 = f'<g transform="translate({2 * fx_} 0) scale(-1 1)">{body2}{arm2}</g>'
        hx, hy = fx_ - 96 * s, ftop + 110 * s
        fe = feather(hx, hy, kx + 30, top + 80 * s, 22)
        laugh = "".join(f'<path d="M{x} {y} q10 -14 20 0" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round"/>' for x, y in ((90, 360), (110, 330), (250, 340)))
        kids = body + arm + hd + body2 + hd2 + fe
        extra = laugh
    return svg(VB, g("room", back, front), g("kid", kids), g("fx", extra), g("sofa", ""))


def long_tay():
    bg = f'<rect width="540" height="960" fill="{SOFA_D}"/><rect y="0" width="540" height="960" fill="{SOFA}" fill-opacity="0.5"/>'
    hnd = hand(270, 640, 1.6) + f'<rect x="206" y="890" width="128" height="120" rx="34" fill="{ORANGE}"/>'
    fe = feather(80, 420, 420, 560, 40)
    return svg(VB, g("room", bg), g("kid", hnd), g("fx", fe), g("sofa", ""))


def can_canh(mode):
    """Cận một bàn tay: đầu ngón đặt lên thìa (sắt) hoặc đũa (gỗ) nằm ngang; chấm hơi ấm cam."""
    hx, hy, s = 270, 760, 1.7
    tip_y = hy - 122 * s + 10          # đỉnh ngón giữa
    if mode == "sat":
        item = spoon(470, tip_y + 28, 1.3, 90)
    elif mode == "go":
        item = sticks(470, tip_y + 28, 1.3, 90)
    else:
        item = ""
    hnd = hand(hx, hy, s) + f'<rect x="{hx - 64}" y="{hy + 175 * s - 30:.0f}" width="128" height="200" rx="34" fill="{ORANGE}"/>'
    glow = lambda cx, cy, r, op: f'<circle cx="{cx}" cy="{cy:.0f}" r="{r}" fill="{ORANGE}" fill-opacity="{op}"/>'
    wave = lambda x, y0: f'<path d="M{x} {y0:.0f} c-10 -20 10 -30 0 -50 c-10 -20 10 -30 0 -50" stroke="{ORANGE}" stroke-width="8" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>'
    if mode == "sat":     # hơi ấm chạy dọc thìa đi mất, đầu ngón lạnh
        dots = "".join(glow(x, tip_y + 28, 9, 0.8) for x in range(320, 540, 45))
        dots += "".join(f'<path d="M{x} {y:.0f} q12 -10 24 0" stroke="{ICE}" stroke-width="7" fill="none" stroke-linecap="round"/>' for x, y in ((200, tip_y - 50), (300, tip_y - 60), (250, tip_y - 100)))
    elif mode == "go":    # hơi ấm ở yên: quầng ấm quanh đầu ngón
        dots = glow(270, tip_y + 60, 110, 0.18) + glow(270, tip_y + 60, 70, 0.18)
    else:                 # da mất nhiệt: hơi ấm bốc khỏi đầu ngón
        dots = glow(270, tip_y + 60, 90, 0.15) + wave(240, tip_y - 20) + wave(300, tip_y - 40)
    return svg(VB, g("table", wood_top(), item), g("hands", hnd), g("dots", dots))


def robot_lab():
    bg = f'<rect width="540" height="960" fill="{WALL}"/><rect y="700" width="540" height="260" fill="{SAND_D}"/><rect y="700" width="540" height="14" fill="{WOOD}"/>'
    hnd = hand(330, 700, 1.25) + f'<rect x="282" y="916" width="96" height="80" rx="28" fill="{ORANGE}"/>'
    base = f'<rect x="20" y="600" width="150" height="110" rx="24" fill="{STEEL_D}"/>'
    arm = (f'<path d="M95 600 L95 330 L300 300 L330 700" stroke="{STEEL}" stroke-width="40" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
           + "".join(f'<circle cx="{x}" cy="{y}" r="28" fill="{STEEL_D}"/><circle cx="{x}" cy="{y}" r="10" fill="{ICE}"/>' for x, y in ((95, 330), (300, 300))))
    foam = f'<rect x="295" y="700" width="70" height="56" rx="18" fill="{Y}"/>'
    lamp = f'<circle cx="60" cy="640" r="12" fill="{LEAF}"/>'
    return svg(VB, g("room", bg, base, lamp, arm), g("kid", hnd), g("fx", foam), g("sofa", ""))




def sparkle(x, y, s=1.0, col=Y):
    return f'<path d="M{x} {y - 22 * s:.0f} L{x + 6 * s:.0f} {y - 6 * s:.0f} L{x + 22 * s:.0f} {y} L{x + 6 * s:.0f} {y + 6 * s:.0f} L{x} {y + 22 * s:.0f} L{x - 6 * s:.0f} {y + 6 * s:.0f} L{x - 22 * s:.0f} {y} L{x - 6 * s:.0f} {y - 6 * s:.0f}Z" fill="{col}"/>'







# ================= Gấu túi có vân tay giống hệt người =================
from fp import fprint  # noqa: E402

BROWN = "#5E270E"
SKY_HI = "#8AA6CF"


def fur(cx, cy, rx, ry, n, col, seed, ln=10, op=0.5, sw=2.2):
    """Nét lông ngắn rải trong một elip, hướng tủa ra ngoài và hơi rủ xuống."""
    r = random.Random(seed)
    out = []
    for _ in range(n):
        a = r.uniform(0, 2 * math.pi); d = r.uniform(0.25, 1.0) ** 0.6
        x, y = cx + rx * d * math.cos(a), cy + ry * d * math.sin(a)
        L = ln * r.uniform(0.6, 1.2)
        out.append(f'M{x:.1f} {y:.1f} l{L * math.cos(a) * 0.6:.1f} {L * math.sin(a) * 0.6 + L * 0.4:.1f}')
    return f'<path d="{" ".join(out)}" stroke="{col}" stroke-opacity="{op}" stroke-width="{sw}" stroke-linecap="round" fill="none"/>'


def leaf(x, y, a, L=70, w=14, col=LEAF):
    """Lá bạch đàn: dài, hẹp hình lưỡi liềm, có gân giữa."""
    ca, sa = math.cos(math.radians(a)), math.sin(math.radians(a))

    def P(u, v):
        return f"{x + u * ca - v * sa:.1f} {y + u * sa + v * ca:.1f}"
    return (f'<path d="M{P(0, 0)} Q{P(L * 0.4, -w)} {P(L, 2)} Q{P(L * 0.5, w * 0.7)} {P(0, 0)}Z" fill="{col}"/>'
            f'<path d="M{P(2, 0)} Q{P(L * 0.5, -w * 0.15)} {P(L * 0.95, 2)}" stroke="{LEAF_L}" stroke-opacity="0.7" stroke-width="1.6" fill="none"/>')


def leaves(spec, L=78, w=13):
    return "".join(leaf(x, y, a, L, w, c) for (x, y, a, c) in spec)


def gum_trunk(x0=318, w=92, seed=4):
    """Thân bạch đàn vỏ trơn, loang mảng vàng nhạt / xám."""
    out = f'<path d="M{x0} 960 C{x0 - 6} 640 {x0 + 8} 330 {x0 - 4} 0 L{x0 + w} 0 C{x0 + w + 10} 330 {x0 + w - 4} 640 {x0 + w + 6} 960Z" fill="{SAND}"/>'
    r = random.Random(seed)
    for _ in range(14):
        yy = r.uniform(0, 940); hh = r.uniform(40, 120); xx = x0 + r.uniform(4, w - 30)
        out += f'<path d="M{xx:.0f} {yy:.0f} q{r.uniform(10, 24):.0f} {hh / 2:.0f} 0 {hh:.0f} q-8 {-hh / 2:.0f} 0 {-hh:.0f}Z" fill="{GREY_L}" fill-opacity="0.75"/>'
    out += f'<path d="M{x0 + w - 14} 0 C{x0 + w - 2} 330 {x0 + w - 16} 640 {x0 + w - 8} 960" stroke="{SAND_D}" stroke-width="14" fill="none"/>'
    return out


BR_LEAVES = [(70, 102, 100, LEAF_D), (100, 110, 75, LEAF), (130, 122, 115, TREE_D), (160, 130, 85, LEAF),
             (190, 132, 105, LEAF_D), (220, 130, 70, LEAF), (250, 128, 120, LEAF_D), (55, 98, 140, LEAF)]


def branch(y=140):
    d = f"M330 {y} C250 {y - 20} 160 {y} 40 {y - 45}"
    out = (f'<path d="{d}" stroke="{WOOD_D}" stroke-width="16" fill="none" stroke-linecap="round"/>'
           f'<path d="{d}" stroke="{SAND_D}" stroke-opacity="0.5" stroke-width="5" fill="none" stroke-linecap="round" transform="translate(0 -4)"/>')
    return out + leaves([(x, yy - 140 + y, a, c) for (x, yy, a, c) in BR_LEAVES])


def tree_bg(sky=SKY_HI):
    return (f'<rect width="540" height="960" fill="{sky}"/><rect y="560" width="540" height="400" fill="{BLUE_D}" fill-opacity="0.2"/>'
            + leaves([(460, 80, 30, LEAF_D), (500, 140, 70, LEAF), (430, 40, 110, TREE_D), (20, 520, 60, LEAF_D), (40, 600, 100, LEAF)], 90, 16))


def _eyes(sleep=False):
    o = ""
    for ex in (-46, 36):
        if sleep:
            o += f'<path d="M{ex - 11} -8 Q{ex} 2 {ex + 11} -8" stroke="{DEEP}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        else:
            o += (f'<ellipse cx="{ex}" cy="-8" rx="9" ry="10" fill="{DEEP}"/><ellipse cx="{ex}" cy="-8" rx="9" ry="10" fill="{GREY_D}" fill-opacity="0.35"/>'
                  f'<circle cx="{ex + 3}" cy="-12" r="3" fill="{W}"/>')
        o += f'<path d="M{ex - 12} -18 q12 -9 24 0" stroke="{GREY_D}" stroke-width="2.5" fill="none" stroke-linecap="round"/>'
    return o


def koala_head(sleep=False, seed=0):
    """Đầu gấu túi quanh (0,0): tai tròn to viền lông trắng xù, mũi to hình thìa sẫm, mắt nhỏ."""
    o = ""
    for ex, ey in ((-92, -48), (70, -62)):
        o += f'<circle cx="{ex}" cy="{ey}" r="50" fill="{GREY}"/>'
        o += f'<circle cx="{ex + (8 if ex < 0 else -8)}" cy="{ey + 4}" r="34" fill="{W}" fill-opacity="0.9"/>'
        r = random.Random(ex + seed)
        st = []
        for _ in range(110):
            a = r.uniform(0, 2 * math.pi); d = r.uniform(18, 44); L = r.uniform(6, 15); bend = r.uniform(-0.5, 0.5)
            px, py = ex + (8 if ex < 0 else -8) + d * math.cos(a), ey + 4 + d * math.sin(a)
            st.append(f'M{px:.1f} {py:.1f} q{L * math.cos(a + bend) * 0.6:.1f} {L * math.sin(a + bend) * 0.6:.1f} {L * math.cos(a):.1f} {L * math.sin(a):.1f}')
        o += f'<path d="{" ".join(st)}" stroke="{W}" stroke-opacity="0.85" stroke-width="2" stroke-linecap="round" fill="none"/>'
        o += f'<circle cx="{ex + (12 if ex < 0 else -12)}" cy="{ey + 8}" r="18" fill="{GREY_L}" fill-opacity="0.8"/>'
    o += f'<path d="M-95 10 C-100 -60 -50 -95 0 -95 C55 -95 95 -60 92 5 C90 60 45 92 -2 92 C-50 92 -92 60 -95 10Z" fill="{GREY}"/>'
    o += fur(0, 0, 85, 80, 90, GREY_L, 5 + seed, 9, 0.5)
    o += f'<ellipse cx="-4" cy="40" rx="52" ry="40" fill="{GREY_L}" fill-opacity="0.55"/>'
    o += _eyes(sleep)
    nose = "M-30 2 C-32 -22 28 -22 26 2 C24 40 14 62 -2 62 C-18 62 -28 40 -30 2Z"
    o += (f'<path d="{nose}" fill="{GREY_D}"/><path d="{nose}" fill="{BROWN}" fill-opacity="0.55"/><path d="{nose}" fill="{DEEP}" fill-opacity="0.35"/>'
          f'<path d="M-14 0 C-12 -8 4 -10 10 -4" stroke="{W}" stroke-opacity="0.45" stroke-width="4" fill="none" stroke-linecap="round"/>'
          f'<ellipse cx="-14" cy="50" rx="5" ry="3" fill="{BROWN}"/><ellipse cx="10" cy="50" rx="5" ry="3" fill="{BROWN}"/>')
    o += f'<path d="M-16 74 Q-2 82 12 74" stroke="{GREY_D}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return o


def claw_hand(x, y, n=5, ang=0, s=1.0):
    """Bàn tay xám nhìn mặt lưng, các ngón gập bám, móng sẫm cong (dùng khi tay ôm thân / với lá)."""
    o = f'<g transform="translate({x} {y}) rotate({ang}) scale({s})">'
    for k in range(n):
        dy = -24 + k * 12
        o += f'<path d="M-12 {dy} q14 -4 22 2" stroke="{GREY_D}" stroke-width="9" stroke-linecap="round" fill="none"/>'
        o += f'<path d="M8 {dy + 1} q8 2 6 10" stroke="{DEEP}" stroke-width="3.2" stroke-linecap="round" fill="none"/>'
    return o + "</g>"


def koala(x, y, s=1.0, sleep=False, joey=False, reach=False, seed=0):
    """Gấu túi ôm thân cây (thân ở bên phải), nhìn 3/4. reach: tay trái vươn lên trái với lá."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="60" cy="40" rx="70" ry="150" fill="{GREY_D}" fill-opacity="0.18"/>'
    o += f'<path d="M-30 120 C10 150 60 160 96 140 L104 170 C60 196 0 186 -40 160Z" fill="{GREY}"/>'
    o += f'<path d="M-95 -40 C-120 60 -90 170 -10 185 C60 196 110 140 100 40 C92 -50 40 -110 -20 -110 C-70 -110 -88 -80 -95 -40Z" fill="{GREY}"/>'
    o += fur(0, 40, 90, 130, 140, GREY_L, 1 + seed, 11, 0.55) + fur(0, 40, 90, 130, 60, GREY_D, 2 + seed, 9, 0.35)
    o += f'<ellipse cx="-45" cy="40" rx="42" ry="95" transform="rotate(8 -45 40)" fill="{W}" fill-opacity="0.4"/>'
    o += fur(-55, 50, 30, 80, 40, W, 3 + seed, 9, 0.8)
    o += f'<ellipse cx="-30" cy="160" rx="45" ry="22" fill="{W}" fill-opacity="0.45"/>'
    if joey:   # gấu túi con thò đầu ra khỏi túi (túi mở về phía dưới-sau)
        o += f'<path d="M-70 95 Q-30 140 30 120 Q0 160 -60 150Z" fill="{GREY_D}" fill-opacity="0.5"/>'
        o += f'<g transform="translate(-38 110) scale(0.36)">{koala_head(seed=7)}</g>'
    if reach:
        reach_arm = (f'<path d="M-80 -40 C-170 -90 -200 -200 -215 -300" stroke="{GREY}" stroke-width="44" fill="none" stroke-linecap="round"/>'
                     + fur(-180, -170, 30, 110, 40, GREY_L, 90 + seed, 9, 0.5)
                     + leaves([(-215, -330, -100, LEAF), (-205, -330, -60, LEAF_D), (-225, -325, -140, TREE_D)], 70, 13)
                     + claw_hand(-212, -312, 5, -90, 1.1))
    o += f'<path d="M-20 -60 C30 -80 80 -70 112 -50 L112 -20 C70 -36 30 -30 -10 -10Z" fill="{GREY}"/>'
    o += fur(50, -45, 55, 18, 30, GREY_L, 4 + seed, 8, 0.5)
    o += claw_hand(116, -34, 5)
    o += f'<g transform="translate(-55 -150)">{koala_head(sleep, seed)}</g>'
    if reach:
        o += reach_arm
    return o + "</g>"


def koala_tree(sleep=False, joey=False, reach=False, br=140, kx=250, ky=520, ks=1.15):
    return g("bg", tree_bg()), g("tree", gum_trunk() + branch(br)), g("koala", koala(kx, ky, ks, sleep, joey, reach))


def head_adult(cx, cy, r, hair=GREY, glasses=True, mood="smile"):
    o = head(cx, cy, r, hair, "boy", mood)
    if glasses:
        for sx in (-1, 1):
            o += f'<circle cx="{cx + sx * r * 0.36:.1f}" cy="{cy + r * 0.12:.1f}" r="{r * 0.22:.1f}" fill="none" stroke="{DEEP}" stroke-width="{r * 0.06:.1f}"/>'
        o += f'<path d="M{cx - r * 0.14:.1f} {cy + r * 0.1:.1f} L{cx + r * 0.14:.1f} {cy + r * 0.1:.1f}" stroke="{DEEP}" stroke-width="{r * 0.06:.1f}"/>'
    return o


def adult(cx, foot, s, shirt=W, pants=GREY_D, arm_up=None, hair=GREY):
    """Người lớn đứng (≈ 6,5 đầu), tay trái buông; arm_up=(dx, dy) đưa tay phải tới điểm đó (toạ độ riêng)."""
    r = 30
    o = f'<g transform="translate({cx} {foot}) scale({s})">'
    o += "".join(f'<rect x="{sx * 17 - 13}" y="-190" width="26" height="182" rx="11" fill="{pants}"/><ellipse cx="{sx * 20}" cy="-6" rx="22" ry="10" fill="{WOOD_D}"/>' for sx in (-1, 1))
    o += f'<path d="M-40 -330 Q-40 -350 -20 -350 L20 -350 Q40 -350 40 -330 L44 -196 Q44 -186 34 -186 L-34 -186 Q-44 -186 -44 -196Z" fill="{shirt}" stroke="{GREY_L}" stroke-width="3"/>'
    o += f'<path d="M-14 -350 L0 -326 L14 -350Z" fill="{SAND_D}"/><rect x="-10" y="-366" width="20" height="18" rx="6" fill="{SAND_D}"/>'
    o += f'<path d="M-40 -336 Q-54 -300 -52 -240" stroke="{shirt}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="-52" cy="-232" r="11" fill="{SKIN}"{OUT}/>'
    if arm_up:
        ax, ay = arm_up
        o += f'<path d="M40 -336 Q{(40 + ax) / 2 + 20:.0f} {(-336 + ay) / 2 + 20:.0f} {ax} {ay}" stroke="{shirt}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="{ax}" cy="{ay}" r="11" fill="{SKIN}"{OUT}/>'
    else:
        o += f'<path d="M40 -336 Q54 -300 52 -240" stroke="{shirt}" stroke-width="22" fill="none" stroke-linecap="round"/><circle cx="52" cy="-232" r="11" fill="{SKIN}"{OUT}/>'
    o += head_adult(0, -398, r, hair)
    return o + "</g>"


def magnifier(x, y, r=40, ang=40, inner=""):
    a = math.radians(ang)
    hx, hy = x + (r + 6) * math.cos(a), y + (r + 6) * math.sin(a)
    return (f'<path d="M{hx:.0f} {hy:.0f} L{hx + 70 * math.cos(a):.0f} {hy + 70 * math.sin(a):.0f}" stroke="{WOOD_D}" stroke-width="16" stroke-linecap="round"/>'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="{W}" fill-opacity="0.35"/>{inner}'
            f'<circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{GREY_D}" stroke-width="9"/>'
            f'<path d="M{x - r * 0.55:.0f} {y - r * 0.3:.0f} A{r * 0.65:.0f} {r * 0.65:.0f} 0 0 1 {x - r * 0.1:.0f} {y - r * 0.62:.0f}" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round"/>')


# ---------- cảnh ----------
def so_sanh():
    """Khung 0: đầu ngón tay người (trên) và đệm đầu ngón gấu túi (dưới), cùng kiểu vân móc."""
    bg = f'<rect width="540" height="960" fill="{NAVY}"/>'
    FING = "M152 560 L157 400 C158 296 322 296 323 400 L328 560Z"
    hum = (f'<path d="{FING}" fill="{SAND}"/>'
           f'<path d="M172 410 C174 352 198 330 222 326" stroke="{W}" stroke-opacity="0.35" stroke-width="10" fill="none" stroke-linecap="round"/>'
           f'<path d="M314 410 L317 552" stroke="{SAND_D}" stroke-width="14" stroke-opacity="0.8" stroke-linecap="round"/>'
           f'<ellipse cx="240" cy="420" rx="70" ry="86" fill="{SAND_D}" fill-opacity="0.45"/>' + fprint(240, 420, 70, 86, "loop", 0, WOOD_D, 1.8, 20, 3, 0.85)
           + f'<path d="M182 520 Q240 532 298 520 M192 536 Q240 546 288 536" stroke="{WOOD}" stroke-opacity="0.45" stroke-width="3" fill="none" stroke-linecap="round"/>'
           f'<path d="{FING}" fill="none" stroke="{SAND_D}" stroke-width="4"/>')
    ko = (f'<path d="M150 960 L160 680 C160 610 320 610 320 680 L330 960Z" fill="{GREY}"/>' + fur(240, 820, 80, 120, 80, GREY_L, 31, 10, 0.5)
          + f'<ellipse cx="240" cy="680" rx="72" ry="84" fill="{GREY_D}"/>' + fprint(240, 680, 72, 84, "loop", 0, GREY_L, 1.7, 18, 4, 0.85)
          + f'<path d="M232 596 Q262 530 300 536 Q276 552 256 600Z" fill="{GREY_D}" stroke="{GREY_L}" stroke-width="2.2"/>')
    return svg(VB, g("bg", bg), g("human", hum), g("koala", f'<g transform="translate(0 40)">{ko}</g>'), g("fx", sparkle(420, 430, 0.9) + sparkle(80, 640, 0.7, W)))


def ban_tay():
    """Cận lòng bàn tay trước (phải) của gấu túi: ngón I–II là hai ngón cái, khe hở, rồi ngón III–V;
    đệm đầu ngón da trần có vân; đệm lòng bàn tay sần; móng dài cong vào lòng bàn tay."""
    o = f'<rect width="540" height="960" fill="{NAVY}"/>'
    h = '<g transform="translate(280 620)">'
    h += f'<path d="M-115 330 C-125 230 -135 150 -115 70 L115 70 C135 150 125 230 115 330Z" fill="{GREY}"/>' + fur(0, 210, 105, 110, 120, GREY_L, 9, 12, 0.5)
    h += f'<path d="M-150 50 C-175 -40 -120 -120 -10 -122 C100 -124 160 -70 152 20 C146 80 90 112 0 112 C-80 112 -140 98 -150 50Z" fill="{GREY}"/>'
    h += f'<path d="M-120 40 C-130 -30 -80 -85 0 -86 C80 -86 120 -40 116 20 C112 64 70 86 0 86 C-66 86 -112 76 -120 40Z" fill="{GREY_D}"/>'
    r = random.Random(21)
    h += "".join(f'<circle cx="{105 * d * math.cos(a):.1f}" cy="{75 * d * math.sin(a):.1f}" r="{r.uniform(2, 4.5):.1f}" fill="{GREY}" fill-opacity="0.45"/>'
                 for a, d in [(r.uniform(0, 2 * math.pi), r.uniform(0, 1) ** 0.5) for _ in range(170)])
    digits = [(-95, -40, -205, -120, "whorl"), (-70, -80, -150, -205, "loop"), (-10, -100, -20, -250, "loop"), (50, -100, 60, -255, "whorl"), (105, -75, 135, -215, "loop")]
    pads, claws = "", ""
    for k, (bx, by, tx, ty, kind) in enumerate(digits):
        ang = math.degrees(math.atan2(ty - by, tx - bx))
        h += f'<path d="M{bx} {by} L{tx} {ty}" stroke="{GREY}" stroke-width="78" stroke-linecap="round"/>'
        rot = ang + 90
        pads += f'<ellipse cx="{tx}" cy="{ty}" rx="30" ry="38" transform="rotate({rot:.0f} {tx} {ty})" fill="{GREY_D}"/>' + fprint(tx, ty, 30, 38, kind, rot, GREY_L, 1.3, 12, 7 + k, 0.85)
        ux, uy = math.cos(math.radians(ang)), math.sin(math.radians(ang)); px, py = -uy, ux
        inward = 1 if k < 2 else (-1 if k > 2 else 0.3)
        sx, sy = tx + 36 * ux, ty + 36 * uy
        ex, ey = sx + 50 * ux + 24 * inward * px, sy + 50 * uy + 24 * inward * py
        qx, qy = sx + 40 * ux, sy + 40 * uy
        claws += f'<path d="M{sx - 7 * px:.0f} {sy - 7 * py:.0f} Q{qx:.0f} {qy:.0f} {ex:.0f} {ey:.0f} Q{qx - 6 * ux:.0f} {qy - 6 * uy:.0f} {sx + 7 * px:.0f} {sy + 7 * py:.0f}Z" fill="{GREY_D}" stroke="{GREY_L}" stroke-width="2.2" stroke-linejoin="round"/>'
    h += f'<path d="M-52 -84 Q-56 -140 -78 -190" stroke="{NAVY}" stroke-opacity="0.45" stroke-width="5" fill="none" stroke-linecap="round"/>'
    h += fur(0, 100, 140, 26, 50, GREY_L, 11, 10, 0.5)
    return svg(VB, g("bg", o), g("hand", h + pads + claws + "</g>"))


def dau_ngon():
    """Phóng to một đệm đầu ngón gấu túi: các đường gờ song song uốn vòng (vân móc) phủ kín."""
    bg = f'<rect width="540" height="960" fill="{NAVY}"/>'
    pad = (f'<path d="M60 960 L70 560 C70 330 470 330 470 560 L480 960Z" fill="{GREY}"/>' + fur(270, 820, 190, 120, 140, GREY_L, 41, 12, 0.5)
           + f'<ellipse cx="270" cy="520" rx="190" ry="215" fill="{GREY_D}"/>' + fprint(270, 520, 190, 215, "loop", 0, GREY_L, 3.2, 24, 12, 0.9))
    claw = f'<path d="M250 310 Q300 170 380 175 Q320 210 290 318Z" fill="{GREY_D}" stroke="{GREY_L}" stroke-width="3"/>'
    return svg(VB, g("bg", bg), g("pad", pad, claw), g("fx", sparkle(450, 300, 0.9) + sparkle(90, 420, 0.6, W)))


def lab_room():
    return (f'<rect width="540" height="960" fill="{WALL}"/><rect y="700" width="540" height="260" fill="{GREY_L}"/>'
            f'<rect x="0" y="640" width="540" height="70" fill="{GREY}"/><rect x="0" y="632" width="540" height="12" fill="{GREY_D}"/>')


def kinh_hv(mode="two"):
    """Kính hiển vi điện tử: cột trụ lớn trên bàn, màn hình bên cạnh hiện đường vân. two: hai dấu vân cạnh nhau."""
    room = lab_room()
    col = (f'<rect x="70" y="330" width="120" height="310" rx="16" fill="{GREY_L}" stroke="{GREY}" stroke-width="5"/>'
           f'<rect x="100" y="250" width="60" height="90" rx="10" fill="{GREY}"/><rect x="90" y="560" width="140" height="60" rx="10" fill="{GREY}"/>'
           f'<rect x="88" y="380" width="84" height="12" rx="6" fill="{BLUE}"/><rect x="88" y="410" width="84" height="12" rx="6" fill="{BLUE}"/>'
           f'<circle cx="130" cy="480" r="22" fill="{GREY_D}"/><circle cx="130" cy="480" r="10" fill="{BLUE}"/>')
    mon = f'<rect x="230" y="230" width="270" height="200" rx="14" fill="{DEEP}"/><rect x="244" y="244" width="242" height="172" rx="6" fill="{GREY_D}"/>'
    mon += f'<rect x="350" y="430" width="30" height="60" fill="{GREY_D}"/><rect x="300" y="486" width="130" height="18" rx="8" fill="{GREY_D}"/>'
    if mode == "two":
        mon += (f'<ellipse cx="305" cy="330" rx="48" ry="62" fill="{SAND_D}"/>' + fprint(305, 330, 48, 62, "loop", 0, WOOD_D, 1.4, 16, 3, 0.9)
                + f'<ellipse cx="425" cy="330" rx="48" ry="62" fill="{GREY}"/>' + fprint(425, 330, 48, 62, "loop", 0, GREY_L, 1.4, 16, 4, 0.9))
    else:
        mon += f'<rect x="244" y="244" width="242" height="172" fill="{GREY}"/>' + fprint(365, 330, 118, 84, "loop", 0, GREY_L, 2.0, 16, 9, 0.9)
    sci = adult(330, 930, 0.95, W, GREY_D, (-150, -330))
    return svg(VB, g("room", room), g("micro", col), g("screen", mon), g("kid", sci))


def cong_vien():
    """Công viên động vật ở Úc: hàng rào gỗ, cây bạch đàn thấp; nhà khoa học cầm kính lúp soi tay gấu túi ngồi trên cành."""
    bg = (f'<rect width="540" height="960" fill="{SKY_HI}"/><rect y="640" width="540" height="320" fill="{GRASS}"/>'
          f'<path d="M0 640 Q140 610 270 640 T540 632 L540 660 L0 660Z" fill="{GRASS_D}"/>'
          + "".join(f'<rect x="{x}" y="590" width="14" height="90" rx="4" fill="{WOOD}"/>' for x in range(10, 540, 70))
          + f'<rect x="0" y="606" width="540" height="12" fill="{WOOD_D}"/><rect x="0" y="640" width="540" height="12" fill="{WOOD_D}"/>')
    tree = (f'<path d="M390 960 C380 720 400 520 380 330 L440 330 C450 520 440 720 460 960Z" fill="{SAND}"/>'
            f'<path d="M390 420 C330 400 260 410 200 380" stroke="{WOOD}" stroke-width="18" fill="none" stroke-linecap="round"/>'
            + leaves([(380, 300, 200, LEAF_D), (410, 280, 250, LEAF), (440, 300, 300, TREE_D), (230, 370, 230, LEAF), (260, 360, 280, LEAF_D), (470, 330, 330, LEAF)], 90, 15))
    ko = f'<g transform="translate(300 470) scale(0.55)">' + koala(0, 0, 1.0) + "</g>"
    sci = adult(150, 900, 0.95, W, GREY_D, (70, -380)) + magnifier(222, 525, 34, 140)
    return svg(VB, g("bg", bg), g("tree", tree), g("koala", ko), g("kid", sci))


def hai_van_scene():
    return ""


def tinh_tinh():
    """Bàn của cảnh sát năm 1975: thẻ lấy dấu vân tay 10 ô, khay mực; bàn tay tinh tinh in dấu lên thẻ; mũ cảnh sát."""
    room = f'<rect width="540" height="960" fill="{WALL_D}"/><rect y="420" width="540" height="540" fill="{WOOD}"/><rect y="420" width="540" height="16" fill="{WOOD_D}"/>'
    card = f'<rect x="60" y="500" width="330" height="360" rx="10" fill="{W}"/>'
    for i in range(2):
        for j in range(3):
            x, y = 82 + j * 102, 540 + i * 150
            card += f'<rect x="{x}" y="{y}" width="88" height="120" rx="6" fill="none" stroke="{GREY_L}" stroke-width="3"/>'
            if i * 3 + j < 3:
                card += fprint(x + 44, y + 60, 30, 40, "loop" if j != 1 else "whorl", 0, DEEP, 1.4, 12, 20 + j, 0.8)
    ink = f'<rect x="400" y="760" width="110" height="70" rx="10" fill="{GREY_D}"/><rect x="412" y="772" width="86" height="46" rx="6" fill="{DEEP}"/>'
    cap = (f'<path d="M380 470 Q450 420 520 470 L520 500 L380 500Z" fill="{DEEP}"/><path d="M370 500 L530 500 Q520 520 450 520 Q380 520 370 500Z" fill="{GREY_D}"/>'
           f'<circle cx="450" cy="468" r="14" fill="{Y}"/>')
    CH, CHD = GREY_D, DEEP
    hand = ('<g transform="translate(300 700) rotate(-18)">'
            f'<path d="M-110 -760 C-90 -400 -62 -140 -52 -70 L58 -70 C76 -160 110 -420 140 -760Z" fill="{BROWN}"/>'
            + fur(14, -380, 85, 300, 300, WOOD, 51, 14, 0.6) + fur(14, -380, 85, 300, 100, WOOD_D, 52, 12, 0.5)
            + f'<path d="M-56 -76 C-66 -10 -48 50 0 62 C52 60 70 10 62 -76Z" fill="{CH}"/>'
            + f'<path d="M-30 -20 Q0 -4 34 -22" stroke="{CHD}" stroke-opacity="0.35" stroke-width="4" fill="none"/>')
    for k, (x, dx, L) in enumerate(((-36, -10, 96), (-12, -3, 112), (12, 4, 108), (34, 12, 88))):
        hand += (f'<path d="M{x} 40 L{x + dx} {40 + L}" stroke="{CH}" stroke-width="24" stroke-linecap="round"/>'
                 + "".join(f'<path d="M{x + dx * f - 8:.0f} {40 + L * f:.0f} q8 4 16 0" stroke="{CHD}" stroke-opacity="0.4" stroke-width="3" fill="none"/>' for f in (0.4, 0.72))
                 + f'<ellipse cx="{x + dx}" cy="{40 + L - 4}" rx="7" ry="9" fill="{GREY}" fill-opacity="0.8"/>')
    hand += f'<path d="M-50 -6 Q-80 20 -96 48" stroke="{CH}" stroke-width="26" fill="none" stroke-linecap="round"/><ellipse cx="-96" cy="50" rx="8" ry="9" fill="{GREY}" fill-opacity="0.8"/></g>'
    return svg(VB, g("room", room), g("card", card, ink, cap), g("hand", hand))


def tham_tu():
    """Bàn tay thám tử cầm kính lúp soi chiếc cốc thuỷ tinh có dấu vân tay; trong tròng kính vân hiện rõ."""
    room = f'<rect width="540" height="960" fill="{WALL_D}"/><rect y="640" width="540" height="320" fill="{WOOD}"/><rect y="640" width="540" height="16" fill="{WOOD_D}"/>'
    cup = (f'<path d="M180 380 L360 380 L340 660 L200 660Z" fill="{W}" fill-opacity="0.35" stroke="{W}" stroke-width="5"/>'
           f'<path d="M200 560 L340 560 L338 600 L203 600Z" fill="{SKY_D}" fill-opacity="0.5"/>'
           f'<path d="M210 400 L220 630" stroke="{W}" stroke-opacity="0.7" stroke-width="8" stroke-linecap="round"/>'
           f'<ellipse cx="290" cy="470" rx="24" ry="30" fill="{GREY_L}" fill-opacity="0.5"/>')
    lens = magnifier(290, 470, 80, 50, f'<ellipse cx="290" cy="470" rx="62" ry="72" fill="{GREY_L}" fill-opacity="0.55"/>' + fprint(290, 470, 62, 72, "loop", 0, DEEP, 1.6, 16, 33, 0.8))
    hand_ = (f'<path d="M378 588 L470 700" stroke="{WOOD_D}" stroke-width="22" stroke-linecap="round"/>'
             + hand(500, 760, 0.55, rot=-130))
    return svg(VB, g("room", room), g("cup", cup), g("lens", lens, hand_))


def chuot_tui():
    """Đồng cỏ Úc: chuột túi đứng, đuôi dài, chân sau to; vòng phóng to bàn tay trước: đầu ngón trơn, không có vân."""
    bg = (f'<rect width="540" height="960" fill="{SKY_HI}"/><rect y="700" width="540" height="260" fill="{SAND_D}"/>'
          f'<path d="M0 700 Q160 680 300 700 T540 690 L540 720 L0 720Z" fill="{GRASS_D}"/>'
          + "".join(f'<path d="M{x} 720 l-6 -26 M{x + 8} 720 l4 -30 M{x + 16} 720 l10 -22" stroke="{GRASS_D}" stroke-width="4" stroke-linecap="round"/>' for x in range(20, 540, 60)))
    K, KD, KL = SAND_D, WOOD, SAND
    roo = ('<g transform="translate(230 720)">'
           f'<ellipse cx="-10" cy="4" rx="150" ry="12" fill="{DEEP}" fill-opacity="0.15"/>'
           f'<path d="M-70 -60 C-150 -40 -230 -14 -300 -4 C-230 -26 -150 -86 -80 -120Z" fill="{K}"/>'          # đuôi dày, thon
           f'<path d="M-300 -4 C-280 -8 -260 -10 -240 -12" stroke="{KD}" stroke-opacity="0.5" stroke-width="6" stroke-linecap="round"/>'
           f'<path d="M-95 -130 C-110 -250 -50 -335 10 -345 C55 -350 72 -310 62 -255 C52 -185 32 -125 -5 -70 C-40 -50 -85 -70 -95 -130Z" fill="{K}"/>'  # thân
           f'<path d="M-30 -310 C0 -300 30 -250 30 -180 C28 -130 10 -100 -10 -80" stroke="{KL}" stroke-width="34" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>'  # ngực bụng sáng
           f'<ellipse cx="-45" cy="-115" rx="62" ry="80" fill="{K}"/><path d="M-100 -110 C-90 -170 -20 -180 0 -120" stroke="{KD}" stroke-opacity="0.35" stroke-width="5" fill="none"/>'  # đùi sau to
           f'<path d="M-70 -50 L-40 -14 L95 -12 Q112 -4 96 6 L-60 6 Q-80 0 -70 -50Z" fill="{K}"/><path d="M-40 4 L95 4" stroke="{KD}" stroke-opacity="0.4" stroke-width="5"/>'  # bàn chân sau dài
           f'<path d="M30 -265 Q60 -240 74 -205" stroke="{K}" stroke-width="16" fill="none" stroke-linecap="round"/>'   # tay trước ngắn
           f'<path d="M72 -205 q8 6 14 2 M70 -202 q6 10 12 10" stroke="{DEEP}" stroke-width="3" fill="none" stroke-linecap="round"/>'
           f'<path d="M0 -335 C5 -360 25 -372 48 -372 C80 -372 100 -360 112 -345 C116 -336 108 -330 96 -332 C80 -334 60 -322 40 -318 C20 -315 0 -320 0 -335Z" fill="{K}"/>'  # đầu + mõm dài
           f'<ellipse cx="111" cy="-342" rx="7" ry="5" fill="{DEEP}"/><path d="M96 -332 Q100 -326 106 -330" stroke="{KD}" stroke-width="2.5" fill="none"/>'
           f'<path d="M14 -362 C2 -400 4 -432 20 -446 C30 -420 32 -390 30 -364Z" fill="{K}"/><path d="M17 -372 C10 -398 12 -420 20 -432 C24 -410 25 -390 24 -372Z" fill="{KL}"/>'  # tai trái
           f'<path d="M32 -368 C30 -404 38 -436 56 -448 C60 -420 56 -392 46 -366Z" fill="{K}"/><path d="M37 -374 C37 -400 42 -422 52 -434 C54 -412 50 -392 44 -374Z" fill="{KL}"/>'
           f'<ellipse cx="58" cy="-352" rx="6" ry="7" fill="{DEEP}"/><circle cx="60" cy="-354" r="2" fill="{W}"/>'
           '</g>')
    inset = (f'<circle cx="400" cy="330" r="110" fill="{W}"/><circle cx="400" cy="330" r="110" fill="none" stroke="{GREY_D}" stroke-width="8"/>'
             f'<path d="M330 430 L360 330 L440 330 L470 430Z" fill="{SAND_D}"/>'
             + "".join(f'<path d="M{x} 335 L{x + dx} 255" stroke="{SAND_D}" stroke-width="28" stroke-linecap="round"/><ellipse cx="{x + dx}" cy="255" rx="14" ry="16" fill="{WOOD}" fill-opacity="0.5"/>'
                       f'<path d="M{x + dx - 4} 240 q4 -26 14 -30" stroke="{DEEP}" stroke-width="5" stroke-linecap="round" fill="none"/>' for x, dx in ((362, -12), (390, -4), (418, 4), (442, 12)))
             + f'<path d="M318 400 L345 380" stroke="{GREY_D}" stroke-width="8" stroke-linecap="round"/>'
             + f'<path d="M290 470 L325 420" stroke="{GREY_D}" stroke-width="8" stroke-linecap="round"/>')
    return svg(VB, g("bg", bg), g("roo", roo), g("inset", inset))


def hai_ban():
    """Hai bạn nhỏ đứng ở hai phía quả địa cầu, mỗi bạn một giá vẽ với cùng một bức tranh (mặt trời, cây)."""
    bg = f'<rect width="540" height="960" fill="{NAVY}"/>' + "".join(f'<circle cx="{(k * 97) % 540}" cy="{(k * 151) % 960}" r="{1 + k % 3}" fill="{W}" fill-opacity="0.5"/>' for k in range(40))
    globe = (f'<circle cx="270" cy="420" r="140" fill="{SKY_D}"/>'
             f'<path d="M170 350 Q200 300 250 370 Q280 350 250 380 Q210 400 190 380Z" fill="{LEAF}"/>'
             f'<path d="M300 430 Q340 400 380 430 Q390 490 340 510 Q300 500 300 460Z" fill="{LEAF}"/>'
             f'<path d="M210 470 Q230 450 250 470 Q240 510 215 500Z" fill="{LEAF_D}"/>'
             f'<path d="M150 420 A120 40 0 0 0 390 420" stroke="{W}" stroke-opacity="0.3" stroke-width="3" fill="none"/>')

    def easel(x, y):
        return (f'<path d="M{x - 40} {y + 160} L{x} {y - 10} L{x + 40} {y + 160}" stroke="{WOOD}" stroke-width="10" fill="none" stroke-linecap="round"/>'
                f'<rect x="{x - 60}" y="{y}" width="120" height="100" rx="6" fill="{W}"/>'
                f'<circle cx="{x + 30}" cy="{y + 28}" r="14" fill="{Y}"/><rect x="{x - 20}" y="{y + 50}" width="10" height="40" fill="{WOOD}"/>'
                f'<circle cx="{x - 15}" cy="{y + 46}" r="22" fill="{LEAF}"/><rect x="{x - 56}" y="{y + 88}" width="112" height="8" fill="{GRASS}"/>')
    kids = (easel(170, 640) + stand_kid(80, 930, 0.85, "smile") + easel(370, 640) + stand_kid(460, 930, 0.85, "smile"))
    return svg(VB, g("bg", bg), g("globe", globe), g("kid", kids))


def nam_canh():
    """Cận bàn tay gấu túi nắm cành bạch đàn ngang: ba ngón vắt qua mặt trước cành, móng cong bấu vào vỏ; hai ngón cái ôm từ dưới lên; lá xung quanh."""
    bg = tree_bg()
    br = (f'<path d="M-20 520 C150 500 380 540 560 500" stroke="{WOOD}" stroke-width="60" fill="none" stroke-linecap="round"/>'
          f'<path d="M-20 505 C150 485 380 525 560 485" stroke="{SAND_D}" stroke-opacity="0.5" stroke-width="12" fill="none"/>'
          + leaves([(470, 470, -60, LEAF_D), (500, 500, -20, LEAF), (440, 520, 40, TREE_D), (60, 500, 200, LEAF), (40, 540, 150, LEAF_D), (90, 470, 240, LEAF)], 110, 20))
    arm = f'<path d="M270 960 C260 800 250 650 260 560" stroke="{GREY}" stroke-width="150" fill="none" stroke-linecap="round"/>' + fur(262, 760, 70, 200, 160, GREY_L, 61, 12, 0.5)
    fing = ""
    for k, x in enumerate((205, 262, 319)):   # ba ngón vắt qua mặt trước cành, viền sẫm để tách ngón
        fing += (f'<path d="M{x} 462 C{x - 6} 500 {x - 4} 532 {x + 2} 556" stroke="{GREY_D}" stroke-width="56" fill="none" stroke-linecap="round"/>'
                 f'<path d="M{x} 462 C{x - 6} 500 {x - 4} 532 {x + 2} 556" stroke="{GREY}" stroke-width="48" fill="none" stroke-linecap="round"/>'
                 + fur(x, 500, 18, 40, 16, GREY_L, 70 + k, 8, 0.55)
                 + f'<path d="M{x - 8} 580 Q{x + 2} 612 {x + 22} 616 Q{x + 8} 600 {x + 8} 578Z" fill="{GREY_D}" stroke="{GREY_L}" stroke-width="2"/>')
    thumbs = ""
    for x in (180, 136):   # hai ngón cái từ dưới cành vòng lên
        thumbs += (f'<path d="M{x + 20} 640 C{x} 630 {x - 18} 600 {x - 16} 566" stroke="{GREY_D}" stroke-width="50" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{x + 20} 640 C{x} 630 {x - 18} 600 {x - 16} 566" stroke="{GREY}" stroke-width="42" fill="none" stroke-linecap="round"/>'
                   f'<path d="M{x - 26} 550 Q{x - 30} 522 {x - 12} 512 Q{x - 18} 530 {x - 6} 552Z" fill="{GREY_D}" stroke="{GREY_L}" stroke-width="2"/>')
    arm = f'<path d="M290 960 C280 820 250 700 220 640" stroke="{GREY}" stroke-width="150" fill="none" stroke-linecap="round"/>' + fur(260, 800, 75, 150, 160, GREY_L, 61, 12, 0.5)
    knuckle = f'<ellipse cx="262" cy="455" rx="108" ry="56" fill="{GREY}"/>' + fur(262, 450, 98, 46, 50, GREY_L, 66, 10, 0.5)
    return svg(VB, g("bg", bg), g("branch", br), g("hand", arm, knuckle, fing, thumbs))


def xa_don():
    """Sân chơi: bạn nhỏ đu xà đơn, hai tay nắm chặt thanh xà."""
    bg = (f'<rect width="540" height="960" fill="{SKY_HI}"/><rect y="760" width="540" height="200" fill="{GRASS}"/>'
          f'<rect x="60" y="250" width="22" height="520" fill="{ORANGE}"/><rect x="458" y="250" width="22" height="520" fill="{ORANGE}"/>'
          + "".join(leaf(x, y, a, 60, 12, LEAF_D) for x, y, a in ((20, 700, -40), (500, 690, 220))))
    bar = f'<rect x="50" y="250" width="440" height="20" rx="10" fill="{GREY}"/>'
    kid = stand_kid(270, 840, 1.0, "smile", arms=())
    arms_ = "".join(f'<path d="M{270 + sx * 33} {840 - 252} Q{270 + sx * 50} {840 - 400} {270 + sx * 40} {280}" stroke="{ORANGE}" stroke-width="21" fill="none" stroke-linecap="round"/>'
                    f'<path d="M{270 + sx * 42} {440} Q{270 + sx * 44} {340} {270 + sx * 40} {280}" stroke="{SKIN}" stroke-width="19" fill="none" stroke-linecap="round"/>'
                    f'<ellipse cx="{270 + sx * 40}" cy="262" rx="18" ry="22" fill="{SKIN}"{OUT}/>' for sx in (-1, 1))
    return svg(VB, g("bg", bg, bar), g("kid", kid.replace('translate(270 840)', 'translate(270 840)'), arms_))


def rung():
    """Đầu ngón tay người lướt trên mặt vải bò thô; sóng rung lan từ mặt vải vào đầu ngón."""
    bg = f'<rect width="540" height="960" fill="{BLUE_D}"/>'
    weave = "".join(f'<path d="M{x} 560 L{x + 220} 960" stroke="{BLUE}" stroke-width="6" stroke-opacity="0.7"/>' for x in range(-300, 600, 18))
    weave += "".join(f'<path d="M{x} 560 L{x - 160} 960" stroke="{SKY_D}" stroke-width="3" stroke-opacity="0.5"/>' for x in range(0, 900, 22))
    cloth = f'<rect y="560" width="540" height="400" fill="{BLUE}"/>' + weave + f'<rect y="552" width="540" height="12" fill="{SKY_D}"/>'
    fin = (f'<path d="M150 220 L170 470 C175 560 345 560 350 470 L370 220Z" fill="{SAND}" stroke="{SAND_D}" stroke-width="4"/>'
           + f'<ellipse cx="260" cy="500" rx="80" ry="48" fill="{SAND_D}" fill-opacity="0.6"/>' + fprint(260, 500, 80, 48, "loop", 0, WOOD_D, 1.4, 14, 44, 0.7))
    waves = "".join(f'<path d="M{200 + 10 * k} {440 - 34 * k} q60 -22 120 0" stroke="{Y}" stroke-width="6" fill="none" stroke-linecap="round" stroke-opacity="{0.9 - 0.2 * k:.1f}"/>' for k in range(4))
    arrow_ = f'<path d="M60 600 L470 600" stroke="{W}" stroke-width="8" stroke-dasharray="4 18" stroke-linecap="round"/><path d="M450 584 L476 600 L450 616" stroke="{W}" stroke-width="8" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
    return svg(VB, g("bg", bg, cloth), g("finger", f'<g transform="translate(0 22)">{fin}</g>'), g("fx", waves, arrow_))


def qmark(x, y, s=1.0, col=Y):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-40 -60 C-40 -110 40 -110 40 -60 C40 -20 0 -20 0 20" stroke="{col}" stroke-width="22" fill="none" stroke-linecap="round"/>'
            f'<circle cx="0" cy="62" r="13" fill="{col}"/></g>')


def bi_an():
    """Gấu túi trên cây và bạn nhỏ dưới gốc cùng nhìn một dấu vân tay lớn có dấu hỏi."""
    bg, tree, ko = koala_tree(ky=600, kx=300, ks=0.8)
    fpbig = f'<ellipse cx="150" cy="340" rx="90" ry="110" fill="{W}" fill-opacity="0.9"/>' + fprint(150, 340, 90, 110, "whorl", 0, DEEP, 2.4, 20, 55, 0.9) + qmark(150, 340, 0.8)
    kid = stand_kid(110, 940, 0.95, "open")
    return svg(VB, bg, tree, ko, g("fx", fpbig), g("kid", kid))


def cay_gau(mood="smile", kid=True):
    bg, tree, ko = koala_tree(ky=470, ks=0.82, kx=262)
    parts = [bg, tree, ko]
    if kid:
        parts.append(g("kid", stand_kid(140, 940, 1.0, mood)))
    return svg(VB, *parts)


def ca_map():
    """Biển cổ: cá mập bơi dưới nước; phía trên mặt nước là đất liền đá trơ trụi, chưa có cây."""
    bg = (f'<rect width="540" height="960" fill="{SKY_HI}"/><path d="M0 330 L120 250 L200 300 L300 220 L420 290 L540 240 L540 380 L0 380Z" fill="{GREY}"/>'
          f'<path d="M0 360 L540 360 L540 380 L0 380Z" fill="{GREY_D}"/><rect y="380" width="540" height="580" fill="{BLUE_D}"/>'
          + "".join(f'<path d="M{x} 380 q30 -12 60 0" stroke="{W}" stroke-width="5" fill="none"/>' for x in (20, 200, 380))
          + "".join(f'<path d="M{x} 380 L{x + 50} 380 L{x - 60} 960 L{x - 110} 960Z" fill="{W}" fill-opacity="0.05"/>' for x in (130, 330, 480)))
    shark = (f'<g transform="translate(270 620)">'
             f'<path d="M-200 0 C-150 -60 60 -70 150 -20 C190 0 190 10 150 20 C60 60 -150 50 -200 0Z" fill="{GREY}"/>'
             f'<path d="M-200 0 C-150 30 60 52 150 20 C60 30 -140 22 -200 0Z" fill="{W}" fill-opacity="0.85"/>'
             f'<path d="M-20 -52 L10 -130 L50 -48Z" fill="{GREY}"/>'
             f'<path d="M-200 0 L-260 -70 L-235 0 L-262 56Z" fill="{GREY}"/>'
             f'<path d="M-10 20 L-60 80 L30 28Z" fill="{GREY_D}"/>'
             f'<circle cx="110" cy="-12" r="7" fill="{DEEP}"/>'
             + "".join(f'<path d="M{60 - k * 12} -14 q-6 18 0 32" stroke="{GREY_D}" stroke-width="3" fill="none"/>' for k in range(4))
             + f'<path d="M150 14 Q165 20 180 10" stroke="{GREY_D}" stroke-width="3" fill="none"/></g>')
    return svg(VB, g("sea", bg), g("shark", shark))


def gau_ngu():
    """Gấu túi ngủ ôm cây; huy hiệu dấu tích xanh: chưa có vụ án nào."""
    bg, tree, ko = koala_tree(sleep=True, ky=560, ks=1.0)
    tick = (f'<circle cx="120" cy="820" r="62" fill="{W}"/><circle cx="120" cy="820" r="62" fill="none" stroke="{LEAF_D}" stroke-width="8"/>'
            f'<path d="M88 820 L112 846 L156 794" stroke="{LEAF_D}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>')
    zz = "".join(f'<path d="M{x} {y} l{s} 0 l{-s} {s} l{s} 0" stroke="{W}" stroke-width="5" fill="none" stroke-linecap="round" stroke-linejoin="round"/>' for x, y, s in ((290, 300, 18), (318, 268, 24), (352, 228, 30)))
    return svg(VB, bg, tree, ko, g("fx", tick, zz))


def ech_teaser():
    import ech
    bg = (f'<rect width="540" height="960" fill="{SKY_HI}"/><rect y="560" width="540" height="400" fill="{W}"/>'
          + "".join(f'<circle cx="{(k * 97) % 540}" cy="{(k * 151) % 540}" r="{2 + k % 3}" fill="{W}"/>' for k in range(40)))
    return svg(VB, g("bg", bg, ech.leaves_bed(615)), g("frog", ech.frog(260, 520, 1.2, True)), g("fx", ech.leaves_bed(705, 11)))


S = {"A-SO-SANH": so_sanh(), "A-BAN-TAY": ban_tay(), "A-DAU-NGON": dau_ngon(),
     "A-KINH-HV": kinh_hv("two"), "A-KINH-DT": kinh_hv("one"), "A-CONG-VIEN": cong_vien(),
     "A-CAY-GAU": cay_gau("open"), "A-CAY-GAU-VUI": cay_gau("smile"), "A-GAU-ME": svg(VB, *koala_tree(joey=True, ky=560, ks=1.0)),
     "A-GAU-NGU": gau_ngu(), "A-CHON-LA": svg(VB, *koala_tree(reach=True, br=200, ky=600, ks=0.95, kx=290)),
     "A-TINH-TINH": tinh_tinh(), "A-THAM-TU": tham_tu(), "A-CHUOT-TUI": chuot_tui(), "A-HAI-BAN": hai_ban(),
     "A-NAM-CANH": nam_canh(), "A-XA": xa_don(), "A-RUNG": rung(), "A-BI-AN": bi_an(), "A-ECH": ech_teaser()}
import re as _re  # noqa: E402
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
MOTION = {"A-SO-SANH": [_B("human", 14, 0, 2.0), _B("koala", 14, 0, 2.2), _T("fx", 0.2, 0.8)],
          "A-BAN-TAY": [_B("hand", 16, 0, 2.0)], "A-DAU-NGON": [_B("pad", 14, 0, 2.2), _T("fx", 0.2, 0.8)],
          "A-KINH-HV": [_T("screen", 0.6, 1.0), _B("kid", 4, 0, 2.0)], "A-KINH-DT": [_T("screen", 0.6, 1.0), _B("kid", 4, 0, 2.0)],
          "A-CONG-VIEN": [_B("kid", 6, 4, 1.8), _B("koala", 8, 0, 2.2)], "A-CAY-GAU": [_B("koala", 10, 0, 2.4), _B("kid", 4, 0, 2.0)],
          "A-CAY-GAU-VUI": [_B("koala", 10, 0, 2.4), _B("kid", 6, 3, 1.2)], "A-GAU-ME": [_B("koala", 12, 0, 2.4)],
          "A-GAU-NGU": [_B("koala", 6, 0, 3.0), _T("fx", 0.4, 1.2)], "A-CHON-LA": [_B("koala", 14, 6, 2.0)],
          "A-TINH-TINH": [_B("hand", 24, 0, 1.6)], "A-THAM-TU": [_B("lens", 22, 18, 2.0)], "A-CHUOT-TUI": [_B("roo", 12, 0, 1.4), _T("inset", 0.7, 1.4)],
          "A-HAI-BAN": [{"layer": "globe", "recipe": "rotate", "center": [270, 420], "period_s": 12}, _B("kid", 6, 0, 1.6)],
          "A-NAM-CANH": [_B("hand", 10, 0, 2.0), _B("branch", 6, 0, 2.0)], "A-XA": [_B("kid", 14, 10, 1.6)],
          "A-RUNG": [_B("finger", 30, 40, 1.2), _T("fx", 0.2, 0.6)], "A-BI-AN": [_B("fx", 16, 0, 2.0), _B("koala", 8, 0, 2.4)],
          "A-ECH": [_B("frog", 10, 0, 2.4), {"layer": "bg", "recipe": "pulse_opacity", "lo": 0.85, "hi": 1.0, "period_s": 1.6}]}
