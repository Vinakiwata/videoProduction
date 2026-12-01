# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-29T10:03:09+07:00 · **Chốt:** 2026-11-29T10:03:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:f346f811ee0e` |
| `00_brief/brief.yaml` | `e26343beb491ebb8` |
| `05_timeline/timeline.yaml` | `d0121c120ac4b981` |
| `02_design/storyboard.yaml` | `63f545964761851b` |
| `06_animation/assets.yaml` | `6784cc86f24b9004` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 16 khung hình, 1642 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 26 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 68 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 68 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 68 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 5 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (68 khung mốc) với 02_design/frames và ảnh ghép hình thật 18 khung (ở cổng 06): vị trí, thứ tự lớp và nền khớp storyboard. - Thumbnail S01-00-a hiện đủ từ khung 0: câu hỏi ba dòng, Khỉ thắc mắc. - S01-01-a: Mặt Trời trái trên, tia nắng chéo, dấu hỏi phải trên, chữ và Khỉ phía dưới. - S02-01-a: lăng kính tách dải 7 màu xoè xuống. - S03-01-a: phân tử trên nền trời, sóng đỏ so với phân tử. - S03-03-b: tia đỏ đi thẳng qua đám tán xạ xanh. - S03-04-a: mũi tên hội tụ về Khỉ, chữ 'Bầu trời xanh!'. - S04-02/03-a: tia chiều kết thúc đúng chấm người quan sát ở đỉnh địa cầu (khung 1171, 1252). - S05-02-a: logo, 'Cảm ơn bạn đã xem!', nút ĐĂNG KÝ, nhãn AI sát mép dưới. check/contact_ui.png chồng giao diện nền tảng che nhiều nhất: không chữ, Khỉ hay nút nào nằm dưới vùng che. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 16 khung hình: crossfade 9, cut 6, zoom_through 1, đúng loại timeline khai. Xem các khung vai 'transition' trong contact.png: 192 (S01→S02 crossfade chồng mờ), 302, 420, 540, 821, 946, 1118 (địa cầu hiện lên qua lớp mờ), 1279 (S04-03-a→b: hoàng hôn hiện dần qua sơ đồ), 1374, 1519. Không giật, không khung 'settled' nào kẹt giữa hai cảnh. Các cut nằm trong cùng nền (vd. S03-03-a→b, S04-02-a→S04-03-a giữ nguyên địa cầu). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao lại việc chấm lúc 09:42 ngày 29/11/2026 ('chỉ hỏi tôi 2 lúc: 1 là cần file giọng, 2 là có kết quả cuối'); chủ dự án sẽ xem bản cuối. Người duyệt chấm bằng số đo: đối chiếu khung mốc với nhịp giọng thật (voice_pauses ở cổng 05). - Khung 108 (3,60s): dấu hỏi vừa vào ngay trước 'Màu xanh ấy từ đâu ra?'. - Khung 594 (19,80s): chữ 'tán xạ' đã hiện khi lời nói 'gọi là tán xạ' (pause 19,63s). - Khung 763 (25,43s): tia đỏ đi thẳng hiện cùng 'còn ánh đỏ gần như đi thẳng' (pause 25,17s). - Khung 917 (30,57s): Khỉ reo và 'Bầu trời xanh!' sau 'Vì thế' (28,97s). - Khung 1027 (34,23s): mắt vào ngay trước 'và mắt ta' (34,77s). - Khung 1252 (41,73s): chấm xanh rơi khỏi tia chiều cùng 'ánh xanh bị tán xạ gần hết'. - Khung 1442 (48,07s): mới có icon ngày; icon hoàng hôn vào 48,43s, trước 'còn hoàng hôn' (48,77s). Không hình nào muộn quá 0,5 giây. Chuyển động có easing theo motion_defaults; sóng có chấm chạy dọc, mây trôi rất chậm, không máy móc. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem ở cỡ thật các khung có chữ: 'Vì sao bầu trời màu xanh?', 'Nhiều màu như cầu vồng' (hai dòng), 'Xanh tán xạ mạnh hơn', 'Đỏ đi thẳng', 'Nắng ít tím hơn xanh', 'Mắt nhạy màu xanh', 'Đường đi dài hơn', 'Còn lại đỏ cam', 'Ngày xanh / Chiều đỏ cam', 'Cảm ơn bạn đã xem!'. Dấu chồng (ạ, ờ, ỏ, ắ) đúng, không ô vuông, không font dự phòng. Chữ vàng/trắng trên tấm nền xanh đậm 90%. PRS-A06 đo trong DOM: không tràn hộp, không ra ngoài vùng an toàn. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc ở S01-01-a (thumbnail S01-00-a là ảnh bìa, không tính), reo vui ở S03-04-a→S03-05-a (tính 1), ngạc nhiên ở S04-01-a. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ file (lớn nhất 432/512 px, logo 540/1024). Khỉ đặt ở góc hoặc cạnh, không che hình chính, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, #FFC907; chữ nút nâu #5E270E). Không logo góc, không intro. |
