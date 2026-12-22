# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-22T21:01:21+07:00 · **Chốt:** 2026-12-22T21:01:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:eeff017408ac` |
| `04_voice/voice_manifest.yaml` | `456748ac9c641206` |
| `02_design/storyboard.yaml` | `3eb5a733f0d71c37` |
| `01_script/script.yaml` | `c597754945d4855b` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 17 khung, 27 cue, 4 SFX; tổng 1959 khung = 65.3s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu SFX với phụ đề: whoosh khung 0 (0,00 s) cùng hình con dấu và câu móc; click khung 823 (27,43 s) khi nhãn 'Strasbourg, 1539' vào, đúng đầu cue 11 'Năm 1539'; pop khung 1305 (43,50 s) khi con dấu đóng lên sách, trong khoảng lặng S04-03 (cue 17 kết thúc 43,47 s, cue 18 bắt đầu 44,07 s) nên không đè lời; pop khung 1835 (61,17 s) khi nút THEO DÕI hiện trong cue 24 'Theo dõi Khỉ Khám Phá'. Khung S05-01-b (Windsor) vào 48,57 s, ngay trước cue 20 'Nữ hoàng Victoria quanh cây thông ở lâu đài Windsor'. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định của chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | params breath 0,3 s, 0,6 s khi đổi cảnh, đuôi 1,0 s. breath_s: S01-03 0,6 (sau lời hứa sân khấu), S02-02 0,6, S03-03 0,6, S05-02 0,6; S04-02 và S06-01 bằng 0 vì có khoảng lặng 0,6 s ngay sau. Không khoảng nghỉ nào < 0,25 s giữa hai câu hay > 1,1 s. Tổng 65,3 s, trong ±15% của 60 s. |
