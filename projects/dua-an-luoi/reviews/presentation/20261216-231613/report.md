# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** dua-an-luoi
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-16T23:16:13+07:00 · **Chốt:** 2026-12-16T23:16:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:2650963da29c` |
| `00_brief/brief.yaml` | `19086ca26c2fa2f6` |
| `05_timeline/timeline.yaml` | `dec758ca51689592` |
| `02_design/storyboard.yaml` | `5d8308473acff417` |
| `06_animation/assets.yaml` | `38f49324af410406` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 19 khung hình, 2391 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 20 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 87 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 87 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 87 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 41 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung mốc đầu/giữa/cuối mỗi khung hình và giữa mỗi chuyển cảnh) đối chiếu 02_design/frames: 19 khung đúng bố cục storyboard, chữ trong vùng an toàn có tấm nền, Khỉ góc dưới trái không che kính lúp, không phần tử nào bị cắt; khung 0 chuyển động (máy quay phóng, chấm rát nhấp nháy). Lần chụp trước phát hiện nút THEO DÕI bị bẹp (viewBox sai do dùng chung hàm svg của cảnh) — đã sửa ve_hinh.py, dựng lại 06 và 07, nút hiển thị đúng. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh mượt: zoom_through 15,3 s từ đĩa dứa vào kính lúp trên lưỡi; cut ở 7,4 s, 19,8 s (cùng kính lúp, máy quay phóng tiếp), 70,9 s (khoảng ngắt); crossfade ở các mốc còn lại. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật: hình mới vào đúng câu ở mọi khung (so sánh 2,8 s, dấu hỏi 7,4 s, đĩa 11,0 s, áo mưa 15,3 s, lưới 19,8 s, kéo 23,6 s, áo thủng 29,1 s, thịt 34,5 s, ướp 39,3 s, nồi 45,4 s, kéo duỗi 48,2 s, hộp vô hại 53,3 s, chảo 57,6 s, lưới lành 63,0 s, lưỡi khép vòng 67,6 s, chuối 71,9 s, màn kết 76,6 s), chữ vào ≤ 0,3 s sau đầu câu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64, chữ tiếng Việt đủ dấu ('dứa ăn lại lưỡi bạn?', 'áo thủng, lưỡi rát', 'nướng qua là hết rát'); không ký tự thiếu font. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc S01-03 (vì sao?), ngạc nhiên S03-02 (áo thủng), vui S06-02 (lưỡi tự lành); màn kết có logo và nút THEO DÕI. presentation lint SẠCH. |
