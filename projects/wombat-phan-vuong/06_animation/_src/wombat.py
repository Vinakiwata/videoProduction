import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"; FUR = "#8A5A2B"; FUR_D = "#6B4A2E"; FUR_L = "#E3BC78"; NOSE = "#5E5E66"; DUNG = "#6B4A2E"


def wombat(x, y, s=1.0):
    """Gấu túi mũi trần (wombat) đứng nghiêng quay phải; gốc ở chân.
    Thân tròn chắc như thùng, chân ngắn to, đầu to bè dẹt, mũi trần to xám đen, tai nhỏ tròn, mắt nhỏ;
    lông nâu thô, bụng nhạt hơn."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="10" cy="4" rx="160" ry="14" fill="{DEEP}" fill-opacity="0.22"/>'
    leg = lambda x0, col: f'<path d="M{x0} -60 L{x0 - 2} -6" stroke="{col}" stroke-width="34" stroke-linecap="round"/><ellipse cx="{x0 + 8}" cy="-4" rx="22" ry="8" fill="{FUR_D}"/>'
    o += leg(-90, FUR_D) + leg(70, FUR_D)
    o += f'<path d="M-150 -90 C-160 -170 -80 -210 10 -206 C100 -204 150 -170 156 -110 C160 -60 120 -36 40 -34 C-40 -32 -140 -40 -150 -90Z" fill="{FUR}"/>'
    o += f'<path d="M-120 -54 C-60 -40 40 -38 120 -52" stroke="{FUR_L}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>'
    for k in range(10):
        o += f'<path d="M{-120 + 25 * k} {-180 + (k % 3) * 18} q8 6 16 0" stroke="{FUR_D}" stroke-width="3" fill="none" stroke-opacity="0.7"/>'
    o += leg(-60, FUR) + leg(100, FUR)
    o += f'<path d="M120 -170 C160 -196 230 -190 250 -150 C266 -116 250 -84 214 -76 C176 -68 130 -80 118 -110Z" fill="{FUR}"/>'
    o += f'<circle cx="150" cy="-182" r="16" fill="{FUR}"/><circle cx="150" cy="-182" r="8" fill="{FUR_D}"/>'
    o += f'<path d="M232 -150 C262 -150 274 -128 268 -110 C262 -94 240 -92 226 -100 C214 -112 214 -140 232 -150Z" fill="{NOSE}"/>'
    o += f'<ellipse cx="256" cy="-114" rx="5" ry="4" fill="{DEEP}"/>'
    o += f'<circle cx="200" cy="-146" r="6" fill="{DEEP}"/><circle cx="202" cy="-148" r="2" fill="{W}"/>'
    o += f'<path d="M226 -88 q-10 6 -22 2" stroke="{FUR_D}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    return o + "</g>"


def cube(x, y, s=1.0, col=DUNG):
    """Viên phân khối vuông nhìn chéo (ba mặt, mặt trên sáng hơn)."""
    a = 30 * s
    o = f'<g transform="translate({x} {y})">'
    o += f'<path d="M0 0 L{a} {-a * 0.5} L{a} {a * 0.6} L0 {a * 1.1}Z" fill="{col}"/>'
    o += f'<path d="M0 0 L{-a} {-a * 0.5} L{-a} {a * 0.6} L0 {a * 1.1}Z" fill="{col}" fill-opacity="0.8"/>'
    o += f'<path d="M0 0 L{a} {-a * 0.5} L0 {-a} L{-a} {-a * 0.5}Z" fill="{FUR}"/>'
    return o + "</g>"
