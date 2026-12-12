import sys
sys.dont_write_bytecode = True
import random
W = "#FFFFFF"; DEEP = "#0A2A66"; NAVY = "#145A9E"; SEA = "#1F7FC4"; ICE = "#B4B4BC"
SKIN = "#6F879E"; SKIN_D = "#5E5E66"; SKIN_L = "#8AA6CF"; BELLY = "#B4B4BC"; PARA = "#E3BC78"


def shark(x, y, s=1.0, seed=7, parasite=True):
    """Cá mập Greenland nhìn nghiêng quay phải, tâm thân ở (0,0), dài ~700 đơn vị.
    Thân dày tròn, nặng nề; mõm ngắn tròn tù; mắt rất nhỏ; hai vây lưng nhỏ thấp (vây 1 giữa lưng,
    vây 2 gần đuôi), không có vây hậu môn; vây ngực nhỏ; đuôi lệch: thuỳ trên dài chếch lên, thuỳ dưới ngắn;
    da xám nâu có đốm và vết xước nhạt; ký sinh vàng nhạt bám ở mắt (đặc trưng thật của loài)."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    cid = f"camap{seed}"
    body = ("M-270 -16 C-200 -40 -110 -76 10 -84 C130 -90 250 -78 310 -50 "
            "C346 -32 362 -8 362 12 C360 36 334 54 292 62 "
            "C200 80 70 84 -40 74 C-150 64 -210 36 -270 16Z")
    o += f'<path d="M150 64 C134 100 116 124 92 136 C126 128 156 104 178 68Z" fill="{SKIN_D}"/>'   # vây ngực xa
    o += f'<path d="M-90 70 C-100 88 -116 100 -136 104 C-108 106 -86 96 -70 76Z" fill="{SKIN_D}"/>'   # vây bụng
    o += f'<clipPath id="{cid}"><path d="{body}"/></clipPath>'
    o += f'<path d="{body}" fill="{SKIN}"/>'
    g = f'<g clip-path="url(#{cid})">'
    g += f'<path d="M-280 10 C-160 50 0 72 140 70 C240 68 320 54 370 24 L370 140 L-280 140Z" fill="{BELLY}" fill-opacity="0.5"/>'
    g += f'<path d="M-200 -50 C-100 -70 80 -90 280 -66" stroke="{SKIN_L}" stroke-opacity="0.4" stroke-width="20" fill="none" stroke-linecap="round"/>'
    r = random.Random(seed)
    for _ in range(60):
        g += f'<circle cx="{r.uniform(-240, 300):.0f}" cy="{r.uniform(-75, 40):.0f}" r="{r.uniform(2, 5):.1f}" fill="{SKIN_D}" fill-opacity="0.4"/>'
    for _ in range(8):
        sx, sy = r.uniform(-180, 240), r.uniform(-60, 30)
        g += f'<path d="M{sx:.0f} {sy:.0f} l{r.uniform(18, 40):.0f} {r.uniform(-6, 6):.0f}" stroke="{BELLY}" stroke-opacity="0.6" stroke-width="2.5" stroke-linecap="round"/>'
    o += g + "</g>"
    # đuôi lệch (heterocercal) nối liền cuống đuôi
    o += (f'<path d="M-236 -28 C-290 -44 -330 -76 -370 -126 C-384 -140 -394 -138 -388 -116 '
          f'C-376 -72 -362 -30 -346 0 C-356 22 -366 44 -372 66 C-340 52 -296 34 -236 26 C-226 8 -226 -10 -236 -28Z" fill="{SKIN_D}"/>')
    o += f'<path d="M-30 -82 C-22 -108 4 -122 30 -120 C22 -106 22 -94 34 -85Z" fill="{SKIN_D}"/>'   # vây lưng 1
    o += f'<path d="M-170 -50 C-164 -70 -146 -80 -128 -80 C-134 -68 -134 -60 -122 -56Z" fill="{SKIN_D}"/>'   # vây lưng 2
    o += "".join(f'<path d="M{gx} -20 q-6 26 0 48" stroke="{SKIN_D}" stroke-width="4" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>'
                 for gx in (200, 214, 228, 242, 256))   # 5 khe mang
    o += f'<path d="M206 54 C194 96 172 124 142 140 C186 134 222 104 238 58Z" fill="{SKIN}" stroke="{SKIN_D}" stroke-width="2"/>'   # vây ngực gần
    o += f'<path d="M296 40 Q328 36 350 22" stroke="{SKIN_D}" stroke-width="4" fill="none" stroke-linecap="round"/>'   # miệng
    o += f'<ellipse cx="350" cy="-6" rx="5" ry="3" fill="{SKIN_D}"/>'   # lỗ mũi
    o += f'<circle cx="314" cy="-24" r="6" fill="{DEEP}"/><circle cx="316" cy="-26" r="2" fill="{W}"/>'   # mắt nhỏ
    if parasite:
        o += f'<path d="M312 -18 C308 0 302 14 298 26" stroke="{PARA}" stroke-width="4" fill="none" stroke-linecap="round"/>'
        o += f'<ellipse cx="297" cy="30" rx="5" ry="7" fill="{PARA}"/>'
    return o + "</g>"


def arctic():
    """Biển Bắc Cực tối lạnh: băng trôi ở mặt nước, tia sáng yếu, đáy sâu."""
    o = f'<rect width="540" height="960" fill="{NAVY}"/>'
    o += "".join(f'<rect y="{200 + k * 24}" width="540" height="{760 - k * 24}" fill="{DEEP}" fill-opacity="0.045"/>' for k in range(30))
    o += f'<rect width="540" height="70" fill="{SEA}"/>'
    o += f'<path d="M0 60 L70 60 L90 130 L160 150 L210 90 L260 60 L540 60 L540 0 L0 0Z" fill="{ICE}"/>'
    o += f'<path d="M330 60 L380 120 L450 110 L480 60Z" fill="{ICE}"/>'
    for k, xx in enumerate((120, 300, 430)):
        o += f'<path d="M{xx} 70 L{xx - 60 - k * 10} 700 L{xx + 20} 700Z" fill="{W}" fill-opacity="0.06"/>'
    return o
