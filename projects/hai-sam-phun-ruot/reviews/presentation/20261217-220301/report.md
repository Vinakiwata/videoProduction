# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-17T22:03:01+07:00 · **Chốt:** 2026-12-17T22:03:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:c2f366ad5ad1` |
| `00_brief/brief.yaml` | `c44ba5208c85b20d` |
| `05_timeline/timeline.yaml` | `7bfd6c8809c0ec37` |
| `02_design/storyboard.yaml` | `172fcda257d1addd` |
| `06_animation/assets.yaml` | `b4f2c00efd065dd8` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 25 khung hình, 2371 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 29 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 107 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 107 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 107 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 64 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu contact.png (khung mốc đầu/giữa/cuối mỗi khung hình) với ảnh ghép storyboard: cảnh lớp dưới, chữ trên tấm nền ở đầu khung, Khỉ ở S01-03 (trái), S03-01 (phải), S05-01 (trái), logo và nút ở cảnh kết; hải sâm luôn nằm trên cát trong vùng an toàn; lint PRS sạch (không chữ tràn, không ra vùng an toàn). |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh: crossfade mượt (6,73 s; 9,17 s; 13,47 s; 29,43 s; 49,17 s), zoom_through vào kính lúp ở 27,03 s và vào góc nhìn con cua ở 33,03 s; cut giữa các khung cùng góc nhìn S02-02→S02-04, S03-03→S03-04; không khung trống ngoài khung ngắt chủ ý S05-06. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Đối chiếu khung với phụ đề theo giây: lịch số 6 hiện 9,30 s đúng 'mọc lại… sáu tuần'; kính lúp khe rách 27,20 s đúng 'mềm hẳn ra, rồi rách'; ruột ra lỗ sau 29,57 s; sợi trắng 34,80 s đúng 'bắn ra hàng trăm sợi trắng'; cây hô hấp 59,50 s; cá ở lỗ sau 64,97 s. Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64; dấu chồng hiện đúng ở 'phun cả ruột ra ngoài', 'đẩy ra qua hậu môn', 'nuốt mồi bằng mắt?'; không ký tự rơi về font dự phòng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ xuất hiện 3 lần (thắc mắc 7,8 s, ngạc nhiên 33,7 s, vui 58,0 s) và logo ở cảnh kết; PNG đúng tỉ lệ, không che hải sâm hay chữ. |
