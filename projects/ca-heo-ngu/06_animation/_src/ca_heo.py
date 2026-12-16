import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"; GR1 = "#B4B4BC"; GR2 = "#8C8C94"; GR3 = "#5E5E66"; SAND = "#F2D49B"


def ca_heo(x, y, s=1.0, rot=0, eye_l="open", flip=False):
    """Cá heo mũi chai xám: thân thuôn cong, mõm ngắn, trán tròn, vây lưng cong, vây ngực, đuôi ngang; bụng xám nhạt.
    eye: 'open' mắt mở, 'closed' mắt nhắm (một vạch cong). Gốc ở giữa thân."""
    f = -1 if flip else 1
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s * f} {s})">'
    o += f'<path d="M-230 10 C-200 -20 -150 -10 -120 -6 C-60 -60 60 -80 150 -46 C180 -36 200 -20 214 -10 C240 -4 262 0 268 8 C262 16 240 18 212 18 C160 50 40 60 -60 40 C-120 28 -180 30 -230 10Z" fill="{GR2}"/>'
    o += f'<path d="M-120 20 C-40 50 100 50 200 16 C150 44 40 58 -60 40 C-90 34 -110 28 -120 20Z" fill="{GR1}"/>'
    o += f'<path d="M-10 -58 C0 -110 30 -130 50 -134 C40 -100 44 -80 60 -64Z" fill="{GR3}"/>'
    o += f'<path d="M60 30 C70 70 50 96 30 104 C40 80 36 56 30 38Z" fill="{GR3}"/>'
    o += f'<path d="M-226 10 C-260 -30 -290 -40 -310 -36 C-290 -10 -280 0 -280 10 C-280 20 -290 30 -310 56 C-290 60 -260 50 -226 10Z" fill="{GR3}"/>'
    if eye_l == "open":
        o += f'<circle cx="190" cy="-14" r="9" fill="{DEEP}"/><circle cx="193" cy="-17" r="3" fill="{W}"/>'
    else:
        o += f'<path d="M180 -14 C186 -8 196 -8 202 -14" stroke="{DEEP}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M226 10 C236 14 252 14 262 10" stroke="{GR3}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    o += f'<path d="M150 -60 C160 -70 172 -70 180 -64" stroke="{GR3}" stroke-width="5" fill="none" stroke-linecap="round"/>'
    return o + "</g>"
