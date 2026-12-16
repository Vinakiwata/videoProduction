# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** dua-an-luoi
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-16T21:59:16+07:00 · **Chốt:** 2026-12-16T21:59:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:4a2f062969a3` |
| `00_brief/brief.yaml` | `0b97e7a05ec6ee7b` |
| `05_timeline/timeline.yaml` | `dceaaeba5f1b06bc` |
| `02_design/storyboard.yaml` | `b7ecb9d50dd9b693` |
| `06_animation/assets.yaml` | `937b67667c4eb0a2` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 22 khung hình, 2644 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 24 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 104 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 104 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 104 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 50 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung mốc đầu/giữa/cuối mỗi khung hình và giữa mỗi chuyển cảnh) đối chiếu 02_design/frames: 22 khung đúng bố cục storyboard, chữ trong vùng an toàn có tấm nền, Khỉ ở vị trí đã sửa (không che lon, quả, đĩa dứa), không phần tử nào bị cắt; khung 0 đã chuyển động ở các mốc 0 s, 1,2 s, 2,5 s (kéo nhảy, lưỡi nhấp nháy). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh mượt: cut ở 6,6 s (câu hỏi), 79,3 s (khoảng ngắt giữ cảnh đĩa dứa, không chữ); crossfade ở các mốc còn lại 2,5–84,9 s. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật: hình mới vào đúng câu ở mọi khung (thạch 2,5 s, tươi/hộp 6,6 s, dạ dày 11,2 s, kéo 15,6 s, thạch mất khung 19,6 s, lớp nhầy 23,2 s, kim 27,6 s, nồi 31,4 s, bát đông 35,2 s, nướng 38,3 s, cây dứa 42,3 s, sâu 45,8 s, ướp 49,8 s, thịt nhão 54,0 s, kéo dạ dày 59,2 s, khiên 64,6 s, lưỡi lành 69,5 s, dứa ăn bạn 74,8 s, chuối 80,3 s), chữ vào ≤ 0,3 s sau đầu câu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64, chữ tiếng Việt đủ dấu ('dứa ăn lại bạn?', 'nhiệt bẻ cong kéo', 'dạ dày tự ăn mình?'); không ký tự thiếu font. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc S01-03 (cùng là dứa?), ngạc nhiên S04-01 (vì sao mang kéo), vui S05-03 (lưỡi tự lành); màn kết có logo và nút THEO DÕI. presentation lint SẠCH. |
