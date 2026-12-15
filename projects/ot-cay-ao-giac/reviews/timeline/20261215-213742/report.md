# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-15T21:37:42+07:00 · **Chốt:** 2026-12-15T21:37:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:6a6d34febf35` |
| `04_voice/voice_manifest.yaml` | `05cd6d216725f432` |
| `02_design/storyboard.yaml` | `33e61ce21e2330f8` |
| `01_script/script.yaml` | `157ed4e9eea00c50` |
| `00_brief/brief.yaml` | `22af51d5610efcce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 19 đoạn, 19 khung, 27 cue, 8 SFX; tổng 2155 khung = 71.833s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 29 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu cue với giọng thật (2155 khung = 71,83 s @30 fps, 19 khung hình, 27 cue). Không cue nào vào muộn quá 0,5 s so với từ khoá: 0 s khung 0 + whoosh, lời ngay khung 0; 3,3 s chim + pop; 6,1 s câu hỏi chính 'lừa não?' (pop Khỉ 6,4 s); 8,1 s công tắc báo nóng; 12,3 s chìa khoá giả + click; 17,0 s Nobel; 21,3 s chuột hay chim; 25,2 s chuột né chim ăn; 29,4 s chim gieo hạt; 33,1 s vị cay là vũ khí (pop Khỉ 33,9 s); 37,8 s hơn 2 tỷ người; 42,2 s tàu lượn; 47,3 s mê cái bẫy (pop Khỉ 48,0 s); 51,5 s nước không ăn thua; 56,7 s uống sữa + pop; 59,8 s lửa ảo; 63,3–64,3 s khoảng ngắt 1 s; 64,3 s tỏi; 68,7 s màn kết, click 69,2 s. Phụ đề 29 cue khớp lời. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (timeline music: [], theo quyết định của chủ dự án cho kênh). |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Nhịp chậm chủ dự án chốt: breath 0,25 s giữa đoạn, 0,45 s giữa cảnh, đuôi 1,0 s sau CTA. Câu hỏi chính 6,1 s; tiến hoá từ 21 s, con người 38 s, mẹo 51,5 s (72%); khoảng ngắt 1 s trước câu nối tập sau. |
