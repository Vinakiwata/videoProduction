# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-11-29T18:40:23+07:00 · **Chốt:** 2026-11-29T18:40:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:824eaeb7649a` |
| `04_voice/voice_manifest.yaml` | `3108bb184d3dec82` |
| `02_design/storyboard.yaml` | `d2436cd522d8924b` |
| `01_script/script.yaml` | `0fcf554b4f916a19` |
| `00_brief/brief.yaml` | `62ac65dd2bcf5a18` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 24 đoạn, 25 khung, 91 cue, 11 SFX; tổng 3412 khung = 113.733s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 39 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S07-02-a hiện 4.0 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (đầu đoạn trong timeline và mốc phụ đề ngắt theo lặng thật). Không cue nào vào muộn quá 0,5 giây so với từ khoá:<br>- 2,67 s nhãn % + pop, 2,43 s chữ 'Black Friday = Thứ Sáu Đen' — cue phụ đề 'giảm giá / Black Friday, nghĩa là Thứ Sáu Đen' 2,07–5,73 s.<br>- 6,57 s mây đen, 6,93 s lịch đen đúng 'Nhưng màu đen…' (6,33 s); 9,40 s Khỉ thắc mắc giữa câu hỏi 'Sao một ngày…' (8,17–11,27 s).<br>- 15,63 s mực đỏ, 16,83 s mực đen đúng 'tiền lãi bằng mực đen' (16,90 s).<br>- 21,20 s ô tháng cuối hoá đen đúng 'chuyển sang có lãi' (cue 19,93–23,27 s).<br>- 27,43 s mốc '1981' + pop nhẹ đúng 'một nghìn chín trăm tám mươi mốt' (26,53–29,80 s).<br>- 30,70 s mây sét + whoosh đầu S03-01; 36,97 s ngày tháng trên lịch cũ đúng 'hai mươi bốn tháng chín năm một nghìn tám trăm sáu mươi chín' (36,50 s).<br>- 42,13 s đường giá lên đúng 'đẩy giá vàng lên cao'; 47,17 s giá sụp + whoosh đúng 'Giá sụp' (46,93 s).<br>- 52,67 s nhãn 'Philadelphia' trước tên thành phố; 59,33 s đoàn xe + whoosh đúng 'Hôm sau, người ngoại ô đổ về' (59,20 s).<br>- 63,13 s bóng bầu dục đúng 'trận bóng bầu dục'; 65,70 s đám đông đúng 'vỉa hè chật ních' (cue 65,30 s).<br>- 70,93 / 71,37 / 71,90 s ba biểu tượng đúng 'tắc đường, tai nạn và trộm vặt' (cue 70,07–72,83 s).<br>- 74,53 s Khỉ ngạc nhiên + pop đúng 'một ngày tồi tệ'.<br>- 81,27 s dấu X + pop nhẹ đúng 'nhưng chẳng ai gọi theo' (cue kết 82,70 s).<br>- 90,70 s quả địa cầu đúng 'rồi tới nhiều nước khác'.<br>- 97,60 s X tin đồn + pop nhẹ đúng 'Điều này cũng sai' (97,37 s).<br>- 105,50 / 106,07 / 106,63 s ba biểu tượng đúng 'kẹt xe, chen lấn và những người cảnh sát'; 107,67 s Khỉ thích + pop cuối câu; 110,57 s nút + click giữa lời CTA.<br>11 SFX trong 113,7 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | breath_s: giữa câu liền mạch 0,6 s (phần lớn đoạn); sau câu hỏi móc S01-02 1,0 s; sau các ý lớn S02-04 (lật lời giải thích sổ sách), S03-04 (giá vàng sụp), S05-03 (lan ra thế giới), S06-02 (bác tin đồn) 0,9 s; S04-05 breath 0 nối đoạn lặng S04-06 0,6 s để 'ngày tồi tệ' ngấm; trước CTA 1,0 s; đuôi sau CTA 1,0 s. Phụ đề 39 cue, cắt đúng nhịp ngừng thật. Không ngắt giữa cụm: thêm vào luật 'nước Mỹ', 'cái tên', 'màu đen', 'cảnh sát', 'gắn với', 'đô la', số 'mốt/lăm', 'tháng + số', và không để dòng chỉ một từ ngắn (test mới). Còn một chỗ ngắt trong dãy số dài 'khoảng năm một nghìn chín trăm / tám mươi mốt' do cụm dài hơn một dòng — vẫn đọc được. Tổng 113,73 s, trong ±15% của 100 s và dưới giới hạn cả ba nền tảng. |
