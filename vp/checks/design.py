"""Kiểm tra tự động cho storyboard (02_design/storyboard.yaml)."""
from collections import defaultdict
from pathlib import Path

from vp.checks import CheckResult, register
from vp.checks.files import load_yaml
from vp.checks.script import segments as script_segments

EPS = 1e-3


def _fmt(bad, head):
    return CheckResult("fail", head + "\n" + "\n".join(f"- {b}" for b in bad[:30])
                       + (f"\n… và {len(bad) - 30} mục khác" if len(bad) > 30 else ""))


def _mmss(t):
    m, s = divmod(t, 60)
    return f"{int(m):02d}:{s:04.1f}"


class Ctx:
    """Nạp storyboard + kịch bản, tính thời lượng và mốc tuyệt đối của từng khung."""

    def __init__(self, project: Path, params: dict):
        self.sb = load_yaml(project, params["path"])
        self.script = load_yaml(project, params.get("script", "01_script/script.yaml"))
        self.seg = {}
        self.seg_start = {}
        t = 0.0
        for _, s in script_segments(self.script):
            self.seg[s["id"]] = s
            self.seg_start[s["id"]] = t
            t += float(s.get("est_duration_s") or 0)
        self.total = t

    def shot_dur(self, shot):
        seg = self.seg.get(shot["segment"])
        if not seg:
            return 0.0
        a, b = shot["span"]
        return float(seg.get("est_duration_s") or 0) * (b - a)

    def shot_start(self, shot):
        seg = self.seg.get(shot["segment"])
        if not seg:
            return 0.0
        return self.seg_start[shot["segment"]] + float(seg.get("est_duration_s") or 0) * shot["span"][0]

    def texts(self):
        for sh in self.sb.get("shots") or []:
            for e in sh.get("elements") or []:
                if "text" in e:
                    yield sh, e


@register("storyboard_coverage")
def coverage(project: Path, params: dict) -> CheckResult:
    c = Ctx(project, params)
    by = defaultdict(list)
    bad = []
    for sh in c.sb.get("shots") or []:
        if sh["segment"] not in c.seg:
            bad.append(f"{sh['id']}: trỏ tới đoạn {sh['segment']} không có trong kịch bản")
            continue
        a, b = sh["span"]
        if not a < b:
            bad.append(f"{sh['id']}: span {sh['span']} không hợp lệ (đầu phải nhỏ hơn cuối)")
        by[sh["segment"]].append(sh)
    for sid in c.seg:
        shots = sorted(by.get(sid, []), key=lambda s: s["span"][0])
        if not shots:
            bad.append(f"{sid}: chưa có khung hình nào")
            continue
        if shots[0]["span"][0] > EPS:
            bad.append(f"{sid}: hở từ 0 tới {shots[0]['span'][0]} (khung đầu {shots[0]['id']})")
        if shots[-1]["span"][1] < 1 - EPS:
            bad.append(f"{sid}: hở từ {shots[-1]['span'][1]} tới 1 (khung cuối {shots[-1]['id']})")
        for p, n in zip(shots, shots[1:]):
            d = n["span"][0] - p["span"][1]
            if d > EPS:
                bad.append(f"{sid}: hở giữa {p['id']} và {n['id']} ({p['span'][1]} → {n['span'][0]})")
            elif d < -EPS:
                bad.append(f"{sid}: chồng giữa {p['id']} và {n['id']} ({p['span'][1]} > {n['span'][0]})")
    if bad:
        return _fmt(bad, "Độ phủ storyboard so với kịch bản bị lỗi:")
    n = len(c.sb.get("shots") or [])
    return CheckResult("pass", f"{len(c.seg)} đoạn kịch bản đều được phủ kín bởi {n} khung hình.")


@register("storyboard_refs")
def refs(project: Path, params: dict) -> CheckResult:
    sb = load_yaml(project, params["path"])
    bad = []
    assets = [a["id"] for a in sb.get("assets") or []]
    dup_a = {a for a in assets if assets.count(a) > 1}
    bad += [f"asset {a}: trùng mã" for a in sorted(dup_a)]
    aset, used = set(assets), set()
    seen = set()
    for sh in sb.get("shots") or []:
        if sh["id"] in seen:
            bad.append(f"{sh['id']}: trùng mã khung")
        seen.add(sh["id"])
        if not sh["id"].startswith(sh["segment"] + "-"):
            bad.append(f"{sh['id']}: mã khung không khớp đoạn {sh['segment']}")
        eids = [e["id"] for e in sh.get("elements") or []]
        bad += [f"{sh['id']}: trùng mã phần tử {e}" for e in sorted({x for x in eids if eids.count(x) > 1})]
        for e in sh.get("elements") or []:
            if "asset" in e:
                used.add(e["asset"])
                if e["asset"] not in aset:
                    bad.append(f"{sh['id']}/{e['id']}: asset {e['asset']} không có trong thư viện")
        if sh.get("focal") not in eids:
            bad.append(f"{sh['id']}: focal {sh.get('focal')} không phải phần tử của khung")
        for fx in sh.get("sfx") or []:
            if fx["target"] not in eids:
                bad.append(f"{sh['id']}: sfx '{fx['name']}' gắn với {fx['target']} không có trong khung")
    if bad:
        return _fmt(bad, "Tham chiếu trong storyboard bị hỏng:")
    unused = sorted(aset - used)
    note = f" Asset chưa dùng: {', '.join(unused)}." if unused else ""
    return CheckResult("pass", f"{len(seen)} khung, {len(aset)} asset, mọi tham chiếu hợp lệ.{note}")


@register("storyboard_palette")
def palette(project: Path, params: dict) -> CheckResult:
    """Chữ, nền, icon, nút: chỉ màu nhận diện. Asset kind=scene: thêm bảng màu tự nhiên (brand.scene_colors)."""
    sb = load_yaml(project, params["path"])
    brief = load_yaml(project, params.get("brief", "00_brief/brief.yaml"))
    brand = {c.upper() for c in brief["brand"]["colors"]}
    scene_brand = {c.upper() for c in brief["brand"].get("scene_colors") or []}
    pal = {c.upper() for c in sb.get("palette") or []}
    spal = {c.upper() for c in sb.get("scene_palette") or []}
    spec_brand = {c.upper() for c in brief["brand"].get("spectrum_colors") or []}
    spec = {c.upper() for c in sb.get("spectrum_palette") or []}
    bad = [f"palette có {c} không thuộc brand.colors của brief" for c in sorted(pal - brand)]
    bad += [f"scene_palette có {c} không thuộc brand.scene_colors của brief" for c in sorted(spal - scene_brand)]
    bad += [f"spectrum_palette có {c} không thuộc brand.spectrum_colors của brief" for c in sorted(spec - spec_brand)]
    for a in sb.get("assets") or []:
        if a.get("kind") == "mascot":
            continue                      # linh vật là ảnh của bộ nhận diện, màu đã chốt ở brand.mascot
        ok = pal | spal if a.get("kind") == "scene" else pal
        where = "bảng màu cảnh" if a.get("kind") == "scene" else "màu nhận diện (chỉ asset kind=scene mới được dùng màu cảnh)"
        if a.get("spectrum"):            # minh hoạ ánh sáng: thêm 7 màu quang phổ (chủ dự án duyệt 29/11/2026)
            ok = ok | spec
            where += " / màu quang phổ"
        bad += [f"asset {a['id']}: màu {c} ngoài {where}" for c in a.get("colors") or [] if c.upper() not in ok]
    tp = sb.get("text_plate")
    if tp and tp["color"].upper() not in pal:
        bad.append(f"text_plate: màu {tp['color']}")
    for sh in sb.get("shots") or []:
        if sh["background"].upper() not in pal:
            bad.append(f"{sh['id']}: nền {sh['background']}")
        for e in sh.get("elements") or []:
            if e.get("color") and e["color"].upper() not in pal:
                bad.append(f"{sh['id']}/{e['id']}: màu chữ {e['color']}")
    if bad:
        return _fmt(bad, f"Màu ngoài bảng màu nhận diện {sorted(pal)} / bảng màu cảnh {sorted(spal)}:")
    extra = f", cảnh dùng thêm {len(spal)} màu tự nhiên" if spal else ""
    if spec:
        extra += f", minh hoạ ánh sáng dùng thêm {len(spec)} màu quang phổ"
    return CheckResult("pass", f"Mọi màu thuộc bảng màu nhận diện ({len(pal)} màu{extra}).")


def _overflow(e, canvas) -> str | None:
    """Đo chữ bằng font thật (DejaVu Sans, hơi rộng hơn font tiêu đề thông dụng) ở kích thước khung thật."""
    from PIL import ImageFont
    try:
        font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
                                  if e["style"] == "title" else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
                                  e["font_px"])
    except OSError:
        return None
    # cùng công thức với bộ dựng Tool 07 (vp/web/player.css .tx): dãn dòng 1,28, tấm nền đệm 0,12 em trên/dưới, 0,42 em hai bên
    bw = canvas["width"] * e["box"]["w"] / 100 - 0.84 * e["font_px"]
    bh = canvas["height"] * e["box"]["h"] / 100
    lines = 0
    for para in e["text"].split("\n"):
        cur = ""
        n = 1
        for w in para.split():
            if font.getlength(w) > bw:
                return f"từ \"{w}\" rộng {font.getlength(w):.0f}px > hộp {bw:.0f}px"
            t = f"{cur} {w}".strip()
            if cur and font.getlength(t) > bw:
                n += 1
                cur = w
            else:
                cur = t
        lines += n
    need = lines * e["font_px"] * 1.28 + 0.24 * e["font_px"]
    if need > bh + 1:
        return f"cần {lines} dòng ≈ {need:.0f}px nhưng hộp cao {bh:.0f}px"
    return None


def thumbnail_ids(sb: dict) -> tuple[set[str], list[str]]:
    """Khung thumbnail hợp lệ (chỉ khung ĐẦU TIÊN có `thumbnail: true`) và lỗi nếu đánh dấu ở khung khác.
    Chủ dự án duyệt 28/11/2026: thumbnail là ảnh bìa — miễn thời gian đọc, không tính lần linh vật phản ứng."""
    shots = sb.get("shots") or []
    ok = {shots[0]["id"]} if shots and shots[0].get("thumbnail") else set()
    bad = [f"{sh['id']}: chỉ khung đầu tiên mới được đánh dấu thumbnail" for sh in shots[1:] if sh.get("thumbnail")]
    return ok, bad


@register("storyboard_text")
def text(project: Path, params: dict) -> CheckResult:
    """Chữ giống hệt nhau, không có exit, nối tiếp qua các khung liền nhau được tính là một lần hiển thị."""
    c = Ctx(project, params)
    min_px, min_title = int(params.get("min_px", 48)), int(params.get("min_title_px", 72))
    max_w = int(params.get("max_words_per_line", 7))
    spw, base = float(params.get("s_per_word", 0.3)), float(params.get("base_s", 1.0))
    order = sorted(c.sb.get("shots") or [], key=c.shot_start)
    thumbs, thumb_bad = thumbnail_ids(c.sb)
    is_ai = bottom_edge_label(project, params)

    def text_el(sh, txt):
        return next((e for e in sh.get("elements") or [] if e.get("text") == txt), None)

    bad, n = [], 0
    for i, sh in enumerate(order):
        for e in sh.get("elements") or []:
            if "text" not in e:
                continue
            n += 1
            where = f"{sh['id']}/{e['id']}"
            need_px = min_title if e["style"] == "title" else min_px
            if e["font_px"] < need_px and not is_ai(e):
                bad.append(f"{where}: cỡ chữ {e['font_px']}px < {need_px}px ({e['style']})")
            lines = e["text"].split("\n")
            for ln in lines:
                w = len(ln.split())
                if w > max_w:
                    bad.append(f"{where}: dòng \"{ln[:40]}\" có {w} từ > {max_w}")
            over = _overflow(e, c.sb["meta"]["canvas"])
            if over:
                bad.append(f"{where}: chữ tràn hộp — {over}")
            prev = text_el(order[i - 1], e["text"]) if i > 0 else None
            if prev and not prev.get("exit") and not (e.get("enter") or {}).get("at", 0):
                continue  # phần nối tiếp của chữ đã xét ở khung trước
            words = sum(len(ln.split()) for ln in lines)
            a = (e.get("enter") or {}).get("at", 0)
            cur, j = e, i
            vis = c.shot_dur(sh) * max(0.0, (cur.get("exit") or {}).get("at", 1) - a)
            while not cur.get("exit") and j + 1 < len(order):
                nxt = text_el(order[j + 1], e["text"])
                if not nxt or (nxt.get("enter") or {}).get("at", 0):
                    break
                cur, j = nxt, j + 1
                vis += c.shot_dur(order[j]) * (cur.get("exit") or {}).get("at", 1)
            need = spw * words + base
            if sh["id"] in thumbs:
                continue  # thumbnail = ảnh bìa: người xem đọc khi lướt, miễn thời gian đọc
            if vis + EPS < need:
                bad.append(f"{where}: {words} từ hiện {vis:.1f}s, cần ≥ {need:.1f}s")
    bad += thumb_bad
    if bad:
        return _fmt(bad, "Chữ trên màn hình khó đọc:")
    return CheckResult("pass", f"{n} phần tử chữ: đủ cỡ, ≤ {max_w} từ/dòng, đủ thời gian đọc.")


def _lum(hexc: str) -> float:
    def ch(v):
        v /= 255
        return v / 12.92 if v <= 0.03928 else ((v + 0.055) / 1.055) ** 2.4
    r, g, b = (int(hexc[i:i + 2], 16) for i in (1, 3, 5))
    return 0.2126 * ch(r) + 0.7152 * ch(g) + 0.0722 * ch(b)


def contrast_ratio(a: str, b: str) -> float:
    la, lb = sorted((_lum(a), _lum(b)), reverse=True)
    return (la + 0.05) / (lb + 0.05)


def _blend(top: str, under: str, opacity: float) -> str:
    t = [int(top[i:i + 2], 16) for i in (1, 3, 5)]
    u = [int(under[i:i + 2], 16) for i in (1, 3, 5)]
    return "#" + "".join(f"{round(opacity * a + (1 - opacity) * b):02X}" for a, b in zip(t, u))


@register("storyboard_contrast")
def contrast(project: Path, params: dict) -> CheckResult:
    """Chữ trên nền khung; nếu khung có cảnh minh hoạ (kind=scene) thì tính với MỌI màu của cảnh
    (trường hợp xấu nhất), qua tấm nền text_plate nếu có."""
    sb = load_yaml(project, params["path"])
    mn = float(params.get("min_ratio", 4.5))
    kinds = {a["id"]: a for a in sb.get("assets") or []}
    tp = sb.get("text_plate")
    bad, worst, n = [], None, 0
    for sh in sb.get("shots") or []:
        scene = sorted({c.upper() for e in sh.get("elements") or [] if e.get("asset")
                        for c in (kinds.get(e["asset"], {}).get("colors") or [])
                        if kinds.get(e["asset"], {}).get("kind") == "scene"})
        for e in sh.get("elements") or []:
            if "text" not in e:
                continue
            n += 1
            if scene:
                cands = [(c, _blend(tp["color"], c, tp["opacity"]) if tp else c) for c in scene]
            elif tp and tp.get("always"):
                cands = [(sh["background"], _blend(tp["color"], sh["background"], tp["opacity"]))]
            else:
                cands = [(sh["background"], sh["background"])]
            r, (src, bg) = min((contrast_ratio(e["color"], bg), (src, bg)) for src, bg in cands)
            worst = r if worst is None else min(worst, r)
            if r < mn:
                via = f" qua tấm nền {tp['color']} {tp['opacity']:g} = {bg}" if tp and (scene or tp.get("always")) else ""
                kind = "cảnh" if scene else "nền"
                bad.append(f"{sh['id']}/{e['id']}: {e['color']} trên {kind} {src}{via} = {r:.2f}:1")
    if bad:
        return _fmt(bad, f"Tương phản chữ/nền dưới {mn}:1:")
    if not n:
        return CheckResult("pass", "Không có phần tử chữ.")
    plate = " (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh)" if tp else ""
    return CheckResult("pass", f"{n} phần tử chữ, tương phản thấp nhất {worst:.2f}:1 (≥ {mn}:1){plate}.")


@register("storyboard_safe_area")
def safe_area(project: Path, params: dict) -> CheckResult:
    """Chữ, linh vật, nút nằm trong vùng an toàn của các nền tảng của brief (lề px từng cạnh, vp.platforms);
    brief không chọn nền tảng → lề text_margin_pct (5%). Hình khác không tràn khung quá max_bleed_pct."""
    from vp import platforms as pf
    sb = load_yaml(project, params["path"])
    cv = (sb.get("meta") or {}).get("canvas") or {"width": 1920, "height": 1080}
    W, H = cv["width"], cv["height"]
    brief = {}
    if params.get("brief") and (project / params["brief"]).is_file():
        brief = load_yaml(project, params["brief"]) or {}
    bleed = float(params.get("max_bleed_pct", 10))
    strict = set(params.get("strict_kinds") or [])
    kinds = {a["id"]: a.get("kind") for a in sb.get("assets") or []}
    if brief.get("platforms"):
        want = pf.canvas(brief)
        if (want["width"], want["height"]) != (W, H):
            return CheckResult("fail", f"Khung storyboard {W}×{H} khác khung của brief {want['width']}×{want['height']} "
                                       f"({', '.join(pf.name(i) for i in brief['platforms'])}). Sửa meta.canvas rồi xếp lại bố cục.")
        m = pf.safe_margins(brief)
        label = "vùng an toàn của " + ", ".join(pf.name(i) for i in brief["platforms"])
    else:
        pct = float(params.get("text_margin_pct", 5)) / 100
        m = {"top": H * pct, "bottom": H * pct, "left": W * pct, "right": W * pct, "by": {}}
        label = f"vùng an toàn {pct * 100:g}%"
    lim = {"left": m["left"], "top": m["top"], "right": W - m["right"], "bottom": H - m["bottom"]}
    is_ai = bottom_edge_label(project, params)
    bad = []
    for sh in sb.get("shots") or []:
        for e in sh.get("elements") or []:
            if is_ai(e):
                continue        # nhãn AI 'sát mép dưới' — DSN-A12 kiểm vị trí riêng
            bx = e["box"]
            x0, y0 = W * bx["x"] / 100, H * bx["y"] / 100
            x1, y1 = W * (bx["x"] + bx["w"]) / 100, H * (bx["y"] + bx["h"]) / 100
            where = f"{sh['id']}/{e['id']}"
            kind = "text" if "text" in e else kinds.get(e.get("asset"))
            if kind == "text" or kind in strict:
                out = [side for side, hit in (("left", x0 < lim["left"] - 0.5), ("top", y0 < lim["top"] - 0.5),
                                              ("right", x1 > lim["right"] + 0.5), ("bottom", y1 > lim["bottom"] + 0.5)) if hit]
                if out:
                    who = ", ".join(sorted({pf.name(m["by"][s_]) for s_ in out if m["by"].get(s_)}))
                    what = "chữ" if kind == "text" else kind
                    bad.append(f"{where}: {what} ra ngoài {label} ở cạnh {'/'.join(out)} (hộp {x0:.0f},{y0:.0f} → {x1:.0f},{y1:.0f} px)"
                               + (f" — {who} che" if who else ""))
            elif bx["x"] < -bleed or bx["y"] < -bleed or bx["x"] + bx["w"] > 100 + bleed or bx["y"] + bx["h"] > 100 + bleed:
                bad.append(f"{where}: hình tràn khung quá {bleed:g}% (hộp {bx['x']:g},{bx['y']:g} → {bx['x'] + bx['w']:g},{bx['y'] + bx['h']:g})")
    if bad:
        return _fmt(bad, "Phần tử ngoài vùng an toàn:")
    sides = f"trên {m['top']:.0f} · dưới {m['bottom']:.0f} · trái {m['left']:.0f} · phải {m['right']:.0f} px"
    return CheckResult("pass", f"Chữ{', ' + ', '.join(sorted(strict)) if strict else ''} trong {label} ({sides} trên khung {W}×{H}); "
                               f"hình không tràn quá {bleed:g}%.")


@register("storyboard_sfx_density")
def sfx_density(project: Path, params: dict) -> CheckResult:
    c = Ctx(project, params)
    mx, win = int(params.get("max_per_10s", 5)), float(params.get("window_s", 10))
    times = []
    for sh in c.sb.get("shots") or []:
        els = {e["id"]: e for e in sh.get("elements") or []}
        for fx in sh.get("sfx") or []:
            e = els.get(fx["target"], {})
            frac = (e.get(fx["event"]) or {}).get("at", 0 if fx["event"] != "exit" else 1)
            times.append((c.shot_start(sh) + c.shot_dur(sh) * frac, f"{sh['id']}:{fx['name']}"))
    times.sort()
    peak, at = 0, 0.0
    for i, (t, _) in enumerate(times):
        k = sum(1 for u, _ in times[i:] if u < t + win)
        if k > peak:
            peak, at = k, t
    if peak > mx:
        return CheckResult("fail", f"{peak} tiếng động trong {win:g} giây từ {_mmss(at)} (tối đa {mx}). Bớt hoặc dàn ra.")
    return CheckResult("pass", f"{len(times)} tiếng động, dày nhất {peak} trong {win:g} giây (tối đa {mx}).")


@register("storyboard_preview_in_sync")
def preview_in_sync(project: Path, params: dict) -> CheckResult:
    import json
    from vp.design_preview import content_hash
    mpath = project / params["manifest"]
    if not mpath.is_file():
        return CheckResult("fail", "Chưa có ảnh phác thảo. Chạy: python -m vp design preview <dự án>")
    man = json.loads(mpath.read_text(encoding="utf-8"))
    now = content_hash(project, params["path"], params.get("script", "01_script/script.yaml"))
    if man.get("hash") != now:
        return CheckResult("fail", "Ảnh phác thảo đã cũ so với storyboard/kịch bản. Chạy lại: python -m vp design preview <dự án>")
    return CheckResult("pass", f"{len(man.get('frames', []))} ảnh phác thảo khớp storyboard hiện tại.")


@register("storyboard_mascot")
def mascot(project: Path, params: dict) -> CheckResult:
    """Linh vật: phản ứng ở điểm nhấn (min–max lần, không tính cảnh kết), cảnh kết luôn có linh vật,
    biểu cảm phải có trong brand.mascot của brief."""
    sb = load_yaml(project, params["path"])
    brief = load_yaml(project, params.get("brief", "00_brief/brief.yaml"))
    m = brief["brand"].get("mascot")
    if not m:
        return CheckResult("pass", "Kênh không có linh vật — bỏ qua.")
    known = {e["id"] for e in m["expressions"]}
    masc = {a["id"]: a for a in sb.get("assets") or [] if a.get("kind") == "mascot"}
    bad = [f"asset {i}: biểu cảm '{a.get('expression')}' không có trong brand.mascot ({sorted(known)})"
           for i, a in masc.items() if a.get("expression") not in known]
    shots = sb.get("shots") or []
    thumbs, thumb_bad = thumbnail_ids(sb)
    bad += thumb_bad
    uses, prev = [], set()
    for sh in shots[:-1]:
        if sh["id"] in thumbs:
            continue  # thumbnail = ảnh bìa kênh, không phải lần phản ứng
        cur = {e["asset"] for e in sh.get("elements") or [] if e.get("asset") in masc}
        uses += [(sh["id"], a) for a in sorted(cur - prev)]   # cùng linh vật kéo dài qua khung nối tiếp = 1 lần phản ứng
        prev = cur
    lo, hi = int(params.get("min_reactions", 2)), int(params.get("max_reactions", 3))
    if not lo <= len(uses) <= hi:
        bad.append(f"{m['name']} phản ứng {len(uses)} lần ngoài cảnh kết (cần {lo}–{hi} lần, ở các điểm nhấn)")
    if shots and not any(e.get("asset") in masc for e in shots[-1].get("elements") or []):
        bad.append(f"cảnh kết {shots[-1]['id']} chưa có {m['name']}")
    if bad:
        return _fmt(bad, "Linh vật chưa đúng luật:")
    where = ", ".join(f"{s}:{masc[a].get('expression')}" for s, a in uses)
    return CheckResult("pass", f"{m['name']} phản ứng {len(uses)} lần ({where}) và có mặt ở cảnh kết {shots[-1]['id']}.")


def ai_disclosure(brief: dict) -> tuple[dict | None, str | None]:
    """Nhãn AI phải dùng: lấy từ brief; nếu hồ sơ kênh (brief.channel_ref) khai báo mà brief thiếu → lỗi
    (không cho brief tắt nhãn pháp lý của kênh). Trả (nhãn, lỗi)."""
    ai = (brief.get("brand") or {}).get("ai_disclosure")
    ref = brief.get("channel_ref")
    if ref:
        from vp.channel import ChannelError, load_channel
        try:
            ch_ai = (load_channel(ref, validate=False).get("brand") or {}).get("ai_disclosure")
        except ChannelError:
            ch_ai = None
        if ch_ai and not ai:
            return None, (f"Kênh '{ref}' khai báo nhãn AI \"{ch_ai['text']}\" (brand.ai_disclosure) nhưng brief thiếu khoá này "
                          f"— thêm brand.ai_disclosure vào 00_brief/brief.yaml như hồ sơ kênh.")
    return ai, None


def bottom_edge_label(project: Path, params: dict):
    """Hàm nhận diện dòng nhãn AI kiểu 'sát mép dưới' (chủ dự án chọn 29/11/2026) — miễn luật cỡ chữ 48 px (DSN-A07)
    và vùng an toàn (DSN-A08) cho riêng dòng này; DSN-A12 kiểm luật riêng của nó."""
    brief = load_yaml(project, params.get("brief", "00_brief/brief.yaml")) or {}
    ai = (brief.get("brand") or {}).get("ai_disclosure") or {}
    if ai.get("where") != "bottom_edge":
        return lambda e: False
    want = norm_text(ai["text"])
    return lambda e: "text" in e and norm_text(e["text"]) == want


def norm_text(s) -> str:
    import re
    import unicodedata
    return re.sub(r"\s+", " ", unicodedata.normalize("NFC", str(s))).strip()


@register("storyboard_ai_label")
def ai_label(project: Path, params: dict) -> CheckResult:
    """Nhãn nội dung AI (Luật Trí tuệ nhân tạo 134/2025/QH15): kênh khai báo brand.ai_disclosure thì khung hình cuối
    phải có đúng dòng chữ đó, đủ cỡ, trong vùng an toàn, hiện ≥ min_s giây (ước theo est_duration_s của đoạn).
    Chủ dự án duyệt 29/11/2026."""
    from vp import platforms as pf
    from vp.checks.script import segments as script_segments
    brief = load_yaml(project, params.get("brief", "00_brief/brief.yaml")) or {}
    ai, err = ai_disclosure(brief)
    if err:
        return CheckResult("fail", err)
    if not ai:
        return CheckResult("pass", "Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn.")
    want, min_px, min_s = norm_text(ai["text"]), int(ai.get("font_px", 48)), float(params.get("min_s", 2))
    sb = load_yaml(project, params["path"]) or {}
    shots = sb.get("shots") or []
    if not shots:
        return CheckResult("fail", "Storyboard chưa có khung hình.")
    last = shots[-1]
    els = [e for e in last.get("elements") or [] if "text" in e and norm_text(e["text"]) == want]
    if not els:
        return CheckResult("fail", f"Khung hình cuối {last['id']} chưa có nhãn AI \"{want}\" (brand.ai_disclosure). "
                                   f"Thêm một phần tử chữ đúng dòng đó, ≥ {min_px} px, trong vùng an toàn.")
    cv = (sb.get("meta") or {}).get("canvas") or {"width": 1080, "height": 1920}
    W, H = cv["width"], cv["height"]
    m = pf.safe_margins(brief)
    script = load_yaml(project, params.get("script", "01_script/script.yaml")) or {}
    est = {s["id"]: float(s.get("est_duration_s") or 0) for _, s in script_segments(script)}
    a, b = last.get("span", [0, 1])
    dur = est.get(last.get("segment"), 0) * (b - a)
    tried = []
    for e in els:                                   # đạt nếu có một phần tử nhãn đạt đủ luật
        bx = e["box"]
        x0, y0, x1, y1 = W * bx["x"] / 100, H * bx["y"] / 100, W * (bx["x"] + bx["w"]) / 100, H * (bx["y"] + bx["h"]) / 100
        bad = []
        if int(e.get("font_px", 0)) < min_px:
            bad.append(f"cỡ chữ {e.get('font_px')} px < {min_px} px")
        if ai.get("where") == "bottom_edge":
            # chủ dự án chọn 29/11/2026: dòng nhỏ, không nổi bật, sát mép dưới (dưới vùng an toàn, trong khung)
            if x0 < -0.5 or y0 < -0.5 or x1 > W + 0.5 or y1 > H + 0.5:
                bad.append(f"hộp {x0:.0f},{y0:.0f} → {x1:.0f},{y1:.0f} px ra ngoài khung {W}×{H}")
            elif y1 < 0.90 * H:
                bad.append(f"đáy hộp ở {100 * y1 / H:.1f}% chiều cao — kiểu 'sát mép dưới' cần ≥ 90%")
        elif x0 < m["left"] - 0.5 or y0 < m["top"] - 0.5 or x1 > W - m["right"] + 0.5 or y1 > H - m["bottom"] + 0.5:
            bad.append(f"hộp {x0:.0f},{y0:.0f} → {x1:.0f},{y1:.0f} px ra ngoài vùng an toàn")
        t_in = float((e.get("enter") or {}).get("at", 0))
        t_out = float((e.get("exit") or {}).get("at", 1))
        shown = dur * max(0.0, t_out - t_in)
        if shown < min_s:
            bad.append(f"chỉ hiện khoảng {shown:.1f} giây (cần ≥ {min_s:g} giây) — cho nhãn vào sớm hơn / ra muộn hơn")
        if not bad:
            pos = (f"sát mép dưới (đáy {100 * y1 / H:.1f}% chiều cao)" if ai.get("where") == "bottom_edge" else "trong vùng an toàn")
            return CheckResult("pass", f"Khung cuối {last['id']}/{e['id']} có nhãn AI \"{want}\" {e.get('font_px')} px, "
                                       f"{pos}, hiện khoảng {shown:.1f} giây (ước; timeline kiểm lại bằng mốc thật).")
        tried += [f"{e['id']}: {x}" for x in bad]
    return _fmt(tried, f"Nhãn AI \"{want}\" ở {last['id']} chưa đạt:")
