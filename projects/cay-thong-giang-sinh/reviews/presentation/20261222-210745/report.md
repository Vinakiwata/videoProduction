# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-22T21:07:45+07:00 · **Chốt:** 2026-12-22T21:07:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:f4592b3b5510` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |
| `05_timeline/timeline.yaml` | `2c3bfeea3b3de7b9` |
| `02_design/storyboard.yaml` | `3eb5a733f0d71c37` |
| `06_animation/assets.yaml` | `e8b4469e47ac385f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 1959 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 18 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 51 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 51 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 51 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 38 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png (57 khung mốc) với 02_design/frames: 17 khung đúng vị trí và lớp; cảnh phủ kín ở lớp dưới; chữ trên tấm nền ở trên cùng. contact_ui.png (giao diện nền tảng che nhiều nhất): chữ, con dấu (x 14–72%), Khỉ (x 62–82%, y 62–74%) và nút THEO DÕI đều trong vùng an toàn. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Mọi khung cắt gọn ở 3,97; 7,50; 12,03; 17,30; 23,03; 27,43; 31,80; 36,93; 41,60; 43,47; 44,07; 48,57; 52,53; 55,83; 59,77; 60,37 s. S01-03 → S02-01 giữ cùng sân khấu, S04-02 → S04-03 giữ cùng sách, chỉ thêm con dấu. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: con dấu và 'Luther phát minh?' từ 0,00 s đúng câu móc; biển cấm 3,97 s đúng 'cấm dân chặt thông'; sân khấu 7,50 s trước 'một sân khấu kịch' (9,37 s); nhãn 'thời trung đại' vào giữa cue 5; Strasbourg 27,43 s đúng 'Năm 1539'; Freiburg 31,80 s đúng 'Mười lăm năm sau'; rừng đêm 36,93 s đúng 'Còn chuyện Luther?'; con dấu đóng lên sách 43,47 s ngay sau 'rất ít cơ sở lịch sử'; báo 44,07 s; Windsor 48,57 s trước 'Nữ hoàng Victoria… lâu đài Windsor'; bản đồ 52,53 s đúng 'Người Anh, rồi người Mỹ và Canada'; màn kết 60,37 s. 130 khung đầu không đứng hình (freezedetect -60 dB, 4 s). Chủ dự án xem bản có tiếng ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'Luther phát minh?', 'cấm chặt thông!', 'hội thợ thủ công', 'báo Luân Đôn, 1848', 'Cảm ơn bạn đã xem!'; chữ con dấu 'CHUYỆN BỊA' vừa khung. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần ở điểm nhấn: thắc mắc ở câu móc (0 s), ngạc nhiên ở Strasbourg 1539 (27,4 s), tự tin ở câu chốt (55,8–60,4 s), cộng logo ở màn kết; đặt góc dưới phải, không che chữ hay con dấu. |
