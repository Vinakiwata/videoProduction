# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-30T13:06:05+07:00 · **Chốt:** 2026-11-30T13:06:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:751d074ec8e6` |
| `04_voice/voice_manifest.yaml` | `dd319f6b0dbd7a65` |
| `02_design/storyboard.yaml` | `267fb8033001f7ee` |
| `01_script/script.yaml` | `87243fec5835333a` |
| `00_brief/brief.yaml` | `f6baec4d6655ccb2` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 20 đoạn, 24 khung, 93 cue, 18 SFX; tổng 2877 khung = 95.9s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 32 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-02-a hiện 3.7 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline và mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 0 s ảnh bìa + whoosh; 1,0 s cốc nước khi lời 'Thả một cây đinh thép' bắt đầu; 1,7 s đinh chạm nước + bubble trong cue đến 3,3 s ('nó chìm ngay').<br>- 3,9 s tàu trượt vào + whoosh đúng 'Vậy mà một con tàu thép'; khoảng 4,8 s 'hơn 200.000 tấn'; 7,5 s lưới máy bay + pop đúng cue 'bằng năm trăm chiếc máy bay' (7,57 s) — đã dời điểm tách từ 0,42 sang 0,53 vì trước đó pop sớm 0,8 s; Khỉ ngạc nhiên khoảng 9,8 s đúng 'lại nổi bồng bềnh'.<br>- 11,27 s thân tàu bí ẩn + click; 13,8 s ổ khoá đúng cue 'Và cuối video…' (13,8 s).<br>- 17,23 s tàu hạ xuống + whoosh đúng 'Khi tàu hạ xuống nước'; 21,47 s mũi tên lực đẩy; 25,87 s cân + pop nhẹ trong cue 'Ác-si-mét đã tìm ra lực đẩy ấy bằng đúng' (25,47 s).<br>- 32,47 s hai mũi tên đúng cue 'Tới khi lực đẩy bằng sức nặng' (32,57 s); 33,23 s 'bằng nhau: tàu nổi' + click.<br>- 38,4 s '195.000 m³' đúng cue 'chừng một trăm chín mươi lăm nghìn' (38,2 s); 40,9 s lưới bể bơi + pop đúng 'Nhiều cỡ bảy mươi tám bể bơi'.<br>- 47,97 s khối thép rơi + bubble trong cue '…chiếm quá ít nước, nên chìm' (47,23 s) — đã dời từ 0,7 sang 0,8.<br>- 56,23 s Khỉ thích lắm + pop trong câu chốt; 61,27 s 'tới vạch: dừng' + click đúng 'Chất hàng tới vạch ấy' (61,37 s).<br>- 70,3 s nước tràn khoang + bubble; 77,7 s tàu chúi + click đúng 'Tảng băng làm thủng'; 81,43 s viên giấy bạc chìm + bubble; 82,97 s thuyền đúng cue 'Gấp chính miếng ấy' (83,0 s) — đã dời điểm tách từ 0,37 sang 0,43; 85,17 s đồng xu + pop.<br>- 89,8 s Khỉ vui + pop đúng 'Bình luận cho Khỉ biết nhé' (89,73 s); 92,77 s nút THEO DÕI + click. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s; 0,9 s sau các ý lớn S01-03 (hai bí mật), S02-04 (tàu dừng lại và nổi), S03-05 (câu chốt), S04-02 (nước ngọt), S05-03 (thí nghiệm); 0,7 s trước CTA; đuôi sau CTA 1,0 s. Phụ đề 32 khối, cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm 'bên trong', 'hai bên', 'bao nhiêu', 'ngược lên' vào NO_BREAK và cho phép 'nghìn / mét khối' thay vì 'mét / khối' (test mới test_split_lines_ship_phrases, cả bộ 345 test xanh). Tổng 95,9 s, trong mục tiêu ≤ 100 s cho Shorts (bài học +10% nhịp thở áp đúng: giọng 82,4 s). |
