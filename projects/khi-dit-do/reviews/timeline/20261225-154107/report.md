# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** khi-dit-do
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-25T15:41:07+07:00 · **Chốt:** 2026-12-25T15:41:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:57e4edad7d8f` |
| `04_voice/voice_manifest.yaml` | `ce4313b62daeefc7` |
| `02_design/storyboard.yaml` | `9cf0e6588de3b407` |
| `01_script/script.yaml` | `bdcc618a7d49d4d7` |
| `00_brief/brief.yaml` | `8ec35c97648eb94c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 19 khung, 21 cue, 4 SFX; tổng 1836 khung = 61.2s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 21 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc; click 23,70 s khi nhãn 'đỏ đậm hay nhạt?' hiện, đúng đầu câu 'Các nhà khoa học cho khỉ cái xem ảnh'; pop 54,13 s khi nhãn tập sau hiện, đúng đầu câu tập sau; pop 58,50 s khi nút THEO DÕI hiện trong câu CTA. Khỉ đỏ dần vào 2,17 s đúng 'tấm biển quảng cáo'; mắt khỉ 6,43 s 'Quảng cáo cho ai xem?'; bầy khỉ 11,07 s 'Ở loài khỉ vàng'; mặt cắt da 15,13 s 'Ngay dưới lớp da'; mạch phồng 20,03 s ở 'Tới mùa ghép đôi'; S03-02-b vào 30,13 s ngay sau 'Ngoài tự nhiên'; áo đỏ 37,03 s 'Lạ hơn nữa'; chốt về khỉ trên cành 50,47 s. Phụ đề ngắt ở dấu câu; hai chỗ ngắt dòng giữa cụm ('đôi mắt của / những con khỉ khác', 'nhiều khỉ / cái tìm đến') vẫn đọc liền được. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 61,2 s (1836 khung), sát mục tiêu 60 s (+2%), dưới giới hạn Shorts. |
