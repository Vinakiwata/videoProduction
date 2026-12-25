# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** khi-dit-do
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-25T15:47:39+07:00 · **Chốt:** 2026-12-25T15:47:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:b56dca668378` |
| `00_brief/brief.yaml` | `8ec35c97648eb94c` |
| `05_timeline/timeline.yaml` | `3cbea5cb85a69082` |
| `02_design/storyboard.yaml` | `9cf0e6588de3b407` |
| `06_animation/assets.yaml` | `b95853243fd88397` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 19 khung hình, 1836 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 57 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 57 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 57 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 37 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames và tờ ghép: 19 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; Khỉ góc phải dưới ở S01-01, S04-01, S05-01/02 không che con khỉ trên cành, người áo đỏ/xanh hay khay; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn; màn kết có logo Khỉ Hỏi Vì Sao. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 2,17; 6,43; 11,07; 15,13; 17,47; 20,03; 23,70; 28,30; 30,13; 33,20; 37,03; 39,67; 44,30; 45,97; 50,47; 53,53; 54,13; 58,07 s; không có khung chuyển trùng hình lạ. Khung đầu mỗi cảnh chưa hiện nhãn (fade vào), giữa và cuối khung đều có nhãn. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: khỉ trên cành từ 0 s đúng 'Mông khỉ đỏ không phải vì ngồi nhiều'; khỉ đỏ dần 2,17 s 'tấm biển quảng cáo… đỏ đậm hơn'; mắt khỉ 6,43 s 'Quảng cáo cho ai xem?'; bầy khỉ 11,07 s 'Ở loài khỉ vàng'; mặt cắt da 15,13 s 'Ngay dưới lớp da mỏng ấy'; 'màu của máu' 17,47 s; mạch phồng 20,03 s 'Tới mùa ghép đôi, hormone'; hai ảnh 23,70 s 'Các nhà khoa học'; bãi rừng 30,13 s ngay sau 'Ngoài tự nhiên'; khỉ cái 33,20 s; áo đỏ 37,03 s 'Lạ hơn nữa'; khỉ chộp chuối 39,67 s 'Trong một thí nghiệm'; hai mắt 44,30 s 'Có giả thuyết'; chốt 50,47 s; hươu 54,13 s; màn kết 58,07 s. Chủ dự án xem bản có tiếng ở sản phẩm cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'mông đỏ để làm gì?', 'Động vật kỳ lạ #22', 'mùa ghép đôi: đỏ hơn', 'da trần, không lông', 'máu dồn về', 'đỏ hơn: được chú ý', 'né áo đỏ', 'giả thuyết', 'mắt đọc màu da?', 'Tập sau: cổ hươu', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Lạ hơn nữa' (37,2 s), vui ở câu chốt (50,7 s), cộng logo màn kết; không che chữ hay vật chính. |
