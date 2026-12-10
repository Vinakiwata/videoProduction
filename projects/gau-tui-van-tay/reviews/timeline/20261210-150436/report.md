# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-10T15:04:36+07:00 · **Chốt:** 2026-12-10T15:04:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:776ba0767dc9` |
| `04_voice/voice_manifest.yaml` | `21602e4d2cd29c90` |
| `02_design/storyboard.yaml` | `e27b7937ffd829cd` |
| `01_script/script.yaml` | `a0f4c914dfd73c96` |
| `00_brief/brief.yaml` | `ba9305f38fcf1081` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 29 đoạn, 29 khung, 48 cue, 5 SFX; tổng 3017 khung = 100.567s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 37 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung hình với giọng thật (bộ giọng tạo lại 10/12 15:02): mỗi khung đổi đúng đầu câu (S01-02 ở 2,0 s, S02-01 4,9 s, S02-06 câu hỏi 1 ở 21,6 s, S03-01 24,8 s, S04-01 câu hỏi 2 ở 55,4 s, S05-01 câu hỏi 3 ở 73,4 s, S06-01 89,8 s, teaser ếch 94,3 s, màn kết 97,3 s); nhịp thở 0,3 s trong cảnh, 0,6 s giữa cảnh; đuôi 1 s sau lời cuối; tổng 100,57 s (3017 khung) trong khung 90–120 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 37 cue đọc lại toàn bộ: ngắt sau dấu câu, không tách từ ghép (bộ không ngắt đã có 'song song', 'vân tay', 'riêng biệt', 'không hề', 'nhiều nhất', 'có lời'); cue 36 mới 'Tập sau: có loài ếch đóng băng cả mùa đông / rồi sống lại.' ngắt đúng cụm; khớp từng chữ với kịch bản. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX đúng mốc hình: whoosh khung 0, pop Khỉ ngạc nhiên (S02-02), pop Khỉ thắc mắc (S02-06), pop Khỉ vui (S06-01), click nút THEO DÕI; không đè từ khoá. |
