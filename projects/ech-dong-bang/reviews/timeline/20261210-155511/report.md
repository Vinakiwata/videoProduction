# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ech-dong-bang
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-10T15:55:11+07:00 · **Chốt:** 2026-12-10T15:55:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:f191fbf662f2` |
| `04_voice/voice_manifest.yaml` | `347c7b33538a9932` |
| `02_design/storyboard.yaml` | `cb85e1f519ddca4c` |
| `01_script/script.yaml` | `0cc8cbca95656e8d` |
| `00_brief/brief.yaml` | `2ab87cda860e27e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 31 đoạn, 31 khung, 45 cue, 5 SFX; tổng 3216 khung = 107.2s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 43 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung hình với giọng thật: mỗi khung đổi đúng đầu câu (S01-02 ở 2,4 s — ếch tan băng nhảy đi; S02-05 câu hỏi 1 ở 20,0 s; S03-06 câu hỏi 2 ở 40,3 s; S04-01 câu hỏi 3 ở 60,4 s; S05-01 câu hỏi 4 ở 81,7 s; S06-01 96,1 s; teaser hà mã 101,4 s; màn kết 104,1 s); nhịp thở 0,3 s trong cảnh, 0,6 s giữa cảnh; đuôi 1 s sau lời cuối; tổng 107,2 s (3216 khung) trong khung 90–120 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 43 cue đọc lại toàn bộ: ngắt sau dấu câu, không tách từ ghép — đã thêm luật không ngắt sau 'âm' trước số và giữa số với 'tháng' (kèm test): cue 5 'lạnh tới / âm bốn mươi lăm độ C', cue 28 '… nổi / âm ba mươi tư độ C', cue 40 'một giấc / bảy tháng'; khớp từng chữ với kịch bản. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX đúng mốc hình: whoosh khung 0, pop Khỉ thắc mắc (S02-05), pop Khỉ ngạc nhiên (S03-06), pop Khỉ vui (S06-01), click nút THEO DÕI; không đè từ khoá. |
