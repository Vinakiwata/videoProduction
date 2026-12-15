# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T18:13:16+07:00 · **Chốt:** 2026-12-15T18:13:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:8df6c6d3bdee` |
| `04_voice/voice_manifest.yaml` | `99cecb4cbf0cf587` |
| `02_design/storyboard.yaml` | `5f77c1111fef4c9e` |
| `01_script/script.yaml` | `9a38f5b80c9da8fe` |
| `00_brief/brief.yaml` | `f37d6c79fe5481ca` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 14 đoạn, 14 khung, 23 cue, 8 SFX; tổng 1544 khung = 51.467s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 19 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (1544 khung = 51,47 s @30 fps, 14 khung hình, 23 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 + whoosh, lời bắt đầu ngay khung 0; 3,2 s 'cả trăm viên' + pop; 7,0 s câu hỏi chính 'góc vuông?' (pop Khỉ 7,5 s); 10,1 s lỗ vuông bị gạch + click; 13,6 s xương bị gạch; 16,1 s đoạn ruột cuối; 22,9 s bóng trong ruột (pop Khỉ ngạc nhiên 23,8 s); 28,0 s túi đất nặn; 31,6 s túi vuông; 34,6 s mặt cắt ruột + pop; 39,7 s wombat bên đá (pop Khỉ vui 40,8 s); 45,0–46,0 s khoảng ngắt 1 s không lời không chữ; 46,0 s teaser cá heo; 48,3 s màn kết, click nút 48,8 s. Phụ đề 19 cue khớp lời, không cắt cụm 'xăng ti mét', 'đất nặn', 'que kem'. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh): không có gì cần giảm âm hay ghi giấy phép. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp chậm chủ dự án chốt: breath 0,25 s giữa đoạn, 0,45 s giữa cảnh, không cộng thêm sau câu hỏi, đuôi 1,0 s sau CTA. Câu hỏi chính ở 7,0 s; manh mối từ 16 s, lời giải bằng ví dụ túi đất nặn từ 28 s (55%); khoảng ngắt 1 s trước teaser theo yêu cầu 15/12. |
