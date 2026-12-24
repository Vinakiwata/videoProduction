# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-24T22:57:13+07:00 · **Chốt:** 2026-12-24T22:57:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:f17181726427` |
| `04_voice/voice_manifest.yaml` | `1e482548d4367976` |
| `02_design/storyboard.yaml` | `0e666d8970c2c387` |
| `01_script/script.yaml` | `e6d43f71177cbaf7` |
| `00_brief/brief.yaml` | `729e8ecd269c3a00` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 15 đoạn, 17 khung, 19 cue, 4 SFX; tổng 1776 khung = 59.2s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 21 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc; click 27,7 s khi nhãn 'kim loại!' hiện, đúng đầu câu 'Nhưng Wi-Fi cũng có khắc tinh'; pop 52,0 s khi nhãn tập sau hiện, đúng đầu câu tập sau; pop 56,4 s khi nút THEO DÕI hiện trong câu CTA. Hai con sóng chạy 2,93 s đúng 'Sóng Wi-Fi và ánh sáng đèn'; S01-03-b vào 9,9 s ngay trước 'Bí mật nằm ở độ dài'; kính lúp 13,13 s đúng 'Sóng ánh sáng cực ngắn'; bút chì 16,13 s; S02-03-b 22,03 s ở 'gạch và gỗ giữ lại ánh sáng'; bếp 34,27 s 'Lạ hơn nữa'; chốt về nhà cắt đôi 47,13 s. Phụ đề ngắt ở dấu câu; một chỗ ngắt giữa cụm 'cùng / dải với Wi-Fi' vẫn đọc liền được. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 59,2 s, đúng mục tiêu 60 s. |
