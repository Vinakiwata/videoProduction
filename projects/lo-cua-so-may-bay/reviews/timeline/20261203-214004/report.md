# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-03T21:40:04+07:00 · **Chốt:** 2026-12-03T21:40:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:9a01ecddedd1` |
| `04_voice/voice_manifest.yaml` | `246642a4bd83d8e0` |
| `02_design/storyboard.yaml` | `eab53c9a6374e831` |
| `01_script/script.yaml` | `26b1b0fd03f7a119` |
| `00_brief/brief.yaml` | `d9ee2f401179c597` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 31 khung, 80 cue, 6 SFX; tổng 3630 khung = 121.0s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 42 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-04-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết trên thời lượng đo được: không cue nào vào muộn hơn từ khoá > 0,5 s. Đúng lúc: vòng vàng khoanh lỗ S01-01 bật 4,6 s ('một lỗ thủng nhỏ xíu' bắt đầu khoảng 4,2 s); vòng khoanh lỗ ở 'nhưng nó giữ bạn an toàn' 10,27 s (câu bắt đầu khoảng 10,0 s); nhãn '2.400 m' 23,03 s ('hai nghìn bốn trăm mét' khoảng 23,5 s, vào sớm để mắt kịp nhìn); chữ 'mỗi ô cỡ tờ A4' 28,37 s, Khỉ ngạc nhiên 31,27 s ('hơn ba trăm ki lô gam' khoảng 31,5 s); '1954: máy bay Comet' 36,27 s cùng đầu câu; 'nứt từ góc ô cửa vuông' 40,3 s; 'chìa khoá!' 49,63 s; nhãn lớp trong 55,17 s, lớp ngoài 59,5 s, lớp giữa 62,63 s — mỗi nhãn cùng đầu câu nói về lớp đó; 'sao lại khoan thủng?' 66,83 s; nhãn 'khe' 70,43 s; khiên 81,83 s, Khỉ thích lắm 83,33 s ở 'tấm khiên dự phòng'; 'gánh thay' 87,73 s ('lập tức gánh thay' khoảng 87,4 s); 'an toàn/hỏng trước' 92,07 s; 'không phải lỗi!' 101,6 s; khiên 'khoan có chủ đích' 103,33 s cùng 'Người ta khoan nó'; bình luận 113,77 s, Khỉ vui 114,53 s; màn kết 117,0 s. 6 SFX gắn đúng lượt bật: whoosh 0 s và 1 s, pop 31,27 / 81,83 / 114,53 s, click 117,9 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 6 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 121,0 s (3630 khung) trên giọng 108,9 s — vượt mục tiêu 110 s 10% (trong ±15%); lặng gồm 1 s ảnh bìa, nhịp thở 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, 0,9 s sau câu hỏi S03-05 (câu nhử, để người xem kịp tự hỏi) và 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,42–0,5 s). Không chỗ hẫng: khoảng lặng dài nhất 0,9 s; không chỗ dồn. Phụ đề 80 cue đọc lại hết; đã thêm 3 cặp không ngắt (quan trọng, ngọn núi, ba lớp) kèm test test_split_lines_window_phrases. |
