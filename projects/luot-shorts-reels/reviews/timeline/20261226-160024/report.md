# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-26T16:00:24+07:00 · **Chốt:** 2026-12-26T16:00:25+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 7 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:f5602435316e` |
| `04_voice/voice_manifest.yaml` | `6979c937130592ed` |
| `02_design/storyboard.yaml` | `3326eef5ed7616c6` |
| `01_script/script.yaml` | `6d9b377fbda6c02b` |
| `00_brief/brief.yaml` | `7ced0e392aa44b3b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 16 đoạn, 18 khung, 20 cue, 4 SFX; tổng 1824 khung = 60.8s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 24 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | SFX và hình khớp lời: whoosh khung 0 cùng khung móc; click 11,37 s khi nhãn 'mổ nút, có hạt' hiện, đúng 'cho chim bồ câu mổ nút'; pop 55,03 s khi nhãn tập sau hiện; pop khoảng 58,1 s khi nút THEO DÕI hiện trong câu CTA. Khung đổi đúng lời: ô quay ra chán/cực hay 2,07 s; hộp chim 6,43 s; mổ nút 11,37 s; bộ đếm cố định 15,53 s 'Cứ mổ đủ số lần cố định'; bộ đếm loạn 19,47 s 'Nhưng khi số lần cần mổ thay đổi'; máng trống 24,03 s 'Kể cả khi thôi cho hạt'; máy đánh bạc 27,30 s ngay trước 'Máy đánh bạc' (27,40 s); não im 30,23 s; não sáng 34,00 s 'Nó bùng lên'; cột video 36,27 s; chọn riêng 41,53 s 'Lạ hơn nữa'; hai phim não 43,40 s ở 'làm vùng phần thưởng'; sách và bảng tin 46,87 s; chốt 51,57 s. Phụ đề ngắt ở dấu câu; vài chỗ ngắt dòng giữa cụm ('một chiếc / máy đánh bạc', 'một phần / thưởng quen thuộc', 'giữ chim / mổ lâu nhất') vẫn đọc liền được. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ➖ Không áp dụng | Không dùng nhạc nền (music rỗng) theo quyết định chủ dự án. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | Theo nhịp chuẩn của loạt: breath 0,35 s giữa câu, 1,1 s khi đổi cảnh, 0 s trước khoảng lặng S05-02 0,6 s, đuôi 1,0 s. Tổng 60,80 s (1824 khung; câu cuối bản Reels ngắn hơn 0,13 s), sát mục tiêu 60 s (+1,3%), dưới giới hạn Shorts. |
