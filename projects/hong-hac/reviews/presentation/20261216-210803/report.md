# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** hong-hac
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-16T21:08:03+07:00 · **Chốt:** 2026-12-16T21:08:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:b8c6575c8dad` |
| `00_brief/brief.yaml` | `3eda36ba9a7b2f93` |
| `05_timeline/timeline.yaml` | `ad893911e7f15a1f` |
| `02_design/storyboard.yaml` | `caafac49961d37f1` |
| `06_animation/assets.yaml` | `9aca9b78e78ed679` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 25 khung hình, 2887 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 29 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 119 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 119 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 119 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 64 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung mốc đầu/giữa/cuối mỗi khung hình và giữa mỗi chuyển cảnh) đối chiếu 02_design/frames: 25 khung đúng bố cục storyboard, chữ trong vùng an toàn có tấm nền, Khỉ ở vị trí đã sửa (thắc mắc góc dưới trái, ngạc nhiên và vui bên phải), không phần tử nào bị cắt; khung 0 đã chuyển động ở các mốc 0 s, 1,2 s, 2,4 s (giọt sữa rơi, chim nhún). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh mượt: cut ở 10,6 s (câu hỏi), 88,0 s (khoảng ngắt giữ cảnh hồ, không chữ); crossfade ở các mốc còn lại 2,5–93,1 s; màu hồng bố mẹ nhạt/đậm theo pulse_opacity ở cảnh bố mẹ phai. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật: hình mới vào đúng câu ở mọi khung (chim con lấm đỏ 2,5 s, bố mẹ phai 6,0 s, câu hỏi 10,6 s, cà rốt 14,4 s, lọc nước 17,6 s, sắc tố 21,6 s, chuỗi 24,7 s, vườn thú 29,6 s, hai chim 33,3 s, hai mỏ 37,8 s, mớm cận 40,9 s, màu chảy 44,2 s, thời gian 48,4 s, trang điểm 53,4 s, tuyến dầu 56,1 s, cọ lông 60,6 s, thước đo 64,0 s, tay cà rốt 70,2 s, bàn tay 73,5 s, mắt 77,8 s, trao màu 83,5 s, bọ 89,0 s), chữ vào ≤ 0,3 s sau đầu câu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64, chữ tiếng Việt đủ dấu ('sữa đỏ như máu?', 'cọ càng nhiều, càng đậm', '2–3 năm mới hồng'); không ký tự thiếu font. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc S01-04 (hồng từ đâu?), ngạc nhiên S04-01 (biết trang điểm), vui S05-03 (mắt vẫn trắng); màn kết có logo và nút THEO DÕI. presentation lint SẠCH. |
