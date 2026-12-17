# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** sao-bien
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T21:04:14+07:00 · **Chốt:** 2026-12-17T21:04:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:5f5da1d120eb` |
| `04_voice/voice_manifest.yaml` | `75c3a110c440c73d` |
| `02_design/storyboard.yaml` | `57fdb81eead64e71` |
| `01_script/script.yaml` | `f5b79d07326fa1ae` |
| `00_brief/brief.yaml` | `889d1d968e77b4a8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 20 đoạn, 20 khung, 24 cue, 8 SFX; tổng 2173 khung = 72.433s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX (khung/30) với phụ đề: whoosh 0,00 s cùng câu móc; pop 7,43 s Khỉ thắc mắc trong câu 'Con vẹm thì khép vỏ…'; pop 22,50 s đúng 'Tới khi cơ mỏi, vỏ hé ra'; bubble 34,13 s và pop 34,57 s đúng 'bữa ăn bắt đầu ngay bên ngoài'; pop 47,93 s đúng 'mười con sò, vẹm'; pop 53,30 s Khỉ vui ở 'không hề có não'; click 69,87 s ở câu theo dõi. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 72,4 s (2173 khung), trong khoảng target 70 s ±15%; 24 cue phụ đề ngắt sau dấu câu. |
