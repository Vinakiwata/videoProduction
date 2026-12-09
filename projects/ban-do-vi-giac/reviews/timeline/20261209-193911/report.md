# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-09T19:39:11+07:00 · **Chốt:** 2026-12-09T19:39:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:c98ea8360191` |
| `04_voice/voice_manifest.yaml` | `77359f32b46adcc5` |
| `02_design/storyboard.yaml` | `c424a0d68474fecf` |
| `01_script/script.yaml` | `1b33cc5ed24ccd7d` |
| `00_brief/brief.yaml` | `b61098446bcb99b8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 13 đoạn, 13 khung, 27 cue, 5 SFX; tổng 1249 khung = 41.633s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 17 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu bảng khung hình với giọng thật từng đoạn: không khung nào vào muộn hơn từ khoá > 0,5 s. Khung móc: áp phích lưỡi bốn vùng, chữ móc và nhãn loạt hiện sẵn ở khung 0, lời vào từ đầu (0–1,7 s). Cận thìa đường 1,8 s cùng 'Thử ngay đi'; Khỉ ngạc nhiên 3,3 s cùng 'vẫn thấy ngọt'; bảng 5,1 s; lưỡi đầy chấm 8,3 s cùng 'mọi vùng'; nụ vị 11,4 s; móc giữa bài 'từ đâu?' 14,6 s; 1901 16,5 s; biểu đồ 20,6 s cùng 'chênh lệch'; sách 1942 22,8 s (trả lời móc, kết câu khoảng 27 s); 1974 27,5 s; bình luận 32,2 s; tập sau 35,4 s; màn kết 37,8 s. 5 SFX đúng mốc phần tử. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Không dùng nhạc nền (music: [], theo quyết định của chủ dự án cho kênh); chỉ có giọng và 5 SFX tự tổng hợp (whoosh, 3 pop, click). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: breath_s 0,15, breath_scene_s 0,4, question_extra 0, tail_s 1,0 — nhịp thở ngắn hơn video trước để vào khung 35–42 s: tổng 41,63 s (1249 khung) trên giọng 38,2 s. Đọc phụ đề: ngừng 0,13 s giữa câu trong cảnh, 0,4 s giữa cảnh; câu ngắt bằng dấu hai chấm (S01-02) giữ khoảng ngắt của giọng; không câu nào dính liền. Chủ dự án nghe nhịp ở bản cuối. |
