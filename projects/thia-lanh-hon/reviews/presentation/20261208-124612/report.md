# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T12:46:12+07:00 · **Chốt:** 2026-12-08T12:46:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:c0f542b8cfe6` |
| `00_brief/brief.yaml` | `02ad116e595ffbfa` |
| `05_timeline/timeline.yaml` | `12f3eebe20592af8` |
| `02_design/storyboard.yaml` | `7b240be3476c140a` |
| `06_animation/assets.yaml` | `de7ae7aa03bf4a33` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 13 khung hình, 1267 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 15 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 51 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 51 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 51 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 14 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạn nhỏ bên bàn ăn có thìa và đũa, chữ móc 'thìa và đũa lạnh như nhau', nhãn loạt 'Não bạn đang lừa bạn #2'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 13 khung hình theo storyboard: cắt cứng trong 13 giây đầu (bàn ăn ↔ hai bàn tay ↔ nhiệt kế ↔ cận đầu ngón), crossfade khi sang cận thìa (16,93 s), cận đũa (21,90 s), nắng gắt (26,53 s), lời mời (30,63 s), tập sau (35,60 s), màn kết (38,53 s): khung chuyển cảnh mờ dần sạch. Hơi ấm không còn hiện đè lên da (đã bỏ chuyển động rise nhân lớp). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; hai bàn tay 'thìa lạnh hơn?!' 2,03 s cùng câu 2; Khỉ ngạc nhiên 3,10 s; nhiệt kế 5,00 s; 'da chỉ biết' 7,83 s; cận đầu ngón 9,90 s; hơi ấm sang đồ vật 12,80 s; sắt 16,80 s; gỗ 21,77 s; nắng gắt + Khỉ đọc sách 26,40 s; câu hỏi + Khỉ vui 30,50 s; lông vũ 35,47 s; màn kết 38,40 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('thìa và đũa lạnh như nhau', 'da chỉ biết: mất nhiệt nhanh hay chậm', 'sắt: kéo hơi ấm thật nhanh', 'gỗ: hơi ấm ở yên', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02-b, đọc sách S03-03-a, vui S04-01-a. Màn kết có logo. PNG giữ tỉ lệ (≤ 238/512 px). Khỉ không che thìa, đũa, bàn tay hay bạn nhỏ. |
