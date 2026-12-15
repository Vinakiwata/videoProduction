import sys
sys.dont_write_bytecode = True
W = "#FFFFFF"; DEEP = "#0A2A66"; RED = "#E0362B"; RED_D = "#A8231B"; SKIN = "#E3BC78"; IVORY = "#F2D49B"; SKY = "#8AA6CF"; GR1 = "#B4B4BC"; BROWN = "#8A5A2B"


def cu_hanh(x, y, s=1.0):
    """Củ hành tím: bầu tròn, cổ thon có cuống khô, rễ râu dưới đáy, vân dọc sáng, bóng nhẹ. Gốc ở đáy."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="0" cy="6" rx="120" ry="16" fill="{DEEP}" fill-opacity="0.22"/>'
    o += f'<path d="M0 -300 C-20 -240 -150 -220 -150 -110 C-150 -30 -80 0 0 0 C80 0 150 -30 150 -110 C150 -220 20 -240 0 -300Z" fill="{RED_D}"/>'
    o += f'<path d="M0 -290 C-40 -230 -100 -180 -100 -100 C-100 -40 -60 -6 0 -2" stroke="{RED}" stroke-width="12" fill="none"/>'
    o += f'<path d="M0 -290 C40 -230 100 -180 100 -100 C100 -40 60 -6 0 -2" stroke="{RED}" stroke-width="12" fill="none"/>'
    o += f'<path d="M0 -290 L0 -4" stroke="{RED}" stroke-width="10"/>'
    o += f'<path d="M-90 -170 C-110 -140 -116 -110 -110 -80" stroke="{W}" stroke-width="12" fill="none" stroke-linecap="round" stroke-opacity="0.5"/>'
    o += f'<path d="M0 -298 C-4 -330 8 -350 26 -364" stroke="{SKIN}" stroke-width="14" fill="none" stroke-linecap="round"/>'
    o += "".join(f'<path d="M{dx} -2 l{dx // 5} 20" stroke="{SKIN}" stroke-width="6" stroke-linecap="round"/>' for dx in (-40, -20, 0, 20, 40))
    return o + "</g>"


def nua_hanh(x, y, s=1.0):
    """Nửa củ hành cắt ngang: các vòng lớp đồng tâm trắng hồng, viền tím. Gốc ở tâm."""
    o = f'<g transform="translate({x} {y}) scale({s})">'
    o += f'<ellipse cx="0" cy="0" rx="160" ry="140" fill="{RED_D}"/>'
    for k, r in enumerate((150, 120, 92, 66, 42, 20)):
        o += f'<ellipse cx="0" cy="0" rx="{r}" ry="{r * 0.87}" fill="{W if k % 2 == 0 else IVORY}"/>'
        o += f'<ellipse cx="0" cy="0" rx="{r}" ry="{r * 0.87}" fill="none" stroke="{RED}" stroke-width="4" stroke-opacity="0.6"/>'
    return o + "</g>"


def suong(x, y, s=1.0, n=12, col=SKY):
    """Màn sương giọt li ti bắn lên hình nón."""
    import math
    o = f'<g transform="translate({x} {y}) scale({s})">'
    for k in range(n):
        a = math.radians(-90 + (k - n / 2) * 9 + (k % 3) * 3)
        for d in (50 + (k % 2) * 30, 120 + (k % 3) * 20, 200 + (k % 2) * 25):
            o += f'<circle cx="{d * math.cos(a):.0f}" cy="{d * math.sin(a):.0f}" r="{9 - d // 40}" fill="{col}"/>'
    return o + "</g>"
