# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-15T18:14:27+07:00 · **Chốt:** 2026-12-15T18:14:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:75a15f505104` |
| `00_brief/brief.yaml` | `f37d6c79fe5481ca` |
| `05_timeline/timeline.yaml` | `fb22507ecac8938b` |
| `02_design/storyboard.yaml` | `5f77c1111fef4c9e` |
| `06_animation/assets.yaml` | `aa84b4442c7f5f88` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 14 khung hình, 1544 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 17 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 58 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 58 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 58 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 31 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung mốc đầu/giữa/cuối mỗi khung hình và giữa mỗi chuyển cảnh) đối chiếu 02_design/frames: 14 khung đúng bố cục storyboard, chữ trong vùng an toàn có tấm nền, Khỉ ở góc phải dưới, không phần tử nào bị cắt. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh mượt: crossfade ở 7,1 s, 16,2 s, 23,0 s, 28,2 s, 34,7 s, 39,9 s, 46,2 s, 48,4 s; cut ở 3,2 s, 10,1 s, 13,6 s, 31,6 s, 45,0 s (khoảng ngắt giữ nguyên cảnh đá, không chữ). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật: hình mới vào đúng câu ở mọi khung (lỗ vuông 10,1 s, xương 13,6 s, ruột 16,1 s, bóng 22,9 s, túi 28,0 s, mặt cắt 34,6 s, đá 39,7 s), chữ vào ≤ 0,3 s sau đầu câu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64, chữ tiếng Việt đủ dấu ('chỗ cứng, chỗ mềm!', 'nặn thành khối vuông!'); không ký tự thiếu font. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc S01-03 (góc vuông?), ngạc nhiên S03-02 (chỗ cứng, chỗ mềm), vui S05-01 (không lăn đi); màn kết có logo và nút THEO DÕI. presentation lint SẠCH. |
