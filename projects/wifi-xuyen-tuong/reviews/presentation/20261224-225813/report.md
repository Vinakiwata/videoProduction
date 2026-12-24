# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-24T22:58:13+07:00 · **Chốt:** 2026-12-24T22:58:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:e36134c2e63a` |
| `00_brief/brief.yaml` | `729e8ecd269c3a00` |
| `05_timeline/timeline.yaml` | `cb5315c94110342c` |
| `02_design/storyboard.yaml` | `0e666d8970c2c387` |
| `06_animation/assets.yaml` | `fd0e9ffc226c0446` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 1776 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 18 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 51 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 51 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 51 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 33 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames: 17 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; Khỉ góc trái dưới ở S01-01, S04-01, S05-01/02 không che bộ phát, chùm đèn hay lò vi sóng chính; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn; màn kết có logo mới Khỉ Hỏi Vì Sao. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 2,93; 6,97; 9,90; 13,13; 16,13; 19,87; 22,03; 27,70; 29,87; 34,27; 37,80; 41,87; 47,13; 51,40; 52,00; 55,97 s; không có khung chuyển trùng hình lạ. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: sóng Wi-Fi xuyên tường từ 0 s đúng 'Wi-Fi nhà bạn là ánh sáng'; hai con sóng chạy 2,93 s 'cùng một loại sóng điện từ'; tường gạch 6,97 s 'Vậy sao bức tường chặn được ánh sáng'; nhãn 'độ dài sóng' 9,90 s; kính lúp 13,13 s 'Sóng ánh sáng cực ngắn'; bút chì 16,13 s; tường và cửa 19,87 s 'Mỗi vật liệu chặn hay cho qua'; kim loại 27,70 s; bê tông, tủ sắt, gương 29,87 s; bếp 34,27 s 'Lạ hơn nữa'; mặt cắt lò 37,80 s 'Vỏ lò bằng kim loại'; Wi-Fi chập chờn 41,87 s; chốt về nhà cắt đôi 47,13 s; teaser 52,0 s. Chủ dự án xem lại ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'Wi-Fi là ánh sáng?', 'Đời thường kỳ lạ #3', 'nhỏ hơn 0,001 mm', 'gạch, gỗ: Wi-Fi qua', 'bê tông, sắt, gương', 'Wi-Fi chập chờn', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Lạ hơn nữa' (34,5 s), vui ở câu chốt (47,3 s), cộng logo màn kết; không che chữ hay vật chính. |
