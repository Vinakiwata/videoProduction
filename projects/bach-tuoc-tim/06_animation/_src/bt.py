"""Bạch tuộc (Octopus vulgaris) vẽ có khối: thân túi gradient cam→đỏ→đỏ sẫm, mắt, ống phụt, tám tay có giác hút.
pose: float (lơ lửng, tay rủ), crawl (bò, tay xoè trên nền), swim (phụt nước: thân đi trước, tay dồn phía sau).
id gradient có tiền tố p."""
import math
W, ORG, RED, RED_D, SAND, NAVY, BLUE = "#FFFFFF", "#FF7A2F", "#E0362B", "#A8231B", "#F2D49B", "#0A2A66", "#3FA7E0"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def bt_defs(p):
    return (f'<radialGradient id="{p}man" cx="0.38" cy="0.3" r="0.85"><stop offset="0" stop-color="{ORG}"/><stop offset="0.55" stop-color="{RED}"/><stop offset="1" stop-color="{RED_D}"/></radialGradient>'
            f'<linearGradient id="{p}arm" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{RED}"/><stop offset="1" stop-color="{RED_D}"/></linearGradient>')


def _arm(pts, w0=22, suckers=True):
    """Tay thuôn: vẽ 3 lớp nét giảm dần độ dày dọc đường cong (đậm → mảnh) + giác hút."""
    (x0, y0), (x1, y1), (x2, y2), (x3, y3) = pts
    d = f"M{x0} {y0} C{x1} {y1} {x2} {y2} {x3} {y3}"
    o = f'<path d="{d}" stroke="{RED_D}" stroke-width="{w0}" fill="none"{RC}/>'
    o += f'<path d="{d}" stroke="{RED}" stroke-width="{w0 * 0.62:.0f}" fill="none"{RC}/>'
    o += f'<path d="{d}" stroke="{ORG}" stroke-width="{max(2, w0 * 0.18):.0f}" fill="none" stroke-opacity="0.7"{RC}/>'
    if suckers:
        for i in range(1, 7):
            t = i / 7.5
            x = (1 - t) ** 3 * x0 + 3 * (1 - t) ** 2 * t * x1 + 3 * (1 - t) * t * t * x2 + t ** 3 * x3
            y = (1 - t) ** 3 * y0 + 3 * (1 - t) ** 2 * t * y1 + 3 * (1 - t) * t * t * y2 + t ** 3 * y3
            o += f'<circle cx="{x:.0f}" cy="{y:.0f}" r="{w0 * 0.2 * (1 - t * 0.6):.1f}" fill="{SAND}"/>'
    # đầu tay vuốt nhọn
    o += f'<path d="{d}" stroke="none" fill="none"/>'
    return o


def _arms(pose):
    a = []
    if pose == "crawl":
        for i, (dx, curl) in enumerate(((-150, -30), (-110, 30), (-60, -20), (-20, 25), (20, -25), (60, 20), (110, -30), (150, 30))):
            a.append(((dx * 0.18, 20), (dx * 0.5, 70), (dx * 1.0, 90), (dx * 1.25, 80 + curl * 0.6)))
    elif pose == "swim":
        for i in range(8):
            dx = (i - 3.5) * 8
            a.append(((dx * 1.5, 20), (dx * 1.2, 110), (dx * 0.8 + math.sin(i) * 14, 220), (dx * 0.6 + math.sin(i * 2) * 20, 300)))
    else:  # float
        for i in range(8):
            dx = (i - 3.5) * 26
            a.append(((dx * 0.4, 20), (dx * 1.1, 90), (dx * 1.5 + (20 if i % 2 else -20), 150), (dx * 1.2 + (40 if i % 2 else -40), 180)))
    return a


def bach_tuoc(p, x, y, s=1.0, pose="float", squeeze=False, blink=False, rot=None, heart=None):
    """(x, y) = gốc tay (dưới thân). squeeze: thân bóp lại khi phụt. heart: None | 'beat' | 'flat' (tim nhìn xuyên thân)."""
    arms = "".join(_arm(pts, 22 if pose != "swim" else 18, pose != "swim") for pts in _arms(pose))
    rx, ry = (52, 70) if squeeze else (68, 90)
    mantle = (f'<ellipse cx="0" cy="{-ry - 5}" rx="{rx}" ry="{ry}" fill="url(#{p}man)"/>'
              f'<ellipse cx="{-rx * 0.35:.0f}" cy="{-ry * 1.45:.0f}" rx="{rx * 0.32:.0f}" ry="{ry * 0.22:.0f}" fill="{W}" fill-opacity="0.35"/>'
              + "".join(f'<circle cx="{c[0] * rx:.0f}" cy="{-ry - 5 + c[1] * ry:.0f}" r="{c[2]}" fill="{RED_D}" fill-opacity="0.45"/>' for c in ((0.4, -0.3, 6), (-0.2, 0.1, 5), (0.15, 0.5, 7), (0.55, 0.2, 4))))
    head = f'<ellipse cx="0" cy="8" rx="{rx * 0.85:.0f}" ry="30" fill="url(#{p}arm)"/>'
    def _mat(cx, far=False):
        op = ' fill-opacity="0.75"' if far else ""
        o = f'<ellipse cx="{cx}" cy="-4" rx="22" ry="20" fill="url(#{p}man)"{op}/>'  # u mắt nổi trên đầu
        o += f'<ellipse cx="{cx}" cy="0" rx="14" ry="{3 if blink else 12}" fill="{W}"{op}/>'
        if not blink:
            o += f'<rect x="{cx - 9}" y="-3" width="18" height="7" rx="3.5" fill="{NAVY}"{op}/>'
        o += f'<path d="M{cx - 16} -14 C{cx - 8} -22 {cx + 8} -22 {cx + 16} -14" stroke="{RED_D}" stroke-width="5" fill="none"{RC}/>'
        return o
    if pose == "swim":
        eye = _mat(-30, far=True) + _mat(34)  # nhìn nghiêng: mắt xa hé sau đầu
    else:
        eye = _mat(-38) + _mat(38)  # nhìn chính diện: đủ hai mắt
    siphon = f'<path d="M-{rx * 0.8:.0f} 10 C-{rx + 14:.0f} 10 -{rx + 22:.0f} 24 -{rx + 16:.0f} 36" stroke="{RED_D}" stroke-width="16" fill="none"{RC}/>'
    hv = ""
    if heart:
        hy = -ry * 0.75
        if heart == "beat":
            hv = f'<g transform="translate(0 {hy:.0f})"><circle cx="0" cy="-2" r="34" fill="{W}" fill-opacity="0.35"/><path d="M0 18 C-30 0 -26 -24 -8 -22 C-2 -21 0 -16 0 -14 C0 -16 2 -21 8 -22 C26 -24 30 0 0 18Z" fill="{RED}" stroke="{W}" stroke-width="3" stroke-opacity="0.8"/></g>'
        else:
            hv = f'<g transform="translate(0 {hy:.0f}) scale(1.6)"><path d="M0 18 C-30 0 -26 -24 -8 -22 C-2 -21 0 -16 0 -14 C0 -16 2 -21 8 -22 C26 -24 30 0 0 18Z" fill="{RED_D}" stroke="{W}" stroke-width="3" stroke-dasharray="6 4"/></g>'
    r = rot if rot is not None else (90 if pose == "swim" else 0)
    return f'<g transform="translate({x} {y}) rotate({r}) scale({s})">{arms}{siphon}{head}{mantle}{eye}{hv}</g>'
