# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-26T16:34:47+07:00 · **Chốt:** 2026-12-26T16:34:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:bd970765d02e` |
| `04_voice/voice_manifest.yaml` | `68643cf0eee86cbe` |
| `02_design/storyboard.yaml` | `a2ee33caac3d12d7` |
| `01_script/script.yaml` | `d5dc04858000a174` |
| `00_brief/brief.yaml` | `a9a0f1658027823e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 20 khung, 22 cue, 4 SFX; tổng 2018 khung = 67.267s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 23 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc; click 15,20 s khi nhãn 'menthol mở cổng' hiện, đúng 'Menthol trong bạc hà bám đúng vào cổng ấy'; pop 59,87 s khi nhãn tập sau hiện; pop 64,67 s khi nút THEO DÕI hiện trong câu CTA. Khung đổi đúng lời: người ngậm kẹo 1,73 s; chuông và huy chương 5,67 s 'Vì bạc hà lừa cái chuông báo lạnh'; cổng báo lạnh 11,47 s; menthol 15,20 s; não 19,03 s 'Tín hiệu chạy về não'; hai cổng 23,30 s; huy chương 25,63 s ngay trước 'cả hai nằm trong' (25,77 s); vườn 29,47 s; túi dầu 31,93 s; sâu bỏ chạy 34,20 s ở 'và tinh dầu'; thang 37,43 s; cốc nước 42,03 s 'Lạ hơn nữa'; người chạy 47,27 s; nhiệt kế thân nhiệt 49,50 s ở 'nhưng thân nhiệt'; nắng và kẹo 54,13 s 'Mẹo'; bóng râm 56,80 s 'Muốn hạ nhiệt thật'; tập sau 59,87 s. Phụ đề ngắt ở dấu câu; vài chỗ ngắt dòng giữa cụm ('chế ra chất / lừa đảo này', 'thấy / buốt hơn hẳn') vẫn đọc liền được. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 67,27 s (2018 khung; câu cuối bản Reels ngắn hơn 0,17 s), dài hơn mục tiêu 60 s 12% (trong ±15% của kịch bản), dưới giới hạn Shorts; giọng thật đọc chậm hơn ước lượng (4,57 âm tiết/giây). |
