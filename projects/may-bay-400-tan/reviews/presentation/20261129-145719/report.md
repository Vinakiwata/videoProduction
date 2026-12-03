# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-29T14:57:19+07:00 · **Chốt:** 2026-11-29T14:57:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:1f725783fbe0` |
| `00_brief/brief.yaml` | `5da9e63a441015ce` |
| `05_timeline/timeline.yaml` | `b8f0f1b3b3126be5` |
| `02_design/storyboard.yaml` | `74297b65405e8f36` |
| `06_animation/assets.yaml` | `96d9eb0d8502bb6f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 27 khung hình, 3521 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 45 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 123 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 123 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 123 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 23 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (123 khung mốc) với 02_design/frames và ảnh ghép hình thật (/tmp/mb3/ghep.png): vị trí, lớp và nền khớp storyboard.<br>- S01-00-a: câu hỏi 3 dòng, máy bay ngóc mũi, Khỉ thắc mắc, đủ từ khung 0.<br>- S01-01-a/b: máy bay đứng ở đường băng → '400 tấn' → khối 300 ô tô mọc dần + 'bằng hơn 300 ô tô' → máy bay bay lên + 'Vì sao?' + Khỉ.<br>- S01-02: mũi tên nâng có dấu hỏi và sức nặng, 'cần 4 triệu N'.<br>- S02: ô tô trên phố có bàn tay → cận cảnh tay trong gió, mũi đẩy → mặt cắt cánh 'cánh cong, chếch lên'.<br>- S03: dòng khí bẻ xuống → thuyền và mái chèo → 'lực nâng'.<br>- S04: hạt áp suất 'trên thấp, dưới cao' → hai nét đứt hiểu lầm + dấu hỏi → X ở mép sau, vệt vàng tới mép sau, chấm trắng nửa đường, 'khí trên tới mép sau trước' → cột 7% → máy bay nhìn trên + ô tạ → phép tính + cân bằng → hai ô hợp nhất.<br>- S05: 'Còn tốc độ?' ô tô → cột 30/90 → đồ thị → đường băng, đồng hồ, 'gần 300 km/h' → cánh tà.<br>- S06: thanh lực → động cơ, mũi đẩy, Khỉ ngạc nhiên, mũi nâng.<br>- S07: bốn lực + Khỉ vui → logo, cảm ơn, ĐĂNG KÝ, nhãn AI sát mép dưới.<br>check/contact_ui.png và PRS-A06: không chữ, Khỉ hay nút nào nằm dưới vùng giao diện che. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 27 khung hình: crossfade 19, cut 6, zoom_through 2, đúng storyboard (timeline transition_in). Khung chuyển cảnh trong contact.png mờ dần sạch: 34 (ảnh bìa → đường băng), 285 (đường băng → bầu trời), 460 (bầu trời → phố), 549 (phố → tay), 901 (cánh → sông), 1039 (sông → cánh), 2255 (hợp nhất → phố), 2345, 2606 (đồ thị → đường băng), 2700 (đường băng → cánh tà), 3214 (động cơ → bầu trời), 3402 (sang màn kết). Không giật, không khung 'settled' kẹt hai cảnh. Các cut S03-03→S04-01→S04-02→S04-03 giữ nguyên mặt cắt cánh, chỉ đổi lớp phủ. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (09:42 ngày 29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật):<br>- 112 (3,73 s): '400 tấn' đã có, khối ô tô đang mọc, cùng 'gần bốn trăm tấn' (cue kết 4,30 s); 195 (6,50 s) đủ nhãn 'bằng hơn 300 ô tô'.<br>- 238 (7,93 s): Khỉ thắc mắc đã vào (7,70 s, 'Vì sao vậy?').<br>- 367 (12,23 s): mũi nâng và sức nặng đủ, đúng 'mạnh bằng sức nặng'.<br>- 604 (20,13 s): mũi đẩy tay sắp vào (20,73 s, 'bị gió đẩy bật lên').<br>- 1105 (36,83 s): lực nâng đã mọc (36,43 s, 'Đó là lực nâng').<br>- 1432 (47,73 s): nét đứt hiểu lầm + nhãn, giữa câu 'gặp lại khí dưới cánh ở mép sau'.<br>- 1615 (53,83 s): X đã có, vệt thực tế vừa vào (53,57 s, 'chạy nhanh hơn thế nhiều').<br>- 2436 (81,20 s): cột 90 km/h đã mọc (80,90 s, 'Chạy chín mươi').<br>- 2648 (88,27 s): 'gần 300 km/h' (87,43 s).<br>- 2787 (92,90 s): cánh tà đã thả (91,87 s); 2879 lực nâng đủ.<br>- 3117 (103,90 s): mũi đẩy đã có (103,23 s, 'chỉ đẩy máy bay lao tới'); 3209 mũi nâng đủ (104,53 s).<br>- 3303 (110,10 s): bốn lực; Khỉ vui vào 111,43 s.<br>Không hình nào muộn quá 0,5 s. Chuyển động có easing; hạt khí, nét đứt, vạch đường, bánh xe chạy đều. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: 'Máy bay / 400 tấn / sao bay được?', 'bằng hơn 300 ô tô', 'Vì sao?', 'cần 4 triệu N', 'tay nghiêng, bị đẩy lên', 'cánh cong, chếch lên', 'đẩy ra sau, tiến tới', 'lực nâng', 'trên thấp, dưới cao', 'hiểu lầm: / gặp nhau ở mép sau?', 'khí trên tới / mép sau trước', 'chỉ chênh 7%', 'áp suất không khí', 'cánh hơn 500 m²', '1 m² × 700 kg', '7% × 525 m²', '= gần 4 triệu N', 'hai cách nhìn, một lực', 'Còn tốc độ?', 'nhanh x3, nâng x9', 'lực nâng theo tốc độ²', 'gần 300 km/h', 'cánh tà: rộng + cong hơn', 'lực đẩy chưa tới 1/3', 'động cơ chỉ đẩy tới', 'Tốc độ + cánh = bay!', 'Cảm ơn bạn đã xem!'. Dấu chồng, ký tự ² và × đúng, không ô vuông, không font dự phòng. PRS-A06 (đo DOM) đạt. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc ở S01-01-b (ảnh bìa không tính), ngạc nhiên ở S06-02, vui ở S07-01. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (lớn nhất 410/512 px, logo 540/1024 px). Khỉ ở góc/cạnh, không che máy bay, cánh hay mũi tên, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907/trắng). Máy bay, ô tô không logo hãng. Không logo góc, không intro. |
