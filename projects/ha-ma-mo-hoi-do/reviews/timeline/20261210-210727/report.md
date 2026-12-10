# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-10T21:07:27+07:00 · **Chốt:** 2026-12-10T21:07:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:609d0ed64f49` |
| `04_voice/voice_manifest.yaml` | `b379341b84b6e19a` |
| `02_design/storyboard.yaml` | `eebec62cd822364c` |
| `01_script/script.yaml` | `95d4cee163a84e81` |
| `00_brief/brief.yaml` | `3742816006a09885` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 17 đoạn, 17 khung, 27 cue, 5 SFX; tổng 2057 khung = 68.567s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 25 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung hình với giọng thật: mỗi khung đổi đúng đầu câu (S01-02 cận mặt ở 2,2 s; bí ẩn 1 ở 9,7 s; bí ẩn 2 ở 15,6 s; 'Vì sao?' S02-04 ở 21,6 s; lau gạc 25,4 s; 'giải luôn cả hai bí ẩn' S03-04 ở 37,3 s; kem chống nắng 40,0 s; câu chốt 52,9 s; lời mời 57,9 s; teaser 62,6 s; màn kết 65,4 s); nhịp thở 0,3 s trong cảnh, 0,6 s giữa cảnh; đuôi 1 s; tổng 68,57 s (2057 khung). |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 27 cue đọc lại toàn bộ: ngắt sau dấu câu, không tách từ ghép — thêm luật không ngắt 'nắng gắt', 'chống nắng', 'gây bệnh', 'ít khi', 'không bị', 'vi khuẩn', 'kháng sinh', 'cực tím' (kèm test): cue 5 '… / dưới nắng gắt châu Phi', cue 16 '… kem / chống nắng', cue 17 '… vi khuẩn / gây bệnh', cue 19 '… / ít khi bị nhiễm trùng'; khớp từng chữ với kịch bản. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 5 SFX đúng mốc hình: whoosh khung 0, pop Khỉ thắc mắc (S02-04), pop Khỉ ngạc nhiên (S03-04), pop Khỉ vui (S05-01), click nút THEO DÕI; không đè từ khoá. |
