# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ca-ngua
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T15:11:17+07:00 · **Chốt:** 2026-12-17T15:11:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:e17088517391` |
| `04_voice/voice_manifest.yaml` | `950d4d4d5c14702a` |
| `02_design/storyboard.yaml` | `6c0586e74d563207` |
| `01_script/script.yaml` | `aac46db76a830df8` |
| `00_brief/brief.yaml` | `296d2fc4da164088` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 20 đoạn, 20 khung, 24 cue, 7 SFX; tổng 2094 khung = 69.8s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 22 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX với phụ đề: whoosh 0,00 s cùng câu móc; pop 6,80 s Khỉ thắc mắc trong câu 'Nhưng trứng là do mẹ đẻ ra' (6,17 s); pop 14,03 s đúng 'Cá ngựa mẹ dùng một cái ống nhỏ'; pop 27,97 s đúng 'Bố còn chuyển chất béo'; pop 35,97 s Khỉ ngạc nhiên trong câu 'Lạ hơn nữa' (35,23 s); pop 59,40 s Khỉ vui trong 'Lần tới…' (58,70 s); click 67,13 s nút theo dõi. Phụ đề viết đúng 'prolactin'. Chữ trên màn hình vào đầu mỗi khung. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn: sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 69,8 s (2094 khung), đúng ý thử bản ngắn (target 65 s ±15%). |
