import sys
sys.dont_write_bytecode = True
import math, random
W="#FFFFFF"; SAND="#F2D49B"; SAND_D="#E3BC78"; WOOD="#8A5A2B"; WOOD_D="#6B4A2E"; BROWN="#5E270E"; DEEP="#0A2A66"
ICE="#B4B4BC"; SKY="#8AA6CF"; SNOW=W; LEAF_BR="#8A5A2B"; GREY="#8C8C94"; GREY_D="#5E5E66"; NAVY="#0B3D91"; ORANGE="#FF7A2F"

def taper(x0, y0, x1, y1, w0, w1, bend=0.0):
    """Hình thon (ngón, chi): gốc rộng w0, đầu w1, cong nhẹ (bend), hai đầu tròn."""
    L = math.hypot(x1 - x0, y1 - y0); ux, uy = (x1 - x0) / L, (y1 - y0) / L; nx, ny = -uy, ux
    mx, my = (x0 + x1) / 2 + nx * bend, (y0 + y1) / 2 + ny * bend
    a0 = (x0 + nx * w0 / 2, y0 + ny * w0 / 2); b0 = (x0 - nx * w0 / 2, y0 - ny * w0 / 2)
    a1 = (x1 + nx * w1 / 2, y1 + ny * w1 / 2); b1 = (x1 - nx * w1 / 2, y1 - ny * w1 / 2)
    am = (mx + nx * (w0 + w1) / 4, my + ny * (w0 + w1) / 4); bm = (mx - nx * (w0 + w1) / 4, my - ny * (w0 + w1) / 4)
    f = lambda p: f"{p[0]:.1f} {p[1]:.1f}"
    return (f"M{f(a0)} Q{f(am)} {f(a1)} A{w1 / 2:.1f} {w1 / 2:.1f} 0 0 0 {f(b1)} Q{f(bm)} {f(b0)} "
            f"A{w0 / 2:.1f} {w0 / 2:.1f} 0 0 0 {f(a0)}Z")


def frog(x, y, s=1.0, frozen=False):
    """Ếch gỗ ngồi nhìn nghiêng quay phải (đất ở y=100). Thân tròn có gù hông; đùi bầu dục ôm hông,
    cẳng chân lộ dưới đùi chạy về gót, bàn chân dài có màng chĩa tới trước; chân trước mảnh hơi gập,
    bốn ngón thon có núm tròn; mặt nạ nâu sẫm từ mõm qua mắt tới màng nhĩ, viền môi trắng."""
    body, shade, dark, light = SAND_D, WOOD, WOOD_D, SAND
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="-20" cy="100" rx="160" ry="12" fill="{DEEP}" fill-opacity="0.18"/>'
    # bàn chân sau (xa): vài ngón ló ra phía sau
    o += f'<path d="{taper(-110, 98, -146, 100, 9, 5, 2)}" fill="{body}" stroke="{shade}" stroke-width="1.5" stroke-opacity="0.6"/>'
    # chân trước (gần): cánh tay ló dưới cằm, khuỷu hơi gập, cẳng tay xuống đất, 4 ngón thon có núm
    ARM = "M64 30 C56 50 58 64 68 74 C76 82 82 90 84 98 L96 96 C92 86 86 76 82 66 C78 52 80 40 78 28Z"
    o += f'<path d="{ARM}" fill="{body}" stroke="{shade}" stroke-width="2" stroke-opacity="0.6"/>'
    o += f'<path d="M66 50 q8 2 12 -2 M72 76 q8 0 12 -4" stroke="{dark}" stroke-width="5" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>'
    for tx, ty, bd in ((72, 103, 2), (86, 106, 1), (101, 105, -1), (112, 100, -2)):
        o += f'<path d="{taper(90, 97, tx, ty, 6, 4, bd)}" fill="{body}" stroke="{shade}" stroke-width="1.2" stroke-opacity="0.6"/>'
        o += f'<circle cx="{tx}" cy="{ty}" r="3.2" fill="{body}" stroke="{shade}" stroke-width="1.2" stroke-opacity="0.6"/>'
    # thân
    BODY = ("M-130 82 C-152 44 -142 -8 -102 -34 C-82 -48 -60 -48 -40 -46 C0 -50 50 -64 92 -72 "
            "C132 -78 170 -62 184 -38 C188 -28 182 -20 172 -14 C150 0 130 10 112 22 C100 36 88 50 72 60 C54 72 36 86 18 96 "
            "L-20 98 C-80 100 -120 96 -130 82Z")
    o += f'<path d="{BODY}" fill="{body}"/>'
    o += f'<path d="M-126 80 C-60 94 0 92 14 90 C40 76 70 58 104 30 C90 50 60 74 18 96 L-20 98 C-80 100 -116 94 -126 80Z" fill="{shade}" fill-opacity="0.3"/>'
    o += f'<path d="M-104 -24 C-60 -44 30 -58 96 -66" stroke="{light}" stroke-width="7" fill="none" stroke-linecap="round"/>'   # gờ lưng
    o += f'<path d="M-96 -10 C-40 -30 40 -44 100 -52" stroke="{light}" stroke-opacity="0.45" stroke-width="16" fill="none" stroke-linecap="round"/>'
    r = random.Random(3)
    o += "".join(f'<ellipse cx="{r.uniform(-90, 60):.0f}" cy="{r.uniform(-30, 20):.0f}" rx="{r.uniform(4, 8):.0f}" ry="{r.uniform(3, 5):.0f}" fill="{dark}" fill-opacity="0.45"/>' for _ in range(9))
    # chân trước (xa): chỉ thấy bàn tay ló ra
    o += "".join(f'<path d="{taper(118, 96, tx, ty, 6, 4, 1)}" fill="{body}" stroke="{shade}" stroke-width="1.2" stroke-opacity="0.6"/>' for tx, ty in ((132, 101), (140, 98)))
    # bàn chân sau (gần): cổ chân dọc đất, 4 ngón dài thon cong nhẹ, màng giữa ngón
    toes = [(66, 86, -4), (78, 95, -2), (74, 104, 2), (56, 106, 4)]
    web = "M22 96 " + " ".join(f"Q{(22 + tx) / 2 + 8:.0f} {(96 + ty) / 2:.0f} {tx * 0.72 + 6:.0f} {ty * 0.72 + 27:.0f}" for tx, ty, _ in toes) + " Z"
    o += f'<path d="{web}" fill="{shade}" fill-opacity="0.5"/>'
    o += f'<path d="{taper(-118, 96, 26, 97, 18, 14, -2)}" fill="{body}"/>'
    o += f'<path d="M-112 102 C-60 104 0 104 26 102" stroke="{shade}" stroke-width="3" fill="none" stroke-opacity="0.6"/>'
    for tx, ty, bd in toes:
        o += f'<path d="{taper(22, 97, tx, ty, 9, 5, bd)}" fill="{body}" stroke="{shade}" stroke-width="1.5" stroke-opacity="0.6"/>'
        o += f'<circle cx="{tx}" cy="{ty}" r="4" fill="{body}" stroke="{shade}" stroke-width="1.5" stroke-opacity="0.6"/>'
    # cẳng chân (lộ dưới đùi, từ gối về gót)
    o += f'<path d="{taper(16, 74, -120, 90, 26, 18, 6)}" fill="{body}" stroke="{shade}" stroke-width="2" stroke-opacity="0.6"/>'
    o += "".join(f'<path d="M{-88 + k * 28} {90 - k * 3:.0f} q-2 -10 2 -18" stroke="{dark}" stroke-width="6" fill="none" stroke-linecap="round" stroke-opacity="0.75"/>' for k in range(4))
    # đùi
    THIGH = "M-140 34 C-124 2 -62 6 -12 38 C10 52 22 68 14 80 C2 92 -40 88 -82 80 C-120 72 -150 60 -140 34Z"
    o += f'<path d="{THIGH}" fill="{body}"/>'
    o += f'<path d="M-136 54 C-110 72 -50 84 10 82 C0 92 -40 90 -84 82 C-120 74 -140 64 -136 54Z" fill="{shade}" fill-opacity="0.35"/>'
    o += f'<path d="{THIGH}" fill="none" stroke="{shade}" stroke-opacity="0.45" stroke-width="2.5"/>'
    o += "".join(f'<path d="M{-112 + k * 30} {18 + k * 9} q-4 22 -10 {36 - k * 4}" stroke="{dark}" stroke-width="8" fill="none" stroke-linecap="round" stroke-opacity="0.7"/>' for k in range(4))
    # mặt nạ, màng nhĩ, viền môi, lỗ mũi
    o += f'<path d="M182 -34 C152 -48 122 -56 98 -54 C76 -52 60 -42 54 -24 C62 -12 78 -14 94 -24 C122 -32 152 -30 180 -26Z" fill="{BROWN}"/>'
    o += f'<circle cx="74" cy="-30" r="11" fill="{dark}"/><circle cx="72" cy="-32" r="4" fill="{light}" fill-opacity="0.35"/>'
    o += f'<path d="M176 -18 C152 -8 114 -4 86 -6" stroke="{W}" stroke-width="6" fill="none" stroke-linecap="round"/>'
    o += f'<circle cx="174" cy="-36" r="2.5" fill="{DEEP}"/>'
    # mắt lồi: tròng vàng nâu, con ngươi ngang
    o += f'<path d="M94 -62 C96 -84 134 -86 138 -62Z" fill="{body}"/>'
    if frozen:
        o += f'<circle cx="116" cy="-62" r="13" fill="{W}"/><circle cx="116" cy="-62" r="13" fill="{ICE}" fill-opacity="0.45"/>'
    else:
        o += f'<circle cx="116" cy="-62" r="13" fill="{SAND}" stroke="{shade}" stroke-width="2"/>'
        o += f'<circle cx="116" cy="-62" r="9" fill="{SAND_D}"/>'
        o += f'<ellipse cx="117" cy="-62" rx="8" ry="4.5" fill="{DEEP}"/><circle cx="121" cy="-66" r="2.6" fill="{W}"/>'
    o += f'<path d="M98 -72 Q116 -84 136 -72" stroke="{shade}" stroke-width="3" fill="none" stroke-linecap="round"/>'
    if frozen:
        FR = "M-142 86 C-162 40 -150 -16 -104 -44 C-80 -58 -56 -56 -38 -56 C4 -60 52 -74 94 -82 C136 -88 178 -70 194 -38 C198 -24 190 -12 176 -6 C150 10 132 18 118 30 C104 52 96 78 100 110 L-150 108Z"
        o += f'<path d="{FR}" fill="{W}" fill-opacity="0.35"/>'
        o += f'<path d="{FR}" stroke="{W}" stroke-width="4" fill="none" stroke-opacity="0.8" stroke-dasharray="2 10" stroke-linecap="round"/>'
        for (cx, cy, sz) in ((-60, -30, 14), (20, -44, 10), (150, -46, 12), (-110, 30, 10), (40, 20, 9)):
            o += "".join(f'<path d="M{cx} {cy} l{sz * math.cos(a):.1f} {sz * math.sin(a):.1f}" stroke="{W}" stroke-width="3" stroke-linecap="round"/>' for a in [k * math.pi / 3 for k in range(6)])
    return o + "</g>"


def leaves_bed(y, seed=5):
    r = random.Random(seed); o = ""
    for _ in range(40):
        x = r.uniform(-20, 560); yy = y + r.uniform(-10, 40); a = r.uniform(0, 180); c = r.choice((WOOD, WOOD_D, SAND_D, ORANGE))
        o += f'<ellipse cx="{x:.0f}" cy="{yy:.0f}" rx="34" ry="12" transform="rotate({a:.0f} {x:.0f} {yy:.0f})" fill="{c}"/>'
    return o

def svg(b): return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 540 960">{b}</svg>'
if __name__ == "__main__":
    a = svg(f'<rect width="540" height="960" fill="#7CC36A"/><rect y="560" width="540" height="400" fill="#5AA84C"/>' + leaves_bed(615) + frog(260, 520, 1.2) + leaves_bed(705, 11))
    b = svg(f'<rect width="540" height="960" fill="{SKY}"/><rect y="560" width="540" height="400" fill="{W}"/>' + leaves_bed(615) + frog(260, 520, 1.2, True) + leaves_bed(705, 11)
            + "".join(f'<circle cx="{(k*97)%540}" cy="{(k*151)%540}" r="{2 + k % 3}" fill="{W}"/>' for k in range(40)))
    open("/tmp/cm/f1.svg", "w").write(a); open("/tmp/cm/f2.svg", "w").write(b)
