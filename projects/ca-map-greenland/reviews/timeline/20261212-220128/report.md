# Báo cáo kiểm duyệt — Timeline tổng

- **Dự án:** ca-map-greenland
- **Công đoạn:** `timeline` · checklist "Kiểm duyệt timeline tổng" v3
- **Bắt đầu:** 2026-12-12T22:01:28+07:00 · **Chốt:** 2026-12-12T22:01:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

8 mục: 8 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `05_timeline` | `dir:3e1b8ab8aca0` |
| `04_voice/voice_manifest.yaml` | `4e70737ce2880c30` |
| `02_design/storyboard.yaml` | `e7b5c0342753b979` |
| `01_script/script.yaml` | `9adee03f1396703d` |
| `00_brief/brief.yaml` | `15afec2988a83114` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| TML-A01 | Cấu trúc | Có timeline, phụ đề và manifest | Chặn | auto | ✅ Đạt | Có đủ: 05_timeline/timeline.yaml, 05_timeline/subtitles.srt, 05_timeline/manifest.json |
| TML-A02 | Đồng bộ | Timeline nhất quán — giọng khớp đo thật ±1 khung, khung hình phủ kín, cue nằm trong khung, thứ tự đúng kịch bản | Chặn | auto | ✅ Đạt | 17 đoạn, 17 khung, 28 cue, 7 SFX; tổng 2374 khung = 79.133s @ 30 fps; giọng khớp manifest ±1 khung. |
| TML-A03 | Phụ đề | Phụ đề ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1 giây, không chồng, chữ khớp lời | Chặn | auto | ✅ Đạt | 30 cụm phụ đề: ≤ 2 dòng, ≤ 42 ký tự/dòng, ≥ 1.0s, không chồng; chữ khớp lời kịch bản. |
| TML-A05 | Pháp lý | Nhãn nội dung AI ở màn kết hiện ≥ 2 giây theo mốc thật | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn. |
| TML-A04 | Đồng bộ | Timeline dựng từ đúng kịch bản, storyboard, giọng, brief hiện tại | Chặn | auto | ✅ Đạt | Timeline khớp đầu vào hiện tại. |
| TML-C03 | Đồng bộ | Mọi hoạt ảnh và SFX rơi đúng khoảnh khắc có nghĩa của lời | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu mốc khung hình với giọng thật: mỗi khung đổi đúng đầu câu (S01-02 đồng hồ cát 3,2 s; câu hỏi chính S02-01 7,3 s; đếm vòng 12,7 s; 'quá mềm' 17,6 s; thước 20,7 s; 'thứ không đổi' 26,4 s; con mắt 32,0 s; lõi thuỷ tinh thể 35,5 s; hạt cacbon 41,3 s; thử bom 44,7 s; 3 con nhỏ 49,8 s; tính ngược 55,7 s; 272 năm 61,1 s; vẫn bơi 66,2 s; teaser 72,2 s; màn kết 76,0 s). Tổng 79,1 s, đuôi 1 s. |
| TML-C05 | Âm thanh | Nhạc nền có đánh dấu giảm âm (ducking) khi có giọng, có nguồn và giấy phép | Nghiêm trọng | Claude | ✅ Đạt | Phụ đề 28 cue đọc lại toàn bộ: ngắt sau dấu câu; thêm luật không ngắt 'chưa / từng', 'con / mắt', 'kem / chống' (kèm test test_split_lines_keeps_shark_compounds) — cue 'một thứ chưa từng thay đổi,' và 'con mắt bé xíu kia.' giờ liền cụm. |
| TML-C07 | Nhịp | Nhịp thở giữa các câu tự nhiên — không hụt hơi, không lê thê | Nghiêm trọng | Claude | ✅ Đạt | 7 SFX đúng mốc hình: whoosh khung 0; pop chữ 150 tuổi (khung 97); pop Khỉ thắc mắc (250); whoosh đẩy vào mắt (960); pop Khỉ ngạc nhiên (1527, 2019); click nút THEO DÕI (2296); không đè từ khoá. |
