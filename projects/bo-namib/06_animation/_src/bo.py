"""Bọ Namib (Onymacris unguicularis) nhìn ngang, quay phải: cánh cứng bầu dục đen bóng có rãnh, đầu nhỏ, râu, chân dài mảnh.
Đen = gradient GR3→NAVY (màu cảnh đã duyệt); id gradient có tiền tố p."""
W, GR1, GR2, GR3, NAVY = "#FFFFFF", "#B4B4BC", "#8C8C94", "#5E5E66", "#0A2A66"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def bo_defs(p):
    return (f'<radialGradient id="{p}shell" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{GR3}"/><stop offset="1" stop-color="{NAVY}"/></radialGradient>')


def bo(p, x, y, s=1.0, pose="stand", wet=False):
    """(x, y) = điểm chân chạm đất giữa thân. pose: stand | head (chổng ngược ~23°)."""
    legs = (f'<path d="M30 -30 L64 -6 L80 6" stroke="{NAVY}" stroke-width="6" fill="none"{RC}/>'
            f'<path d="M0 -30 L10 -4 L4 6" stroke="{NAVY}" stroke-width="6" fill="none"{RC}/>')
    if pose == "head":
        legs += f'<path d="M-30 -34 L-70 -10 L-92 18" stroke="{NAVY}" stroke-width="7" fill="none"{RC}/>'
    else:
        legs += f'<path d="M-30 -30 L-60 -8 L-78 6" stroke="{NAVY}" stroke-width="6" fill="none"{RC}/>'
    shell = (f'<ellipse cx="-6" cy="-58" rx="74" ry="40" fill="url(#{p}shell)"/>'
             + "".join(f'<path d="M-70 {-58 + d} C-30 {-74 + d} 20 {-74 + d} 64 {-58 + d}" stroke="{GR3}" stroke-width="3" fill="none" stroke-opacity="0.7"/>' for d in (-18, -6, 6, 18))
             + f'<path d="M-50 -82 C-20 -96 20 -96 46 -84" stroke="{W}" stroke-width="7" fill="none" stroke-opacity="0.45"{RC}/>')
    head = (f'<ellipse cx="78" cy="-52" rx="22" ry="18" fill="{NAVY}"/><circle cx="88" cy="-58" r="4" fill="{GR1}"/>'
            f'<path d="M92 -64 C110 -84 120 -88 132 -86 M94 -60 C116 -70 126 -70 138 -64" stroke="{NAVY}" stroke-width="4" fill="none"{RC}/>'
            f'<path d="M98 -46 L108 -40" stroke="{NAVY}" stroke-width="5"{RC}/>')
    drops = ""
    if wet:
        drops = "".join(f'<circle cx="{a}" cy="{b}" r="{r}" fill="{W}" fill-opacity="0.85"/>' for a, b, r in ((-40, -80, 5), (-10, -88, 4), (20, -84, 6), (40, -74, 4), (-20, -66, 3)))
    rot = 23 if pose == "head" else 0
    return f'<g transform="translate({x} {y}) scale({s}) rotate({rot} 40 0)">{legs}{shell}{drops}{head}</g>'
