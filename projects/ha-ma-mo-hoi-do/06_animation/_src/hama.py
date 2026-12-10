import sys
sys.dont_write_bytecode = True
import math, random
W="#FFFFFF"; GREY="#8C8C94"; GREY_D="#5E5E66"; GREY_L="#B4B4BC"; PINK="#E3BC78"; DEEP="#0A2A66"; ORANGE="#FF7A2F"; BROWN="#5E270E"
SKY="#8AA6CF"; GRASS="#7CC36A"; GRASS_D="#5AA84C"; RIVER="#1F7FC4"; MUD="#8A5A2B"; MUD_D="#6B4A2E"; SAND="#F2D49B"

def hippo(x, y, s=1.0, sweat=True, seed=6):
    """Hà mã đứng nhìn nghiêng quay phải (đất ở y=0): thân thùng phuy, lưng hơi võng, chân ngắn to có 4 móng,
    đầu to, mõm rộng vuông, lỗ mũi trên đỉnh mõm, mắt nhô trên đỉnh đầu, tai nhỏ tròn; da xám tím, hồng quanh mắt/tai/bụng;
    sweat: chất lỏng đỏ loáng thành giọt trên lưng, vai, mặt và sau tai."""
    B, BD, BL = GREY, GREY_D, GREY_L
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="0" cy="4" rx="230" ry="16" fill="{DEEP}" fill-opacity="0.2"/>'
    # chân phía xa (tối hơn)
    for lx in (-150, 70):
        o += f'<path d="M{lx - 10} -90 L{lx - 14} -4 Q{lx + 16} 4 {lx + 44} -4 L{lx + 40} -90Z" fill="{BD}"/>'
    # thân
    body = ("M-210 -120 C-224 -190 -170 -240 -80 -246 C0 -252 80 -250 140 -232 C190 -218 214 -186 214 -150 "
            "C214 -110 196 -78 160 -66 C80 -44 -60 -42 -150 -56 C-196 -64 -214 -86 -210 -120Z")
    o += f'<path d="{body}" fill="{B}"/>'
    o += f'<path d="M-190 -78 C-110 -50 40 -46 150 -70 C110 -52 -40 -40 -150 -56 C-176 -60 -190 -68 -190 -78Z" fill="{PINK}" fill-opacity="0.5"/>'   # bụng hồng
    o += f'<path d="M-190 -170 C-130 -226 20 -238 150 -214" stroke="{BL}" stroke-opacity="0.5" stroke-width="18" fill="none" stroke-linecap="round"/>'  # ánh sáng lưng
    o += f'<path d="M-200 -150 Q-230 -150 -236 -126 Q-226 -120 -206 -132Z" fill="{BD}"/>'   # đuôi ngắn dẹt
    o += "".join(f'<path d="M{fx} -110 q-8 26 0 50" stroke="{BD}" stroke-width="4" fill="none" stroke-opacity="0.5" stroke-linecap="round"/>' for fx in (-120, 110))   # nếp da
    # chân phía gần
    for lx in (-120, 100):
        o += f'<path d="M{lx - 30} -110 C{lx - 34} -60 {lx - 30} -30 {lx - 26} -4 Q{lx + 6} 6 {lx + 38} -4 C{lx + 40} -30 {lx + 42} -70 {lx + 40} -110Z" fill="{B}"/>'
        o += "".join(f'<path d="M{lx - 22 + k * 15} -2 q6 -12 12 0Z" fill="{BL}"/>' for k in range(4))   # 4 móng
        o += f'<path d="M{lx - 26} -40 q32 6 64 0" stroke="{BD}" stroke-width="3" fill="none" stroke-opacity="0.5"/>'
    # cổ + đầu
    head = ("M150 -220 C190 -256 250 -262 292 -244 C320 -232 340 -228 372 -228 C406 -226 422 -198 422 -158 "
            "C422 -116 406 -82 372 -76 C336 -70 296 -78 266 -92 C226 -108 186 -122 160 -140Z")
    o += f'<path d="{head}" fill="{B}"/>'
    o += f'<path d="M296 -118 C340 -112 390 -114 418 -120 C412 -96 396 -80 372 -76 C336 -70 300 -80 276 -92Z" fill="{PINK}" fill-opacity="0.35"/>'   # má/mõm dưới hồng
    o += f'<path d="M284 -116 Q350 -110 418 -118" stroke="{BD}" stroke-width="4" fill="none" stroke-linecap="round"/>'   # khoé miệng
    o += f'<ellipse cx="404" cy="-216" rx="9" ry="5" fill="{BD}"/><ellipse cx="380" cy="-224" rx="8" ry="5" fill="{BD}"/>'   # lỗ mũi trên đỉnh mõm
    o += f'<path d="M262 -240 C264 -268 302 -268 304 -238Z" fill="{B}"/>'   # gò mắt nhô
    o += f'<ellipse cx="284" cy="-244" rx="9" ry="8" fill="{DEEP}"/><circle cx="287" cy="-247" r="2.5" fill="{W}"/>'
    o += f'<path d="M270 -232 q14 6 28 0" stroke="{PINK}" stroke-width="4" fill="none"/>'
    o += f'<ellipse cx="226" cy="-258" rx="12" ry="18" transform="rotate(-25 226 -258)" fill="{B}"/><ellipse cx="226" cy="-256" rx="6" ry="10" transform="rotate(-25 226 -256)" fill="{PINK}"/>'   # tai
    o += "".join(f'<path d="M{wx} -128 l-6 -8 M{wx + 8} -126 l2 -10" stroke="{BD}" stroke-width="2" stroke-linecap="round"/>' for wx in (350, 376, 400))   # râu lún phún
    if sweat:
        o += f'<path d="M-180 -190 C-120 -236 40 -246 160 -222 C120 -200 -60 -190 -180 -170Z" fill="{ORANGE}" fill-opacity="0.25"/>'
        o += f'<path d="M230 -236 C270 -258 320 -240 360 -228 C320 -214 270 -214 236 -222Z" fill="{ORANGE}" fill-opacity="0.25"/>'
        r = random.Random(seed)
        spots = [(r.uniform(-190, 150), r.uniform(-236, -150)) for _ in range(26)] + [(r.uniform(240, 360), r.uniform(-236, -170)) for _ in range(10)] + [(r.uniform(200, 240), r.uniform(-250, -220)) for _ in range(4)]
        for k, (sx, sy) in enumerate(spots):
            L = r.uniform(14, 32)
            w = L * 0.22
            col = ORANGE if k % 4 else BROWN
            o += (f'<path d="M{sx:.1f} {sy:.1f} C{sx + 1:.1f} {sy + L * 0.5:.1f} {sx + w:.1f} {sy + L * 0.7:.1f} {sx + w:.1f} {sy + L * 0.85:.1f} '
                  f'A{w:.1f} {w:.1f} 0 0 1 {sx - w:.1f} {sy + L * 0.85:.1f} C{sx - w:.1f} {sy + L * 0.7:.1f} {sx - 1:.1f} {sy + L * 0.5:.1f} {sx:.1f} {sy:.1f}Z" fill="{col}" fill-opacity="0.9"/>')
            if k % 4 == 0:
                o += f'<circle cx="{sx - w * 0.3:.0f}" cy="{sy + L * 0.8:.0f}" r="2" fill="{W}" fill-opacity="0.8"/>'
    return o + "</g>"

def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 960">{b}</svg>'
def bank(): return (f'<rect width="540" height="960" fill="{SKY}"/><rect y="520" width="540" height="140" fill="{GRASS}"/>'
                    f'<path d="M0 640 Q200 620 540 650 L540 960 L0 960Z" fill="{MUD}"/><rect y="760" width="540" height="200" fill="{RIVER}"/>'
                    + "".join(f'<path d="M{x} 780 q30 -12 60 0" stroke="{W}" stroke-width="4" fill="none"/>' for x in (20, 220, 420)))
