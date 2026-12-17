"""Cảnh (kind=scene) cho 'Ăn rau mùi thấy vị xà phòng không phải kén ăn'. Khung 540×960, chỉ màu scene_colors; khối bằng gradient.
Rau mùi vẽ như cây thật: cuống mảnh xanh nhạt, lá kép chia ba thuỳ tròn có mép khía răng tròn, gân sáng; bó rau buộc dây.
Cách dẫn hình tập này: thụ thể mùi vẽ như ổ khoá, phân tử anđehit vẽ như chiếc chìa khoá (chuỗi hạt xám, đầu đỏ là nguyên tử ô xi)."""
import math
import re as _re
import sys

sys.dont_write_bytecode = True

W = "#FFFFFF"
SAND, SAND2, BROWN, BROWN_D = "#F2D49B", "#E3BC78", "#8A5A2B", "#6B4A2E"
ORG, RED, RED_D, NAVY = "#FF7A2F", "#E0362B", "#A8231B", "#0A2A66"
G1, G2, G3, G4 = "#7CC36A", "#5AA84C", "#3E9B4F", "#2F7A3A"
BLUE, SEA, SEA2 = "#3FA7E0", "#1F7FC4", "#145A9E"
GR1, GR2, GR3 = "#B4B4BC", "#8C8C94", "#5E5E66"
SL2 = "#8AA6CF"
V = "0 0 540 960"
RC = ' stroke-linecap="round" stroke-linejoin="round"'


def svg(*parts):
    body = "\n".join(parts)
    used = set(_re.findall(r'url\(#([^)]+)\)', body))
    body = _re.sub(r'<(linear|radial)Gradient id="([^"]+)".*?</\1Gradient>', lambda m: m.group(0) if m.group(2) in used else "", body)
    return f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{V}">\n' + body + "\n</svg>\n"


def g(id_, *parts):
    return f'<g id="{id_}">' + "".join(parts) + "</g>"


def defs(p):
    return (f'<defs><linearGradient id="{p}wall" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></linearGradient>'
            f'<linearGradient id="{p}wood" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{BROWN}"/><stop offset="1" stop-color="{BROWN_D}"/></linearGradient>'
            f'<radialGradient id="{p}leaf" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="{G1}"/><stop offset="0.6" stop-color="{G2}"/><stop offset="1" stop-color="{G3}"/></radialGradient>'
            f'<linearGradient id="{p}dark" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{SEA2}"/><stop offset="1" stop-color="{NAVY}"/></linearGradient>'
            f'<radialGradient id="{p}skin" cx="0.4" cy="0.35" r="0.75"><stop offset="0" stop-color="{SAND}"/><stop offset="1" stop-color="{SAND2}"/></radialGradient>'
            f'<radialGradient id="{p}soap" cx="0.35" cy="0.3" r="0.8"><stop offset="0" stop-color="{W}"/><stop offset="1" stop-color="{SL2}"/></radialGradient>'
            '</defs>')


def bep(p, table=700):
    """Bếp: tường vàng nhạt có gạch men, cửa sổ sáng, mặt bàn gỗ."""
    o = f'<rect width="540" height="960" fill="url(#{p}wall)"/>'
    o += "".join(f'<path d="M0 {y} L540 {y}" stroke="{SAND2}" stroke-width="3"/>' for y in range(80, table, 70))
    o += "".join(f'<path d="M{x + (35 if (k % 2) else 0)} {80 + k * 70} L{x + (35 if (k % 2) else 0)} {150 + k * 70}" stroke="{SAND2}" stroke-width="3"/>' for k in range((table - 80) // 70) for x in range(0, 540, 70))
    o += f'<rect x="350" y="290" width="150" height="170" rx="10" fill="{BLUE}"/><path d="M425 290 L425 460 M350 375 L500 375" stroke="{W}" stroke-width="10"/><rect x="350" y="290" width="150" height="170" rx="10" fill="none" stroke="{W}" stroke-width="12"/>'
    o += f'<rect x="0" y="{table}" width="540" height="{960 - table}" fill="url(#{p}wood)"/><path d="M0 {table} L540 {table}" stroke="{BROWN_D}" stroke-width="8"/>'
    o += "".join(f'<path d="M{x} {table + 40 + (x % 3) * 30} q60 -10 120 0" stroke="{BROWN_D}" stroke-opacity="0.5" stroke-width="4" fill="none"/>' for x in (20, 200, 380))
    return o


def toi(p):
    """Nền tối cho cảnh bên trong mũi và sơ đồ."""
    return f'<rect width="540" height="960" fill="url(#{p}dark)"/>' + "".join(f'<circle cx="{(k * 97) % 520 + 10}" cy="{(k * 173) % 900 + 30}" r="3" fill="{SL2}" fill-opacity="0.4"/>' for k in range(14))


def la(p, x, y, s=1.0, rot=0):
    """Một lá rau mùi thật: ba thuỳ tròn xẻ sâu tới gốc, mép mỗi thuỳ khía răng tròn nông (như mép vỏ sò), gân sáng, cuống mảnh."""
    o = ""
    for ang, sc in ((-90, 1.0), (-160, 0.8), (-20, 0.8)):
        a = math.radians(ang)
        cx_, cy_ = 36 * sc * math.cos(a), 36 * sc * math.sin(a)
        r = 30 * sc
        n = 6
        start = ang + 180 - 140
        pts = [(cx_ + r * math.cos(math.radians(start + k * 280 / n)), cy_ + r * math.sin(math.radians(start + k * 280 / n))) for k in range(n + 1)]
        d = f"M0 0 L{pts[0][0]:.1f} {pts[0][1]:.1f} "
        for k in range(n):
            mid = math.radians(start + (k + 0.5) * 280 / n)
            qx, qy = cx_ + r * 1.32 * math.cos(mid), cy_ + r * 1.32 * math.sin(mid)
            d += f"Q{qx:.1f} {qy:.1f} {pts[k + 1][0]:.1f} {pts[k + 1][1]:.1f} "
        d += "Z"
        o += f'<path d="{d}" fill="url(#{p}leaf)" stroke="{G3}" stroke-width="2"{RC}/>'
        o += f'<path d="M0 0 L{cx_ * 1.45:.1f} {cy_ * 1.45:.1f}" stroke="{G1}" stroke-width="3"{RC}/>'
        for side in (-35, 35):
            bb = math.radians(ang + side)
            o += f'<path d="M{cx_ * 0.7:.1f} {cy_ * 0.7:.1f} L{cx_ * 0.7 + 20 * sc * math.cos(bb):.1f} {cy_ * 0.7 + 20 * sc * math.sin(bb):.1f}" stroke="{G1}" stroke-width="2"{RC}/>'
    o += f'<path d="M0 0 L0 40" stroke="{G2}" stroke-width="5"{RC}/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">{o}</g>'


def bo_rau(p, x, y, s=1.0):
    """Bó rau mùi: nhiều cuống mảnh toả lên, đầu mỗi cuống là cụm lá, gốc có rễ trắng, buộc dây cam."""
    o = ""
    tips = [(-110, -230), (-60, -280), (0, -300), (60, -275), (115, -225), (-150, -160), (150, -165), (-30, -200), (35, -205)]
    for k, (tx, ty) in enumerate(tips):
        o += f'<path d="M0 0 C{tx * 0.2:.0f} {ty * 0.5:.0f} {tx * 0.7:.0f} {ty * 0.75:.0f} {tx} {ty}" stroke="{G1}" stroke-width="5" fill="none"{RC}/>'
    for k, (tx, ty) in enumerate(tips):
        o += la(p, tx, ty, 0.95 - (k % 3) * 0.1, (k * 37) % 60 - 30)
        o += la(p, tx * 0.75 + 10, ty * 0.75, 0.6, (k * 53) % 80 - 40)
    o += f'<path d="M-10 0 L-14 70 M0 0 L0 80 M10 0 L16 68" stroke="{G2}" stroke-width="6"{RC}/>'
    o += "".join(f'<path d="M{dx} 75 l{dx // 2} 26" stroke="{SAND}" stroke-width="3"{RC}/>' for dx in (-14, -4, 6, 14))
    o += f'<path d="M-20 20 C-10 30 10 30 20 20" stroke="{ORG}" stroke-width="8" fill="none"{RC}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def bot(x, y, r, op=0.85, p="x"):
    return f'<circle cx="{x}" cy="{y}" r="{r}" fill="url(#{p}soap)" fill-opacity="{op}"/><circle cx="{x - r * 0.35:.0f}" cy="{y - r * 0.35:.0f}" r="{r * 0.22:.1f}" fill="{W}"/>'


def phan_tu(x, y, s=1.0, rot=0, broken=0.0):
    """Phân tử anđehit như chiếc chìa khoá: chuỗi hạt cac bon xám nối nhau, đầu cuối là nguyên tử ô xi đỏ."""
    o = ""
    pts = [(k * 20, (k % 2) * 12) for k in range(8)]
    for (a, b), (c, d) in zip(pts, pts[1:]):
        if broken and (a // 20) % 3 == 2:
            continue
        o += f'<path d="M{a} {b} L{c} {d}" stroke="{GR2}" stroke-width="6"{RC}/>'
    o += "".join(f'<circle cx="{a}" cy="{b}" r="8" fill="{GR1}"/>' for a, b in pts)
    o += f'<path d="M140 12 L158 -6" stroke="{GR2}" stroke-width="6"{RC}/><circle cx="162" cy="-10" r="11" fill="{RED}"/>'
    return f'<g transform="translate({x} {y}) rotate({rot}) scale({s})" opacity="{1 - 0.6 * broken:.2f}">{o}</g>'


def khoa(x, y, s=1.0, col=GR1, notch=0, lit=False):
    """Ổ khoá thụ thể: thân bo tròn, quai trên, lỗ khoá hình dạng khác nhau (notch 0..3)."""
    hole = ["M-8 -6 L8 -6 L4 18 L-4 18Z", "M0 -12 L10 4 L0 18 L-10 4Z", "M-10 -8 L10 -8 L10 4 L-10 4Z", "M-6 -12 C10 -12 10 10 -6 10Z"][notch % 4]
    glow = f'<circle cx="0" cy="0" r="62" fill="{G1}" fill-opacity="0.35"/>' if lit else ""
    return (f'<g transform="translate({x} {y}) scale({s})">{glow}<path d="M-26 -20 L-26 -46 C-26 -80 26 -80 26 -46 L26 -20" stroke="{GR2}" stroke-width="12" fill="none"/>'
            f'<rect x="-40" y="-24" width="80" height="70" rx="16" fill="{col}"/><path d="{hole}" transform="translate(0 6)" fill="{NAVY}"/></g>')


def mui(p, x, y, s=1.0, cols=(G2, ORG, BLUE, SAND2), flip=False):
    """Mặt nghiêng có cái mũi (nét mềm), trong khoang mũi một hàng ổ khoá nhỏ nhiều màu."""
    o = (f'<path d="M-40 -150 C40 -150 60 -110 70 -70 C80 -40 120 -10 110 10 C104 22 80 20 70 30 C60 50 40 120 -40 140 Z" fill="url(#{p}skin)"/>'
         f'<path d="M70 -70 C80 -40 120 -10 110 10 C104 22 80 20 70 30" stroke="{BROWN}" stroke-width="6" fill="none"{RC}/>'
         f'<ellipse cx="88" cy="18" rx="10" ry="6" fill="{BROWN_D}"/>'
         f'<path d="M0 -60 C30 -70 60 -50 70 -20 C60 0 20 0 0 -10Z" fill="{NAVY}" fill-opacity="0.85"/>')
    o += "".join(khoa(10 + k * 18, -36 + (k % 2) * 6, 0.22, c, k) for k, c in enumerate(cols))
    sx = -s if flip else s
    return f'<g transform="translate({x} {y}) scale({sx} {s})">{o}</g>'


def hoi(x, y, s=1.0, col=ORG):
    return (f'<g transform="translate({x} {y}) scale({s})"><path d="M-36 -40 C-36 -90 36 -90 36 -40 C36 -8 0 -4 0 30" stroke="{col}" stroke-width="22" fill="none"{RC}/><circle cx="0" cy="68" r="13" fill="{col}"/></g>')


def xa_phong(p, x, y, s=1.0):
    """Bánh xà phòng trắng xanh nhạt bo tròn, mặt trên bóng, vài bọt."""
    o = (f'<rect x="-80" y="-34" width="160" height="68" rx="26" fill="{SL2}"/><rect x="-74" y="-40" width="148" height="60" rx="24" fill="url(#{p}soap)"/>'
         f'<path d="M-50 -26 C-20 -34 20 -34 50 -26" stroke="{W}" stroke-width="7" fill="none"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def mat(p, x, y, s=1.0, vui=True):
    """Mặt người hoạt hình tròn (không phải người thật): tóc nâu, mắt chấm, miệng cười hoặc nhăn."""
    mouth = "M-24 24 C-10 40 10 40 24 24" if vui else "M-24 36 C-10 22 10 22 24 36"
    brow = "" if vui else f'<path d="M-34 -22 L-14 -14 M34 -22 L14 -14" stroke="{BROWN_D}" stroke-width="6"{RC}/>'
    o = (f'<circle cx="0" cy="0" r="62" fill="url(#{p}skin)"/><path d="M-62 -6 C-62 -70 62 -70 62 -6 C40 -40 -40 -40 -62 -6Z" fill="{BROWN_D}"/>'
         f'<circle cx="-22" cy="-4" r="7" fill="{NAVY}"/><circle cx="22" cy="-4" r="7" fill="{NAVY}"/>{brow}'
         f'<path d="{mouth}" stroke="{RED_D}" stroke-width="7" fill="none"{RC}/>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def bat_pho(p, x, y, s=1.0):
    """Bát phở: bát trắng viền xanh, nước dùng vàng nâu, sợi bánh trắng, lá rau mùi rắc trên."""
    o = (f'<path d="M-120 0 C-120 90 120 90 120 0Z" fill="{W}"/><path d="M-118 10 C-110 40 110 40 118 10" stroke="{BLUE}" stroke-width="8" fill="none"/>'
         f'<ellipse cx="0" cy="0" rx="120" ry="26" fill="{SAND2}"/>'
         + "".join(f'<path d="M{-90 + k * 30} -4 q15 10 30 0" stroke="{W}" stroke-width="5" fill="none"{RC}/>' for k in range(6))
         + "".join(la(p, -70 + k * 45, -8 + (k % 2) * 6, 0.32, k * 40) for k in range(4)))
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def tao_bot(n=6, seed=0, p="x"):
    return "".join(bot((k * 83 + seed * 41) % 300 + 120, 470 - (k * 61) % 300, 10 + (k * 7) % 14, 0.8, p) for k in range(n))


# ---------------- cảnh ----------------
def c_mo(p="mo"):
    return svg(defs(p), bep(p), g("bunch", bo_rau(p, 230, 690, 1.0)), g("bubbles", tao_bot(8, 1, p)), g("q", hoi(410, 470, 0.9)))


def c_xaphong(p="xp"):
    mol = phan_tu(90, 420, 0.8, -10) + phan_tu(300, 380, 0.8, 8)
    return svg(defs(p), bep(p), g("leaf", la(p, 140, 620, 2.0, -10)), g("soap", xa_phong(p, 380, 650, 1.0)), g("mol", mol))


def c_hainguoi(p="hn"):
    return svg(defs(p), bep(p), g("bowl", bat_pho(p, 270, 690, 1.0)), g("sad", mat(p, 130, 470, 0.95, False)), g("happy", mat(p, 400, 470, 0.95, True)))


def c_haimui(p="hm"):
    return svg(defs(p), toi(p), g("noseA", mui(p, 160, 420, 1.15, (G2, ORG, BLUE, SAND2))), g("noseB", mui(p, 170, 700, 1.15, (RED, GR1, G1, ORG))))


def c_dau(p="dn"):
    """Mặt cắt đầu nghiêng quay sang phải: trán, mũi, môi, cằm; bên trong khoang miệng có lá rau, khoang mũi tối;
    chấm mùi đi từ miệng ra sau họng rồi ngược lên khoang mũi."""
    head = (f'<path d="M120 180 C250 150 360 200 380 300 C385 340 392 360 420 420 C430 440 420 450 400 452 '
            f'C404 470 402 480 392 486 C400 500 398 512 388 516 C392 540 384 560 360 566 C350 600 330 620 290 626 '
            f'L270 760 L110 760 C110 660 70 560 70 430 C70 300 80 200 120 180Z" fill="url(#{p}skin)" stroke="{BROWN}" stroke-width="6"/>'
            f'<path d="M380 300 C385 340 392 360 420 420 C430 440 420 450 400 452" stroke="{BROWN}" stroke-width="6" fill="none"{RC}/>')
    cavity = (f'<path d="M370 400 C320 380 260 380 220 400 C200 420 200 460 210 500 L230 500 C226 470 228 440 240 424 C280 410 330 414 372 430Z" fill="{NAVY}" fill-opacity="0.8"/>'
              f'<path d="M386 500 C340 492 290 494 250 506 C236 520 236 540 250 548 C290 540 340 538 380 532Z" fill="{RED_D}" fill-opacity="0.75"/>')
    leaf = la(p, 330, 520, 0.42, 80)
    dots = "".join(f'<circle cx="{x}" cy="{y}" r="9" fill="{W}"/>' for x, y in ((300, 520), (262, 520), (236, 500), (222, 470), (232, 438), (270, 410), (320, 404)))
    return svg(defs(p), toi(p), g("head", head, cavity), g("leaf", leaf), g("flow", dots))


def c_niemmac(p="nm"):
    locks = "".join(khoa(80 + (k % 4) * 125, 560 + (k // 4) * 150, 0.9, (G2, ORG, BLUE, SAND2, GR1, RED, G1, SL2)[k], k) for k in range(8))
    mols = phan_tu(60, 330, 0.9, 10) + phan_tu(300, 260, 0.9, -12) + phan_tu(200, 400, 0.7, 30)
    return svg(defs(p), toi(p), g("locks", locks), g("mols", mols))


def c_khoavua(p="kv"):
    return svg(defs(p), toi(p), g("lock", khoa(270, 600, 2.4, G2, 0, lit=True)), g("key", phan_tu(70, 420, 1.3, 20)), g("small", khoa(90, 800, 0.8, ORG, 1) + khoa(450, 800, 0.8, BLUE, 2)))


def adn(x, y, s=1.0, odd=4):
    o = ""
    for k in range(12):
        yy = k * 40
        dx = 70 * math.sin(k * 0.6)
        col = ORG if k == odd else GR1
        o += f'<path d="M{-dx:.0f} {yy} L{dx:.0f} {yy}" stroke="{col}" stroke-width="{14 if k == odd else 8}"{RC}/>'
    o += '<path d="' + "M" + " L".join(f"{-70 * math.sin(k * 0.3):.0f} {k * 20}" for k in range(23)) + f'" stroke="{BLUE}" stroke-width="10" fill="none"{RC}/>'
    o += '<path d="' + "M" + " L".join(f"{70 * math.sin(k * 0.3):.0f} {k * 20}" for k in range(23)) + f'" stroke="{G2}" stroke-width="10" fill="none"{RC}/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_adn(p="ad"):
    return svg(defs(p), toi(p), g("dna", adn(160, 300, 1.0, 5)), g("lock", khoa(380, 520, 1.2, G2, 0)), g("soap", xa_phong(p, 380, 760, 0.8)))


def thanh(x, y, h, col, w=70):
    return f'<rect x="{x}" y="{y - h}" width="{w}" height="{h}" rx="14" fill="{col}"/>'


def c_thanhmui(p="tm"):
    """Trái: người thích — thanh xà phòng bị thanh thơm xanh phủ lên cao hơn. Phải: người ghét — chỉ còn thanh xà phòng."""
    a = thanh(70, 720, 200, SL2) + thanh(150, 720, 330, G2)
    b = thanh(330, 720, 200, SL2) + thanh(410, 720, 40, G2)
    faces = mat(p, 150, 300, 0.7, True) + mat(p, 410, 300, 0.7, False)
    return svg(defs(p), toi(p), f'<path d="M40 722 L500 722" stroke="{W}" stroke-width="6"/>', g("bars", a, b), g("faces", faces), g("soapdots", tao_bot(4, 3, p)))


def c_lahoi(p="lh"):
    return svg(defs(p), bep(p), g("leaf", la(p, 230, 600, 3.2, -8)), g("q", hoi(420, 420, 0.9)))


def c_dia(p="dk"):
    """Đĩa thí nghiệm: vi khuẩn hình que đỏ khắp đĩa, giọt tinh dầu xanh nhỏ xuống, vùng sạch tròn lan ra ở giữa."""
    dish = f'<circle cx="270" cy="600" r="210" fill="{SAND}"/><circle cx="270" cy="600" r="210" fill="none" stroke="{GR1}" stroke-width="14"/>'
    bac = ""
    for k in range(46):
        a = k * 2.4
        r = 60 + (k * 37) % 140
        x, y = 270 + r * math.cos(a), 600 + r * math.sin(a)
        bac += f'<rect x="{x - 12:.0f}" y="{y - 5:.0f}" width="24" height="10" rx="5" transform="rotate({(k * 47) % 180} {x:.0f} {y:.0f})" fill="{RED}"/>'
    clear = f'<circle cx="270" cy="600" r="80" fill="{SAND}"/><circle cx="270" cy="600" r="80" fill="none" stroke="{G1}" stroke-width="6" stroke-dasharray="10 10"/>'
    drop = f'<path d="M270 330 C250 370 250 390 270 400 C290 390 290 370 270 330Z" fill="{G2}"/><rect x="250" y="240" width="40" height="80" rx="12" fill="{GR1}"/>'
    return svg(defs(p), toi(p), dish, g("bacteria", bac), g("clear", clear), g("drop", drop))


def lo(x, y, s, col, leaf=False, p="x"):
    o = f'<rect x="-34" y="-80" width="68" height="110" rx="16" fill="{W}" fill-opacity="0.85"/><rect x="-30" y="-40" width="60" height="66" rx="12" fill="{col}"/><rect x="-20" y="-104" width="40" height="28" rx="6" fill="{GR2}"/>'
    if leaf:
        o += la(p, 0, -12, 0.45, 0)
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_can(p="cn"):
    """Cân đĩa: bên trái lọ chất từ rau mùi hạ thấp (nặng gấp đôi), bên phải lọ kháng sinh nâng lên."""
    beam = f'<path d="M270 360 L270 720" stroke="{GR2}" stroke-width="16"/><path d="M200 740 L340 740" stroke="{GR3}" stroke-width="20"{RC}/><path d="M90 400 L450 340" stroke="{GR3}" stroke-width="14"{RC}/>'
    pans = (f'<path d="M90 400 L60 520 M90 400 L120 520" stroke="{GR1}" stroke-width="4"/><path d="M30 520 L150 520 C140 550 40 550 30 520Z" fill="{GR1}"/>'
            f'<path d="M450 340 L420 460 M450 340 L480 460" stroke="{GR1}" stroke-width="4"/><path d="M390 460 L510 460 C500 490 400 490 390 460Z" fill="{GR1}"/>')
    left = lo(65, 500, 0.6, G2, True, p) + lo(115, 500, 0.6, G2, True, p)
    right = lo(450, 440, 0.6, BLUE)
    return svg(defs(p), toi(p), g("scale", beam, pans), g("left", left), g("right", right))


def rep(p, x, y, s=1.0):
    """Con rệp: thân dẹt bầu dục nâu đỏ có vằn ngang, đầu nhỏ, hai râu, sáu chân đốt."""
    o = "".join(f'<path d="M{sx * 30} {yy} L{sx * 64} {yy - 14} L{sx * 80} {yy + 16}" stroke="{BROWN_D}" stroke-width="6" fill="none"{RC}/>' for sx in (-1, 1) for yy in (-10, 14, 38))
    o += f'<ellipse cx="0" cy="16" rx="44" ry="56" fill="{BROWN}"/>' + "".join(f'<path d="M-38 {y} C-10 {y + 6} 10 {y + 6} 38 {y}" stroke="{BROWN_D}" stroke-width="4" fill="none"/>' for y in (6, 24, 42))
    o += f'<ellipse cx="0" cy="-44" rx="18" ry="14" fill="{BROWN_D}"/><path d="M-8 -54 C-20 -80 -36 -84 -46 -78 M8 -54 C20 -80 36 -84 46 -78" stroke="{BROWN_D}" stroke-width="4" fill="none"{RC}/>'
    o += f'<ellipse cx="-14" cy="0" rx="10" ry="20" fill="{SAND2}" fill-opacity="0.35"/>'
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_rep(p="rp"):
    mol = phan_tu(150, 380, 0.7, -20) + phan_tu(270, 430, 0.6, 15)
    return svg(defs(p), bep(p), g("leaf", la(p, 150, 640, 1.9, -15)), g("bug", rep(p, 390, 620, 1.0)), g("mol", mol))


def nguoi(x, y, s, col):
    return f'<g transform="translate({x} {y}) scale({s})"><circle cx="0" cy="-70" r="26" fill="{col}"/><path d="M-36 40 L-36 -10 C-36 -40 36 -40 36 -10 L36 40Z" fill="{col}"/></g>'


def c_namnguoi(p="nn"):
    ppl = "".join(nguoi(70 + k * 100, 600, 1.0, GR1) for k in (0, 1, 3, 4))
    odd = nguoi(270, 600, 1.0, ORG) + la(p, 320, 560, 0.5, 20) + f'<path d="M240 470 L300 500 M300 470 L240 500" stroke="{RED_D}" stroke-width="8"{RC}/>'
    return svg(defs(p), bep(p, 720), g("people", ppl), g("odd", odd))


def c_gen(p="gn"):
    bars = thanh(110, 600, 70, ORG, 90) + thanh(330, 600, 300, G2, 90)
    return svg(defs(p), bep(p), g("bars", bars), g("dna", adn(155, 620, 0.18, 5)), g("bowl", bat_pho(p, 375, 690, 0.8)))


def coi(p, x, y, s=1.0):
    """Cối đá xám và chày gỗ, trong cối là lá rau mùi dập."""
    o = (f'<path d="M-110 -40 L110 -40 C110 60 60 100 0 100 C-60 100 -110 60 -110 -40Z" fill="{GR2}"/><ellipse cx="0" cy="-40" rx="110" ry="26" fill="{GR3}"/>'
         + "".join(la(p, -60 + k * 40, -46, 0.4, k * 70) for k in range(4))
         + f'<g id="pestle_in"><rect x="20" y="-210" width="36" height="180" rx="18" fill="{BROWN}" transform="rotate(20 38 -40)"/></g>')
    return f'<g transform="translate({x} {y}) scale({s})">{o}</g>'


def c_gia(p="gi"):
    board = f'<rect x="270" y="700" width="240" height="60" rx="12" fill="{SAND2}"/>' + "".join(f'<circle cx="{300 + k * 26}" cy="{715 + (k % 3) * 10}" r="7" fill="{G2}"/>' for k in range(8))
    knife = f'<path d="M300 690 L470 620 L480 640 L320 705Z" fill="{GR1}"/><rect x="470" y="600" width="60" height="22" rx="8" fill="{BROWN_D}" transform="rotate(-22 470 610)"/>'
    return svg(defs(p), bep(p, 760), g("mortar", coi(p, 150, 640, 1.0)), board, g("knife", knife))


def c_phangiai(p="pg"):
    whole = phan_tu(80, 380, 1.0, 0)
    bits = "".join(f'<circle cx="{120 + k * 34}" cy="{560 + (k % 3) * 24}" r="7" fill="{GR1}" fill-opacity="0.6"/>' for k in range(9))
    bar = thanh(140, 820, 160, SL2) + thanh(320, 820, 60, SL2)
    arrow = f'<path d="M230 800 L300 800 M285 786 L302 800 L285 814" stroke="{W}" stroke-width="8" fill="none"{RC}/>'
    return svg(defs(p), toi(p), g("mol", whole), g("bits", bits), g("bars", bar, arrow), g("leafbits", "".join(la(p, 380 + k * 30, 400 + k * 30, 0.35, k * 60) for k in range(3))))


def c_ngat(p="ng"):
    return svg(defs(p), bep(p), g("bunch", bo_rau(p, 270, 700, 0.85)))


def c_teaser(p="ts"):
    """Bàn chải có kem đánh răng trắng xanh cạnh cốc nước cam, dấu hỏi trắng."""
    brush = (f'<rect x="60" y="600" width="260" height="30" rx="15" fill="{BLUE}" transform="rotate(-12 60 600)"/>'
             f'<rect x="270" y="520" width="90" height="40" rx="8" fill="{W}" transform="rotate(-12 270 540)"/>'
             f'<path d="M270 520 C300 490 330 510 360 490" stroke="{SL2}" stroke-width="22" fill="none" transform="rotate(-12 270 540)"{RC}/>')
    glass = f'<path d="M370 520 L470 520 L456 690 C455 700 385 700 384 690Z" fill="{W}" fill-opacity="0.6"/><path d="M374 560 L466 560 L456 690 C455 700 385 700 384 690Z" fill="{ORG}"/><circle cx="440" cy="520" r="26" fill="{ORG}"/><circle cx="440" cy="520" r="18" fill="{SAND}"/>'
    return svg(defs(p), bep(p), g("brush", brush), g("glass", glass), g("q", hoi(130, 380, 0.9, ORG)))


S = {"A-MO": c_mo(), "A-XA-PHONG": c_xaphong(), "A-HAI-NGUOI": c_hainguoi(), "A-HAI-MUI": c_haimui(), "A-DAU": c_dau(),
     "A-NIEM-MAC": c_niemmac(), "A-KHOA-VUA": c_khoavua(), "A-ADN": c_adn(), "A-THANH-MUI": c_thanhmui(), "A-LA-HOI": c_lahoi(),
     "A-DIA": c_dia(), "A-CAN": c_can(), "A-REP": c_rep(), "A-NAM-NGUOI": c_namnguoi(), "A-GEN": c_gen(), "A-GIA": c_gia(),
     "A-PHAN-GIAI": c_phangiai(), "A-NGAT": c_ngat(), "A-TEASER": c_teaser()}
LAYERS = {k: _re.findall(r'<g id="([^"]+)"', v) for k, v in S.items()}
_B = lambda l, a, ax, p: {"layer": l, "recipe": "bob", "amp": a, "ax": ax, "period_s": p}
_T = lambda l, lo, p: {"layer": l, "recipe": "twinkle", "lo": lo, "hi": 1, "period_s": p}
_P = lambda l, lo, p: {"layer": l, "recipe": "pulse_opacity", "lo": lo, "hi": 1.0, "period_s": p}
MOTION = {
    "A-MO": [_B("bubbles", 30, 6, 1.0), _B("bunch", 5, 4, 1.6), _B("q", 18, 0, 0.9)],
    "A-XA-PHONG": [_B("mol", 20, 10, 1.0), _B("leaf", 6, 0, 1.6), _B("soap", 4, 0, 1.4)],
    "A-HAI-NGUOI": [_B("sad", 8, 6, 0.6), _B("happy", 10, 0, 0.8), _B("bowl", 3, 0, 1.6)],
    "A-HAI-MUI": [_B("noseA", 6, 0, 1.2), _B("noseB", 6, 0, 1.4)],
    "A-DAU": [_B("flow", 14, 10, 0.7), _B("leaf", 4, 0, 1.2)],
    "A-NIEM-MAC": [_B("mols", 24, 16, 1.0), _P("locks", 0.6, 1.2)],
    "A-KHOA-VUA": [_B("key", 20, 24, 0.9), _P("lock", 0.6, 0.8), _B("small", 4, 0, 1.4)],
    "A-ADN": [_B("dna", 8, 0, 1.4), _P("lock", 0.5, 0.8), _B("soap", 6, 0, 1.2)],
    "A-THANH-MUI": [_P("bars", 0.6, 0.9), _B("faces", 6, 0, 1.2), _B("soapdots", 20, 0, 1.0)],
    "A-LA-HOI": [_B("q", 20, 0, 0.9), _B("leaf", 6, 4, 1.6)],
    "A-DIA": [_B("drop", 18, 0, 0.8), _P("clear", 0.4, 0.9), _T("bacteria", 0.5, 0.7)],
    "A-CAN": [_B("left", 10, 0, 1.0), _B("right", 10, 0, 1.0), _B("scale", 3, 0, 1.0)],
    "A-REP": [_B("bug", 6, 14, 0.8), _B("mol", 18, 8, 1.0), _B("leaf", 4, 0, 1.6)],
    "A-NAM-NGUOI": [_B("odd", 12, 0, 0.7), _B("people", 3, 0, 1.6)],
    "A-GEN": [_P("bars", 0.5, 0.9), _B("bowl", 4, 0, 1.4), _B("dna", 4, 0, 1.2)],
    "A-GIA": [_B("mortar", 6, 0, 0.5), _B("knife", 18, 8, 0.45)],
    "A-PHAN-GIAI": [_B("bits", 20, 16, 0.8), _P("mol", 0.3, 0.9), _P("bars", 0.6, 1.0), _B("leafbits", 10, 6, 1.0)],
    "A-NGAT": [_B("bunch", 6, 10, 1.6)],
    "A-TEASER": [_B("q", 20, 0, 0.9), _B("glass", 6, 0, 1.2), _B("brush", 8, 6, 1.0)],
}
