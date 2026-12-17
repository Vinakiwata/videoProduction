# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** sau-rieng-loi-moi
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-17T11:48:05+07:00 · **Chốt:** 2026-12-17T11:48:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:8759051c630c` |
| `04_voice/voice_manifest.yaml` | `094e00a6bfa3c86f` |
| `02_design/storyboard.yaml` | `86ac986b441d6e8f` |
| `01_script/script.yaml` | `2f442c3fc190a019` |
| `00_brief/brief.yaml` | `fb70e385b1c0309c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 26 đoạn, 26 khung, 30 cue, 8 SFX; tổng 2649 khung = 88.3s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 29 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | So bảng SFX với phụ đề: whoosh 0,00 s cùng câu móc; pop 7,43 s Khỉ thắc mắc trong câu 'Quả muốn được ăn…' (6,97 s); pop 13,03 s đúng 'Năm hai nghìn không trăm mười bảy'; pop 33,87 s đúng 'Chúng ăn phần cơm ngọt'; pop 44,07 s đúng 'Lạ hơn nữa'; pop 47,97 s Khỉ ngạc nhiên trong câu 'Quả nó tự nứt' (47,43 s); pop 69,17 s Khỉ vui trong 'Mùi càng đậm' (68,67 s); click 85,77 s nút theo dõi. Chữ trên màn hình vào đầu mỗi khung, khung cắt đúng đầu câu. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params: nghỉ giữa câu 0,35 s, giữa cảnh 1,1 s, đuôi 1,0 s; trong đoạn: sau dấu chấm 0,45 s, sau câu hỏi 0,5 s. Tổng 88,3 s (2649 khung), trong khung 75–90 s. |
