# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T07:12:08+07:00 · **Chốt:** 2026-12-08T07:12:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:ce33576ed515` |
| `04_voice/voice_manifest.yaml` | `a98e5856d40b9683` |
| `02_design/storyboard.yaml` | `f93c93c88948485e` |
| `01_script/script.yaml` | `a8dc5574c4fab8c2` |
| `00_brief/brief.yaml` | `c0fe847b84e940ee` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 13 đoạn, 13 khung, 41 cue, 6 SFX; tổng 1514 khung = 50.467s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 16 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-02-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết: không cue nào vào muộn hơn từ khoá > 0,5 s. Khung móc: mọi thứ hiện sẵn ở khung 0, lời vào ở 0,06 s. Đúng lúc: tim lớn có dấu hỏi 2,7 s cùng 'Lạ hơn nữa'; sơ đồ hai tim mang 6,0 s cùng 'Hai tim nhỏ', nhãn 'tim mang' 6,5 s, 'mang' 6,8 s ('hai lá mang' khoảng 7,2 s); tim lớn 9,67 s ('tim lớn ở giữa' khoảng 11,3 s — sơ đồ hiện từ đầu câu 'Máu ra khỏi mang', chấm máu chạy ra tay khớp cả câu); tim người / ba tim 13,73 s, nhãn 'bạch tuộc: 3 tim' 14,9 s ('còn bạch tuộc' khoảng 15,9 s); phun nước 18,47 s cùng 'Khi bơi'; nhịp tim phẳng + bò 23,43 s cùng 'Tim lớn ngừng đập', Khỉ ngạc nhiên 23,97 s ('ngừng đập' khoảng 24,0 s); giọt Cu 26,93 s cùng 'Còn máu xanh'; hồng cầu 28,63 s, Fe 29,5 s ('bằng sắt' khoảng 29,9 s); ống nghiệm 31,97 s, Khỉ đọc sách 32,9 s, 'có ô xy' 33,37 s ('gặp ô xy' khoảng 33,7 s), 'thiếu ô xy' 34,3 s (khoảng 35,0 s); biển sâu 37,03 s, nhiệt kế 37,9 s ('nước biển lạnh' khoảng 38,4 s); bong bóng 42,7 s, '3? 8? 100?' 43,1 s, Khỉ vui 43,7 s ('Bình luận một con số' khoảng 44,3 s); màn kết 46,6 s. 6 SFX gắn đúng lượt bật: whoosh 0 / 18,47 s, pop 6,0 / 23,97 / 43,7 s, click 47,33 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 6 SFX tự tổng hợp. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 50,47 s (1514 khung) trên giọng 43,0 s — sát mục tiêu 48 s (+5%). Không có ảnh bìa im lặng ở đầu: lời vào ở 0,06 s. Lặng gồm nhịp thở 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, 0,5 s sau câu hỏi S05-01, 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,14–0,48 s). Không chỗ hẫng: khoảng lặng dài nhất 0,8 s giữa cảnh có crossfade; không chỗ dồn. Phụ đề 16 cue đọc lại hết: ngắt sau dấu phẩy hoặc giữa cụm trọn nghĩa, không ngắt giữa từ ghép. |
