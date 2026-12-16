"""Cảnh (kind=scene) cho 'Ăn dứa thì dứa cũng ăn bạn' — bản làm lại 16/12 tối.
Một mạch hình: lưỡi thật → kính lúp phóng vào lớp nhầy (lưới sợi đạm) → kéo enzim cắt → thạch → nhiệt làm kéo duỗi.
Chỉ màu scene_colors; khối bằng gradient giữa các màu đã duyệt và độ trong suốt. Mỗi gradient có id tiền tố theo asset (trang trình chiếu nhúng nhiều SVG cùng lúc)."""
import sys
sys.dont_write_bytecode = True
import re as _re
import math

SKY, SKY2, LAKE, SAND, SAND2, BROWN, BROWN_D, GRASS, GRASS2, ORG, BLUE = "#8AA6CF", "#5B7DB1", "#4A98D6", "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E", "#5AA84C", "#2F7A3A", "#FF7A2F", "#3FA7E0"
W, RED, RED_D, NAVY, GR1, GR2, GR3, NIGHT = "#FFFFFF", "#E0362B", "#A8231B", "#0A2A66", "#B4B4BC", "#8C8C94", "#5E5E66", "#145A9E"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + "\n".join(parts) + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    """Gradient dùng chung, tiền tố p."""
    return (f'<defs>'
            f'<linearGradient id="{p}pine" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="0.55" stop-color="{SAND2}"/><stop offset="1" stop-color="{ORG}"/></linearGradient>'
            f'<radialGradient id="{p}tong" cx="0.5" cy="0.35" r="0.7"><stop offset="0" stop-color="{W}"/><stop offset="1" stop-color="{RED}"/></radialGradient>'
            f'<linearGradient id="{p}wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SKY}"/><stop offset="1" stop-color="{SKY2}"/></linearGradient>'
            f'<linearGradient id="{p}wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN}"/><stop offset="1" stop-color="{BROWN_D}"/></linearGradient>'
            f'<radialGradient id="{p}cell" cx="0.4" cy="0.35" r="0.8"><stop offset="0" stop-color="{W}"/><stop offset="1" stop-color="{RED}"/></radialGradient>'
            f'<linearGradient id="{p}can" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stop-color="{GR2}"/><stop offset="0.35" stop-color="{W}"/><stop offset="1" stop-color="{GR2}"/></linearGradient>'
            f'<radialGradient id="{p}jel" cx="0.4" cy="0.3" r="0.8"><stop offset="0" stop-color="{W}"/><stop offset="0.25" stop-color="{RED}"/><stop offset="1" stop-color="{RED_D}"/></radialGradient>'
            f'</defs>')


def nen(p, floor=None):
    o = f'<rect width="540" height="960" fill="url(#{p}wall)"/>'
    if floor:
        o += f'<rect y="{floor}" width="540" height="{960 - floor}" fill="url(#{p}wood)"/><rect y="{floor}" width="540" height="10" fill="{BROWN_D}"/>'
    return o


def luoi(p, cx=270, cy=640, s=1.0, sore=0.0):
    """Chiếc lưỡi nhìn từ trên: thân hồng có khối, rãnh giữa, gai vị giác li ti, chấm rát (sore 0..1)."""
    body = (f'<path d="M-200 220 C-230 40 -170 -200 0 -210 C170 -200 230 40 200 220Z" fill="{RED}" fill-opacity="0.55"/>'
            f'<path d="M-200 220 C-230 40 -170 -200 0 -210 C170 -200 230 40 200 220Z" fill="url(#{p}tong)" fill-opacity="0.75"/>'
            f'<path d="M0 -170 C-10 -60 10 60 0 200" stroke="{RED_D}" stroke-width="8" fill="none" stroke-opacity="0.45"{RC}/>'
            f'<path d="M-120 -120 C-80 -170 -20 -180 20 -175" stroke="{W}" stroke-width="14" fill="none" stroke-opacity="0.45"{RC}/>')
    dots = "".join(f'<circle cx="{(i * 47) % 340 - 170}" cy="{(i * 83) % 360 - 170}" r="{4 + i % 3}" fill="{RED_D}" fill-opacity="0.25"/>' for i in range(46))
    so = ""
    if sore > 0:
        so = "".join(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{RED_D}" fill-opacity="{sore}"/>' for x, y, r in ((-60, -80, 22), (40, -40, 26), (-20, 20, 20), (70, 50, 18), (-90, 60, 16), (10, -120, 16)))
    return f'<g transform="translate({cx} {cy}) scale({s})">{body}{dots}</g>', f'<g transform="translate({cx} {cy}) scale({s})">{so}</g>'


def mieng(p, x, y, s=1.0, rot=0):
    """Miếng dứa tươi hình nêm: thịt vàng chuyển màu, thớ dọc, lõi nhạt, viền vỏ nâu có mắt, giọt nước."""
    o = (f'<path d="M-120 70 L120 70 L66 -90 L-66 -90Z" fill="url(#{p}pine)"/>'
         + "".join(f'<path d="M{a} 66 L{a * 0.55:.0f} -86" stroke="{ORG}" stroke-width="3" stroke-opacity="0.35"/>' for a in range(-100, 101, 20))
         + f'<path d="M-46 -90 L46 -90 L36 -64 L-36 -64Z" fill="{W}" fill-opacity="0.55"/>'
         f'<path d="M-124 70 L124 70 L116 96 L-116 96Z" fill="{BROWN}"/>'
         + "".join(f'<path d="M{a} 72 l10 12 l10 -12" stroke="{BROWN_D}" stroke-width="4" fill="none"/>' for a in range(-110, 110, 26))
         + f'<path d="M-90 40 L-60 -60" stroke="{W}" stroke-width="10" stroke-opacity="0.5"{RC}/>'
         + "".join(f'<path d="M{a} {b} c-7 12 -7 20 0 22 c7 -2 7 -10 0 -22z" fill="{W}" fill-opacity="0.8"/>' for a, b in ((-30, -40), (40, 0), (10, 30))))
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def lon(p, x, y, s=1.0):
    o = (f'<rect x="-80" y="-120" width="160" height="240" rx="16" fill="url(#{p}can)"/>'
         f'<rect x="-80" y="-60" width="160" height="110" fill="{SAND2}"/><circle cx="0" cy="-5" r="34" fill="{SAND}"/><circle cx="0" cy="-5" r="12" fill="{SAND2}"/>'
         f'<ellipse cx="0" cy="-120" rx="80" ry="18" fill="{GR1}"/><ellipse cx="0" cy="-120" rx="64" ry="12" fill="{GR2}"/>'
         + "".join(f'<path d="M-80 {yy} L80 {yy}" stroke="{GR2}" stroke-width="4"/>' for yy in (-90, 80, 100)))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def keo_enzim(x, y, s=1.0, rot=0, op=1.0):
    """Enzim: chiếc kéo tròn trịa màu cam (đạm cuộn thành hình kéo)."""
    return (f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" opacity="{op}">'
            f'<path d="M0 0 L46 -12 C52 -10 52 -4 46 -2Z" fill="{SAND}"/><path d="M0 0 L46 12 C52 10 52 4 46 2Z" fill="{SAND}"/>'
            f'<circle cx="-16" cy="-12" r="11" fill="none" stroke="{ORG}" stroke-width="7"/><circle cx="-16" cy="12" r="11" fill="none" stroke="{ORG}" stroke-width="7"/><circle cx="0" cy="0" r="4" fill="{BROWN}"/></g>')


def luoi_soi(x0, y0, w, h, cut=0.0, col=W, op=0.9, seed=1):
    """Lưới sợi đạm đan chéo; cut = tỉ lệ sợi bị cắt (vẽ thành hai đầu đứt)."""
    o = ""
    n = 9
    for i in range(n):
        for k, (ax, ay, bx, by) in enumerate(((x0 + i * w / (n - 1) - 60, y0, x0 + i * w / (n - 1) + 60, y0 + h), (x0 + i * w / (n - 1) + 60, y0, x0 + i * w / (n - 1) - 60, y0 + h))):
            broken = ((i * 7 + k * 3 + seed) % 10) / 10 < cut
            if broken:
                mx, my = (ax + bx) / 2, (ay + by) / 2
                o += f'<path d="M{ax:.0f} {ay:.0f} L{(ax + mx) / 2 + 6:.0f} {(ay + my) / 2:.0f}" stroke="{col}" stroke-width="6" stroke-opacity="{op}"{RC}/>'
                o += f'<path d="M{(mx + bx) / 2 - 6:.0f} {(my + by) / 2 + 10:.0f} L{bx:.0f} {by:.0f}" stroke="{col}" stroke-width="6" stroke-opacity="{op}"{RC}/>'
            else:
                o += f'<path d="M{ax:.0f} {ay:.0f} C{ax + 20:.0f} {(ay + by) / 2 - 10:.0f} {bx - 20:.0f} {(ay + by) / 2 + 10:.0f} {bx:.0f} {by:.0f}" stroke="{col}" stroke-width="6" stroke-opacity="{op}" fill="none"{RC}/>'
    return o


def kinh_lup(p, inner, cx=270, cy=440, r=210, handle=True):
    """Kính lúp: nội dung cắt trong hình tròn, viền dày, cán."""
    clip = f'<defs><clipPath id="{p}kl"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath></defs>'
    ring = f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="{GR3}" stroke-width="22"/><circle cx="{cx}" cy="{cy}" r="{r - 12}" fill="none" stroke="{W}" stroke-width="5" stroke-opacity="0.6"/>'
    hdl = f'<path d="M{cx + r * 0.7:.0f} {cy + r * 0.7:.0f} L{cx + r * 0.7 + 90:.0f} {cy + r * 0.7 + 110:.0f}" stroke="{BROWN_D}" stroke-width="40"{RC}/>' if handle else ""
    glare = f'<path d="M{cx - r * 0.6:.0f} {cy - r * 0.35:.0f} A{r * 0.75:.0f} {r * 0.75:.0f} 0 0 1 {cx - r * 0.2:.0f} {cy - r * 0.7:.0f}" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.5"{RC}/>'
    return clip, f'<g clip-path="url(#{p}kl)">{inner}</g>', hdl + ring + glare


def te_bao(p, x0, y0, w, red=0.0):
    o = f'<rect x="{x0 - 40}" y="{y0}" width="{w + 80}" height="400" fill="{RED}" fill-opacity="0.35"/>'
    for i in range(7):
        x = x0 + i * w / 6
        o += f'<rect x="{x - 34:.0f}" y="{y0 + 6}" width="66" height="96" rx="28" fill="url(#{p}cell)"/><circle cx="{x:.0f}" cy="{y0 + 50}" r="10" fill="{RED_D}" fill-opacity="0.5"/>'
    if red:
        o += f'<rect x="{x0 - 40}" y="{y0}" width="{w + 80}" height="110" fill="{RED}" fill-opacity="{red}"/>'
    return o


def bat(p, x, y, s=1.0, dong=True, pieces="fresh"):
    bowl = (f'<path d="M-130 0 L130 0 C120 110 -120 110 -130 0Z" fill="{W}"/><path d="M-130 0 L130 0 C126 40 100 70 60 90" stroke="{GR1}" stroke-width="10" fill="none"/>'
            f'<ellipse cx="0" cy="0" rx="130" ry="26" fill="{GR1}"/>')
    if dong:
        jel = (f'<path d="M-96 4 C-100 -80 -80 -130 0 -130 C80 -130 100 -80 96 4Z" fill="url(#{p}jel)" fill-opacity="0.9"/>'
               f'<path d="M-60 -100 C-40 -118 -10 -122 10 -120" stroke="{W}" stroke-width="10" fill="none" stroke-opacity="0.6"{RC}/>')
        top = ""
    else:
        jel = ""
        top = (f'<ellipse cx="0" cy="0" rx="118" ry="20" fill="{RED}" fill-opacity="0.85"/>'
               f'<path d="M-110 0 C-80 -12 -50 12 -20 0 C10 -12 40 12 70 0 C90 -8 100 4 110 0" stroke="{RED_D}" stroke-width="5" fill="none"/>')
    chunks = ""
    if pieces == "fresh":
        chunks = f'<g transform="translate(20 -8) scale(0.28)">{mieng(p, 0, 0)}</g>'
    elif pieces == "can":
        chunks = "".join(f'<g transform="translate({a} {b}) scale(0.4)"><circle r="40" fill="{SAND2}"/><circle r="14" fill="{SAND}"/></g>' for a, b in ((-40, -60), (30, -90), (40, -30)))
    return f'<g transform="translate({x} {y}) scale({s})">' + (jel + chunks + bowl if dong else bowl + top + chunks) + '</g>'


def lua(x, y, s=1.0):
    return "".join(f'<path d="M{x + dx * s:.0f} {y} C{x + (dx - 26) * s:.0f} {y - 40 * s:.0f} {x + (dx - 6) * s:.0f} {y - 70 * s:.0f} {x + dx * s:.0f} {y - 100 * s:.0f} C{x + (dx + 10) * s:.0f} {y - 70 * s:.0f} {x + (dx + 26) * s:.0f} {y - 40 * s:.0f} {x + dx * s:.0f} {y}Z" fill="{ORG}"/><path d="M{x + dx * s:.0f} {y} C{x + (dx - 12) * s:.0f} {y - 24 * s:.0f} {x + dx * s:.0f} {y - 46 * s:.0f} {x + dx * s:.0f} {y - 56 * s:.0f} C{x + (dx + 6) * s:.0f} {y - 40 * s:.0f} {x + (dx + 12) * s:.0f} {y - 24 * s:.0f} {x + dx * s:.0f} {y}Z" fill="{SAND}"/>' for dx in (-60, 0, 60))


def hoi(x, y, s=1.0):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{ORG}" stroke-width="22" fill="none"{RC}/>'
            f'<circle cx="0" cy="68" r="13" fill="{ORG}"/></g>')


def tich(x, y, s=1.0):
    return f'<path d="M{x - 50 * s} {y} L{x - 10 * s} {y + 40 * s} L{x + 60 * s} {y - 40 * s}" stroke="{GRASS}" stroke-width="{24 * s}" fill="none"{RC}/>'


# ---------------- Cảnh ----------------
def c_luoi_dua(p="ld", sore=0.9):
    t, so = luoi(p, 270, 620, 1.15, sore)
    return svg(defs(p), nen(p), g("tongue", t), g("sore", so), g("chunk", mieng(p, 280, 380, 1.25, -8)),
               g("enz", keo_enzim(200, 500, 1.1, 60), keo_enzim(330, 520, 1.1, 120), keo_enzim(270, 560, 1.0, 95)))


def c_so_sanh(p="ss"):
    t1, so1 = luoi(p, 140, 600, 0.55, 0.9)
    t2, _ = luoi(p, 400, 600, 0.55, 0)
    mid = f'<path d="M270 160 L270 760" stroke="{W}" stroke-width="8" stroke-dasharray="20 16" stroke-opacity="0.8"/>'
    return svg(defs(p), nen(p), g("left", t1, so1, mieng(p, 140, 330, 0.75)), g("right", t2, lon(p, 400, 330, 0.75)), g("mid", mid), g("sore", so1))


def c_hoi(p="ho"):
    return svg(defs(p), nen(p, 600), g("chunk", mieng(p, 140, 520, 0.95)), g("can", lon(p, 410, 480, 0.95)), g("q", hoi(275, 330, 1.3)))


def c_dia(p="di"):
    plate = f'<ellipse cx="270" cy="600" rx="230" ry="56" fill="{W}"/><ellipse cx="270" cy="596" rx="190" ry="40" fill="{GR1}" fill-opacity="0.4"/>'
    return svg(defs(p), nen(p, 610), g("plate", plate), g("pieces", mieng(p, 180, 520, 0.7, -10), mieng(p, 370, 525, 0.7, 12), mieng(p, 275, 440, 0.75)), g("tick", tich(420, 260, 1.2)))


def kl_scene(p, inner, bg_sore=0.0):
    t, so = luoi(p, 270, 820, 1.6, bg_sore)
    clip, body, frame = kinh_lup(p, inner)
    return clip, t, so, body, frame


def c_kl_ao(p="ka", weave=True):
    inner = f'<rect x="40" y="200" width="460" height="480" fill="{LAKE}" fill-opacity="0.35"/>' + te_bao(p, 90, 500, 360) + f'<rect x="40" y="380" width="460" height="120" fill="{BLUE}" fill-opacity="0.35"/>' + (luoi_soi(70, 385, 400, 110) if weave else "")
    clip, t, so, body, frame = kl_scene(p, inner)
    return svg(defs(p), clip, nen(p), g("tongue", t), g("lens", body, frame))


def c_kl_keo(p="kk", cut=0.0, red=0.0, enz=True):
    inner = (f'<rect x="40" y="200" width="460" height="480" fill="{LAKE}" fill-opacity="0.35"/>' + te_bao(p, 90, 500, 360, red)
             + f'<rect x="40" y="380" width="460" height="120" fill="{BLUE}" fill-opacity="{0.35 * (1 - cut * 0.7):.2f}"/>')
    net = luoi_soi(70, 385, 400, 110, cut)
    enzs = "".join(keo_enzim(x, y, 1.2, r) for x, y, r in ((150, 300, 70), (260, 270, 100), (370, 320, 120), (200, 360, 80), (330, 360, 110))) if enz else ""
    clip, t, so, body, frame = kl_scene(p, "", 0.6 if red else 0)
    clip2 = clip
    body = f'<g clip-path="url(#{p}kl)">{inner}<g id="net">{net}</g></g>'
    return svg(defs(p), clip2, nen(p), g("tongue", t), g("sore", so), g("lens", body, frame), g("enz", f'<g clip-path="url(#{p}kl)">{enzs}</g>'),
               g("chunk", mieng(p, 400, 150, 0.6, 15)))


def c_thach(p="th", dong=True, pieces="none", lens_cut=None):
    parts = [defs(p), nen(p, 640), g("bowl", bat(p, 270, 610, 1.35, dong, pieces))]
    if lens_cut is not None:
        inner = f'<rect x="200" y="160" width="320" height="320" fill="{RED}" fill-opacity="0.75"/>' + luoi_soi(240, 220, 240, 220, lens_cut, W, 0.95, 3) + "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{BLUE}" fill-opacity="0.8"/>' for x, y in ((280, 280), (350, 350), (420, 300), (310, 400), (430, 390)))
        if lens_cut > 0:
            inner += "".join(keo_enzim(x, y, 0.9, r) for x, y, r in ((300, 260, 60), (410, 360, 120), (350, 300, 90)))
        clip, body, frame = kinh_lup(p, inner, 360, 350, 140, handle=False)
        parts += [clip, g("lens", body, frame)]
    if pieces == "drop":
        parts.append(g("chunk", mieng(p, 150, 330, 0.55, -20)))
    if dong and pieces == "can":
        parts.append(g("tick", tich(120, 250, 1.0)))
    return svg(*parts)


def c_noi(p="no"):
    stove = f'<rect x="60" y="640" width="420" height="44" rx="10" fill="{GR3}"/>' + lua(270, 640, 0.9)
    pot = f'<path d="M100 420 L440 420 L420 630 L120 630Z" fill="url(#{p}can)"/><rect x="80" y="400" width="380" height="34" rx="12" fill="{GR3}"/><path d="M80 420 L40 400 M460 420 L500 400" stroke="{GR3}" stroke-width="18"{RC}/>'
    steam = "".join(f'<path d="M{x} 380 C{x - 24} 330 {x + 24} 290 {x} 240" stroke="{W}" stroke-width="14" fill="none" stroke-opacity="0.75"{RC}/>' for x in (180, 270, 360))
    return svg(defs(p), nen(p, 690), g("fire", stove), g("pot", pot, lon(p, 270, 560, 0.55)), g("steam", steam))


def c_kl_duoi(p="kd"):
    inner = (f'<rect x="40" y="200" width="460" height="480" fill="{LAKE}" fill-opacity="0.35"/>'
             + keo_enzim(170, 360, 2.0, 0)
             + f'<path d="M300 340 C330 300 360 380 390 330 C420 290 440 380 470 350" stroke="{ORG}" stroke-width="12" fill="none"{RC}/>'
             + f'<path d="M250 360 L290 360" stroke="{W}" stroke-width="10"{RC}/><path d="M280 345 L296 360 L280 375" stroke="{W}" stroke-width="10" fill="none"{RC}/>'
             + lua(270, 640, 1.0))
    clip, body, frame = kinh_lup(p, inner)
    return svg(defs(p), clip, nen(p, 760), g("lens", body, frame), g("heat", f'<g clip-path="url(#{p}kl)">{lua(270, 640, 1.0)}</g>'))


def c_chao(p="ch"):
    pan = f'<ellipse cx="270" cy="560" rx="230" ry="70" fill="{GR3}"/><ellipse cx="270" cy="548" rx="200" ry="56" fill="{GR2}"/><path d="M490 560 L560 600" stroke="{BROWN_D}" stroke-width="30"{RC}/>'
    sl = "".join(f'<g transform="translate({x} 540)"><ellipse rx="80" ry="34" fill="url(#{p}pine)"/><ellipse rx="80" ry="34" fill="none" stroke="{BROWN}" stroke-width="8"/><ellipse rx="22" ry="10" fill="{W}" fill-opacity="0.6"/>'
                 f'<path d="M-56 -12 L56 -12 M-56 10 L56 10" stroke="{BROWN_D}" stroke-width="9" stroke-opacity="0.8"{RC}/></g>' for x in (175, 365))
    steam = "".join(f'<path d="M{x} 470 C{x - 20} 430 {x + 20} 400 {x} 360" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.7"{RC}/>' for x in (160, 270, 380))
    return svg(defs(p), nen(p, 640), g("fire", lua(270, 690, 0.7)), g("pan", pan, sl), g("steam", steam))


def c_kl_lanh(p="kn"):
    inner = (f'<rect x="40" y="200" width="460" height="480" fill="{LAKE}" fill-opacity="0.35"/>' + te_bao(p, 90, 500, 360)
             + f'<rect x="40" y="380" width="460" height="120" fill="{BLUE}" fill-opacity="0.35"/>')
    clip, t, so, body, frame = kl_scene(p, inner)
    body = f'<g clip-path="url(#{p}kl)">{inner}<g id="net">{luoi_soi(70, 385, 400, 110, 0.0)}</g><g id="new">{luoi_soi(70, 385, 400, 110, 0.0, W, 0.5, 7)}</g></g>'
    return svg(defs(p), clip, nen(p), g("tongue", t), g("lens", body, frame))


def c_chuoi(p="cu"):
    o = f'<rect width="540" height="960" fill="{NIGHT}"/>'
    banana = (f'<path d="M120 470 C170 660 420 680 470 470 C440 560 330 600 250 575 C180 550 140 510 120 470Z" fill="{SAND2}"/>'
              f'<path d="M140 490 C200 600 380 620 450 500" stroke="{SAND}" stroke-width="16" fill="none"{RC}/><path d="M120 470 L96 430" stroke="{BROWN}" stroke-width="16"{RC}/>')
    gas = "".join(f'<path d="M{x} 420 C{x - 22} 380 {x + 22} 350 {x} 310" stroke="{W}" stroke-width="10" fill="none" stroke-opacity="0.5"{RC}/>' for x in (220, 300, 380))
    return svg(o, g("banana", banana), g("gas", gas))


def thit(p, x, y, s=1.0):
    """Miếng thịt bò: khối đỏ sẫm có khối, vân mỡ trắng, thớ chéo."""
    o = (f'<path d="M-170 40 C-180 -60 -90 -110 10 -100 C120 -92 190 -40 180 30 C170 90 60 110 -40 100 C-120 92 -164 80 -170 40Z" fill="{RED_D}"/>'
         f'<path d="M-170 40 C-180 -60 -90 -110 10 -100 C120 -92 190 -40 180 30 C170 90 60 110 -40 100 C-120 92 -164 80 -170 40Z" fill="{RED}" fill-opacity="0.45"/>'
         + "".join(f'<path d="M{a} -80 C{a + 30} -30 {a - 20} 20 {a + 10} 90" stroke="{W}" stroke-width="7" fill="none" stroke-opacity="0.55"{RC}/>' for a in (-110, -40, 40, 110))
         + "".join(f'<path d="M{a} -60 L{a + 60} 60" stroke="{RED_D}" stroke-width="4" stroke-opacity="0.6"/>' for a in range(-150, 150, 30))
         + f'<path d="M-120 -60 C-80 -90 -20 -96 30 -92" stroke="{W}" stroke-width="12" fill="none" stroke-opacity="0.4"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def bo_soi(cut=0.0):
    """Bó sợi đạm cơ thịt nằm ngang trong kính lúp; cut = tỉ lệ bị cắt."""
    o = f'<rect x="100" y="210" width="440" height="360" fill="{RED_D}" fill-opacity="0.85"/>'
    for i in range(8):
        y = 235 + i * 42
        broken = ((i * 5 + 2) % 10) / 10 < cut
        if broken:
            o += f'<rect x="110" y="{y}" width="150" height="30" rx="15" fill="{RED}"/><rect x="350" y="{y + 6}" width="180" height="30" rx="15" fill="{RED}"/>'
        else:
            o += f'<rect x="110" y="{y}" width="420" height="30" rx="15" fill="{RED}"/><path d="M130 {y + 9} L510 {y + 9}" stroke="{W}" stroke-width="4" stroke-opacity="0.4"{RC}/>'
    return o


def c_thit(p="tb", cut=None):
    board = f'<rect x="40" y="600" width="460" height="90" rx="20" fill="url(#{p}wood)"/>'
    parts = [defs(p), nen(p, 660), g("board", board), g("meat", thit(p, 260, 560, 1.15))]
    inner = bo_soi(cut or 0.0)
    if cut:
        inner += "".join(keo_enzim(x, y, 1.3, r) for x, y, r in ((230, 300, 80), (390, 380, 110), (300, 460, 95)))
        parts.append(g("drops", "".join(f'<path d="M{x} {y} c-9 16 -9 26 0 30 c9 -4 9 -14 0 -30z" fill="{SAND2}"/>' for x, y in ((150, 420), (210, 380), (120, 360)))))
        parts.append(g("chunk", mieng(p, 140, 280, 0.5, -15)))
    clip, body, frame = kinh_lup(p, inner, 330, 380, 150, handle=False)
    parts += [clip, g("lens", body, frame)]
    return svg(*parts)


def c_hop_vo_hai(p="hv"):
    t, _ = luoi(p, 160, 640, 0.6, 0)
    return svg(defs(p), nen(p), g("tongue", t), g("can", lon(p, 390, 560, 0.85)), g("tick", tich(270, 260, 1.3)))


S = {"A-LUOI-DUA": c_luoi_dua(), "A-SO-SANH": c_so_sanh(), "A-HOI": c_hoi(), "A-DIA-DUA": c_dia(),
     "A-KL-AO": c_kl_ao(), "A-KL-KEO": c_kl_keo("kk", 0.0), "A-KL-THUNG": c_kl_keo("kt", 0.6, 0.35),
     "A-THIT": c_thit("tb"), "A-THIT-UOP": c_thit("tu", 0.7),
     "A-NOI": c_noi(), "A-KL-DUOI": c_kl_duoi(), "A-HOP-VO-HAI": c_hop_vo_hai(),
     "A-CHAO": c_chao(), "A-KL-LANH": c_kl_lanh(), "A-CHUOI": c_chuoi()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-LUOI-DUA": [_P("sore", 0.2, 1.0), _B("enz", 30, 20, 0.7), _B("chunk", 10, 0, 1.2)],
    "A-SO-SANH": [_P("sore", 0.2, 0.9), _B("left", 8, 0, 1.2), _B("right", 8, 0, 1.4)],
    "A-HOI": [_B("q", 24, 0, 0.9), _B("chunk", 10, 0, 1.2), _B("can", 8, 0, 1.4)],
    "A-DIA-DUA": [_B("pieces", 10, 0, 1.1), _P("tick", 0.4, 0.8)],
    "A-KL-AO": [_B("lens", 8, 0, 1.4), _T("lens", 0.85, 1.0)],
    "A-KL-KEO": [_B("enz", 40, 30, 0.6), _B("chunk", 10, 0, 1.2), _B("lens", 6, 0, 1.4)],
    "A-KL-THUNG": [_B("enz", 30, 40, 0.6), _P("sore", 0.3, 0.8), _B("lens", 6, 0, 1.4)],
    "A-THIT": [_B("meat", 6, 0, 1.2), _B("lens", 8, 0, 1.3)],
    "A-THIT-UOP": [_B("drops", 40, 0, 0.8), _B("chunk", 10, 0, 1.2), _B("lens", 8, 0, 1.0)],
    "A-NOI": [_B("steam", 30, 0, 0.8), _T("fire", 0.5, 0.4), _B("pot", 6, 0, 1.2)],
    "A-KL-DUOI": [_B("heat", 16, 0, 0.5), _T("heat", 0.5, 0.4), _B("lens", 6, 0, 1.4)],
    "A-HOP-VO-HAI": [_B("can", 8, 0, 1.2), _P("tick", 0.4, 0.8), _B("tongue", 6, 0, 1.4)],
    "A-CHAO": [_B("steam", 30, 0, 0.8), _T("fire", 0.5, 0.4), _B("pan", 6, 0, 1.2)],
    "A-KL-LANH": [_P("new", 0.0, 1.2), _B("lens", 6, 0, 1.4)],
    "A-CHUOI": [_B("gas", 30, 0, 0.9), _P("gas", 0.2, 0.9), _B("banana", 8, 0, 1.3)],
}
