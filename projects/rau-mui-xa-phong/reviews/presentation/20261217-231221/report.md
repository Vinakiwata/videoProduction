# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** rau-mui-xa-phong
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T23:12:21+07:00 · **Chốt:** 2026-12-17T23:12:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:545f1e1ae39a` |
| `00_brief/brief.yaml` | `d87f2eeed7cdb383` |
| `05_timeline/timeline.yaml` | `371a7dd2111257cb` |
| `02_design/storyboard.yaml` | `69de7bffc5be05ba` |
| `06_animation/assets.yaml` | `f3c6a18c46a1e685` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 20 khung hình, 2198 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 24 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 92 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 92 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 92 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 50 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png (khung mốc đầu/giữa/cuối mỗi khung hình) với ảnh ghép storyboard: cảnh lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở S01-03 (giữa trên), S03-01 (trái), S04-01 (phải), logo và nút ở cảnh kết; lint PRS sạch (không chữ tràn, không ra vùng an toàn). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade mượt (7,93 s; 13,43 s; 26,93 s; 32,50 s; 48,90 s), zoom_through vào hai cái mũi ở 9,97 s, vào ổ khoá ở 17,07 s, vào đĩa vi khuẩn ở 34,90 s và vào phân tử ở 62,53 s; cut ở S02-03, S05-03; không khung trống ngoài khung ngắt chủ ý. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Đối chiếu khung với phụ đề theo giây: hai mũi hiện 10,13 s đúng 'mũi mỗi người…'; chấm mùi từ miệng lên mũi 13,57 s đúng 'phần lớn đến từ mũi'; chìa khoá vào ổ sáng 19,93 s đúng 'bắt rất nhạy… anđehit'; đĩa vi khuẩn 35,07 s; cân 39,33 s 'mạnh gấp đôi'; con rệp 43,40 s; cối giã 58,87 s. Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'rau mùi vị xà phòng?', 'bắt nhạy anđehit', 'giã hoặc băm thật nhỏ'; không ký tự rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 8,8 s, ngạc nhiên 33,5 s, đọc sách 51,2 s) và logo ở cảnh kết; PNG đúng tỉ lệ, không che lá rau hay chữ. |
