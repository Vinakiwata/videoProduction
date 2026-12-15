# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T23:11:04+07:00 · **Chốt:** 2026-12-15T23:11:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:95c769169862` |
| `04_voice/voice_manifest.yaml` | `a78f22392d115eb8` |
| `02_design/storyboard.yaml` | `2118c57852d060f3` |
| `01_script/script.yaml` | `8c3aa834954e10d6` |
| `00_brief/brief.yaml` | `fbcc98886eb393c3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 16 khung, 24 cue, 8 SFX; tổng 1909 khung = 63.633s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 24 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (1909 khung = 63,63 s @30 fps, 16 khung hình, 24 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 + whoosh, lời ngay khung 0; 4,3 s ống thông + pop; 9,5 s câu hỏi chính 'mùi từ đâu?' (pop Khỉ 9,9 s); 12,0 s mìn hai ngăn; 17,0 s vỡ vách + click; 22,4 s sâu trong đất; 25,7 s cắn là nổ (pop Khỉ 26,5 s); 30,3 s vào máu; 34,4 s phổi; 37,6 s cả ngày sau (pop Khỉ 38,5 s); 42,8 s đập rồi chờ; 48,1 s táo + pop; 52,1 s câu kết; 55,6–56,6 s khoảng ngắt 1 s; 56,6 s hành; 60,4 s màn kết, click 60,9 s. Phụ đề khớp lời. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo dặn 15/12 'nhịp nhàng, ngắt quãng': breath 0,35 s giữa đoạn, 0,6 s giữa cảnh (dài hơn mức 0,25/0,45 thường dùng), đuôi 1,0 s. Câu hỏi chính 9,5 s (muộn hơn mốc 7–8 s vì nhịp chậm hơn — đánh đổi chủ dự án yêu cầu, ghi vào báo cáo); tự vệ 22 s, con người 30 s, mẹo 43 s (67%); ngắt 1 s trước câu nối. |
