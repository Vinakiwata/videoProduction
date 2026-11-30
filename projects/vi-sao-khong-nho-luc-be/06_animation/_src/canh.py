"""Cảnh chân thật (asset kind=scene) cho 'Vì sao bạn không nhớ gì về lúc mình còn là em bé?'.
Khung dọc 540×960 (= 1080×1920 chia 2). Màu tự nhiên trong scene_colors, mảng phẳng. Người chỉ vẽ trong cảnh, kiểu hoạt hình chung chung.
Vùng chữ trên cùng (y 110–220) để trống tường; vật chính nằm trong y 220–730.
"""
W, Y, NAVY = "#FFFFFF", "#FFC907", "#0B3D91"
SKY, SKY_D, WALL_B, SAND, SAND_D = "#8AA6CF", "#4A98D6", "#5B7DB1", "#F2D49B", "#E3BC78"
WOOD, WOOD_D, ORANGE, LEAF_L, LEAF = "#8A5A2B", "#6B4A2E", "#FF7A2F", "#7CC36A", "#5AA84C"
GREY_L, GREY, GREY_D, BLUE, BLUE_D = "#B4B4BC", "#8C8C94", "#5E5E66", "#1F7FC4", "#145A9E"
SKIN, HAIR = SAND, WOOD_D
FONT = "Be Vietnam Pro, DejaVu Sans, sans-serif"


def svg(vb, *parts, extra=""):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{vb}"{extra}>\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def face(cx, cy, r):
    return (f'<circle cx="{cx - r * 0.35:.1f}" cy="{cy - r * 0.05:.1f}" r="{r * 0.09:.1f}" fill="{GREY_D}"/>'
            f'<circle cx="{cx + r * 0.35:.1f}" cy="{cy - r * 0.05:.1f}" r="{r * 0.09:.1f}" fill="{GREY_D}"/>'
            f'<path d="M{cx - r * 0.25:.1f} {cy + r * 0.3:.1f} Q{cx:.1f} {cy + r * 0.5:.1f} {cx + r * 0.25:.1f} {cy + r * 0.3:.1f}" stroke="{GREY_D}" stroke-width="{r * 0.08:.1f}" fill="none" stroke-linecap="round"/>')


def head(cx, cy, r, hair=HAIR, long=False):
    back = ""
    if long:   # tóc dài xoã sau gáy
        back = f'<path d="M{cx - r * 1.1} {cy + r * 1.1} L{cx - r * 1.05} {cy - r * 0.2} A{r * 1.05} {r * 1.05} 0 0 1 {cx + r * 1.05} {cy - r * 0.2} L{cx + r * 1.1} {cy + r * 1.1}Z" fill="{hair}"/>'
    fringe = (f'<path d="M{cx - r} {cy - r * 0.1} A{r} {r} 0 0 1 {cx + r} {cy - r * 0.1} Q{cx + r * 0.5} {cy - r * 0.55} {cx} {cy - r * 0.5} '
              f'Q{cx - r * 0.5} {cy - r * 0.55} {cx - r} {cy - r * 0.1}Z" fill="{hair}"/>')
    return back + f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{SKIN}"/>' + fringe + face(cx, cy, r)


def sitter(cx, top, s, shirt, pants=BLUE_D, hair=HAIR, long=False, arm_up=False):
    """Người ngồi nhìn thẳng: cx tâm, top đỉnh đầu, s tỉ lệ (người lớn 1, trẻ 0.7)."""
    r = 34 * s
    cy = top + r
    body_t, body_b = cy + r * 0.9, cy + r * 0.9 + 110 * s
    body = f'<rect x="{cx - 48 * s:.1f}" y="{body_t:.1f}" width="{96 * s:.1f}" height="{110 * s:.1f}" rx="{30 * s:.1f}" fill="{shirt}"/>'
    legs = (f'<rect x="{cx - 48 * s:.1f}" y="{body_b - 30 * s:.1f}" width="{96 * s:.1f}" height="{40 * s:.1f}" rx="{16 * s:.1f}" fill="{pants}"/>'
            f'<rect x="{cx - 46 * s:.1f}" y="{body_b - 4 * s:.1f}" width="{34 * s:.1f}" height="{60 * s:.1f}" rx="{14 * s:.1f}" fill="{pants}"/>'
            f'<rect x="{cx + 12 * s:.1f}" y="{body_b - 4 * s:.1f}" width="{34 * s:.1f}" height="{60 * s:.1f}" rx="{14 * s:.1f}" fill="{pants}"/>')
    arm_l = f'<rect x="{cx - 66 * s:.1f}" y="{body_t + 10 * s:.1f}" width="{24 * s:.1f}" height="{78 * s:.1f}" rx="{12 * s:.1f}" fill="{shirt}"/><circle cx="{cx - 54 * s:.1f}" cy="{body_t + 92 * s:.1f}" r="{12 * s:.1f}" fill="{SKIN}"/>'
    if arm_up:
        arm_r = (f'<g><rect x="{cx + 42 * s:.1f}" y="{body_t - 60 * s:.1f}" width="{24 * s:.1f}" height="{78 * s:.1f}" rx="{12 * s:.1f}" fill="{shirt}" transform="rotate(25 {cx + 54 * s:.1f} {body_t + 10 * s:.1f})"/>'
                 f'<circle cx="{cx + 84 * s:.1f}" cy="{body_t - 54 * s:.1f}" r="{12 * s:.1f}" fill="{SKIN}"/></g>')
    else:
        arm_r = f'<rect x="{cx + 42 * s:.1f}" y="{body_t + 10 * s:.1f}" width="{24 * s:.1f}" height="{78 * s:.1f}" rx="{12 * s:.1f}" fill="{shirt}"/><circle cx="{cx + 54 * s:.1f}" cy="{body_t + 92 * s:.1f}" r="{12 * s:.1f}" fill="{SKIN}"/>'
    return legs + body + arm_l, arm_r, head(cx, cy, r, hair, long)


def room(wall, floor, floor_y=640):
    return (f'<rect x="0" y="0" width="540" height="{floor_y}" fill="{wall}"/>'
            f'<rect x="0" y="{floor_y}" width="540" height="{960 - floor_y}" fill="{floor}"/>'
            f'<rect x="0" y="{floor_y}" width="540" height="14" fill="{WOOD_D}"/>'
            + "".join(f'<path d="M0 {y} L540 {y}" stroke="{WOOD_D}" stroke-width="3" stroke-opacity="0.5"/>' for y in range(floor_y + 70, 960, 70)))


def window(x, y, w, h):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="{SKY_D}"/>'
            f'<ellipse cx="{x + w * 0.35}" cy="{y + h * 0.35}" rx="{w * 0.18}" ry="{h * 0.08}" fill="{W}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="8" fill="none" stroke="{W}" stroke-width="10"/>'
            f'<path d="M{x + w / 2} {y} L{x + w / 2} {y + h} M{x} {y + h / 2} L{x + w} {y + h / 2}" stroke="{W}" stroke-width="7"/>')


S = {}

# ---------- phòng em bé: nôi, bé nằm, đồ chơi treo nối dây vào chân ----------
def nursery():
    base = room(SKY, WOOD)
    win = window(340, 240, 150, 150)
    crib_back = (f'<rect x="80" y="430" width="380" height="20" rx="8" fill="{SAND_D}"/>'
                 + "".join(f'<rect x="{x}" y="430" width="12" height="190" fill="{SAND_D}"/>' for x in range(96, 450, 36)))
    mattress = f'<rect x="86" y="560" width="368" height="40" rx="14" fill="{W}"/>'
    crib_front = (f'<rect x="70" y="600" width="400" height="22" rx="8" fill="{WOOD}"/>'
                  f'<rect x="70" y="410" width="18" height="250" rx="6" fill="{WOOD}"/><rect x="452" y="410" width="18" height="250" rx="6" fill="{WOOD}"/>')
    baby = (f'<ellipse cx="250" cy="548" rx="78" ry="30" fill="{ORANGE}"/>'
            f'<circle cx="150" cy="540" r="34" fill="{SKIN}"/>' + face(150, 540, 34)
            + f'<path d="M118 528 A34 34 0 0 1 182 528 Q150 512 118 528Z" fill="{HAIR}"/>'
            f'<circle cx="230" cy="520" r="12" fill="{SKIN}"/>')
    legs = (f'<path d="M318 548 L372 500" stroke="{ORANGE}" stroke-width="30" stroke-linecap="round"/><circle cx="378" cy="494" r="15" fill="{SKIN}"/>'
            f'<path d="M318 556 L380 548" stroke="{ORANGE}" stroke-width="30" stroke-linecap="round"/><circle cx="388" cy="548" r="15" fill="{SKIN}"/>'
            f'<path d="M378 494 L330 328" stroke="{Y}" stroke-width="6"/>')
    mobile = (f'<path d="M452 420 L452 300 Q452 286 438 286 L200 286" stroke="{WOOD}" stroke-width="10" fill="none" stroke-linecap="round"/>'
              + "".join(f'<path d="M{x} 286 L{x} {y}" stroke="{W}" stroke-width="3"/>' for x, y in ((230, 340), (290, 330), (350, 345)))
              + f'<circle cx="230" cy="356" r="20" fill="{LEAF_L}"/><path d="M290 316 l9 18 20 3 -14 14 3 20 -18 -9 -18 9 3 -20 -14 -14 20 -3z" fill="{Y}"/>'
              f'<rect x="334" y="345" width="32" height="32" rx="8" fill="{SKY_D}"/>')
    return svg("0 0 540 960", g("room", base, win, crib_back, mattress), g("baby", baby), g("legs", legs), g("mobile", mobile), g("crib", crib_front))


S["A-PHONG-BE"] = nursery()

# ---------- phòng chụp não ----------
def scanner():
    base = room(GREY_L, GREY)
    lamp = f'<rect x="60" y="250" width="70" height="20" rx="10" fill="{SKY_D}"/><rect x="410" y="250" width="70" height="20" rx="10" fill="{SKY_D}"/>'
    machine = (f'<rect x="150" y="360" width="340" height="360" rx="60" fill="{W}"/>'
               f'<circle cx="320" cy="540" r="112" fill="{GREY_D}"/><circle cx="320" cy="540" r="96" fill="{GREY}"/>')
    bed = f'<rect x="40" y="590" width="330" height="34" rx="14" fill="{SAND_D}"/><rect x="70" y="624" width="24" height="96" fill="{GREY_D}"/>'
    baby = (f'<ellipse cx="230" cy="572" rx="76" ry="26" fill="{BLUE}"/><circle cx="330" cy="566" r="30" fill="{SKIN}"/>'
            f'<path d="M300 556 A30 30 0 0 1 360 556 Q330 540 300 556Z" fill="{HAIR}"/>'
            f'<rect x="312" y="530" width="36" height="16" rx="8" fill="{ORANGE}"/><circle cx="314" cy="566" r="12" fill="{ORANGE}"/>'
            f'<circle cx="338" cy="566" r="3" fill="{GREY_D}"/>'
            f'<rect x="120" y="562" width="40" height="22" rx="10" fill="{SKIN}"/>')
    screen = (f'<rect x="250" y="430" width="140" height="60" rx="8" fill="{NAVY}"/>')
    fish = f'<ellipse cx="315" cy="460" rx="26" ry="14" fill="{Y}"/><path d="M341 460 l16 -12 0 24z" fill="{Y}"/><circle cx="304" cy="456" r="3" fill="{NAVY}"/>'
    return svg("0 0 540 960", g("room", base, lamp, machine, bed), g("baby", baby), g("screen", screen), g("fish", fish))


S["A-PHONG-CHUP-NAO"] = scanner()

# ---------- phòng khách: mẹ và bé kể chuyện ----------
def living():
    base = room(SAND, WOOD)
    pic = (f'<rect x="300" y="250" width="160" height="130" rx="6" fill="{W}"/><rect x="312" y="262" width="136" height="106" fill="{SKY}"/>'
           f'<path d="M370 360 L378 300 L388 290 L400 296 L392 306 L386 360Z" fill="{Y}"/><circle cx="380" cy="320" r="4" fill="{WOOD}"/>'
           f'<circle cx="384" cy="340" r="5" fill="{WOOD}"/><rect x="340" y="336" width="60" height="24" rx="10" fill="{Y}"/>')
    sofa = (f'<rect x="40" y="470" width="460" height="90" rx="30" fill="{BLUE}"/><rect x="30" y="540" width="480" height="110" rx="30" fill="{BLUE_D}"/>')
    mom_b, mom_arm, mom_h = sitter(170, 360, 1.0, SKY_D, GREY_D, HAIR, long=True)
    kid_b, kid_arm, kid_h = sitter(360, 430, 0.72, ORANGE, LEAF, HAIR, arm_up=True)
    table = (f'<rect x="380" y="700" width="140" height="18" rx="6" fill="{WOOD_D}"/><rect x="396" y="718" width="14" height="80" fill="{WOOD_D}"/><rect x="490" y="718" width="14" height="80" fill="{WOOD_D}"/>'
             f'<rect x="410" y="664" width="80" height="36" rx="8" fill="{GREY_D}"/><circle cx="432" cy="682" r="9" fill="{GREY_L}"/><circle cx="470" cy="682" r="5" fill="{ORANGE}"/>')
    return svg("0 0 540 960", g("room", base, pic, sofa, table), g("people", mom_b, mom_arm, mom_h, kid_b, kid_h), g("wave", kid_arm))


S["A-PHONG-KHACH"] = living()

# ---------- góc chơi: bé và đồ chơi lạ ----------
def play():
    base = room(SKY, WOOD)
    shelf = (f'<rect x="40" y="300" width="200" height="14" rx="5" fill="{WOOD}"/>'
             f'<rect x="60" y="250" width="40" height="50" rx="8" fill="{ORANGE}"/><circle cx="140" cy="276" r="24" fill="{LEAF_L}"/><rect x="178" y="262" width="44" height="38" rx="6" fill="{Y}"/>')
    rug = f'<ellipse cx="270" cy="760" rx="250" ry="70" fill="{ORANGE}"/><ellipse cx="270" cy="760" rx="200" ry="50" fill="none" stroke="{SAND}" stroke-width="8"/>'
    kid_b, kid_arm, kid_h = sitter(150, 520, 0.8, LEAF, BLUE_D, HAIR)
    box = (f'<rect x="270" y="560" width="210" height="170" rx="18" fill="{SKY_D}"/><rect x="290" y="580" width="170" height="60" rx="10" fill="{BLUE_D}"/>'
           f'<path d="M440 560 L470 500" stroke="{GREY_D}" stroke-width="12" stroke-linecap="round"/><circle cx="472" cy="496" r="16" fill="{ORANGE}"/>'
           f'<rect x="300" y="660" width="70" height="50" rx="25" fill="{GREY_D}"/>')
    lights = "".join(f'<circle cx="{x}" cy="610" r="14" fill="{c}"/>' for x, c in ((315, Y), (355, LEAF_L), (395, W), (435, ORANGE)))
    return svg("0 0 540 960", g("room", base, shelf, rug, box), g("kid", kid_b, kid_arm, kid_h), g("lights", lights))


S["A-BE-CHOI"] = play()

# ---------- thư viện ----------
def library():
    wall = f'<rect x="0" y="0" width="540" height="960" fill="{WOOD_D}"/>'
    cols = [BLUE, ORANGE, LEAF, Y, SKY_D, GREY_L, SAND_D, BLUE_D]
    shelves, books, moving = [], [], []
    for row, y in enumerate((250, 400, 550)):
        shelves.append(f'<rect x="20" y="{y + 110}" width="500" height="16" rx="4" fill="{WOOD}"/>')
        x = 30
        k = row * 3
        while x < 500:
            w = 22 + (k * 7) % 16
            h = 80 + (k * 13) % 28
            el = f'<rect x="{x}" y="{y + 110 - h}" width="{w}" height="{h}" rx="3" fill="{cols[k % len(cols)]}"/>'
            (moving if k % 5 == 2 else books).append(el)
            x += w + 4
            k += 1
    lamp = f'<path d="M270 0 L270 120" stroke="{GREY_D}" stroke-width="4"/><path d="M220 160 Q270 100 320 160Z" fill="{Y}"/><ellipse cx="270" cy="200" rx="120" ry="40" fill="{Y}" fill-opacity="0.15"/>'
    desk = (f'<rect x="0" y="720" width="540" height="240" fill="{WOOD}"/><rect x="0" y="720" width="540" height="16" fill="{SAND_D}"/>'
            f'<path d="M150 770 L270 790 L390 770 L390 860 L270 880 L150 860Z" fill="{W}"/><path d="M270 790 L270 880" stroke="{GREY_L}" stroke-width="4"/>'
            + "".join(f'<path d="M{x1} {y} L{x2} {y + 4}" stroke="{GREY}" stroke-width="3"/>' for x1, x2, y in ((170, 255, 805), (170, 255, 825), (285, 370, 800), (285, 340, 820)))
            + f'<path d="M340 840 L420 760" stroke="{ORANGE}" stroke-width="10" stroke-linecap="round"/>')
    return svg("0 0 540 960", g("room", wall, *shelves, *books, lamp, desk), g("moving", *moving))


S["A-THU-VIEN"] = library()

# ---------- ảnh bìa ----------
def cover():
    base = room(SAND, WOOD, 700)
    frames = []
    for (x, y, sz, op) in ((80, 400, 90, 0.9), (380, 380, 100, 0.8), (300, 520, 70, 0.55), (420, 600, 60, 0.35), (60, 560, 64, 0.5)):
        frames.append(f'<g opacity="{op}"><rect x="{x}" y="{y}" width="{sz}" height="{sz * 0.8:.0f}" rx="6" fill="{W}"/>'
                      f'<rect x="{x + 8}" y="{y + 8}" width="{sz - 16}" height="{sz * 0.8 - 16:.0f}" fill="{SKY}"/></g>')
    kid_b, kid_arm, kid_h = sitter(200, 560, 0.75, ORANGE, BLUE_D, HAIR)
    bear = f'<circle cx="250" cy="690" r="34" fill="{WOOD}"/><circle cx="250" cy="650" r="24" fill="{WOOD}"/><circle cx="232" cy="632" r="9" fill="{WOOD}"/><circle cx="268" cy="632" r="9" fill="{WOOD}"/>'
    q = (f'<path d="M410 440 Q410 410 440 410 Q470 410 470 438 Q470 456 446 466 L446 486" stroke="{Y}" stroke-width="16" fill="none" stroke-linecap="round" stroke-linejoin="round"/>'
         f'<circle cx="446" cy="516" r="11" fill="{Y}"/>')
    band = (f'<rect x="0" y="118" width="540" height="210" fill="{NAVY}" fill-opacity="0.94"/>'
            f'<rect x="0" y="118" width="540" height="6" fill="{Y}"/><rect x="0" y="322" width="540" height="6" fill="{Y}"/>')
    tx = 243
    text = "".join(f'<text x="{tx}" y="{y}" font-family="{FONT}" font-size="{fs}" font-weight="800" text-anchor="middle" fill="{col}" '
                   f'stroke="{NAVY}" stroke-width="{sw}" paint-order="stroke" stroke-linejoin="round">{s}</text>'
                   for s, y, fs, col, sw in (("VÌ SAO BẠN", 182, 44, W, 8), ("KHÔNG NHỚ", 246, 60, Y, 10), ("LÚC LÀ EM BÉ?", 306, 46, W, 8)))
    return svg("0 0 540 960", g("picture", base, *frames, kid_b, kid_arm, kid_h, bear, q, band), g("title", text))


S["A-ANH-BIA"] = cover()

LAYERS = {"A-PHONG-BE": ["room", "baby", "legs", "mobile", "crib"], "A-PHONG-CHUP-NAO": ["room", "baby", "screen", "fish"],
          "A-PHONG-KHACH": ["room", "people", "wave"], "A-BE-CHOI": ["room", "kid", "lights"],
          "A-THU-VIEN": ["room", "moving"], "A-ANH-BIA": ["picture", "title"]}
MOTION = {"A-PHONG-BE": [{"layer": "legs", "recipe": "bob", "amp": 8, "ax": 4, "period_s": 0.8},
                         {"layer": "mobile", "recipe": "bob", "amp": 3, "ax": 8, "period_s": 0.8}],
          "A-PHONG-CHUP-NAO": [{"layer": "fish", "recipe": "bob", "amp": 2, "ax": 10, "period_s": 1.6},
                               {"layer": "baby", "recipe": "bob", "amp": 1.5, "ax": 0, "period_s": 2.4}],
          "A-PHONG-KHACH": [{"layer": "wave", "recipe": "bob", "amp": 6, "ax": 3, "period_s": 0.9}],
          "A-BE-CHOI": [{"layer": "lights", "recipe": "twinkle", "lo": 0.3, "hi": 1, "period_s": 0.8},
                        {"layer": "kid", "recipe": "bob", "amp": 2, "ax": 0, "period_s": 1.6}],
          "A-THU-VIEN": [{"layer": "moving", "recipe": "bob", "amp": 3, "ax": 14, "period_s": 1.6}]}
