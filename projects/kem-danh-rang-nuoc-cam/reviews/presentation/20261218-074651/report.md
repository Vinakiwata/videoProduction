# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** kem-danh-rang-nuoc-cam
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-18T07:46:51+07:00 · **Chốt:** 2026-12-18T07:46:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:99eeaf0c8186` |
| `00_brief/brief.yaml` | `20b2424799f457a6` |
| `05_timeline/timeline.yaml` | `704200922157e9f7` |
| `02_design/storyboard.yaml` | `b5c6dc6a4cde479b` |
| `06_animation/assets.yaml` | `9dc46764f03e9e20` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 21 khung hình, 2203 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 25 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 93 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 93 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 93 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 48 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png với ảnh ghép storyboard: cảnh lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở S01-03 (phải trên), S03-01 (trái dưới), S04-02 (phải), logo và nút ở cảnh kết; lint PRS sạch. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade mượt (6,23 s; 16,70 s; 30,37 s; 33,00 s…), zoom_through vào nụ vị giác ở 12,67 s; cut giữa các khung cùng góc nhìn (S01-02, S01-04, S02-04, S03-04); không khung trống ngoài khung ngắt chủ ý S05-04. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Đối chiếu khung với phụ đề theo giây: chùm bọt 3,83 s đúng 'chất tạo bọt'; hai núm vặn 8,53 s đúng 'kém ngọt… đắng gắt lên'; nụ vị giác 12,83 s; lớp màng bị cuốn 22,00 s; tế bào đắng sáng 26,00 s; não giữa đường và chai độc 33,13 s; cân lật 41,70 s; đồng hồ và cốc cam 58,50 s đúng 'chờ khoảng một giờ'. Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'nước cam hoá đắng?', 'đường kém ngọt, axit đắng hơn'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 7,3 s, ngạc nhiên 31,5 s, đọc sách 50,7 s) và logo ở cảnh kết; không che cốc nước cam hay chữ. |
