# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-15T21:39:05+07:00 · **Chốt:** 2026-12-15T21:39:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:2432120b0bdb` |
| `00_brief/brief.yaml` | `22af51d5610efcce` |
| `05_timeline/timeline.yaml` | `7ef610746c1c1444` |
| `02_design/storyboard.yaml` | `33e61ce21e2330f8` |
| `06_animation/assets.yaml` | `c29d65e08b0130e5` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 19 khung hình, 2155 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 20 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 83 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 83 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 83 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 41 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung mốc đầu/giữa/cuối mỗi khung hình và giữa mỗi chuyển cảnh) đối chiếu 02_design/frames: 19 khung đúng bố cục storyboard, chữ trong vùng an toàn có tấm nền, Khỉ ở góc phải, không phần tử nào bị cắt; khung đầu S02-02 (12,3 s) trống trước lượt vào là đúng luật. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh mượt: crossfade ở 6,1 s, 8,1 s, 17,0 s, 21,3 s, 29,4 s, 33,1 s, 37,8 s, 42,2 s, 51,5 s, 56,7 s, 59,8 s, 64,3 s, 68,7 s; cut ở 3,3 s, 12,3 s, 25,2 s, 47,3 s, 63,3 s (khoảng ngắt giữ nguyên cảnh ớt bốc khói, không chữ). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật: hình mới vào đúng câu ở mọi khung (lưỡi 8,1 s, chìa khoá 12,3 s, huy chương 17,0 s, hai đĩa 21,3 s, gieo hạt 29,4 s, khiên 33,1 s, địa cầu 37,8 s, tàu lượn 42,2 s, dầu nước 51,5 s, sữa 56,7 s, khói 59,8 s, tỏi 64,3 s), chữ vào ≤ 0,3 s sau đầu câu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64, chữ tiếng Việt đủ dấu ('chìa khoá giả!', 'nước không ăn thua'); không ký tự thiếu font. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc S01-03 (lừa não?), ngạc nhiên S03-04 (vị cay là vũ khí), vui S04-03 (mê cái bẫy); màn kết có logo và nút THEO DÕI. presentation lint SẠCH. |
