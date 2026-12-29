from vp.timeline import split_lines
import pytest
import yaml

from conftest import FIXTURES, write_yaml
from test_voice import FakeEngine
from vp import timeline as tl
from vp import voice
from vp.checks import run_check

TP = {"path": "05_timeline/timeline.yaml", "script": "01_script/script.yaml",
      "voice": "04_voice/voice_manifest.yaml", "storyboard": "02_design/storyboard.yaml"}


@pytest.fixture
def tproj(project, monkeypatch):
    (project / "02_design").mkdir(exist_ok=True)
    (project / "02_design" / "storyboard.yaml").write_text(
        (FIXTURES / "storyboard_good.yaml").read_text(encoding="utf-8"), encoding="utf-8")
    monkeypatch.setattr(voice.review, "gate", lambda p, s: voice.review.GateStatus(True, "ĐẠT"))
    voice.synth_all(project, FakeEngine())
    return project


def load(p):
    return yaml.safe_load((p / "05_timeline" / "timeline.yaml").read_text(encoding="utf-8"))


def test_voice_track_and_breaths(tproj):
    tl.build(tproj, check_gate=False)
    t = load(tproj)
    man = yaml.safe_load((tproj / "04_voice" / "voice_manifest.yaml").read_text(encoding="utf-8"))
    dur = {m["id"]: m["duration_s"] for m in man["segments"]}
    segs = {s["id"]: s for s in t["segments"]}
    fps = t["fps"]
    assert fps == 30 and segs["S01-01"]["start_frame"] == 0
    # S01-01 kết thúc bằng '?', nhưng đoạn sau là im lặng -> không chèn thở
    assert segs["S01-01"]["breath_s"] == 0
    assert segs["S01-02"]["start_frame"] == round(dur["S01-01"] * fps)
    # hai đoạn giọng cùng cảnh -> ngắt 0,6 giây; sang cảnh mới (S02-03 -> S03-01) -> 0,9 giây
    assert segs["S02-01"]["breath_s"] == pytest.approx(0.60)
    gap = segs["S02-02"]["start_frame"] - segs["S02-01"]["speech_end_frame"]
    assert gap == round(0.60 * fps)
    assert segs["S02-03"]["breath_s"] == pytest.approx(0.90)
    expected = sum(dur.values()) + 1 + 0.60 * 2 + 0.90 + 1.0  # 1 giây im lặng S01-02 + 1 giây đuôi sau lời cuối
    assert t["total_frames"] == pytest.approx(expected * fps, abs=2)


def test_shots_contiguous_and_cues_inside(tproj):
    tl.build(tproj, check_gate=False)
    t = load(tproj)
    shots = t["shots"]
    assert shots[0]["start_frame"] == 0 and shots[-1]["end_frame"] == t["total_frames"]
    for a, b in zip(shots, shots[1:]):
        assert a["end_frame"] == b["start_frame"]
    by = {s["id"]: s for s in shots}
    for c in t["cues"]:
        s = by[c["shot"]]
        assert s["start_frame"] <= c["frame"] <= s["end_frame"]
    # cue tính theo phần lời, không gồm khoảng thở: S01-01-a/e3 enter at 0.3
    segs = {s["id"]: s for s in t["segments"]}
    e3 = next(c for c in t["cues"] if c["shot"] == "S01-01-a" and c["element"] == "e3" and c["event"] == "enter")
    s0 = segs["S01-01"]
    assert e3["frame"] == round(0.3 * s0["speech_end_frame"])


def test_sfx_track(tproj):
    tl.build(tproj, check_gate=False)
    t = load(tproj)
    names = [x["name"] for x in t["sfx"]]
    assert names == ["pop", "whoosh"]
    pop = t["sfx"][0]
    e2 = next(c for c in t["cues"] if c["shot"] == "S01-01-a" and c["element"] == "e2" and c["event"] == "enter")
    assert pop["frame"] == e2["frame"]


def test_subtitles(tproj):
    tl.build(tproj, check_gate=False)
    p = {"path": "05_timeline/subtitles.srt", "script": "01_script/script.yaml", "max_chars": 42, "max_lines": 2, "min_s": 1.0}
    r = run_check("subtitles_valid", tproj, p)
    assert r.status == "pass", r.evidence
    srt = (tproj / "05_timeline" / "subtitles.srt").read_text(encoding="utf-8")
    assert srt.startswith("1\n00:00:00,000 --> ")
    # sửa chữ phụ đề -> phải bị bắt
    (tproj / "05_timeline" / "subtitles.srt").write_text(srt.replace("bầu trời", "bầu trơi", 1), encoding="utf-8")
    r = run_check("subtitles_valid", tproj, p)
    assert r.status == "fail" and "khác lời" in r.evidence


def test_split_lines():
    lines = tl.split_lines("Khi đi qua khí quyển, ánh sáng xanh có bước sóng ngắn bị các phân tử khí tán xạ mạnh hơn nhiều.", 42)
    assert all(len(x) <= 42 for x in lines)
    assert " ".join(lines).split() == "Khi đi qua khí quyển, ánh sáng xanh có bước sóng ngắn bị các phân tử khí tán xạ mạnh hơn nhiều.".split()
    assert lines[0].endswith(",")          # ưu tiên ngắt ở dấu câu


def test_consistency_and_sync(tproj):
    tl.build(tproj, check_gate=False)
    assert run_check("timeline_consistency", tproj, TP).status == "pass"
    assert run_check("timeline_in_sync", tproj, {**TP, "manifest": "05_timeline/manifest.json"}).status == "pass"
    t = load(tproj)
    t["shots"][2]["start_frame"] += 3                                  # tạo khe hở
    write_yaml(tproj / "05_timeline" / "timeline.yaml", t)
    r = run_check("timeline_consistency", tproj, TP)
    assert r.status == "fail" and "hở" in r.evidence
    sb = (tproj / "02_design" / "storyboard.yaml").read_text(encoding="utf-8")
    (tproj / "02_design" / "storyboard.yaml").write_text(sb.replace("Đặt câu hỏi", "Đặt câu hỏi mới"), encoding="utf-8")
    r = run_check("timeline_in_sync", tproj, {**TP, "manifest": "05_timeline/manifest.json"})
    assert r.status == "fail" and "build" in r.evidence


def test_consistency_detects_voice_mismatch(tproj):
    tl.build(tproj, check_gate=False)
    t = load(tproj)
    v = t["voice"][1]
    v["end_frame"] += 5
    write_yaml(tproj / "05_timeline" / "timeline.yaml", t)
    r = run_check("timeline_consistency", tproj, TP)
    assert r.status == "fail" and v["segment"] in r.evidence


def test_build_requires_voice_gate(project):
    with pytest.raises(tl.TimelineError, match="voice"):
        tl.build(project)


def test_tail_after_last_voice(tproj):
    """Đuôi video: lời cuối dứt rồi màn kết giữ thêm `tail` giây im lặng (chủ dự án chọn 1 giây, 28/11/2026)."""
    tl.build(tproj, check_gate=False)
    t = load(tproj)
    last = t["segments"][-1]
    assert last["kind"] == "voice" and last["breath_s"] == pytest.approx(1.0)
    assert t["total_frames"] - t["voice"][-1]["end_frame"] == 30
    assert t["shots"][-1]["end_frame"] == t["total_frames"] and t["params"]["tail_s"] == 1.0
    tl.build(tproj, check_gate=False, tail=0.5)
    t2 = load(tproj)
    assert t2["total_frames"] == t["total_frames"] - 15


def test_split_lines_no_orphan_tail():
    """Không cắt giữa cụm để lại đuôi mồ côi ('li / ti,', 'hàng triệu / năm,')."""
    a = tl.split_lines("Nước mưa ấy chảy trên đá, bào mòn dần và hoà tan các khoáng chất li ti, trong đó có muối.", 42)
    b = tl.split_lines("Mây lại đổ mưa, vòng tuần hoàn ấy lặp lại suốt hàng triệu năm, khiến muối trong biển tích tụ dần.", 42)
    for ln in a + b:
        assert len(ln) <= 42
        assert not ln.startswith(("ti,", "năm,")), (a, b)
    assert " ".join(a).split() == "Nước mưa ấy chảy trên đá, bào mòn dần và hoà tan các khoáng chất li ti, trong đó có muối.".split()


def test_subtitle_boundary_snaps_to_real_pause(tmp_path):
    """Ranh giới hai dòng trong một đoạn kéo về khoảng lặng thật của giọng (±0,4 giây)."""
    import numpy as np
    from test_mix import write_wav, speechlike
    sr = 48000
    x = np.concatenate([speechlike(1.3), np.zeros(int(0.25 * sr)), speechlike(1.2)])
    write_wav(tmp_path / "s.wav", x)
    pauses = tl.voice_pauses(tmp_path / "s.wav", start_frame=30, fps=30)
    assert any(abs(p - (30 + 1.425 * 30)) <= 2 for p in pauses)
    seg = {"text": "Một hai ba bốn năm sáu bảy tám chín mười, mười một mười hai mười ba", "start_frame": 30,
           "speech_end_frame": 30 + round(2.75 * 30), "end_frame": 30 + round(2.75 * 30) + 18}
    cues = tl._subtitle_cues(seg, 30, 42, 1, 30, pauses=pauses)
    assert len(cues) == 2
    assert abs(cues[0]["end"] - (30 + 1.425 * 30)) <= 2 and cues[1]["start"] == cues[0]["end"]


def test_subtitle_groups_break_after_punctuation():
    """Gom dòng thành cụm sao cho ranh giới cụm rơi sau dấu câu (chỗ người đọc ngắt hơi), không giữa câu."""
    seg = {"text": "Nước mưa ấy chảy trên đá, bào mòn dần và hoà tan các khoáng chất li ti, trong đó có muối.",
           "start_frame": 0, "speech_end_frame": 128, "end_frame": 146}
    cues = tl._subtitle_cues(seg, 30, 42, 2, 30)
    for c in cues[:-1]:
        assert c["lines"][-1].rstrip().endswith((",", ".", "!", "?", ";", ":")), [c["lines"] for c in cues]
    seg2 = {"text": "Mây lại đổ mưa, vòng tuần hoàn ấy lặp lại suốt hàng triệu năm, khiến muối trong biển tích tụ dần.",
            "start_frame": 0, "speech_end_frame": 148, "end_frame": 166}
    cues2 = tl._subtitle_cues(seg2, 30, 42, 2, 30)
    for c in cues2[:-1]:
        assert c["lines"][-1].rstrip().endswith((",", ".")), [c["lines"] for c in cues2]


def test_subtitle_groups_avoid_too_short_cue():
    """'Ngoài ra,' đọc chưa tới 1 giây: không tách thành cụm riêng (sẽ bị kéo dài lấn sang lời sau)."""
    seg = {"text": "Ngoài ra, núi lửa và các khe nứt nóng dưới đáy biển cũng bổ sung thêm khoáng chất.",
           "start_frame": 0, "speech_end_frame": 125, "end_frame": 152}
    cues = tl._subtitle_cues(seg, 30, 42, 2, 30)
    assert cues[0]["lines"] != ["Ngoài ra,"], [c["lines"] for c in cues]
    assert all(c["end"] - c["start"] >= 30 for c in cues)


def test_split_lines_never_inside_unit_word():
    """Không ngắt giữa một đơn vị đo đọc rời âm tiết ('ki / lô mét', 'mét / vuông')."""
    text = "Vì thế, máy bay phải chạy đà tới khoảng ba trăm ki lô mét mỗi giờ mới cất cánh."
    lines = tl.split_lines(text, 42)
    joined = " | ".join(lines)
    assert "ki |" not in joined and "| lô" not in joined and "lô |" not in joined, lines
    assert "trăm | ki" not in joined and "ba | trăm" not in joined, lines   # số và đơn vị đi liền
    sv = " | ".join(tl.split_lines("Cánh hơi cong và chếch lên một chút so với luồng gió.", 42))
    assert "so | với" not in sv, sv          # 'so với' là một từ
    for t in ("Cánh lại rộng hơn năm trăm mét vuông, mỗi mét vuông gánh hơn bảy trăm ki lô gam.",):
        for ln in tl.split_lines(t, 30):
            assert not ln.startswith(("vuông", "lô", "gam", "mét vuông")), tl.split_lines(t, 30)


def test_subtitle_boundary_after_comma_snaps_to_farther_pause():
    """Cụm kết thúc bằng dấu câu: kéo ranh giới về khoảng lặng thật dù ước theo âm tiết lệch ~0,5 giây
    (S05-02 video máy bay: ước 50,10 s, lặng thật 50,57 s — phụ đề tắt trước khi đọc xong 'bay đủ nhanh,')."""
    seg = {"text": "Tóm lại, cánh bẻ dòng khí xuống; bay đủ nhanh, cánh đủ rộng là nhấc bổng được bốn trăm tấn!",
           "start_frame": 1427, "speech_end_frame": 1579, "end_frame": 1600}
    # (từ 27/12/2026 vế dài được ngắt hai dòng cân nhau, nên ranh giới cue rơi sau 'xuống;', ước ~1480)
    cues = tl._subtitle_cues(seg, 30, 42, 2, 30, pauses=[1447, 1500])
    assert len(cues) == 2 and cues[0]["lines"][-1].endswith("xuống;"), [c["lines"] for c in cues]
    assert cues[0]["end"] == 1500 and cues[1]["start"] == 1500, [(c["start"], c["end"]) for c in cues]
    # không có khoảng lặng gần → giữ ước tính (không nhảy xa hơn 0,8 giây)
    far = tl._subtitle_cues(seg, 30, 42, 2, 30, pauses=[1447, 1540])
    assert far[0]["end"] == 1480


def test_split_lines_short_opener_and_weak_line_end():
    """Vế mở ngắn ('Ở người,') không chiếm cả dòng để vế dài bị cắt 'kéo theo nhiều / bệnh nặng';
    không để 'như', 'thứ' đứng cuối dòng (video hươu cao cổ)."""
    f = tl.split_lines
    assert f("Ở người, số đốt cổ mà lệch đi thường kéo theo nhiều bệnh nặng khác.") == \
        ["Ở người, số đốt cổ mà lệch đi", "thường kéo theo nhiều bệnh nặng khác."]
    for t in ("Lạ hơn nữa: đốt lưng đầu tiên của hươu lại cử động như một đốt cổ thứ tám.",
              "Thử cúi đầu rồi sờ gáy: cục xương lồi to nhất chính là đốt cổ thứ bảy của bạn.",
              "Tập sau: con mèo nhà bạn kêu meo chỉ để nói chuyện với bạn."):
        for ln in f(t)[:-1]:
            assert ln.split()[-1] not in ("như", "thứ", "kêu"), f(t)
    # video cà phê: không cắt 'gần / như', 'hình / dạng'
    assert f("Ly cà phê đen này gần như không có năng lượng:") == ["Ly cà phê đen này", "gần như không có năng lượng:"]
    assert all(ln.split()[-1] != "hình" for ln in f("Caffeine trong cà phê có hình dạng gần giống chiếc chìa ấy."))
    # video mèo: không cắt 'không / bao giờ', 'tiếng / khóc'
    for t in ("Hai con mèo lớn gặp nhau gần như không bao giờ kêu meo với nhau.",
              "Lạ hơn nữa: khi đói, nhiều con mèo giấu một tiếng khóc vào trong tiếng gừ gừ."):
        for ln in f(t)[:-1]:
            assert ln.split()[-1] not in ("không", "tiếng"), f(t)


def test_split_lines_keeps_common_two_syllable_words():
    """'sức / nặng', 'không / phải' là một từ: phụ đề không ngắt giữa (lỗi thấy ở video máy bay 400 tấn)."""
    for t in ("Muốn bay, máy bay cần một lực đẩy lên mạnh bằng sức nặng của nó, gần bốn triệu niu tơn.",
              "Cộng lại, chúng đẩy chưa tới một phần ba sức nặng máy bay.",
              "Bẻ dòng khí và chênh áp suất không phải hai lực, mà là hai cách nhìn cùng một lực nâng."):
        j = " | ".join(tl.split_lines(t, 42))
        assert "sức | nặng" not in j and "không | phải" not in j, j


def test_split_lines_black_friday_phrases():
    """Lỗi thấy ở video Black Friday: 'tám mươi / mốt', 'nước / Mỹ', 'cái / tên', 'màu / đen', dòng chỉ có 'Cuối'."""
    cases = ["Nhưng chuyện này được ghi lại sớm nhất vào khoảng năm một nghìn chín trăm tám mươi mốt, hơn hai mươi năm sau cái tên.",
             "Black Friday đầu tiên của nước Mỹ là thứ Sáu, hai mươi bốn tháng chín năm một nghìn tám trăm sáu mươi chín.",
             "Sao một ngày mua sắm vui vẻ lại mang cái tên đáng sợ như vậy?",
             "Thế là câu chuyện sổ sách chuyển sang màu đen được kể ra, nghe tích cực hơn hẳn.",
             "Cuối những năm một nghìn chín trăm tám mươi, cái tên lan khắp nước Mỹ, rồi tới nhiều nước khác.",
             "Tóm lại, chữ đen của ngày mua sắm không đến từ tiền lãi, mà từ kẹt xe, chen lấn và những người cảnh sát mệt nhoài."]
    for t in cases:
        lines = tl.split_lines(t, 42)
        j = " | ".join(lines)
        for bad in ("mươi | mốt", "nước | Mỹ", "cái | tên", "màu | đen", "cảnh | sát", "tháng | chín"):
            assert bad not in j, j
        assert all(len(ln.split()) > 1 for ln in lines), j


def test_split_lines_spacex_phrases():
    """Lỗi thấy ở video SpaceX: 'mỗi / khi', 'ranh giới / ngày và đêm', 'hai nghìn không / trăm', 'hết hạn ở / trên', đuôi 'cũng'."""
    cases = ["Trung tâm dữ liệu là những nhà kho đầy máy tính, nơi trí tuệ nhân tạo chạy mỗi khi bạn đặt câu hỏi.",
             "Còn trên quỹ đạo dọc ranh giới ngày và đêm, tấm pin mặt trời gần như lúc nào cũng có nắng, không mây, không ban đêm.",
             "Vệ tinh đầu tiên phải lên quỹ đạo trước năm hai nghìn không trăm ba mươi ba, và đủ một triệu trước năm hai nghìn không trăm bốn mươi.",
             "Kế hoạch xử lý vệ tinh hết hạn ở trên sáu trăm ki lô mét cũng chưa được duyệt.",
             "Để trí tuệ nhân tạo thông minh hơn, có người định đưa cả trung tâm dữ liệu lên vũ trụ.",
             "Nhân với một triệu, là gấp đôi tất cả nhà máy điện của Việt Nam cộng lại."]
    for t in cases:
        lines = tl.split_lines(t, 42)
        j = " | ".join(lines)
        for bad in ("mỗi | khi", "ranh | giới", "giới | ngày", "không | trăm", "ở | trên", "mét cũng |", "dữ | liệu", "tâm | dữ", "Việt | Nam"):
            assert bad not in j, j


def test_split_lines_number_classifier_and_ant_phrases():
    """Video kiến: 'hai mươi hai / chiếc xe', 'nghìn con / kiến', 'sóng / tắc' bị ngắt giữa cụm."""
    cases = ["Năm hai nghìn không trăm lẻ tám, các nhà khoa học Nhật Bản cho hai mươi hai chiếc xe chạy vòng tròn.",
             "Thí nghiệm với tới hai mươi lăm nghìn con kiến cho thấy, chúng vẫn chạy đều.",
             "Ở Mỹ, một xe tự lái chạy thật đều giữa khoảng hai mươi xe đã làm sóng tắc tan dần."]
    for t in cases:
        j = " | ".join(tl.split_lines(t, 42))
        for bad in ("hai | chiếc", "con | kiến", "nghìn | con", "sóng | tắc", "mươi | xe"):
            assert bad not in j, j


def test_split_lines_ship_phrases():
    """Video tàu thép: 'bên / trong', 'hai / bên', 'bao / nhiêu', 'ngược / lên', 'mét / khối' bị ngắt giữa cụm."""
    cases = ["Bí mật nằm ở thứ bạn không nhìn thấy bên trong thân tàu.",
             "nó phải đẩy nước dạt sang hai bên để lấy chỗ.",
             "Thuyền giấy bạc của bạn chở được bao nhiêu đồng xu?",
             "Nước bị chen chỗ thì đẩy ngược lên đáy tàu.",
             "chừng một trăm chín mươi lăm nghìn mét khối nước biển."]
    for t in cases:
        j = " | ".join(tl.split_lines(t, 42))
        for bad in ("bên | trong", "hai | bên", "bao | nhiêu", "ngược | lên", "mét | khối"):
            assert bad not in j, j


def test_split_lines_ship_compartment_phrases():
    """Video tàu thép bản làm sâu: 'nhiều lớp / nước', 'cạnh / hai mươi', 'bị gọi / là', 'nhiều / khoang', 'khoang / kín nước', 'số phận / của' bị ngắt giữa cụm."""
    cases = ["Nước càng sâu càng phải đỡ nhiều lớp nước phía trên, nên ép càng mạnh.",
             "Nếu ngần ấy tấn là một khối thép đặc, nó chỉ là khối vuông cạnh hai mươi chín mét, chiếm quá ít nước, nên chìm.",
             "Thế kỷ mười chín, có tàu chở quá tải tới mức bị gọi là tàu quan tài.",
             "Vì thế thân tàu được chia thành nhiều khoang bằng những vách kín nước, giống khay đá trong tủ lạnh.",
             "Người Trung Hoa đã đóng thuyền có khoang kín nước từ gần một nghìn năm trước.",
             "Và cũng chính nó đã quyết định số phận của Titanic."]
    for t in cases:
        j = " | ".join(tl.split_lines(t, 42))
        for bad in ("lớp | nước", "cạnh | hai", "gọi | là", "nhiều | khoang", "khoang | kín", "phận | của", "số | phận", "nhiều | lớp", "gần | một"):
            assert bad not in j, j


def test_split_lines_baby_memory_phrases():
    """Video ký ức em bé: 'khoảnh / khắc', 'hai mươi sáu / em bé', 'tế bào / thần kinh', 'sách không / tên', 'nhiều / chi tiết'."""
    cases = ["Vậy mà gần như không ai nhớ nổi một khoảnh khắc nào trước ba tuổi.",
             "Gần đây, các nhà khoa học Mỹ chụp não hai mươi sáu em bé đang thức.",
             "Lý do thứ nhất: não lớn quá nhanh. Hồi hải mã liên tục mọc thêm tế bào thần kinh mới.",
             "Ký ức không có chữ giống cuốn sách không tên trên kệ: vẫn còn đó, nhưng không tìm ra.",
             "Trẻ được hỏi như thế nhớ nhiều chi tiết hơn."]
    for t in cases:
        j = " | ".join(tl.split_lines(t, 42))
        for bad in ("khoảnh | khắc", "sáu | em", "bào | thần", "tế | bào", "không | tên", "nhiều | chi", "chi | tiết"):
            assert bad not in j, j


def test_split_lines_sun_past_phrases():
    """Video Mặt Trời của quá khứ: 'Mặt / Trời', 'năng / lượng', 'đúng / bằng', 'y / như'."""
    cases = ["Hơi ấm bạn thấy hôm nay đã rời lõi Mặt Trời từ trước cả khi loài người biết viết chữ.",
             "Neutrino sinh ra cùng lúc với năng lượng trong lõi, nhưng xuyên qua mọi thứ như không có gì.",
             "Vì lực hút của Mặt Trời cũng lan đi đúng bằng tốc độ ánh sáng.",
             "Kết quả: lõi Mặt Trời hôm nay vẫn tỏa năng lượng y như một trăm nghìn năm trước."]
    for t in cases:
        j = " | ".join(tl.split_lines(t, 42))
        for bad in ("Mặt | Trời", "năng | lượng", "đúng | bằng", "y | như"):
            assert bad not in j, j


def test_split_lines_mars_trajectory_phrases():
    """Video bắn trúng Sao Hỏa: 'mỗi / giây', 'theo / dõi', 'uốn / cong', 'gần / ba mươi', 'từ / con số không'."""
    cases = ["Nhanh hơn Trái Đất chừng ba ki lô mét mỗi giây là đủ để vươn ra tới quỹ đạo Sao Hỏa.",
             "Những ăng ten khổng lồ trên Trái Đất theo dõi tàu liên tục, đo xem nó lệch bao nhiêu.",
             "Suốt chặng đường, tàu gần như tắt máy. Lực hút của Mặt Trời tự uốn cong đường bay.",
             "Trái Đất lao quanh Mặt Trời gần ba mươi ki lô mét mỗi giây, còn nhanh hơn Sao Hỏa.",
             "Nên tên lửa không phải đuổi Sao Hỏa từ con số không. Nó chỉ cần đẩy thêm một chút, rồi thả trôi."]
    for t in cases:
        j = " | ".join(tl.split_lines(t, 42))
        for bad in ("mỗi | giây", "theo | dõi", "uốn | cong", "gần | ba", "từ | con"):
            assert bad not in j, j


def test_split_lines_recording_voice_phrases():
    cases = [
        "Ngay cả một người dẫn chương trình phát thanh nổi tiếng nước Mỹ cũng kể:",
        "bạn nghe giọng mình bằng hai con đường cùng lúc.",
        "Vậy sao nhiều người ghét giọng ghi âm của mình?",
        "các nhà tâm lý học cho tám mươi người chấm điểm nhiều giọng nói,",
    ]
    out = [" | ".join(tl.split_lines(t, 42)) for t in cases]
    for bad, s in zip(["phát | thanh", "con | đường", "ghi | âm", "chấm | điểm"], out):
        assert bad not in s, s


def test_split_lines_blind_spot_phrases():
    cases = [
        "Chỗ chui ra rộng chừng một phẩy năm mi li mét,",
        "não vẫn tô kín chỗ trống bằng màu và đường nét xung quanh.",
        "vùng mù ấy đủ rộng để che gần chín Mặt Trăng tròn.",
    ]
    out = [" | ".join(tl.split_lines(t, 42)) for t in cases]
    for bad, s in zip(["phẩy | năm", "đường | nét", "chín | Mặt"], out):
        assert bad not in s, s


def test_split_lines_troxler_phrases():
    cases = [
        "màn hình điện thoại nhỏ làm hiệu ứng yếu hơn,",
        "Các nhà khoa học từng giữ cho hình đứng yên tuyệt đối trên mắt: chỉ sau vài giây,",
    ]
    out = [" | ".join(tl.split_lines(t, 42)) for t in cases]
    for bad, s in zip(["hiệu | ứng", "đứng | yên"], out):
        assert bad not in s, s


def test_short_cue_extends_into_following_silence():
    """Lời đếm ngắn ('Bắt đầu.') theo sau là đoạn im lặng: phụ đề được kéo vào khoảng lặng cho đủ 1 giây."""
    segs = [{"id": "A", "kind": "voice", "start_frame": 0, "speech_end_frame": 17, "end_frame": 17, "text": "Bắt đầu."},
            {"id": "B", "kind": "silent", "start_frame": 17, "end_frame": 150},
            {"id": "C", "kind": "voice", "start_frame": 150, "speech_end_frame": 177, "end_frame": 189, "text": "Còn mười lăm giây."}]
    assert tl._subtitle_limit(segs, 0) == 150
    assert tl._subtitle_limit(segs, 2) == 189
    cues = tl._subtitle_cues({**segs[0], "end_frame": tl._subtitle_limit(segs, 0)}, 30, 42, 2, 30)
    assert cues[-1]["end"] - cues[-1]["start"] >= 30


def test_split_lines_nose_phrases():
    cases = [
        "gần hơn cả khoảng cách gần nhất mà mắt có thể nhìn rõ.",
        "Nhưng lý do thứ ba mới làm các nhà khoa học tò mò nhất.",
        "giống gọng kính với người đeo kính lâu ngày.",
        "Bạn còn biết thứ gì não hay giấu đi nữa không?",
    ]
    out = [" | ".join(tl.split_lines(t, 42)) for t in cases]
    for bad, s in zip(["có | thể", "khoa | học", "đeo | kính", "giấu | đi"], out):
        assert bad not in s, s


def test_split_lines_window_phrases():
    cases = [
        "Vậy sao lại khoan thủng một lớp quan trọng như thế?",
        "giữ cho bạn như đang đứng trên một ngọn núi cao khoảng hai nghìn bốn trăm mét.",
        "Cửa sổ máy bay thật ra có ba lớp nhựa trong.",
    ]
    out = [" | ".join(tl.split_lines(t, 42)) for t in cases]
    for bad, s in zip(["quan | trọng", "ngọn | núi", "ba | lớp"], out):
        assert bad not in s, s


def test_split_lines_mirror_phrases():
    cases = [
        "Nhưng không ai có khuôn mặt đối xứng hoàn toàn.",
        "nên bản lật đã thành gương mặt quen thuộc của bạn.",
        "Có những điện thoại hiện hình xem trước như gương, nhưng bấm chụp xong,",
        "năm hai nghìn không trăm mười tám tính được: ở khoảng cách đó,",
        "Bạn chỉ đang nhìn mình theo chiều mà người khác vẫn thấy mỗi ngày.",
    ]
    out = [" | ".join(tl.split_lines(t, 42)) for t in cases]
    for bad, s in zip(["đối | xứng", "quen | thuộc", "xem | trước", "tính | được", "người | khác"], out):
        assert bad not in s, s


def test_split_lines_bike_phrases():
    s = " | ".join(tl.split_lines("đạp xe bốn tiếng sau khi học lại giúp nhớ bài lâu hơn là đạp ngay sau đó.", 42))
    assert "nhớ | bài" not in s, s


def test_split_lines_no_orphan_tu_in_year():
    # 'bảy mươi / tư,' để chữ 'tư' mồ côi (ban-do-vi-giac, 09/12/2026)
    lines = split_lines("Mãi tới năm một nghìn chín trăm bảy mươi tư, thí nghiệm mới cho thấy vị nào cũng nếm được khắp lưỡi.")
    assert all(not ln.startswith("tư") for ln in lines), lines


def test_split_lines_keeps_con_moi_and_kinh_be():
    # 'trúng con / mồi', 'kính / bể' tách đôi từ ghép (tom-tit-cu-dam, 10/12/2026)
    a = split_lines("Nhưng vì sao mỗi cú đấm lại trúng con mồi hai lần?")
    b = split_lines("một con tôm tít đã đấm thủng kính bể dày sáu li.")
    assert not any(ln.endswith(" con") for ln in a), a
    assert not any(ln.endswith(" kính") for ln in b), b


def test_split_lines_keeps_common_compounds():
    # 'chưa loài / nào', 'lặp / lại', 'toàn / bộ' (sua-bat-tu, 10/12/2026)
    for text, bad in (("Nhưng sứa bất tử làm được điều chưa loài nào làm được.", " loài"),
                      ("vòng quay ngược này có thể lặp lại mãi mãi.", " lặp"),
                      ("các nhà khoa học Tây Ban Nha giải mã toàn bộ gen của nó.", " toàn")):
        lines = split_lines(text)
        assert not any(ln.endswith(bad) for ln in lines), lines


def test_split_lines_keeps_koala_compounds():
    # 'song / song', 'vân / tay', 'riêng / biệt', 'không / hề', 'nhiều / nhất' (gau-tui-van-tay, 10/12/2026)
    for text, a, b in (("Vân tay là những đường gờ nhỏ chạy song song trên da đầu ngón.", "song", "song"),
                       ("Nhưng vì sao một con thú có túi lại có vân tay giống người?", "vân", "tay"),
                       ("Đường vân của gấu túi phức tạp và riêng biệt chẳng kém gì vân tay người.", "riêng", "biệt"),
                       ("họ hàng gần của nó như chuột túi lại không hề có vân tay.", "không", "hề"),
                       ("Theo bạn, vân tay giúp ích cho bạn nhiều nhất ở việc gì?", "nhiều", "nhất")):
        lines = split_lines(text)
        for x, y in zip(lines, lines[1:]):
            assert not (x.split()[-1].strip(",.?!").lower() == a and y.split()[0].lower() == b), lines


def test_split_lines_keeps_negative_numbers_and_months():
    # 'âm / bốn mươi lăm độ C', 'bảy / tháng' (ech-dong-bang, 10/12/2026)
    for text, last in (("Mùa đông ở đó có thể lạnh tới âm bốn mươi lăm độ C.", "âm"),
                       ("Có những ngày nhiệt độ không lên nổi âm ba mươi tư độ C.", "âm"),
                       ("Nếu được ngủ một giấc bảy tháng như ếch gỗ,", "bảy")):
        lines = split_lines(text)
        assert not any(ln.split()[-1] == last for ln in lines[:-1]), lines


def test_split_lines_keeps_hippo_compounds():
    # 'nắng / gắt', 'chống / nắng', 'gây / bệnh', 'ít / khi' (ha-ma-mo-hoi-do, 10/12/2026)
    for text, a, b in (("vậy mà nó vẫn sống được dưới nắng gắt châu Phi.", "nắng", "gắt"),
                       ("Chính màu đỏ ấy là lớp kem chống nắng của hà mã!", "chống", "nắng"),
                       ("Còn chất màu đỏ thì ngăn vi khuẩn gây bệnh sinh sôi,", "gây", "bệnh"),
                       ("Đó có thể là lý do vết thương của hà mã ít khi bị nhiễm trùng.", "ít", "khi")):
        lines = split_lines(text)
        for x, y in zip(lines, lines[1:]):
            assert not (x.split()[-1] == a and y.split()[0] == b), lines


def test_split_lines_keeps_shark_compounds():
    # 'chưa / từng', 'con / mắt', 'kem / chống' (ca-map-greenland, ha-ma-mo-hoi-do — 12/12/2026)
    for text, a, b in (("Trong cơ thể nó có một thứ chưa từng thay đổi, kể từ trước khi nó chào đời.", "chưa", "từng"),
                       ("Gợi ý: thứ đó nằm sâu bên trong con mắt bé xíu kia.", "con", "mắt"),
                       ("Chính màu đỏ ấy là lớp kem chống nắng của hà mã!", "kem", "chống"),
                       ("Năm một nghìn chín trăm chín mươi tám, vài con chim va vào một trạm ra đa ngay sau khi cất cánh.", "ngay", "sau")):
        lines = split_lines(text)
        for x, y in zip(lines, lines[1:]):
            assert not (x.split()[-1] == a and y.split()[0] == b), lines
