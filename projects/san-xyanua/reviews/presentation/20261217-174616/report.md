# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** san-xyanua
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T17:46:16+07:00 · **Chốt:** 2026-12-17T17:46:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:5d22aa3d92b7` |
| `00_brief/brief.yaml` | `9fd66058657dc6c8` |
| `05_timeline/timeline.yaml` | `6333a3eda269f9e4` |
| `02_design/storyboard.yaml` | `a33a7320806444a6` |
| `06_animation/assets.yaml` | `0210a8d40a3cdabc` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 21 khung hình, 2139 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 25 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 89 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 89 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 89 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 41 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png và contact_ui.png (81 khung mốc) với ảnh ghép storyboard: cảnh nằm lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở góc dưới trái (S01-03) và góc trên trái (S04-03, S05-01), logo và nút ở cảnh kết; chữ, Khỉ, nút đều nằm ngoài vùng giao diện của nền tảng che. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade hoà mượt (vd. 7,50 s; 10,13 s; 35,47 s), zoom_through vào két hai ngăn ở 14,43 s, cut đúng chỗ khai báo trong chuỗi két S02-02→S03-02; không chớp hay khung trống. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Em đối chiếu khung với phụ đề theo giây: két hai ngăn hiện ở 14,6 s, đúng 'Nhìn vào một tế bào sắn'; khí bốc lên ở 28,4 s, đúng 'Men gặp linamarin'; nồi mở vung ở 43,1 s, đúng 'Bước ba'. Phần chấm bằng mắt và tai xin chủ dự án xem ở video cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'sắn, củ mì sinh ra xyanua', 'nguyên vẹn là vô hại', 'rau có vị xà phòng?'; không ký tự rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 7,8 s, vui 43,5 s, ngạc nhiên 47,7 s) và logo ở cảnh kết; PNG đúng tỉ lệ, không che nồi, két hay chữ. |
