"""Vật thể dùng chung: quả sầu riêng (gai có khối), múi, làn mùi, voi, đười ươi, dơi, cây, chuỗi gen. id gradient có tiền tố p."""
import math
W, SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, GRASS3, GREEN_D, ORG, RED, RED_D, GR1, GR2, GR3, NAVY, BLUE = (
    "#FFFFFF", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#5AA84C", "#2F7A3A", "#7CC36A", "#3E9B4F", "#FF7A2F", "#E0362B", "#A8231B", "#B4B4BC", "#8C8C94", "#5E5E66", "#0A2A66", "#3FA7E0")
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def sr_defs(p):
    return (f'<radialGradient id="{p}husk" cx="0.38" cy="0.32" r="0.8"><stop offset="0" stop-color="{GRASS3}"/><stop offset="0.6" stop-color="{GRASS}"/><stop offset="1" stop-color="{GRASS2}"/></radialGradient>'
            f'<radialGradient id="{p}ripe" cx="0.38" cy="0.32" r="0.85"><stop offset="0" stop-color="{GRASS3}"/><stop offset="0.5" stop-color="{SAND2}"/><stop offset="1" stop-color="{BROWN}"/></radialGradient>'
            f'<radialGradient id="{p}pulp" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{SAND}"/><stop offset="0.6" stop-color="{SAND2}"/><stop offset="1" stop-color="{ORG}"/></radialGradient>'
            f'<radialGradient id="{p}gr" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{SAND}"/><stop offset="0.6" stop-color="{ORG}"/><stop offset="1" stop-color="{BROWN}"/></radialGradient>'
            f'<radialGradient id="{p}fur" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{ORG}"/><stop offset="1" stop-color="{BROWN}"/></radialGradient>'
            f'<linearGradient id="{p}ele" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{GR1}"/><stop offset="1" stop-color="{GR3}"/></linearGradient>')


def _gai(cx, cy, rx, ry, n_ring=4, col=GRASS2, hi=GRASS3, size=14):
    """Gai hình chóp có mặt sáng/tối, xếp theo vòng elip."""
    o = ""
    for k in range(n_ring):
        rr = 0.25 + 0.75 * (k + 0.5) / n_ring
        m = max(5, int(14 * rr))
        for i in range(m):
            a = 2 * math.pi * i / m + k * 0.37
            x, y = cx + rx * rr * math.cos(a) * 0.92, cy + ry * rr * math.sin(a) * 0.92
            s = size * (0.75 + 0.25 * rr)
            o += f'<path d="M{x - s * 0.6:.0f} {y + s * 0.35:.0f} L{x:.0f} {y - s:.0f} L{x + s * 0.6:.0f} {y + s * 0.35:.0f}Z" fill="{col}"/>'
            o += f'<path d="M{x - s * 0.6:.0f} {y + s * 0.35:.0f} L{x:.0f} {y - s:.0f} L{x - s * 0.05:.0f} {y + s * 0.3:.0f}Z" fill="{hi}" fill-opacity="0.8"/>'
    return o


def sau_rieng(p, x, y, s=1.0, ripe=True, cut=False, stem=True):
    """Quả sầu riêng nguyên (bầu dục, gai) hoặc bổ đôi (cut: lộ múi vàng). (x, y) = tâm."""
    fill = f"url(#{p}ripe)" if ripe else f"url(#{p}husk)"
    if not cut:
        body = f'<ellipse cx="0" cy="0" rx="100" ry="120" fill="{fill}"/>'
        spikes = _gai(0, 0, 100, 120, 4, BROWN_D if ripe else GRASS2, GRASS3, 15)
        rim = f'<ellipse cx="0" cy="0" rx="100" ry="120" fill="none" stroke="{BROWN_D if ripe else GREEN_D}" stroke-width="4" stroke-opacity="0.5"/>'
        shine = f'<ellipse cx="-36" cy="-50" rx="26" ry="16" fill="{W}" fill-opacity="0.25"/>'
        st = f'<path d="M0 -118 L6 -150 L16 -160" stroke="{BROWN_D}" stroke-width="12" fill="none"{RC}/>' if stem else ""
        return f'<g transform="translate({x} {y}) scale({s})">{st}{body}{spikes}{rim}{shine}</g>'
    # bổ dọc: vỏ dày có gai quanh mép, ruột trắng ngà, các múi vàng thuôn dài nằm trong ngăn
    outline = "M0 -130 C80 -130 116 -60 116 0 C116 80 70 130 0 130 C-70 130 -116 80 -116 0 C-116 -60 -80 -130 0 -130Z"
    shell = f'<path d="{outline}" fill="{fill}"/>'
    for i in range(22):
        import math as _m
        a = 2 * _m.pi * i / 22
        x0, y0 = 116 * _m.cos(a), 130 * _m.sin(a)
        x1, y1 = 140 * _m.cos(a), 156 * _m.sin(a)
        nx, ny = -_m.sin(a) * 10, _m.cos(a) * 10
        shell += f'<path d="M{x0 + nx:.0f} {y0 + ny:.0f} L{x1:.0f} {y1:.0f} L{x0 - nx:.0f} {y0 - ny:.0f}Z" fill="{BROWN_D}"/>'
    inner = f'<path d="M0 -104 C64 -104 92 -50 92 0 C92 64 56 104 0 104 C-56 104 -92 64 -92 0 C-92 -50 -64 -104 0 -104Z" fill="{SAND}" stroke="{W}" stroke-width="6"/>'
    inner += f'<path d="M0 -100 L0 100 M-90 0 L90 0" stroke="{W}" stroke-width="10"/>'
    mui = "".join(f'<ellipse cx="{cx}" cy="{cy}" rx="34" ry="44" fill="url(#{p}pulp)"/><ellipse cx="{cx - 10}" cy="{cy - 16}" rx="10" ry="16" fill="{W}" fill-opacity="0.6"/>' for cx, cy in ((-44, -48), (44, -48), (-44, 48), (44, 48)))
    return f'<g transform="translate({x} {y}) scale({s})">{shell}{inner}{mui}</g>'


def sr_rung(p, x, y, s=1.0, opened=False):
    """Loài sầu riêng rừng: quả cam nhạt tròn; opened: nứt 5 mảnh lộ cơm đỏ."""
    if not opened:
        return f'<g transform="translate({x} {y}) scale({s})"><circle r="80" fill="url(#{p}gr)"/>{_gai(0, 0, 80, 80, 3, BROWN, SAND, 12)}<ellipse cx="-26" cy="-34" rx="20" ry="12" fill="{W}" fill-opacity="0.3"/></g>'
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for i in range(5):
        a = -90 + i * 72
        o += f'<g transform="rotate({a})"><path d="M0 0 C40 -20 70 -10 100 30 C70 50 30 40 0 0Z" fill="url(#{p}gr)"/><path d="M14 6 C40 -4 60 2 82 26" stroke="{BROWN}" stroke-width="5" fill="none"/></g>'
    o += "".join(f'<ellipse cx="{24 * math.cos(math.radians(-90 + i * 72 + 36)):.0f}" cy="{24 * math.sin(math.radians(-90 + i * 72 + 36)):.0f}" rx="18" ry="14" fill="{RED}"/>' for i in range(5))
    o += f'<circle r="16" fill="{RED_D}"/></g>'
    return o


def lan_mui(x, y, h=260, w=70, op=0.55, col=GRASS3):
    """Làn mùi: 3 sợi lượn sóng bay lên, mảnh dần."""
    o = ""
    for k, dx in enumerate((-w * 0.5, 0, w * 0.5)):
        d = f"M{x + dx:.0f} {y} C{x + dx - 30:.0f} {y - h * 0.3:.0f} {x + dx + 30:.0f} {y - h * 0.55:.0f} {x + dx:.0f} {y - h * 0.8:.0f} S{x + dx - 10:.0f} {y - h:.0f} {x + dx + 10:.0f} {y - h * 1.05:.0f}"
        o += f'<path d="{d}" stroke="{col}" stroke-width="{16 - k * 3}" fill="none" stroke-opacity="{op}"{RC}/>'
        o += f'<path d="{d}" stroke="{SAND}" stroke-width="4" fill="none" stroke-opacity="{op * 0.8:.2f}" stroke-dasharray="10 22"{RC}/>'
    return o


def cay(x, y, s=1.0, fruits=3):
    o = f'<g transform="translate({x} {y}) scale({s})"><path d="M-30 0 L-18 -420 L18 -420 L30 0Z" fill="{BROWN}"/><path d="M-6 -400 L-4 -20" stroke="{BROWN_D}" stroke-width="8" stroke-opacity="0.5"/>'
    o += f'<path d="M0 -300 L-120 -380 M0 -340 L110 -430" stroke="{BROWN}" stroke-width="22"{RC}/>'
    for cx, cy, r in ((-150, -440, 110), (0, -520, 140), (150, -470, 120), (-60, -400, 90), (90, -390, 90)):
        o += f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{GRASS2}"/><circle cx="{cx - r * 0.3:.0f}" cy="{cy - r * 0.3:.0f}" r="{r * 0.6:.0f}" fill="{GRASS}" fill-opacity="0.8"/>'
    o += "</g>"
    return o


def voi(p, x, y, s=1.0, sniff=False, flip=False):
    sx = -s if flip else s
    trunk = "M118 -80 C150 -100 170 -160 190 -200" if sniff else "M118 -80 C140 -40 140 0 130 40"
    return (f'<g transform="translate({x} {y}) scale({sx} {s})">'
            f'<ellipse cx="0" cy="-120" rx="140" ry="95" fill="url(#{p}ele)"/>'
            + "".join(f'<rect x="{lx}" y="-60" width="44" height="80" rx="16" fill="{GR3}"/>' for lx in (-110, -50, 30, 80))
            + f'<circle cx="110" cy="-150" r="64" fill="url(#{p}ele)"/><path d="M70 -190 C20 -200 20 -90 70 -110Z" fill="{GR2}"/>'
            f'<path d="{trunk}" stroke="{GR2}" stroke-width="30" fill="none"{RC}/><circle cx="140" cy="-168" r="8" fill="{NAVY}"/>'
            f'<path d="M150 -110 C170 -110 176 -96 170 -86" stroke="{W}" stroke-width="10" fill="none"{RC}/></g>')


def duoi_uoi(p, x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><ellipse cx="0" cy="-70" rx="60" ry="70" fill="url(#{p}fur)"/>'
            f'<path d="M-50 -110 C-110 -60 -120 0 -100 40 M50 -110 C110 -60 120 0 100 40" stroke="{BROWN}" stroke-width="26" fill="none"{RC}/>'
            f'<circle cx="0" cy="-160" r="46" fill="url(#{p}fur)"/><ellipse cx="0" cy="-150" rx="30" ry="26" fill="{SAND2}"/>'
            f'<circle cx="-12" cy="-162" r="6" fill="{NAVY}"/><circle cx="12" cy="-162" r="6" fill="{NAVY}"/><path d="M-10 -140 C-4 -134 4 -134 10 -140" stroke="{BROWN_D}" stroke-width="4" fill="none"{RC}/></g>')


def doi(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M0 0 C-30 -30 -70 -30 -100 -10 C-80 -6 -70 6 -60 14 C-50 0 -30 4 -20 14 C-10 6 -4 6 0 10 C4 6 10 6 20 14 C30 4 50 0 60 14 C70 6 80 -6 100 -10 C70 -30 30 -30 0 0Z" fill="{NAVY}"/>'
            f'<ellipse cx="0" cy="2" rx="14" ry="18" fill="{GR3}"/><circle cx="-5" cy="-4" r="3" fill="{SAND}"/><circle cx="5" cy="-4" r="3" fill="{SAND}"/></g>')


def chuoi_gen(x, y, h=360, glow=(), col1=BLUE, col2=GRASS3):
    """Chuỗi xoắn kép thẳng đứng; glow = các chỉ số bậc thang sáng vàng."""
    o = ""
    n = 14
    for i in range(n):
        t = i / (n - 1)
        yy = y - h / 2 + t * h
        dx = 60 * math.sin(t * math.pi * 3)
        c = ORG if i in glow else (col1 if i % 2 else col2)
        o += f'<path d="M{x - dx:.0f} {yy:.0f} L{x + dx:.0f} {yy:.0f}" stroke="{c}" stroke-width="{12 if i in glow else 8}"{RC}/>'
        if i in glow:
            o += f'<circle cx="{x}" cy="{yy:.0f}" r="22" fill="{SAND}" fill-opacity="0.45"/>'
    p1 = " ".join(f"{'M' if i == 0 else 'L'}{x - 60 * math.sin(i / 40 * math.pi * 3):.0f} {y - h / 2 + i / 40 * h:.0f}" for i in range(41))
    p2 = " ".join(f"{'M' if i == 0 else 'L'}{x + 60 * math.sin(i / 40 * math.pi * 3):.0f} {y - h / 2 + i / 40 * h:.0f}" for i in range(41))
    return o + f'<path d="{p1}" stroke="{NAVY}" stroke-width="10" fill="none"{RC}/><path d="{p2}" stroke="{NAVY}" stroke-width="10" fill="none"{RC}/>'
