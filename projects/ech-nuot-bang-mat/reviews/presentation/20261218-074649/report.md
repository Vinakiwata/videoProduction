# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ech-nuot-bang-mat
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-18T07:46:49+07:00 · **Chốt:** 2026-12-18T07:46:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:b1d90f34bdc1` |
| `00_brief/brief.yaml` | `8f6a343f319079ff` |
| `05_timeline/timeline.yaml` | `abd0dacc225e77d0` |
| `02_design/storyboard.yaml` | `bcd7a6123c18ee3e` |
| `06_animation/assets.yaml` | `925075d65167a825` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 22 khung hình, 2151 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 26 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 98 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 98 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 98 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 53 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png (khung mốc đầu/giữa/cuối mỗi khung hình) với ảnh ghép storyboard: cảnh lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở S01-03 (trái), S04-01 (trái), S05-01 (phải), logo và nút ở cảnh kết; lint PRS sạch. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade mượt (5,57 s; 15,97 s; 20,23 s; 40,57 s…), zoom_through vào mặt cắt đầu ở 7,93 s; cut giữa các khung cùng góc nhìn (S01-02, S02-02, S03-03, S03-05); không khung trống ngoài khung ngắt chủ ý S05-03. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Đối chiếu khung với phụ đề theo giây: mắt tụt có mũi tên ở 2,77 s đúng 'hai con mắt tụt hẳn vào trong đầu'; mặt cắt mắt ép mồi 8,10 s; răng hàm trên 11,57 s; sọ hai hốc mắt 20,37 s đúng 'không có xương ngăn'; phim X quang 30,50 s; sách cũ 43,00 s đúng 'năm một nghìn chín trăm lẻ sáu'; vạch đếm 53,00 s đúng 'gần gấp đôi'. Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'nuốt mồi bằng mắt', 'mắt tụt vào đầu', 'không đảo mắt được?'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 6,6 s, ngạc nhiên 41,6 s, vui 58,1 s) và logo ở cảnh kết; không che con ếch hay chữ. |
