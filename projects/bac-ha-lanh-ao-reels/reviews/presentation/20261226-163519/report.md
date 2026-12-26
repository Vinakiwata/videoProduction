# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-26T16:35:19+07:00 · **Chốt:** 2026-12-26T16:35:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:852cb3ab58b9` |
| `00_brief/brief.yaml` | `a9a0f1658027823e` |
| `05_timeline/timeline.yaml` | `a959a25937a6eca9` |
| `02_design/storyboard.yaml` | `a2ee33caac3d12d7` |
| `06_animation/assets.yaml` | `e16a89c0ec8e93a6` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 20 khung hình, 2018 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 23 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 60 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 60 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 60 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 42 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames và tờ ghép: 20 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; Khỉ góc phải dưới ở S01-01 (cạnh nhiệt kế), S04-01 (cạnh cốc), S05-01-b/S05-02 (cạnh người ngồi) không che vật chính; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn; màn kết bản Reels có logo Khỉ Khám Phá. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 1,73; 5,67; 11,47; 15,20; 19,03; 23,30; 25,63; 29,47; 31,93; 34,20; 37,43; 42,03; 47,27; 49,50; 54,13; 56,80; 59,87; 64,23 s. Khung đầu mỗi cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: kẹo và nhiệt kế từ 0 s 'Kẹo bạc hà không lạnh chút nào'; người ngậm kẹo 1,73 s 'thân nhiệt bạn không hề đổi'; chuông và huy chương 5,67 s; cổng báo lạnh 11,47 s 'Trên đầu dây thần kinh'; menthol 15,20 s; não 19,03 s 'Tín hiệu chạy về não'; ớt/bạc hà 23,30 s 'họ hàng của cổng báo nóng'; huy chương 25,63 s 'cả hai nằm trong công trình…'; vườn 29,47 s; túi dầu 31,93 s; sâu bỏ chạy 34,20 s 'và tinh dầu…'; thang 37,43 s 'Với ta'; cốc 42,03 s 'Lạ hơn nữa'; người chạy 47,27 s; nhiệt kế dâng 49,50 s 'nhưng thân nhiệt'; kẹo bị gạch 54,13 s 'Mẹo'; bóng râm 56,80 s; tập sau 59,87 s; màn kết 64,23 s. Chủ dự án xem bản có tiếng ở sản phẩm cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'không hề lạnh?', 'Vị giác kỳ lạ #9', 'nhiệt độ không đổi', 'chuông báo lạnh', 'menthol mở cổng', 'não tin là lạnh', 'ớt nóng, bạc hà lạnh', 'giải Nô-ben', 'túi dầu trên lá', 'vũ khí chống sâu', 'chỉ đủ báo mát', 'nước buốt hơn', 'người thấy mát', 'thân nhiệt lại tăng', 'đừng tin cảm giác mát', 'nước và bóng râm', 'Tập sau: vị chát', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Lạ hơn nữa' (42,2 s), vui ở mẹo hạ nhiệt (57,0 s), cộng logo màn kết; không che chữ hay vật chính. |
