import sys
sys.dont_write_bytecode = True
import random
W = "#FFFFFF"; DEEP = "#0A2A66"
BROWN = "#8A5A2B"; BROWN_D = "#6B4A2E"; BUFF = "#F2D49B"; BUFF_D = "#E3BC78"
GREY = "#8C8C94"; GREY_D = "#5E5E66"; PALE = "#B4B4BC"; BILL = "#FF7A2F"


def _mottle(r, n, x0, x1, y0, y1):
    return "".join(f'<path d="M{r.uniform(x0, x1):.0f} {r.uniform(y0, y1):.0f} q6 -5 12 0" stroke="{BROWN_D}" stroke-width="3" fill="none" stroke-linecap="round" stroke-opacity="0.8"/>' for _ in range(n))


def godwit_stand(x, y, s=1.0, seed=3):
    """Chim choắt mỏ thẳng đuôi vằn (Limosa lapponica) đứng nghiêng quay phải; gốc toạ độ ở chân.
    Thân thon dài nằm ngang, cổ vừa, đầu nhỏ; mỏ rất dài hơi cong lên, gốc cam, chóp sẫm;
    lưng nâu xám có vảy viền nhạt; bụng trắng ngà; đuôi trắng có vằn nâu; chân dài xám đen."""
    r = random.Random(seed)
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="10" cy="4" rx="70" ry="9" fill="{DEEP}" fill-opacity="0.25"/>'
    o += f'<path d="M-4 0 L0 -96 M24 0 L18 -96" stroke="{GREY_D}" stroke-width="5" stroke-linecap="round"/>'
    o += f'<path d="M-14 0 L6 0 M12 0 L34 0" stroke="{GREY_D}" stroke-width="4" stroke-linecap="round"/>'
    o += f'<path d="M-100 -128 C-80 -160 20 -168 70 -150 C92 -140 92 -110 60 -100 C10 -86 -70 -96 -100 -128Z" fill="{BUFF}"/>'
    o += f'<path d="M-104 -130 C-80 -162 20 -170 66 -150 C40 -134 -10 -122 -50 -120 C-80 -120 -96 -124 -104 -130Z" fill="{BROWN}"/>'
    o += f'<path d="M-100 -136 L-146 -144 L-142 -122 L-96 -120Z" fill="{W}"/>'
    o += "".join(f'<path d="M{-112 - 11 * k} -140 l2 18" stroke="{BROWN}" stroke-width="4"/>' for k in range(3))
    for k in range(14):
        cx, cy = -84 + (k % 7) * 20 + (k // 7) * 10, -150 + (k // 7) * 14
        o += f'<path d="M{cx} {cy} q8 8 16 0" stroke="{BUFF}" stroke-width="2.5" fill="none" stroke-opacity="0.85"/>'
    o += f'<path d="M50 -150 C62 -170 72 -186 88 -194 C104 -200 116 -190 114 -178 C110 -166 92 -156 76 -140Z" fill="{BUFF_D}"/>'
    o += f'<circle cx="98" cy="-186" r="18" fill="{BUFF_D}"/>'
    o += f'<path d="M86 -194 q14 -6 28 0" stroke="{W}" stroke-width="3.5" fill="none" stroke-linecap="round" stroke-opacity="0.85"/>'
    o += f'<path d="M84 -186 L102 -186" stroke="{BROWN}" stroke-width="2.5" stroke-linecap="round" stroke-opacity="0.6"/>'
    o += f'<circle cx="104" cy="-188" r="4" fill="{DEEP}"/><circle cx="105.3" cy="-189.3" r="1.3" fill="{W}"/>'
    o += f'<path d="M112 -186 C150 -188 190 -196 226 -210 C196 -192 156 -180 112 -177Z" fill="{BILL}"/>'
    o += f'<path d="M180 -194 C196 -198 212 -203 226 -210 C210 -198 194 -192 182 -188Z" fill="{DEEP}"/>'
    return o + "</g>"


def godwit_fly(x, y, s=1.0, wing=0):
    """Chim bay nghiêng quay phải, cánh dài nhọn quặt ra sau; wing 0 giương lên, 1 hạ xuống (lớp vỗ cánh)."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    up = wing == 0
    far = "M10 -8 C0 -60 -30 -110 -80 -150 C-50 -100 -30 -50 -14 -2Z" if up else "M10 8 C0 50 -26 90 -70 118 C-46 80 -30 40 -14 6Z"
    near = "M24 -6 C20 -70 -6 -130 -60 -176 C-30 -116 -10 -56 -6 4Z" if up else "M24 6 C20 60 0 110 -44 146 C-20 96 -8 50 -6 6Z"
    o += f'<path d="{far}" fill="{BROWN_D}"/>'
    o += f'<path d="M-86 0 L-126 -10 L-122 12 L-84 10Z" fill="{W}"/>' + "".join(f'<path d="M{-96 - 9 * k} -6 l2 14" stroke="{BROWN}" stroke-width="3.5"/>' for k in range(3))
    o += f'<path d="M-90 2 C-60 -22 30 -24 70 -10 C86 -2 84 16 60 22 C10 32 -60 26 -90 2Z" fill="{BUFF}"/>'
    o += f'<path d="M-86 -2 C-50 -20 30 -22 64 -10 C30 -2 -30 2 -86 -2Z" fill="{BROWN}"/>'
    o += f'<path d="M-76 14 L-130 24" stroke="{GREY_D}" stroke-width="4" stroke-linecap="round"/>'
    o += f'<circle cx="86" cy="-6" r="16" fill="{BUFF_D}"/><circle cx="93" cy="-9" r="3.5" fill="{DEEP}"/>'
    o += f'<path d="M100 -6 C138 -8 174 -14 204 -26 C178 -10 140 0 100 4Z" fill="{BILL}"/><path d="M166 -12 C180 -16 192 -20 204 -26 C190 -14 178 -9 168 -6Z" fill="{DEEP}"/>'
    o += f'<path d="{near}" fill="{BROWN}"/>'
    o += "".join(f'<path d="M{8 - 12 * k} {(-40 - 24 * k) if up else (40 + 22 * k)} l14 {4 if up else -4}" stroke="{BUFF}" stroke-width="2.5" stroke-opacity="0.8"/>' for k in range(4))
    return o + "</g>"
