# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T23:50:54+07:00 · **Chốt:** 2026-12-15T23:50:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:5946b9d0c232` |
| `04_voice/voice_manifest.yaml` | `4c77713586d90de3` |
| `02_design/storyboard.yaml` | `8b17a2030630c57f` |
| `01_script/script.yaml` | `6bdd5ed53157182b` |
| `00_brief/brief.yaml` | `e7750165805757c7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 16 khung, 24 cue, 7 SFX; tổng 1808 khung = 60.267s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 24 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (1808 khung = 60,27 s @30 fps, 16 khung hình, 24 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 + whoosh, lời ngay khung 0; 2,7 s sương + câu hỏi chính (pop Khỉ 3,3 s); 6,4 s chất thứ ba; 11,4 s khí cay + click; 14,6 s dao nén; 21,4 s chuột chũi; 26,4 s lựu đạn (pop Khỉ 26,8 s); 28,8 s mắt; 34,5 s nước mắt; 37,8 s hành không cay mắt (pop Khỉ 38,7 s); 42,7 s dao sắc; 46,7 s tủ lạnh + pop; 50,0 s câu kết; 52,5–53,5 s khoảng ngắt 1 s; 53,5 s dứa; 57,0 s màn kết, click 57,6 s. Phụ đề khớp lời. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp nhàng ngắt quãng như tập #2: breath 0,35 s giữa đoạn, 0,6 s giữa cảnh, đuôi 1,0 s. Câu hỏi chính ~5 s (đã kéo về trước giây 8 theo bài học tập #2); tiến hoá 21 s, con người 29 s, mẹo 43 s (71%); ngắt 1 s trước câu nối. |
