# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** pin-sac-80
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-23T11:53:34+07:00 · **Chốt:** 2026-12-23T11:53:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:2f8f849d7bc7` |
| `04_voice/voice_manifest.yaml` | `fbff0e54fa890ec4` |
| `02_design/storyboard.yaml` | `cdd92a6334de0e6e` |
| `01_script/script.yaml` | `12d9d53991d0883c` |
| `00_brief/brief.yaml` | `91026f214fedd1ed` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 18 khung, 21 cue, 4 SFX; tổng 1954 khung = 65.133s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 23 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc vạch pin 80%; click khung 767 (25,57 s) khi nhãn '2 chặng sạc' hiện, đúng đầu câu 'Vì thế bộ sạc chia làm hai chặng'; pop khung 1747 (58,23 s) khi nhãn 'Tập sau: ảnh đêm' hiện, đúng đầu câu tập sau; pop khung 1876 (62,5 s) khi nút THEO DÕI hiện trong câu CTA. Khung S03-01-b vào 27,97 s ngay 'Chặng một'; S04-02-b (rạng sáng) vào 48,97 s, trước 'gần sáng mới sạc nốt' 49,13 s; S05-01 (vạch đầy) vào 54,1 s ở 'Vậy chậm lại…'. Điểm trừ nhỏ: phụ đề ngắt 'học giờ bạn / hay rút sạc' và 'dòng sạc chỉ / còn vài phần trăm' giữa cụm vì câu dài; vẫn đọc liền được. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh (S01→S02 10,8→11,9 s; S02→S03; S03→S04; S04→S05), 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 65,1 s, trong ±15% của mục tiêu 60 s (+8,5%). |
