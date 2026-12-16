# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** dua-an-luoi
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-16T23:13:20+07:00 · **Chốt:** 2026-12-16T23:13:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:f75b5892a552` |
| `04_voice/voice_manifest.yaml` | `f06eb0f741b472f7` |
| `02_design/storyboard.yaml` | `5d8308473acff417` |
| `01_script/script.yaml` | `db9e393de80b4694` |
| `00_brief/brief.yaml` | `19086ca26c2fa2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 19 đoạn, 19 khung, 23 cue, 8 SFX; tổng 2391 khung = 79.7s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 31 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (2391 khung = 79,7 s @30 fps, 19 khung hình, 23 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 lưỡi + dứa, máy quay phóng, whoosh, lời ngay khung 0; 2,8 s so sánh tươi/hộp + pop; 7,4 s câu hỏi (pop Khỉ 8,1 s); 11,0 s lời hứa đĩa dứa; 15,3 s zoom_through vào kính lúp áo mưa (câu trả lời đầu tiên); 19,8 s lưới sợi đạm; 23,6 s kéo enzim; 29,1 s áo thủng + click (pop Khỉ 29,9 s); 34,5 s thịt bò qua kính lúp; 39,3 s ướp dứa + pop; 45,4 s nồi nấu; 48,2 s kéo duỗi; 53,3 s hộp vô hại; 57,6 s chảo nướng + pop; 63,0 s lưới dệt lại; 67,6 s lưỡi khép vòng; 70,9–71,9 s khoảng ngắt 1 s; 71,9 s chuối; 76,6 s màn kết, click 77,1 s. Phụ đề khớp lời. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp theo luật 16/12: breath 0,35 s giữa đoạn, 1,1 s khi chuyển vấn đề, đuôi 1,0 s. Câu hỏi chính 7,4 s, lời hứa 11,0 s, câu trả lời đầu tiên 15,3 s; ngắt 1 s trước câu nối. Tổng 79,7 s, trong khung 75–90 s. |
