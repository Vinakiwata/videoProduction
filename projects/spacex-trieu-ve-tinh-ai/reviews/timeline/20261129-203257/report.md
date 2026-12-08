# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T20:32:57+07:00 · **Chốt:** 2026-11-29T20:32:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:542a140a1bd7` |
| `04_voice/voice_manifest.yaml` | `cfa41cfb4fdaf2fb` |
| `02_design/storyboard.yaml` | `5e71494f470bd1f0` |
| `01_script/script.yaml` | `fbe4d1eb19a56215` |
| `00_brief/brief.yaml` | `d4d745f744853dbc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 20 đoạn, 21 khung, 74 cue, 7 SFX; tổng 3166 khung = 105.533s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 37 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S06-02-a hiện 3.8 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline và mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 0 s ảnh bìa + whoosh; 1,00 s giấy phép đúng lời đầu; 2,57 s con dấu + pop trong cue 'cho phép SpaceX' (2,40–5,77 s); 3,63 s tên lửa, 4,07 s vành vệ tinh dày đúng 'một triệu vệ tinh lên quỹ đạo'.<br>- 6,37 s vệ tinh, 6,83 s wifi gạch đúng 'Không phải để phát internet' (6,37 s); 8,73 s chip AI đúng 'trí tuệ nhân tạo' (cue 7,97–10,57 s).<br>- 13,30 s Trái Đất đúng 'Một triệu nhiều cỡ nào?'; 15,23 s vệ tinh thưa + nhãn đúng 'mười bảy nghìn' (15,67 s).<br>- 18,27 s khối nhỏ, 19,00 s lưới 60 khối, 19,93 s Khỉ ngạc nhiên + pop trong cue 'gấp gần sáu mươi lần' (18,20–21,33 s).<br>- 21,93 s quỹ đạo, 22,33 s nhãn Starmind đúng 'Chúng mang tên Starmind'.<br>- 26,93 s nhà kho đúng 'Trung tâm dữ liệu là những nhà kho'; 29,67 s điện thoại hỏi đúng 'nơi trí tuệ nhân tạo chạy' (29,47 s); 32,83 s cột điện, 34,07 s giọt nước đúng 'nhiều nước để làm mát'.<br>- 36,20 s ngày đêm đúng 'Còn trên quỹ đạo'; 38,67 s nhãn nắng đúng 'tấm pin mặt trời…' (38,33 s).<br>- 42,97 s vệ tinh; 46,17 s laser nối trong cue 'tia la de' (45,77–47,67 s).<br>- 48,63 s nhiệt kế đúng 'Nhưng có một cái bẫy'; 49,87 s Khỉ thắc mắc + pop nhẹ đúng 'không hề lạnh'.<br>- 52,43 s toả nhiệt đúng 'Chân không…'; 55,67 s nhãn bức xạ đúng 'toả nhiệt thành bức xạ' (54,90 s).<br>- 59,50 s so sánh tản nhiệt đúng 'Ước tính'; 63,37 s bốn sân bóng rổ trong cue 'rộng gần bằng bốn sân bóng rổ' (62,27–65,73 s).<br>- 66,33 s va chạm đúng 'Rồi còn chuyện va chạm'; 68,40 s nhãn '×10.000' vào trước 'mười nghìn lần' (69,40 s), sớm chứ không muộn.<br>- 72,43 s ba bên phản đối đúng 'Amazon, Viasat…'; 75,70 s kế hoạch + pop nhẹ đúng 'Kế hoạch xử lý' (75,40 s).<br>- 80,37 s dòng thời gian đúng 'Giấy phép cũng có hạn'; 82,37–83,63 s mốc 2033 trong cue 81,57–84,83 s; 84,47–85,47 s mốc 2040 trong cue 84,83–87,30 s.<br>- 88,20 s 'có điều kiện'; 90,73 s ba câu hỏi đúng 'Giá phóng' (90,80 s).<br>- 94,73 s Trái Đất + vành vệ tinh; 98,00 s bình luận, 99,20 s Khỉ vui + pop đúng 'Bình luận cho Khỉ biết nhé'; 101,40 s logo; 102,33 s nút THEO DÕI + click giữa lời CTA (101,40–104,53 s).<br>7 SFX trong 105,5 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s (phần lớn đoạn); sau câu móc S01-02 1,0 s; sau các ý lớn S02-04 (Starmind/độ cao), S03-04 (laser), S04-05 (phản đối), S05-02 (có điều kiện) 0,9 s; S02-02 breath 0 nối đoạn lặng S02-03 0,6 s để con số 'sáu mươi lần' ngấm; S06-01 0,7 s trước CTA; đuôi sau CTA 1,0 s. Phụ đề 37 cue, cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm vào luật 'mỗi khi', 'ranh giới', 'ngày và đêm', 'quỹ đạo', 'hết hạn', 'ở trên', 'hai nghìn không trăm', và ngắt được trước 'ở', 'cũng', 'dọc' (test mới test_split_lines_spacex_phrases, cả bộ 341 test xanh). Tổng 105,53 s, trong ±15% của 100 s và dưới giới hạn cả ba nền tảng. |
