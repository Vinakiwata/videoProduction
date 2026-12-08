# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T14:42:49+07:00 · **Chốt:** 2026-11-29T14:42:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:05991bbc7f66` |
| `04_voice/voice_manifest.yaml` | `f007e57eb78e76b4` |
| `02_design/storyboard.yaml` | `74297b65405e8f36` |
| `01_script/script.yaml` | `6bb041854d187688` |
| `00_brief/brief.yaml` | `5da9e63a441015ce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 25 đoạn, 27 khung, 89 cue, 9 SFX; tổng 3521 khung = 117.367s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 40 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S07-02-a hiện 3.8 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline và mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 3,37 s '400 tấn' + pop: cue phụ đề đầu kết ở 4,30 s sau 'gần bốn trăm tấn,'; khối ô tô 3,67 s, nhãn 'bằng hơn 300 ô tô' 3,77 s, ngay trước cụm 'bằng hơn ba trăm' (4,30 s).<br>- 6,53 s máy bay ngóc mũi + 'Vì sao?' đúng 'Vậy mà nó vẫn bay được' (6,27 s); Khỉ thắc mắc 7,70 s đúng 'Vì sao vậy?'.<br>- 11,0 s mũi tên nâng / 11,73 s sức nặng, đúng 'mạnh bằng sức nặng' (cue 12,07 s).<br>- 15,17 s ô tô + whoosh đúng đầu S02-01; 20,73 s mũi đẩy tay, đúng 'bị gió đẩy bật lên' (cue kết 21,60 s).<br>- 27,10 s dòng khí + whoosh, 28,47 s khí xuống đúng 'chúc xuống phía sau'.<br>- 36,43 s lực nâng + pop đúng 'Đó là lực nâng' (cue 35,70–38,33 s).<br>- 45,13 s đường hiểu lầm đúng 'khí trên cánh đi đường dài hơn' (S04-02 bắt đầu 44,57 s); 51,37 s dấu X + pop nhẹ đúng 'không hề gặp lại nhau' (S04-03 50,93 s); 53,57 s chấm thực tế đúng 'Khí trên cánh chạy nhanh hơn thế nhiều' (cue 52,77 s).<br>- 80,90 s cột 90 km/h đúng 'Chạy chín mươi' (cue 81,00 s).<br>- 86,73 s máy bay chạy đà + whoosh, 87,43 s 'gần 300 km/h' (cue 86,20–89,27 s).<br>- 91,87 s cánh tà đúng 'thả cánh tà'; 94,17 s lực nâng đúng 'để thêm lực nâng'.<br>- 102,43 s chữ 'động cơ chỉ đẩy tới', 103,23 s mũi đẩy đúng 'Chúng chỉ đẩy máy bay lao tới' (cue 103,13 s); 104,53 s mũi nâng đúng 'việc nâng là của đôi cánh'.<br>- 111,43 s Khỉ vui + pop cuối câu tóm tắt; 114,37 s nút + click giữa lời CTA.<br>Có 9 SFX trong 117,4 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | timeline.yaml có music: []. Kênh không dùng nhạc nền (chủ dự án chốt 'Không dùng nhạc' ở Tool 09), nên không có ducking, nguồn hay giấy phép để kiểm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s (phần lớn đoạn); sau câu hỏi móc S01-01 0,7 s; sau các ý lớn S01-02 (bài toán 4 triệu N), S02-03 (cánh chếch lên), S03-03 (lực nâng), S05-04 (cánh tà), S06-02 (động cơ chỉ đẩy) 0,9 s; S04-07 breath 0 nối đoạn lặng S04-08 0,6 s (74,43–75,03 s) để hình hai cách nhìn ngấm. Đuôi sau CTA 1,0 s. Phụ đề 40 cue, cắt đúng nhịp ngừng thật (vd. 4,300 / 12,067 / 35,700 / 52,767 / 81,000 / 103,133 s). Không ngắt giữa cụm: đã thêm vào luật 'sức nặng', 'không phải', 'lực nâng', 'lực đẩy', 'động cơ' (test mới), nên các dòng 'sức nặng của nó…', 'không phải hai lực,' liền mạch. Tổng 117,37 s, trong ±15% của 110 s và dưới giới hạn cả ba nền tảng. |
