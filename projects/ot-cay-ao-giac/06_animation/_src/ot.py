import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"; RED = "#E0362B"; RED_D = "#A8231B"; ORG = "#FF7A2F"; GRN = "#3E9B4F"; GRN_D = "#2F7A3A"; Y = "#FFC907"


def ot(x, y, s=1.0, col=RED, dark=RED_D, rot=-15):
    """Quả ớt sừng: thân dài thuôn, cong dần, chóp nhọn cong vểnh; vai tròn dưới đài xanh; cuống xanh cong.
    Mặt phải tối hơn, vệt bóng trắng dọc thân, hai nếp nhăn nhẹ ở vai. Gốc ở đài."""
    o = f'<g transform="translate({x} {y}) rotate({rot}) scale({s})">'
    body = "M-40 10 C-62 40 -60 120 -40 200 C-20 280 20 340 80 370 C96 378 104 372 96 362 C60 330 44 270 40 200 C36 130 44 60 40 10 C20 -2 -20 -2 -40 10Z"
    o += f'<path d="{body}" fill="{col}"/>'
    o += f'<path d="M40 10 C44 60 36 130 40 200 C44 270 60 330 96 362 C104 372 96 378 80 370 C64 350 34 300 22 220 C12 150 24 70 40 10Z" fill="{dark}" fill-opacity="0.55"/>'
    o += f'<path d="M-30 50 C-40 110 -36 180 -14 250" stroke="{W}" stroke-width="10" fill="none" stroke-linecap="round" stroke-opacity="0.55"/>'
    o += f'<path d="M-20 22 C-24 40 -22 60 -18 70 M10 24 C8 44 10 60 14 70" stroke="{dark}" stroke-width="4" fill="none" stroke-linecap="round" stroke-opacity="0.6"/>'
    o += f'<path d="M-48 16 C-46 -6 -20 -12 0 -8 C20 -12 46 -6 48 16 C34 6 22 22 12 10 C2 24 -10 24 -14 10 C-24 22 -36 8 -48 16Z" fill="{GRN}"/>'
    o += f'<path d="M0 -6 C-2 -36 8 -60 32 -76" stroke="{GRN_D}" stroke-width="13" fill="none" stroke-linecap="round"/>'
    return o + "</g>"


def lua(x, y, s=1.0):
    """Ngọn lửa ảo (viền nét đứt) — lửa không có thật."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<path d="M0 0 C-60 -40 -50 -110 -10 -170 C-6 -120 20 -110 30 -140 C60 -90 70 -30 0 0Z" fill="{ORG}" fill-opacity="0.85"/>'
    o += f'<path d="M0 -10 C-26 -30 -22 -70 -4 -100 C0 -70 14 -66 18 -84 C34 -56 30 -24 0 -10Z" fill="{Y}"/>'
    return o + "</g>"
