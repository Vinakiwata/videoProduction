"""Hồng hạc phẳng, nét tròn. Màu hồng = nền trắng phủ đỏ #E0362B với độ trong `p` (0 = trắng, 0.55 = hồng đậm),
để chỉ dùng màu đã có trong scene_colors. Chim con: lông tơ xám."""
W = "#FFFFFF"; RED = "#E0362B"; RED_D = "#A8231B"; NAVY = "#0A2A66"; GR1 = "#B4B4BC"; GR2 = "#8C8C94"; GR3 = "#5E5E66"


def _pink(shape, p):
    return shape.format(fill=W) + (shape.format(fill=RED).replace("/>", f' fill-opacity="{p}"/>', 1) if p > 0 else "")


def hong_hac(x, y, s=1.0, p=0.5, head="up", flip=False, legs=True):
    """(x, y) = điểm chân chạm đất. head: up | feed (cúi mớm) | down (lọc nước) | back (cọ lưng)."""
    leg = (f'<path d="M-6 0 L-6 -150" stroke="{RED_D}" stroke-width="7" stroke-linecap="round"/>'
           f'<path d="M10 -150 L10 -95 L40 -120 L18 -140" stroke="{RED_D}" stroke-width="7" fill="none" stroke-linecap="round" stroke-linejoin="round"/>') if legs else ""
    body = _pink('<path d="M-70 -190 C-70 -240 40 -250 75 -200 C95 -170 60 -140 0 -140 C-40 -140 -70 -160 -70 -190Z" fill="{fill}"/>', p)
    wing = f'<path d="M-50 -195 C-20 -225 40 -220 60 -195 C30 -170 -20 -170 -50 -195Z" fill="{RED_D}" fill-opacity="{min(0.9, p * 1.2):.2f}"/>' if p > 0 else f'<path d="M-50 -195 C-20 -225 40 -220 60 -195 C30 -170 -20 -170 -50 -195Z" fill="{GR1}"/>'
    tail = f'<path d="M-70 -195 L-105 -185 L-72 -170Z" fill="{NAVY}"/>'
    necks = {
        "up": ("M55 -215 C110 -260 30 -330 70 -400", (70, -410), 0),
        "feed": ("M55 -215 C120 -250 150 -330 175 -300", (182, -292), 120),
        "down": ("M55 -215 C120 -230 150 -150 140 -40", (140, -30), 170),
        "back": ("M55 -215 C80 -280 10 -300 -30 -240", (-40, -232), -110),
    }
    nd, (hx, hy), rot = necks[head]
    neck = _pink(f'<path d="{nd}" stroke="{{fill}}" stroke-width="22" fill="none" stroke-linecap="round"/>', p).replace('fill="none" stroke-linecap="round" fill-opacity', 'fill="none" stroke-linecap="round" stroke-opacity')
    hd = (_pink('<circle cx="0" cy="0" r="22" fill="{fill}"/>', p)
          + f'<path d="M12 -8 C40 -10 52 4 50 22 C44 12 30 8 14 10Z" fill="{W}"/><path d="M42 4 C52 8 54 18 50 26 C44 20 40 14 38 10Z" fill="{NAVY}"/>'
          f'<circle cx="2" cy="-6" r="5" fill="{W}"/><circle cx="3" cy="-6" r="3" fill="{NAVY}"/>')
    hd = f'<g transform="translate({hx} {hy}) rotate({rot})">{hd}</g>'
    inner = leg + body + wing + tail + neck + hd
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{inner}</g>'


def chim_con(x, y, s=1.0, speck=False, p=0.0):
    """Chim con lông tơ xám, mỏ thẳng; speck = lấm tấm sữa đỏ; p = ửng hồng."""
    o = (f'<path d="M-8 0 L-8 -40 M10 0 L10 -40" stroke="{GR3}" stroke-width="6" stroke-linecap="round"/>'
         f'<ellipse cx="0" cy="-75" rx="55" ry="45" fill="{GR1}"/><circle cx="40" cy="-125" r="30" fill="{GR1}"/>'
         f'<path d="M66 -128 L100 -122 L66 -114Z" fill="{GR3}"/><circle cx="48" cy="-132" r="5" fill="{NAVY}"/>'
         f'<path d="M-40 -90 C-20 -105 10 -100 20 -80" stroke="{GR2}" stroke-width="6" fill="none" stroke-linecap="round"/>')
    if p > 0:
        o += f'<ellipse cx="0" cy="-75" rx="55" ry="45" fill="{RED}" fill-opacity="{p}"/><circle cx="40" cy="-125" r="30" fill="{RED}" fill-opacity="{p}"/>'
    if speck:
        o += "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{RED}"/>' for a, b, r in ((20, -140, 6), (-20, -80, 7), (10, -60, 5), (35, -100, 6), (-35, -60, 5)))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def giot_sua(x, y, n=3, gap=26, r=7):
    return "".join(f'<path d="M{x} {y + i * gap - r} C{x - r} {y + i * gap} {x - r} {y + i * gap + r} {x} {y + i * gap + r} C{x + r} {y + i * gap + r} {x + r} {y + i * gap} {x} {y + i * gap - r}Z" fill="{RED}"/>' for i in range(n))
