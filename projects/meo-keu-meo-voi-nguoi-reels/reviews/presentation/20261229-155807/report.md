# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-29T15:58:07+07:00 · **Chốt:** 2026-12-29T15:58:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:2c3946e2715c` |
| `00_brief/brief.yaml` | `634b17f578e5ede7` |
| `05_timeline/timeline.yaml` | `5af10769f80ee6e5` |
| `02_design/storyboard.yaml` | `9d98a76590d91144` |
| `06_animation/assets.yaml` | `2b00b42f57084bbd` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 20 khung hình, 2220 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 24 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 72 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 72 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 72 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 52 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png và contact_ui.png (chồng giao diện nền tảng) với 02_design/frames và tờ ghép: 20 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; mèo, ổ, bát, người, voi đều trong vùng an toàn, không vào vùng giao diện che; Khỉ thắc mắc góc trái ở S01-04 (7,67 s), Khỉ ngạc nhiên trên kệ trái ở S04-01 (40,93 s), Khỉ vui bên trái mèo ở S05-03 (62,23 s); chữ, nhãn loạt 'Động vật kỳ lạ #24' và nút THEO DÕI trong vùng an toàn; màn kết có logo Khỉ Khám Phá. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở 3,07; 5,07; 7,67; 13,97; 24,6; 26,27; 31,3; 45,0; 50,0; 58,83; 62,23; 70,97 s; crossfade mượt ở 11,83; 18,5; 35,5; 41,07; 53,97; 66,23 s (khung transition trong tờ). Khung đầu chuyển cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn; S05-03 → S05-04 cùng cảnh mèo chớp lại, không giật. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: hai mèo 0 s 'Hai con mèo lớn'; mèo hoang 3,07 s; mèo nhà kêu 5,07 s 'Vậy mà con mèo nhà bạn'; dấu hỏi 7,67 s; mèo con 11,7 s; mèo mẹ 13,97 s 'khi bị mẹ lỡ nằm đè'; chạm mũi 18,37 s; vào nhà 24,6 s; bóng mèo mẹ 26,27 s; bát ăn 31,3 s; tóm lại 35,37 s; tiếng gừ 40,93 s; 50 người 45,0 s; lọc 50,0 s; hai nhà 53,83 s; chớp mắt 58,83 s; mèo chớp lại 62,23 s; tập sau 66,1 s; kết 70,97 s ('Theo dõi Khỉ Khám Phá'). Chủ dự án xem lại ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở '0 tiếng meo', 'im lặng', 'meo! meo! meo!', 'học kêu meo từ đâu?', 'Động vật kỳ lạ #24', 'mèo con kêu suốt', 'gọi mẹ', 'mùi, dáng, chạm mũi', 'bạn là mèo mẹ', 'kêu là được đáp', 'gọi mẹ, giữ lại gọi bạn', 'tiếng khóc trong tiếng gừ', '50 người nghe thử', 'bỏ tiếng khóc: bớt gấp', 'mỗi nhà một kiểu meo', 'chớp mắt thật chậm', 'mèo chớp lại', 'Tập sau: voi nghe bằng gì?', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu hỏi chốt (7,67 s), ngạc nhiên ở 'Lạ hơn nữa' (40,93 s), vui ở việc làm được (62,23 s), cộng logo màn kết; không che chữ hay mèo. |
