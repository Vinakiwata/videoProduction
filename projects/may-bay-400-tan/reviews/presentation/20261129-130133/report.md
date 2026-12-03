# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-29T13:01:33+07:00 · **Chốt:** 2026-11-29T13:01:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:687eb5649a71` |
| `00_brief/brief.yaml` | `c83cdc1920bbd95e` |
| `05_timeline/timeline.yaml` | `0084f75bee98455a` |
| `02_design/storyboard.yaml` | `a61b838fc534d609` |
| `06_animation/assets.yaml` | `d84042e0fc92a6d4` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 15 khung hình, 1721 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 23 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 63 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 63 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 63 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 10 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (63 khung mốc) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. - S01-00-a: câu hỏi 3 dòng, máy bay ngóc mũi, Khỉ thắc mắc, hiện đủ từ khung 0. - S01-01-a/b: máy bay lăn vào → '400 tấn' → máy bay bay lên + 'Vì sao vậy?'. - S02: mặt cắt cánh → dòng khí → mũi tên lực nâng chạm cánh, mũi tên khí xuống dưới mép sau. - S03: hạt áp suất, nhãn thấp/cao, hàng mũi tên ép, 'cùng một lực nâng'. - S04-01: cột x1/x4. - S04-02: đường băng, đồng hồ, 'gần 300 km/h'. Nhãn đã đổi từ '~300' vì dấu ~ nhỏ dễ đọc thành '-300'. - S04-03: máy bay nhìn trên, ô tạ, '1 m² gánh 700 kg'. - S05-01: động cơ, Khỉ ngạc nhiên, mũi tên đẩy. - S05-02: bốn lực, Khỉ vui. - S05-03: logo, cảm ơn, ĐĂNG KÝ, nhãn AI sát mép dưới. check/contact_ui.png: không chữ, Khỉ hay nút nào nằm dưới vùng giao diện che. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 15 khung hình: crossfade 8, cut 6, zoom_through 1, đúng storyboard. Khung chuyển cảnh trong contact.png: - 34 (ảnh bìa → đường băng, mờ dần); - 215 (zoom_through từ đường băng vào mặt cắt cánh); - 601 (sang cách nhìn áp suất); - 874 (sang cột so sánh); - 1006 (cột → đường băng); - 1146 (đường băng → máy bay nhìn trên); - 1295, 1431 (sang bầu trời); - 1604 (sang màn kết). Không giật, không khung 'settled' kẹt hai cảnh. Các cut S02-01→S02-02→S02-03 và S03-01→S03-02→S03-03 giữ nguyên mặt cắt cánh, chỉ thêm lớp. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (09:42 ngày 29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với nhịp giọng thật (voice_pauses ở cổng 05): - 72 (2,40 s): chưa có '400 tấn'; 114 (3,80 s) đã có — số vào 2,93 s, cuối 'bốn trăm tấn' (câu kết 3,53 s). - 162 (5,40 s): Khỉ thắc mắc vừa vào, đúng 'Vì sao vậy?' (lặng 5,20 s). - 396 (13,20 s): dòng khí đang chảy, mũi tên khí xuống vào 13,53 s ≈ 'đi xuống'. - 521 (17,37 s): lực nâng đã mọc (16,97 s), cùng 'đẩy ngược cánh lên'. - 668 (22,27 s): hạt trên cánh chạy nhanh, nhãn 'áp suất thấp' vào 22,30 s. - 935 (31,17 s): cột 4X đã mọc (30,70 s, 'Nhanh gấp đôi'). - 1071 (35,70 s): 'gần 300 km/h' (35,50 s ≈ 'ba trăm'). - 1216 (40,53 s): ô tạ đã rơi (39,60 s). - 1358 (45,27 s): Khỉ ngạc nhiên (44,10 s), mũi tên đẩy vào ngay sau đó (45,40 s). - 1599 (53,30 s): Khỉ vui (51,20 s, 'nhấc bổng'). Không hình nào muộn quá 0,5 s. Chuyển động có easing; hạt khí, vạch đường băng và khí phụt chạy đều nên không máy móc. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem cỡ thật f01071.jpg ('gần 300 km/h') và các khung chữ: 'Máy bay / 400 tấn / sao bay được?', 'cánh cong, chếch lên', 'lực nâng', 'áp suất thấp/cao', 'cùng một / lực nâng', 'nhanh x2, nâng x4', 'tốc độ x1/x2', 'cánh hơn 500 m²', '1 m² gánh 700 kg', 'động cơ chỉ đẩy tới', 'Cánh + tốc độ = bay!', 'Cảm ơn bạn đã xem!'. Dấu chồng (ầ, ấ, ế, ộ, ẩ, ợ) và ký tự ² đúng, không ô vuông, không font dự phòng. PRS-A06 (đo DOM) đạt sau khi dời nhãn tốc độ vào trong vùng an toàn (lúc pop nảy lên, tấm nền từng chạm cạnh phải). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc ở S01-01-b (thumbnail không tính), ngạc nhiên ở S05-01, vui ở S05-02. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (lớn nhất 410/512 px, logo 540/1024 px). Khỉ ở góc/cạnh, không che máy bay hay mũi tên, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907/trắng). Máy bay không logo hãng. Không logo góc, không intro. |
