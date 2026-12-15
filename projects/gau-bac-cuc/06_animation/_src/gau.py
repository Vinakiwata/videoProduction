import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"; SHADE = "#B4B4BC"; SHADE2 = "#8C8C94"; CREAM = "#F2D49B"; DARK = "#5E5E66"; GREEN = "#7CC36A"


def bear(x, y, s=1.0, tint=None):
    """Gấu Bắc Cực đứng nghiêng quay phải; gốc toạ độ ở chân.
    Thân dài nặng, vai cao, mông cao; cổ dài; đầu nhỏ thuôn, tai nhỏ tròn, mũi đen, mắt đen nhỏ;
    bàn chân to; lông trắng ngà có bóng xám; tint: phủ màu (vd. xanh rêu cho gấu ở vườn thú)."""
    fur = tint or W
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="10" cy="6" rx="190" ry="16" fill="{DEEP}" fill-opacity="0.2"/>'
    leg = lambda x0, w, col: (f'<path d="M{x0} -150 C{x0 - 6} -90 {x0 - 4} -40 {x0} -8" stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round"/>'
                              f'<ellipse cx="{x0 + 10}" cy="-6" rx="{w * 0.7:.0f}" ry="10" fill="{col}"/>')
    o += leg(-110, 50, SHADE) + leg(90, 48, SHADE)
    o += (f'<path d="M-170 -150 C-190 -230 -120 -280 -30 -276 C40 -274 110 -290 150 -250 C180 -220 176 -160 150 -130 '
          f'C100 -100 -40 -100 -120 -110 C-150 -114 -166 -128 -170 -150Z" fill="{fur}"/>')
    o += f'<path d="M-150 -130 C-80 -108 60 -108 140 -132" stroke="{SHADE}" stroke-width="14" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>'
    o += f'<path d="M-176 -200 C-190 -196 -196 -184 -186 -176" stroke="{fur}" stroke-width="16" fill="none" stroke-linecap="round"/>'
    o += leg(-70, 54, fur) + leg(118, 52, fur)
    o += (f'<path d="M130 -250 C170 -262 200 -270 228 -262 C262 -252 290 -246 312 -236 C330 -228 328 -212 310 -208 '
          f'C280 -202 240 -200 210 -196 C180 -190 150 -170 140 -150Z" fill="{fur}"/>')
    o += f'<circle cx="236" cy="-268" r="11" fill="{fur}"/><circle cx="236" cy="-268" r="5" fill="{SHADE}"/>'
    o += f'<ellipse cx="318" cy="-228" rx="9" ry="7" fill="{DARK}"/>'
    o += f'<circle cx="268" cy="-246" r="4.5" fill="{DARK}"/>'
    o += f'<path d="M296 -210 q10 4 18 0" stroke="{DARK}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    for k in range(5):
        o += f'<path d="M{-140 + 60 * k} -250 q10 8 20 0" stroke="{SHADE}" stroke-width="3" fill="none" stroke-opacity="0.6"/>'
    return o + "</g>"


def hair(x, y, h=300, w=40, algae=False, algae_col=GREEN):
    """Mặt cắt một sợi lông: ống trong suốt, lõi rỗng có các bọt khí; algae: tảo xanh mọc trong lõi."""
    o = f'<g transform="translate({x} {y})">'
    o += f'<rect x="{-w / 2}" y="0" width="{w}" height="{h}" rx="{w / 2}" fill="{W}" fill-opacity="0.25" stroke="{W}" stroke-width="4"/>'
    o += f'<rect x="{-w / 4}" y="10" width="{w / 2}" height="{h - 20}" rx="{w / 4}" fill="{algae_col if algae else W}" fill-opacity="{0.8 if algae else 0.15}"/>'
    o += "".join(f'<circle cx="0" cy="{20 + k * (h - 40) / 7:.0f}" r="{w / 6:.0f}" fill="{W}" fill-opacity="0.7"/>' for k in range(8))
    return o + "</g>"
