# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** sua-bat-tu
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-10T11:43:47+07:00 · **Chốt:** 2026-12-10T11:43:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:37050d38e4bd` |
| `04_voice/voice_manifest.yaml` | `584acf9efbad95ae` |
| `02_design/storyboard.yaml` | `3e4c7a4972d1dbce` |
| `01_script/script.yaml` | `4616102df6533960` |
| `00_brief/brief.yaml` | `908028a49805a2ff` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 30 đoạn, 30 khung, 44 cue, 5 SFX; tổng 3184 khung = 106.133s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 40 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng 30 khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc có chữ và nhãn loạt ở khung 0, lời vào từ đầu. Mốc chính: sơ đồ quay ngược 2,2 s; bể sứa 5,7 s, Khỉ ngạc nhiên 6,07 s; móng tay út 7,9 s; câu hỏi 1 ở 26,2 s (Khỉ thắc mắc 26,63 s), trả lời 29,1–49,7 s; câu hỏi 2 ở 53,4 s, trả lời 55,7–66 s; gen 66,0 s; câu hỏi 3 ở 79,6 s, trả lời 81,4–95 s; lời mời 95,5 s (Khỉ vui 96,43 s); gấu túi 100,4 s; màn kết 103,0 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 5 SFX tự tổng hợp (whoosh, 3 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,3, breath_scene_s 0,6, question_extra 0, tail_s 1,0: tổng 106,13 s (3184 khung) trên giọng 95,0 s, trong khung 90–120 s chủ dự án chọn. Đọc 44 cue phụ đề: đã sửa bộ ngắt dòng để không tách 'lặp / lại', 'toàn / bộ', 'đại / dương', 'giống hệt / nhau' (thêm cặp không ngắt + test); ngắt sau dấu câu. Còn 'chưa / loài nào' là ngắt cụm chấp nhận được. Chủ dự án nghe nhịp ở bản cuối. |
