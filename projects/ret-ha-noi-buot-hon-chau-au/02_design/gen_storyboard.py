"""Sinh storyboard.yaml cho video dài 16:9 'Rét Hà Nội buốt hơn châu Âu'. Chạy: python3 gen_storyboard.py"""
import math, yaml
from pathlib import Path

HERE = Path(__file__).parent
PRJ = HERE.parent
script = yaml.safe_load(open(PRJ / "01_script/script.yaml"))
brief = yaml.safe_load(open(PRJ / "00_brief/brief.yaml"))
B = brief["brand"]

SC = {  # asset scene: mô tả, màu
 "A-HN-MUA": ("Cầu sắt dài nhiều nhịp vắt qua sông dưới trời xám mưa phùn, vài người đi xe máy mặc áo mưa co ro, vệt mưa phùn chéo", ['#6F879E','#8C8C94','#5E5E66','#B4B4BC','#145A9E','#8A5A2B','#FF7A2F','#FFFFFF']),
 "A-CHAU-AU": ("Phố châu Âu nắng vàng: nhà mái dốc nhiều màu, quán cà phê vỉa hè có ô, bầu trời xanh trong, nhiệt kế đường phố", ['#4A98D6','#3FA7E0','#F2D49B','#E3BC78','#8A5A2B','#FF7A2F','#B4B4BC','#FFFFFF']),
 "A-BANG": ("Bảng điều tra bằng gỗ treo trên tường: các ảnh nghi phạm ghim bằng đinh, dây đỏ nối, giấy ghi chú", ['#6B4A2E','#8A5A2B','#E3BC78','#F2D49B','#FF7A2F','#FFFFFF','#0A2A66']),
 "A-HOP-HOI": ("Sơ đồ trên nền xanh đậm: hai hộp không khí trong suốt 1 m³; hộp ấm nhiều viên bi hơi nước, hộp lạnh chỉ vài viên; nhiệt kế cạnh mỗi hộp", ['#0A2A66','#145A9E','#3FA7E0','#FFFFFF','#FF7A2F','#8AA6CF']),
 "A-THANH": ("Sơ đồ trên nền xanh đậm: hai thanh ngang 'dẫn nhiệt' của không khí khô và không khí ẩm dài gần bằng nhau", ['#0A2A66','#145A9E','#3FA7E0','#FFFFFF','#FF7A2F']),
 "A-SOI-LEN": ("Cận sợi len phóng to dưới kính hiển vi: các sợi vàng nâu đan chéo, giữa là nhiều túi khí tròn trong suốt", ['#0A2A66','#E3BC78','#F2D49B','#8A5A2B','#8AA6CF','#FFFFFF']),
 "A-SOI-AM": ("Cùng sợi len phóng to nhưng giọt nước xanh chiếm chỗ các túi khí, sợi vải xẹp, mũi tên nhiệt cam thoát ra", ['#0A2A66','#E3BC78','#8A5A2B','#3FA7E0','#1F7FC4','#FF7A2F','#FFFFFF']),
 "A-CHIM-SE": ("Chim sẻ nâu xù lông tròn như quả bóng đậu trên cành cây trơ lá, trời đông xanh nhạt", ['#8AA6CF','#6B4A2E','#8A5A2B','#E3BC78','#F2D49B','#5E5E66','#FFFFFF']),
 "A-AO-PHOI": ("Dây phơi trong ngõ ẩm trời xám, áo len treo nhỏ giọt mãi không khô, hơi ẩm mờ", ['#6F879E','#8C8C94','#B4B4BC','#FF7A2F','#3FA7E0','#5E5E66','#FFFFFF']),
 "A-QUAT": ("Bàn trong phòng: chiếc quạt đứng thổi gió về hai bàn tay, tay trái trần, tay phải đeo găng len ẩm có vạch lạnh xanh", ['#B4B4BC','#8C8C94','#E3BC78','#F2D49B','#FF7A2F','#3FA7E0','#8A5A2B','#FFFFFF']),
 "A-BAN-DO": ("Bản đồ châu Á phẳng: lục địa xanh lá nâu, biển xanh; vùng áp cao Xi-bia phía trên, mũi tên gió lạnh xanh đi xuống qua biển vào miền Bắc Việt Nam", ['#3FA7E0','#1F7FC4','#7CC36A','#5AA84C','#E3BC78','#8A5A2B','#FFFFFF','#0A2A66']),
 "A-LOP-KHI": ("Sơ đồ cận da tay trên nền xanh đậm: lớp không khí ấm cam mỏng quanh da, mũi tên gió xanh thổi lớp ấm bay đi", ['#0A2A66','#145A9E','#F2D49B','#E3BC78','#FF7A2F','#3FA7E0','#FFFFFF']),
 "A-XE-MAY": ("Cận người đi xe máy trên cầu sắt dưới mưa phùn, khăn bay ngược, vệt gió, đồng hồ tốc độ", ['#6F879E','#8C8C94','#5E5E66','#145A9E','#FF7A2F','#8A5A2B','#3FA7E0','#FFFFFF']),
 "A-NHA-AU": ("Nội thất nhà châu Âu: tường dày, cửa sổ kính hai lớp có tuyết ngoài, lò sưởi dưới cửa sổ, sàn gỗ ấm, nhiệt kế trên tường", ['#E3BC78','#F2D49B','#8A5A2B','#6B4A2E','#FF7A2F','#B4B4BC','#8AA6CF','#FFFFFF']),
 "A-NHA-HN": ("Nội thất nhà ống Hà Nội: cửa xếp sắt rộng hở, sàn gạch men ô vuông lạnh, tường quét vôi, ngoài cửa mưa phùn, nhiệt kế trên tường", ['#B4B4BC','#8C8C94','#6F879E','#8AA6CF','#5E5E66','#FF7A2F','#3FA7E0','#FFFFFF']),
 "A-24H": ("Sơ đồ trên nền xanh đậm: hai đồng hồ — bên trái vòng tròn xanh lạnh phủ kín 24 giờ, bên phải chỉ một lát 30 phút", ['#0A2A66','#145A9E','#3FA7E0','#FF7A2F','#FFFFFF']),
 "A-HE": ("Phố mùa hè nắng gắt: mặt trời lớn, sóng nóng bốc lên mặt đường, cây xanh, nhiệt kế 38 độ", ['#3FA7E0','#4A98D6','#7CC36A','#3E9B4F','#E3BC78','#FF7A2F','#B4B4BC','#FFFFFF']),
 "A-AO-XU-LANH": ("Người xứ lạnh mặc áo khoác gió dày, mũ len, găng tay, giày kín, đi trên phố nắng lạnh", ['#4A98D6','#145A9E','#1F7FC4','#E3BC78','#F2D49B','#FF7A2F','#5E5E66','#FFFFFF']),
 "A-AO-LEN-GIO": ("Người mặc nhiều lớp áo len mỏng, mũi tên gió xanh và vệt mưa phùn xuyên qua các lớp áo", ['#6F879E','#8C8C94','#FF7A2F','#E3BC78','#3FA7E0','#FFFFFF']),
 "A-NAO": ("Màn chia đôi: trái trời xám mưa phùn, phải nắng vàng; giữa là bộ não hồng nhạt đơn giản với nhiệt kế", ['#6F879E','#8C8C94','#3FA7E0','#F2D49B','#E3BC78','#FF7A2F','#FFFFFF']),
 "A-3-LOP": ("Sơ đồ trên nền xanh đậm: ba lớp áo xếp chồng — lớp trong mỏng xanh, lớp giữa len vàng, lớp ngoài áo gió cam có giọt mưa trượt đi", ['#0A2A66','#3FA7E0','#E3BC78','#FF7A2F','#FFFFFF','#145A9E']),
 "A-XE-CHE": ("Người đi xe máy che kín: áo gió, khẩu trang, găng, khăn quàng cổ, mũ bảo hiểm, đường mưa phùn", ['#6F879E','#8C8C94','#145A9E','#FF7A2F','#E3BC78','#3FA7E0','#FFFFFF']),
 "A-PHONG-AM": ("Phòng nhỏ ấm: thảm dày trên sàn gạch, khe cửa được chặn bằng gối dài, ánh đèn vàng ấm", ['#E3BC78','#F2D49B','#8A5A2B','#6B4A2E','#FF7A2F','#B4B4BC','#FFFFFF']),
 "A-NOM": ("Cửa sổ kính mờ hơi nước có giọt chảy, tường nhà đọng nước như đổ mồ hôi, sàn gạch ướt bóng", ['#8AA6CF','#B4B4BC','#8C8C94','#3FA7E0','#1F7FC4','#E3BC78','#FFFFFF']),
}
MASCOT = {"A-KHI-THAM-HOI": "tham-hoi", "A-KHI-NGAC-NHIEN": "ngac-nhien", "A-KHI-NGAU": "ngau", "A-KHI-VUI": "vui-mung", "A-KHI-LOGO": "logo"}

# đoạn → (cảnh, cảnh phụ cho nửa sau hoặc None)
SEG = {
 "S01-01": ("A-HN-MUA", None), "S01-02": ("A-CHAU-AU", None), "S01-03": ("A-HN-MUA", None), "S01-04": ("A-BANG", None), "S01-05": ("A-BANG", None),
 "S02-01": ("A-BANG", "A-HN-MUA"), "S02-02": ("A-CHAU-AU", None), "S02-03": ("A-HOP-HOI", None), "S02-04": ("A-HOP-HOI", None), "S02-05": ("A-HOP-HOI", None),
 "S02-06": ("A-HOP-HOI", None), "S02-07": ("A-THANH", None), "S02-08": ("A-BANG", None), "S02-09": ("A-SOI-LEN", None), "S02-10": ("A-SOI-LEN", None),
 "S03-01": ("A-SOI-LEN", None), "S03-02": ("A-CHIM-SE", None), "S03-03": ("A-SOI-AM", None), "S03-04": ("A-SOI-AM", None), "S03-05": ("A-AO-PHOI", None),
 "S03-06": ("A-QUAT", None), "S03-07": ("A-QUAT", None),
 "S04-01": ("A-BAN-DO", None), "S04-02": ("A-BAN-DO", None), "S04-03": ("A-LOP-KHI", None), "S04-04": ("A-XE-MAY", None), "S04-05": ("A-XE-MAY", None), "S04-06": ("A-NHA-AU", None),
 "S05-01": ("A-CHAU-AU", "A-NHA-AU"), "S05-02": ("A-NHA-AU", None), "S05-03": ("A-NHA-HN", None), "S05-04": ("A-NHA-HN", None), "S05-05": ("A-NHA-AU", "A-NHA-HN"),
 "S05-06": ("A-24H", None), "S05-07": ("A-24H", None),
 "S06-01": ("A-HE", "A-HN-MUA"), "S06-02": ("A-AO-XU-LANH", None), "S06-03": ("A-AO-LEN-GIO", None), "S06-04": ("A-NAO", None), "S06-05": ("A-BANG", None),
 "S07-01": ("A-BANG", None), "S07-02": ("A-BANG", None), "S07-03": ("A-3-LOP", None), "S07-04": ("A-XE-CHE", None), "S07-05": ("A-PHONG-AM", None), "S07-06": ("A-3-LOP", None),
 "S08-01": ("A-NOM", None), "S08-02": ("A-NOM", None), "S08-03": (None, None),
}
REACT = {"S01-04": ("A-KHI-THAM-HOI", "Khỉ thám tử đặt câu hỏi (phản ứng 1)"),
         "S02-08": ("A-KHI-NGAC-NHIEN", "Khỉ ngạc nhiên khi nghi phạm số một ngoại phạm (phản ứng 2)"),
         "S07-03": ("A-KHI-NGAU", "Khỉ tự tin với mẹo mặc 3 lớp (phản ứng 3)")}
TXT = {"S01-01": "12°C buốt hơn\n5°C?", "S07-03": "khô, ấm, chắn gió", "S02-05": "ít hơi nước", "S04-05": None, "S08-02": None, "S08-01": "tập sau: nồm"}
CAMS = ["zoom_in", "pan_right", "zoom_out", "pan_left"]
LBL = {"x": 6, "y": 7, "w": 52}
PAL = brief["brand"]["colors"]

def lbl_box(text, px):
    w = 70 if px > 100 else LBL["w"]
    lines = text.count("\n") + 1
    h = (lines * px * 1.28 + 0.24 * px) / 1080 * 100
    return dict(LBL, w=w, h=round(h + 0.4, 1))

def wrap(t):
    w = t.split()
    if len(w) <= 4 and len(t) <= 22: return t
    k = math.ceil(len(w) / 2)
    return " ".join(w[:k]) + "\n" + " ".join(w[k:])

shots, ci, prev_asset = [], 0, None
segs = [(s, g) for s in script["scenes"] for g in s["segments"]]
for si, (sc, g) in enumerate(segs):
    sid, d = g["id"], g.get("est_duration_s", 1.0)
    main, alt = SEG[sid]
    if sid == "S08-03":
        continue
    n = max(1, math.ceil(d / 4.2))
    for k in range(n):
        span = [round(k / n, 3), round((k + 1) / n, 3)] if n > 1 else [0, 1]
        asset = alt if (alt and k >= n / 2) else main
        cam = "static" if (prev_asset == asset and k > 0) else "zoom_in"; prev_asset = asset
        els = [{"id": "e0", "asset": asset, "box": {"x": 0, "y": 0, "w": 100, "h": 100}}]
        txt = TXT.get(sid, g.get("on_screen_text"))
        if txt:
            t = txt if "\n" in txt else wrap(txt); px = 130 if sid == "S01-01" else 84
            el = {"id": "e1", "text": t, "style": "label", "font_px": px, "color": "#FFC907", "box": lbl_box(t, px)}
            if k == 0:
                if sid != "S01-01":
                    el["enter"] = {"anim": "pop", "at": 0.05, "dur_s": 0.4, "ease": "back_out"}
            els.append(el)
        sfx = []
        if sid == "S01-01" and k == 0:
            sfx.append({"name": "whoosh nhẹ", "target": "e0", "event": "enter"})
        if sid in REACT and k == n - 1:
            m, note = REACT[sid]
            els.append({"id": "e7", "asset": m, "box": {"x": 75, "y": 50, "w": 20, "h": 35.6},
                        "enter": {"anim": "pop", "at": 0.05, "dur_s": 0.4, "ease": "back_out"},
                        "loop": {"anim": "bob", "period_s": 2.0}})
            sfx.append({"name": "pop", "target": "e7", "event": "enter"})
        elif txt and k == 0 and sid not in ("S01-01",):
            sfx.append({"name": "pop nhẹ", "target": "e1", "event": "enter"})
        shot = {"id": f"{sid}-{'abcdefgh'[k]}", "segment": sid, "span": span,
                "purpose": (sc["purpose"] if k == 0 else (g.get("visual") or "")[:90]) or sc["purpose"],
                "background": "#0B3D91", "focal": "e7" if any(e["id"] == "e7" for e in els) else "e0",
                "camera": {"move": cam}, "transition_in": "crossfade" if (k == 0 and g is sc["segments"][0]) else "cut",
                "elements": els}
        if sfx: shot["sfx"] = sfx
        if sid == "S01-01" and k == 0: shot["thumbnail"] = True
        shot["notes"] = (g.get("visual") or "")
        shots.append(shot)

# màn kết
shots.append({"id": "S08-03-a", "segment": "S08-03", "span": [0, 1], "purpose": "Cảm ơn người xem, mời bình luận và đăng ký kênh",
 "background": "#0078E0", "focal": "e1", "camera": {"move": "static"}, "transition_in": "crossfade",
 "elements": [
  {"id": "e4", "asset": "A-KHI-LOGO", "box": {"x": 8, "y": 14, "w": 20, "h": 35.6}, "enter": {"anim": "scale_in", "at": 0, "dur_s": 0.4, "ease": "back_out"}},
  {"id": "e3", "text": "Cảm ơn bạn\nđã xem!", "style": "title", "font_px": 96, "color": "#FFC907", "box": {"x": 32, "y": 18, "w": 44, "h": 25.0}, "enter": {"anim": "fade", "at": 0.0, "dur_s": 0.3}},
  {"id": "e6", "text": "Bạn thấy rét ở đâu buốt nhất?", "style": "label", "font_px": 56, "color": "#FFFFFF", "box": {"x": 32, "y": 46, "w": 50, "h": 8.2}, "enter": {"anim": "fade", "at": 0.1, "dur_s": 0.3}},
  {"id": "e1", "asset": "A-NUT-DANG-KY", "box": {"x": 32, "y": 60, "w": 22, "h": 11}, "enter": {"anim": "pop", "at": 0.25, "dur_s": 0.4, "ease": "back_out"}, "loop": {"anim": "pulse", "period_s": 1.2}},
  {"id": "e7", "asset": "A-KHI-VUI", "box": {"x": 76, "y": 48, "w": 18, "h": 32.0}, "enter": {"anim": "pop", "at": 0.1, "dur_s": 0.4, "ease": "back_out"}, "loop": {"anim": "bob", "period_s": 2.0}},
  {"id": "e5", "text": B["ai_disclosure"]["text"], "style": "label", "font_px": 30, "color": "#FFFFFF", "box": {"x": 6, "y": 94, "w": 40, "h": 4.3}, "enter": {"anim": "fade", "at": 0.0, "dur_s": 0.3}},
 ], "sfx": [{"name": "click", "target": "e1", "event": "enter"}],
 "notes": "Màn kết: logo, cảm ơn, câu hỏi bình luận, nút ĐĂNG KÝ, Khỉ vui mừng, nhãn AI sát mép dưới."})

assets = [{"id": k, "kind": "scene", "description": v[0], "colors": v[1]} for k, v in SC.items()]
for k, e in MASCOT.items():
    assets.append({"id": k, "kind": "mascot", "description": f"Linh vật Khỉ — {e}", "colors": ['#FFC907', '#5E270E', '#FD8305'], "expression": e})
assets.append({"id": "A-NUT-DANG-KY", "kind": "ui", "description": "Nút bo tròn vàng chữ ĐĂNG KÝ màu nâu tối, tự thiết kế", "colors": ['#5E270E', '#FFC907']})

sb = {"meta": {"title": brief["title"], "canvas": dict(brief["format"])},
      "palette": PAL, "fonts": {"title": "Be Vietnam Pro", "body": "Be Vietnam Pro"},
      "scene_palette": B["scene_colors"], "text_plate": {"color": "#0B3D91", "opacity": 0.9, "always": True},
      "style": B["style"] + ". Khung ngang 16:9 cho YouTube; khung điều tra thám tử xuyên suốt; chữ ở góc trên trái, Khỉ góc dưới phải.",
      "assets": assets, "shots": shots}
yaml.safe_dump(sb, open(HERE / "storyboard.yaml", "w"), allow_unicode=True, sort_keys=False, width=1000)
print(len(shots), "khung,", len(assets), "asset")
