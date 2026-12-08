# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-08T08:08:19+07:00 · **Chốt:** 2026-12-08T08:08:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:3e688c511e72` |
| `04_voice/voice_manifest.yaml` | `cc7c194d67ce4128` |
| `02_design/storyboard.yaml` | `349e0b2332f4bbbe` |
| `01_script/script.yaml` | `e971bb8159e80b4b` |
| `00_brief/brief.yaml` | `152ee762582b93ce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 15 đoạn, 17 khung, 35 cue, 8 SFX; tổng 1209 khung = 40.3s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 12 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Nhãn AI "Giọng đọc tạo bằng AI" ở S05-02-a hiện 3.9 giây theo mốc thật của timeline (≥ 2). |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng cue (khung) với giọng thật từng đoạn, ước vị trí từ khoá theo âm tiết: không cue nào vào muộn hơn từ khoá > 0,5 s. Khung móc: bạn nhỏ, gợn sóng âm và chữ móc hiện sẵn ở khung 0, lời vào từ đầu. Đúng lúc: cảnh gần ở giữa câu móc (khoảng 1,1 s); loa và 'bật tiếng lên!' 2,5 s cùng 'Bật tiếng lên'; dấu hỏi 4,07 s, Khỉ thắc mắc 4,17 s ('bạn nghe ra chữ gì' khoảng 4,1 s); lượt 1 + giọng nhiễu 5,13 s ngay sau dấu hỏi, trong đoạn im 1,6 s không phụ đề; thẻ 'Hôm nay trời đẹp quá' bật 6,93 s ở 'đọc dòng chữ này'; lượt 2 + giọng nhiễu 8,7 s; hai dải y nguyên 10,3 s ở 'Rõ hơn hẳn', nhãn 10,57/11,13 s; thẻ 'Hôm nay tôi mệt quá' 14,03 s ở 'đọc dòng này'; lượt 3 + giọng nhiễu 16,0 s; bịt tai 17,6 s, Khỉ ngạc nhiên 18,5 s ('tôi mệt' khoảng 18,6 s); 'câu thật:' 21,03 s, thẻ câu thật 21,27 s; dấu tích 22,63 s cùng lúc giọng đọc 'Hôm nay trời đẹp quá'; sơ đồ xoá chi tiết 24,53 s, 'chỉ còn nhịp' 25,63 s (khoảng 26,4 s); não lấp chỗ trống 28,07 s; bong bóng 33,1 s, câu hỏi trong bong bóng 33,27 s, Khỉ vui 33,9 s ('Bình luận cho Khỉ' khoảng 34,7 s); màn kết 36,37 s. 8 SFX gắn đúng lượt bật: whoosh 0 s, pop 4,17 / 18,5 / 33,9 s, ba lần giọng nhiễu 5,13 / 8,7 / 16,0 s, click 37,1 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng, 5 SFX tự tổng hợp và 3 lần giọng nhiễu tạo từ đoạn S03-05. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,4, breath_scene_s 0,8 (giữa cảnh), question_extra_s 0,1, tail_s 1,0. Tổng 40,3 s (1209 khung) trên giọng 34,8 s + 3 đoạn im 1,6 s — đúng mục tiêu 40 s. Không có ảnh bìa im lặng ở đầu: lời vào từ khung 0. Ba đoạn im 1,6 s là lượt nghe (giọng nhiễu dài 1,1 s + 0,5 s để người xem nghĩ). Lặng khác: nhịp thở 0,4 s sau mỗi đoạn, 0,8 s giữa cảnh, 0,5 s sau câu hỏi, 1 s đuôi. Ngừng trong câu giữ nguyên theo giọng (0,02–0,52 s). Không chỗ hẫng, không chỗ dồn. Phụ đề 12 cue đọc lại hết: ngắt sau dấu phẩy, dấu hỏi hoặc giữa cụm trọn nghĩa; không cue nào trong ba đoạn im (không lộ đáp án). |
