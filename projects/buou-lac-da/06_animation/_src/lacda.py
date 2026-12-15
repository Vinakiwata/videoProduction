import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"
TAN = "#E3BC78"; TAN_L = "#F2D49B"; BROWN = "#8A5A2B"; BROWN_D = "#6B4A2E"; GREY_D = "#5E5E66"


def camel(x, y, s=1.0, hump=1.0):
    """Lạc đà một bướu (dromedary) đứng nghiêng quay phải; gốc toạ độ ở chân.
    Chân dài có khớp gối, bàn chân to dẹt; thân cao; một bướu giữa lưng (hump: 1 đầy, <1 xẹp);
    cổ dài cong chữ S, đầu nhỏ mõm dài, môi trễ, tai nhỏ, mắt có mi dày; đuôi ngắn có chùm lông;
    lông nâu vàng nhạt, bụng sáng hơn, đầu gối và khuỷu có chai sẫm."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="0" cy="6" rx="130" ry="12" fill="{DEEP}" fill-opacity="0.22"/>'
    leg = lambda x0, x1, xk, back=False: (f'<path d="M{x0} -170 C{x0 + 4} -130 {xk} -110 {xk} -86 C{xk} -60 {x1} -30 {x1} -6" stroke="{BROWN if back else TAN}" stroke-width="{16 if back else 18}" fill="none" stroke-linecap="round"/>'
                                         f'<circle cx="{xk}" cy="-86" r="9" fill="{BROWN_D}" fill-opacity="0.55"/>'
                                         f'<ellipse cx="{x1 + 6}" cy="-2" rx="16" ry="7" fill="{BROWN_D}"/>')
    o += leg(-70, -84, -78, True) + leg(56, 48, 54, True)
    o += f'<path d="M-112 -196 C-126 -170 -128 -150 -120 -128" stroke="{BROWN}" stroke-width="6" fill="none" stroke-linecap="round"/><path d="M-124 -134 l-6 18 l12 -4Z" fill="{BROWN_D}"/>'
    o += f'<path d="M-118 -200 C-120 -244 -70 -262 -20 -262 C40 -262 90 -246 104 -210 C110 -176 80 -158 20 -156 C-50 -154 -110 -160 -118 -200Z" fill="{TAN}"/>'
    o += f'<path d="M-100 -168 C-40 -150 40 -150 96 -176 C80 -158 30 -150 -20 -152 C-60 -152 -90 -158 -100 -168Z" fill="{TAN_L}"/>'
    hh = 90 * hump
    o += f'<path d="M-70 -250 C-60 {-250 - hh * 0.9:.0f} -10 {-250 - hh:.0f} 10 {-250 - hh:.0f} C40 {-250 - hh:.0f} 60 {-250 - hh * 0.7:.0f} 66 -246Z" fill="{TAN}"/>'
    o += f'<path d="M-40 {-250 - hh * 0.75:.0f} C-20 {-250 - hh * 0.95:.0f} 20 {-250 - hh * 0.95:.0f} 36 {-250 - hh * 0.8:.0f}" stroke="{TAN_L}" stroke-width="8" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'
    o += leg(-86, -98, -92) + leg(70, 66, 72)
    o += f'<path d="M86 -230 C112 -250 120 -290 118 -330 C116 -360 130 -384 156 -388 C176 -390 186 -372 178 -356 C168 -340 150 -330 148 -300 C146 -260 128 -214 100 -196Z" fill="{TAN}"/>'
    o += f'<path d="M150 -386 C170 -400 204 -398 222 -384 C234 -374 232 -360 220 -356 C204 -352 180 -356 164 -352Z" fill="{TAN}"/>'
    o += f'<path d="M206 -356 C216 -350 226 -352 228 -358" stroke="{BROWN_D}" stroke-width="4" fill="none" stroke-linecap="round"/>'
    o += f'<ellipse cx="224" cy="-376" rx="4" ry="2.5" fill="{BROWN_D}"/>'
    o += f'<path d="M158 -396 l-6 -14 l12 6Z" fill="{BROWN}"/>'
    o += f'<circle cx="176" cy="-384" r="5" fill="{DEEP}"/><path d="M168 -390 q8 -5 16 0" stroke="{BROWN_D}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return o + "</g>"


def rbc_round(x, y, r=40, col="#E63946"):
    """Hồng cầu tròn hình đĩa lõm (như người)."""
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="{col}"/><circle cx="{x}" cy="{y}" r="{r * 0.45:.0f}" fill="{W}" fill-opacity="0.25"/>'


def rbc_oval(x, y, rx=50, ry=26, col="#E63946", rot=0):
    """Hồng cầu bầu dục (như lạc đà)."""
    return f'<g transform="translate({x} {y}) rotate({rot})"><ellipse cx="0" cy="0" rx="{rx}" ry="{ry}" fill="{col}"/><ellipse cx="0" cy="0" rx="{rx * 0.5:.0f}" ry="{ry * 0.35:.0f}" fill="{W}" fill-opacity="0.25"/></g>'
