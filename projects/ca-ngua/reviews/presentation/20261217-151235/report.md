# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ca-ngua
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T15:12:35+07:00 · **Chốt:** 2026-12-17T15:12:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:cdecacb57252` |
| `00_brief/brief.yaml` | `296d2fc4da164088` |
| `05_timeline/timeline.yaml` | `28e7df24f5e68d9b` |
| `02_design/storyboard.yaml` | `6c0586e74d563207` |
| `06_animation/assets.yaml` | `b75b635228711351` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 20 khung hình, 2094 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 24 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 82 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 82 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 82 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 42 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png và contact_ui.png (81 khung mốc) với ảnh ghép storyboard: cảnh nằm lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở góc dưới trái (S01-03) và góc trên phải (S04-01, S06-02), logo và nút ở cảnh kết; chữ, Khỉ, nút đều nằm ngoài vùng giao diện của nền tảng che. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade hoà mượt (vd. 6,30 s; 9,77 s; 14,17 s), zoom_through vào mặt cắt túi ở 21,07 s và vào cảnh hormone ở 35,40 s, cut đúng chỗ khai báo; không chớp hay khung trống. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Em đối chiếu khung với phụ đề theo giây: dòng trứng hiện ở 14,3 s, đúng 'Cá ngựa mẹ dùng một cái ống nhỏ'; mặt cắt túi ở 21,2 s, đúng 'Nhìn vào trong'; chấm hormone ở 35,6 s, đúng 'prolactin'. Phần chấm bằng mắt và tai xin chủ dự án xem ở video cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'bố đang đẻ con', 'mẹ bơm trứng vào túi bố', 'nôn dạ dày để ăn?'; không ký tự rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 6,8 s, ngạc nhiên 36,0 s, vui 59,4 s) và logo ở cảnh kết; PNG đúng tỉ lệ, không che cá ngựa hay chữ. |
