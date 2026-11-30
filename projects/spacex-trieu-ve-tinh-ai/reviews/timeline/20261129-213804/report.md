# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T21:38:04+07:00 · **Chốt:** 2026-11-29T21:38:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:a211981b3980` |
| `04_voice/voice_manifest.yaml` | `f713d43d78c13fdc` |
| `02_design/storyboard.yaml` | `47491c15086441f2` |
| `01_script/script.yaml` | `50fbde90c412c7a9` |
| `00_brief/brief.yaml` | `ce04b11e88643a5a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 22 đoạn, 25 khung, 92 cue, 11 SFX; tổng 3402 khung = 113.4s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 40 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-02-a hiện 3.8 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật bản 2 (đầu đoạn trong timeline và mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 0 s ảnh bìa + whoosh; 1,20 s 'máy tính… lên vũ trụ?!'; 2,60 s nhà kho bay lên + whoosh trong cue 'có người định đưa cả trung tâm dữ liệu lên vũ trụ' (2,67–4,97 s); 3,77 s Khỉ ngạc nhiên.<br>- 5,57 s giấy phép đúng 'Và ngày hai mươi lăm…'; 7,23 s con dấu + pop trong cue 'nước Mỹ đã bật đèn xanh' (5,57–8,73 s); 8,63 s tên lửa, 8,83 s 'SpaceX: 1 triệu vệ tinh', 9,97 s vành vệ tinh trong cue 'cho phép SpaceX phóng tới một triệu vệ tinh' (8,73–12,03 s).<br>- 12,87 s ổ khoá đúng 'Nhưng có một chuyện…'; 14,23 s 'bài toán khó nhất?' đúng cue 14,10 s.<br>- 18,17 s '1 triệu lớn cỡ nào?'; 19,67 s khối + 'Starlink: 10.000' đúng 'Starlink' (19,27 s).<br>- 24,10 s lưới 100, 24,47 s '× 100' + pop trong cue 'gấp một trăm lần' (24,03–25,43 s).<br>- 26,03 s vệ tinh, 26,33 s '175 kW'; 28,97–30,13 s nhà máy điện Việt Nam rồi hai cụm, 30,37 s 'gấp đôi!' + pop nhẹ trong cue 'là gấp đôi tất cả nhà máy điện' (29,80 s).<br>- 34,30 s 'AI rất đói điện', 35,00 s đồng hồ điện trong cue 'Vì trí tuệ nhân tạo rất đói điện' (33,27–36,73 s); 38,77 s hàng nhà, 39,07 s '100.000 hộ' trong cue 'dùng điện bằng cả trăm nghìn hộ' (37,33–41,37 s); 41,63 s giọt nước đúng 'nhiều nước để làm mát' (41,37 s).<br>- 43,67 s ngày đêm; 45,47 s 'nắng gần như liên tục' đúng 'tấm pin mặt trời' (45,83 s).<br>- 50,20 s 'AI đã chạy trên quỹ đạo', 50,57 s vệ tinh nhỏ bay vào đúng 'một vệ tinh nhỏ' (49,83 s); 53,23 s lời chào + pop trước 'Xin chào, người Trái Đất!' (54,73 s), sớm chứ không muộn.<br>- 57,60 s 'vũ trụ lạnh, dễ làm mát?', 58,23 s nhiệt kế, 59,27 s Khỉ thắc mắc + pop nhẹ đúng 'chắc làm mát dễ lắm'.<br>- 61,83 s 'Sai!' + pop nhẹ đúng lời 'Sai!'; 62,43 s hai ô, 62,80 s 'chân không: nhiệt bị kẹt'.<br>- 66,33 s phích đúng 'Giống như cái phích'.<br>- 70,17 s tản nhiệt; 74,30 s '1 MW cần khoảng 1.600 m²' đúng cue 74,00 s; 75,47–75,87 s '4 sân' và sân bóng rổ trước 'gần bằng bốn sân bóng rổ' (76,53 s).<br>- 78,93 s quỹ đạo đúng 'Rồi còn va chạm'; 81,00 s '10.000 lần' trước lời 'mười nghìn lần' (81,93 s).<br>- 85,00 s biển phản đối + '3 bên phản đối' đúng cue 84,70 s; 87,57 s câu chê + pop nhẹ đúng 'Amazon còn chê' (87,70 s).<br>- 91,17 s dòng thời gian + 'giấy phép có điều kiện' đúng cue 91,03 s; 94,13 s mốc 2033 trong cue 'năm hai nghìn không trăm ba mươi ba' (92,50–95,50 s); 95,83 s mốc 2040 trong cue 95,50–97,90 s.<br>- 98,63 s kế hoạch + 'chưa duyệt' đúng cue 98,50 s.<br>- 101,83 s Trái Đất; 102,83 s 'giấc mơ quá lớn?'; 106,00 s 'SpaceX', 106,80 s 'Amazon' đúng lúc gọi tên trong cue 104,97–108,57 s; 107,37–107,57 s bình luận, Khỉ vui + pop đúng 'Bình luận cho Khỉ'; 109,27 s logo; 110,20 s nút THEO DÕI + click giữa lời CTA (109,27–112,40 s).<br>11 SFX trong 113,4 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s (phần lớn đoạn); sau bí mật để dành S01-03 0,9 s; sau ý lớn S02-04 (gấp đôi điện Việt Nam), S04-04 (4 sân bóng rổ), S05-04 (chưa duyệt) 0,9 s; sau lời chào S03-04 1,0 s; S04-01 0,7 s trước 'Sai!'; S02-02 breath 0 nối đoạn lặng S02-03 0,6 s để '× 100' ngấm; S06-01 0,7 s trước CTA; đuôi sau CTA 1,0 s. Phụ đề 40 cue, cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm vào luật 'dữ liệu', 'trung tâm', 'trung tâm dữ liệu', 'Việt Nam' (test test_split_lines_spacex_phrases mở rộng). Tổng 113,4 s, trong ±15% của 100 s và dưới giới hạn cả ba nền tảng. |
