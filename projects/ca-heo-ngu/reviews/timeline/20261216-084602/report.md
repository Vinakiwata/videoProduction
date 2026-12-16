# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-16T08:46:02+07:00 · **Chốt:** 2026-12-16T08:46:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:ea8323bbaba8` |
| `04_voice/voice_manifest.yaml` | `b57e446d5d363245` |
| `02_design/storyboard.yaml` | `742b9b3b0728ae13` |
| `01_script/script.yaml` | `2c9d14b7d10403d9` |
| `00_brief/brief.yaml` | `44d1b0a9b7d279a0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 15 đoạn, 15 khung, 22 cue, 6 SFX; tổng 1737 khung = 57.9s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 22 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (1737 khung = 57,9 s @30 fps, 15 khung hình, 22 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 + whoosh, lời ngay khung 0; 3,9 s sóng âm 15 ngày, câu hỏi chính 'Vậy nó ngủ lúc nào?' ~7 s (pop Khỉ 4,8 s); 8,9 s đồng hồ 8 tiếng; 14,1 s bãi cát + click; 18,2 s một mắt mở (pop Khỉ 19,0 s); 22,7 s não chia đôi; 26,9 s mắt canh chừng; 30,4 s đổi ca; 34,2 s xe khách; 39,5 s ngoi thở; 43,7 s mẹ con (pop Khỉ 44,4 s); 47,8 s trăng; 51,0–52,0 s khoảng ngắt 1 s; 52,0 s hồng hạc; 54,7 s màn kết, click 55,2 s. Phụ đề khớp lời. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp nhàng ngắt quãng: breath 0,35 s giữa đoạn, 0,6 s giữa cảnh, đuôi 1,0 s. Câu hỏi chính ~7 s (trước giây 8); manh mối 18 s (31%), cơ chế 22,7–34 s, lời giải ví dụ lái xe từ 34 s (59%); ngắt 1 s trước câu nối. |
