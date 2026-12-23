# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-23T22:56:10+07:00 · **Chốt:** 2026-12-23T22:56:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:d065b5b155a1` |
| `04_voice/voice_manifest.yaml` | `6d5468da04325e22` |
| `02_design/storyboard.yaml` | `03c1b0a169612ef6` |
| `01_script/script.yaml` | `62b351e0b7afea88` |
| `00_brief/brief.yaml` | `64660a3d818669ac` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 19 đoạn, 21 khung, 25 cue, 4 SFX; tổng 2185 khung = 72.833s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc; click khung 1006 (33,53 s) khi nhãn 'Johns Hopkins, 2013' hiện, đúng đầu cue 13 'Năm 2013'; pop khung 2002 (66,73 s) khi nhãn tập sau hiện, đúng cue 24; pop khung 2104 (70,13 s) khi nút THEO DÕI hiện trong cue 25. Khung S03-03-b (4 mẹo) vào 36,73 s ngay trước 'tìm ra bốn mẹo'; mỗi mẹo đổi khung đúng lúc lời đọc 'Một:' 40,43 s, 'Hai:' 45,30 s, 'Ba:' 49,63 s, 'Bốn:' 53,60 s. Điểm trừ nhỏ: cue 13/14 ngắt giữa cụm 'chụp mạch / máu' do câu dài không có dấu phẩy; người xem vẫn đọc liền được. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh (sau S01-04, S02-03, S03-03, S04-04), 0 s trước khoảng lặng S05-03 0,6 s, đuôi 1,0 s. Không khoảng nghỉ < 0,25 s hay > 1,1 s. Tổng 72,8 s, trong ±15% của 70 s. |
