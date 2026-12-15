import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"; IVORY = "#F2D49B"; SKIN = "#E3BC78"; GR1 = "#B4B4BC"; GR2 = "#8C8C94"; BROWN = "#8A5A2B"; ORG = "#FF7A2F"; RED = "#E0362B"


def cu_toi(x, y, s=1.0):
    """Củ tỏi trắng ngà: tròn bầu, khía múi, chóp cuống khô xoắn, rễ râu dưới đáy. Gốc ở đáy."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="0" cy="8" rx="120" ry="16" fill="{DEEP}" fill-opacity="0.22"/>'
    o += f'<path d="M0 -210 C-24 -170 -130 -150 -128 -60 C-126 -10 -70 0 0 0 C70 0 126 -10 128 -60 C130 -150 24 -170 0 -210Z" fill="{W}"/>'
    for k in (-2, -1, 1, 2):
        o += f'<path d="M0 -200 C{k * 22} -150 {k * 52} -90 {k * 42} -4" stroke="{GR1}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M60 -150 C80 -120 90 -80 80 -40" stroke="{IVORY}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'
    o += f'<path d="M-6 -208 C-6 -240 8 -256 22 -268" stroke="{SKIN}" stroke-width="12" fill="none" stroke-linecap="round"/>'
    o += "".join(f'<path d="M{dx} -2 l{dx // 6} 18" stroke="{SKIN}" stroke-width="5" stroke-linecap="round"/>' for dx in (-50, -25, 0, 25, 50))
    return o + "</g>"


def tep_toi(x, y, s=1.0, rot=0):
    """Một tép tỏi: hình giọt cong, lưng tròn, bụng thẳng, chóp nhọn, đế phẳng ngà. Gốc ở đế."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    o += f'<path d="M-46 0 C-100 -40 -96 -130 -20 -190 C-10 -198 0 -196 2 -188 C10 -130 50 -70 44 0Z" fill="{W}"/>'
    o += f'<path d="M2 -188 C10 -130 50 -70 44 0 L26 0 C30 -70 6 -130 2 -188Z" fill="{IVORY}"/>'
    o += f'<path d="M-50 -60 C-50 -100 -40 -130 -24 -150" stroke="{IVORY}" stroke-width="8" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M-46 0 C-20 8 20 8 44 0" stroke="{SKIN}" stroke-width="10" fill="none" stroke-linecap="round"/>'
    return o + "</g>"


def mo_cat(x, y, s=1.0, mix=False):
    """Mặt cắt tép tỏi như quả mìn hai ngăn: ngăn trái chấm xám (chất không mùi), ngăn phải chấm cam (enzyme);
    mix=True: vách vỡ, chấm trộn lẫn, bùng sóng mùi."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<path d="M-140 60 C-180 -40 -120 -200 0 -230 C120 -200 180 -40 140 60Z" fill="{W}"/>'
    if not mix:
        o += f'<path d="M0 -226 L0 60" stroke="{GR2}" stroke-width="10"/>'
        o += "".join(f'<circle cx="{-cx}" cy="{cy}" r="14" fill="{GR2}"/><circle cx="{cx}" cy="{cy}" r="14" fill="{ORG}"/>' for cx, cy in ((50, -120), (80, -40), (40, 10), (90, 30), (60, -170)))
    else:
        o += f'<path d="M0 -226 L-10 -160 L12 -100 L-8 -40 L10 20 L0 60" stroke="{GR2}" stroke-width="10" fill="none" stroke-dasharray="40 30"/>'
        o += "".join(f'<circle cx="{cx}" cy="{cy}" r="14" fill="{c}"/>' for cx, cy, c in ((-40, -120, GR2), (-10, -110, ORG), (30, -60, GR2), (60, -80, ORG), (-60, -30, ORG), (-30, 10, GR2), (40, 20, ORG), (80, -10, GR2), (0, -170, ORG), (-80, -80, GR2)))
    return o + "</g>"
