"""Cá ngựa nhìn nghiêng (quay phải): mõm ống, mũ gai, mắt, vây lưng, thân có đốt, đuôi cuộn; bố có túi bụng tròn, mẹ bụng thon.
Nhìn nghiêng nên chỉ thấy một mắt (đúng giải phẫu). id gradient có tiền tố p."""
W, SAND, SAND2, BROWN, BROWN_D, ORG, RED, RED_D, NAVY, GR3, GRASS, GRASS2, GRASS3, BLUE = (
    "#FFFFFF", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66", "#5E5E66", "#5AA84C", "#2F7A3A", "#7CC36A", "#3FA7E0")
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def cn_defs(p):
    return (f'<radialGradient id="{p}body" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="{SAND}"/><stop offset="0.45" stop-color="{ORG}"/><stop offset="1" stop-color="{RED_D}"/></radialGradient>'
            f'<radialGradient id="{p}bodyf" cx="0.35" cy="0.3" r="0.85"><stop offset="0" stop-color="{SAND}"/><stop offset="0.5" stop-color="{SAND2}"/><stop offset="1" stop-color="{BROWN}"/></radialGradient>'
            f'<radialGradient id="{p}pouch" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="{SAND}"/><stop offset="0.7" stop-color="{SAND2}"/><stop offset="1" stop-color="{ORG}"/></radialGradient>')


def ca_ngua(p, x, y, s=1.0, male=True, belly="full", flip=False, pouch_open=False, mouth_tube=False):
    """(x, y) ≈ giữa thân. belly: full | mid | thin (chỉ với bố)."""
    body = f"url(#{p}body)" if male else f"url(#{p}bodyf)"
    edge = RED_D if male else BROWN
    o = ""
    # đuôi cuộn
    o += f'<path d="M-6 70 C-10 140 10 190 40 205 C70 220 80 185 60 172 C42 160 30 180 42 190" stroke="{edge}" stroke-width="22" fill="none"{RC}/>'
    o += f'<path d="M-6 70 C-10 140 10 190 40 205 C70 220 80 185 60 172 C42 160 30 180 42 190" stroke="{SAND2 if male else SAND}" stroke-width="8" fill="none" stroke-opacity="0.6"{RC}/>'
    # thân: lưng cong
    o += f'<path d="M-30 -110 C-62 -60 -58 30 -10 80 C10 96 30 70 30 40 C34 0 22 -70 0 -110Z" fill="{body}"/>'
    # bụng / túi
    if male:
        r = {"full": 52, "mid": 38, "thin": 24}[belly]
        o += f'<ellipse cx="{12 + r * 0.25:.0f}" cy="30" rx="{r}" ry="{r * 1.15:.0f}" fill="url(#{p}pouch)"/>'
        o += f'<ellipse cx="{r * 0.1:.0f}" cy="{30 - r * 0.5:.0f}" rx="{r * 0.35:.0f}" ry="{r * 0.2:.0f}" fill="{W}" fill-opacity="0.45"/>'
        if pouch_open:
            o += f'<ellipse cx="{14 + r * 0.6:.0f}" cy="{30 - r * 1.0:.0f}" rx="10" ry="6" fill="{BROWN_D}"/>'
    # đốt thân
    o += "".join(f'<path d="M{-52 + abs(k) * 0:.0f} {-80 + k * 26} C-30 {-74 + k * 26} -10 {-74 + k * 26} 8 {-80 + k * 26}" stroke="{edge}" stroke-width="4" fill="none" stroke-opacity="0.55"/>' for k in range(6))
    # vây lưng
    o += f'<path d="M-50 -30 C-80 -40 -86 -2 -56 6Z" fill="{SAND}" fill-opacity="0.75"/>' + "".join(f'<path d="M-54 {-26 + i * 8} L-78 {-30 + i * 8}" stroke="{edge}" stroke-width="2" stroke-opacity="0.5"/>' for i in range(4))
    # cổ + đầu (mõm chúi xuống như cá ngựa thật)
    o += '<g transform="rotate(18 0 -150)">'
    o += f'<path d="M-30 -110 C-40 -150 -10 -180 20 -170 C40 -160 30 -130 0 -110Z" fill="{body}"/>'
    o += f'<path d="M14 -168 C40 -168 80 -150 108 -146 L110 -132 C80 -134 44 -132 20 -138Z" fill="{body}"/>'
    o += f'<rect x="100" y="-148" width="14" height="18" rx="5" fill="{edge}"/>'
    # mũ gai
    o += f'<path d="M-6 -176 L-2 -200 L8 -180 L16 -204 L22 -176Z" fill="{edge}"/>'
    # mắt (một mắt, nhìn nghiêng)
    o += f'<circle cx="26" cy="-150" r="13" fill="{W}"/><circle cx="29" cy="-150" r="7" fill="{NAVY}"/><circle cx="31" cy="-153" r="2.5" fill="{W}"/>'
    o += '</g>'
    # vây ngực
    o += f'<path d="M-6 -128 C10 -136 18 -120 4 -114Z" fill="{SAND}" fill-opacity="0.8"/>'
    if mouth_tube and not male:
        o += f'<path d="M14 60 C40 70 60 60 80 50" stroke="{BROWN}" stroke-width="10" fill="none"{RC}/>'
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{o}</g>'


def ca_con(x, y, s=1.0, col=ORG):
    """Cá ngựa con tí hon: đầu tròn có mõm, thân cong, đuôi cuộn."""
    return (f'<g transform="translate({x} {y}) scale({s})">'
            f'<path d="M-2 -14 C-10 -4 -10 10 -2 18 C2 24 8 28 4 34 C0 38 -6 34 -2 30" stroke="{col}" stroke-width="7" fill="none"{RC}/>'
            f'<circle cx="0" cy="-18" r="7" fill="{col}"/><path d="M4 -18 L18 -14" stroke="{col}" stroke-width="5"{RC}/>'
            f'<circle cx="2" cy="-20" r="2" fill="{NAVY}"/></g>')


def trung(x, y, r=14, phoi=0.0):
    """Quả trứng cam trong suốt; phoi 0..1 = phôi lớn dần (cá ngựa con cuộn)."""
    o = f'<circle cx="{x}" cy="{y}" r="{r}" fill="{ORG}" fill-opacity="0.55"/><circle cx="{x}" cy="{y}" r="{r}" fill="none" stroke="{SAND}" stroke-width="2"/>'
    o += f'<circle cx="{x - r * 0.35:.0f}" cy="{y - r * 0.35:.0f}" r="{r * 0.25:.1f}" fill="{W}" fill-opacity="0.7"/>'
    if phoi > 0:
        o += ca_con(x, y, 0.35 * r / 14 * (0.5 + phoi), RED_D)
    return o


def sao_bien(x, y, s=1.0):
    import math
    pts = []
    for i in range(10):
        a = -math.pi / 2 + i * math.pi / 5
        rr = 90 if i % 2 == 0 else 36
        pts.append(f"{rr * math.cos(a):.0f},{rr * math.sin(a):.0f}")
    dots = "".join(f'<circle cx="{r * math.cos(-math.pi / 2 + k * 2 * math.pi / 5):.0f}" cy="{r * math.sin(-math.pi / 2 + k * 2 * math.pi / 5):.0f}" r="5" fill="{SAND}"/>' for k in range(5) for r in (30, 50, 70))
    return f'<g transform="translate({x} {y}) scale({s})"><polygon points="{" ".join(pts)}" fill="{ORG}" stroke="{RED_D}" stroke-width="6" stroke-linejoin="round"/>{dots}</g>'
