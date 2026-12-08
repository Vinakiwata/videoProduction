# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-29T19:00:39+07:00 · **Chốt:** 2026-11-29T19:00:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:234c873b46da` |
| `00_brief/brief.yaml` | `62ac65dd2bcf5a18` |
| `05_timeline/timeline.yaml` | `a3cbaab40bef1820` |
| `02_design/storyboard.yaml` | `e521127bee0b3335` |
| `06_animation/assets.yaml` | `908d3222953b27a3` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 25 khung hình, 3412 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 41 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 111 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 111 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 111 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 16 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (111 khung mốc) với 02_design/frames và ảnh ghép hình thật (/tmp/bf/ghep2.png): vị trí, lớp và nền khớp storyboard.<br>- S01-00: câu hỏi 2 dòng, tờ lịch đen, Khỉ thắc mắc, đủ từ khung 0; S01-01: túi đồ, nhãn % đỏ, 'Black Friday = Thứ Sáu Đen'; S01-02: mây đen, lịch đen, 'Sao lại "đen"?', Khỉ.<br>- S02: sổ sách → mực đỏ rồi mực đen + bút → thanh 11 tháng đỏ, ô cuối đen + mũi tên → dòng thời gian 1961/1981 với sổ nhỏ.<br>- S03: mây sét → toà nhà giao dịch (cờ bay trên mái) + lịch cũ, camera tiến chậm 'Thứ Sáu 24/9/1869' → chồng vàng + giá lên → túi vàng, giá sụp 163/133.<br>- S04: bản đồ Philadelphia → lịch tháng 11 → phố 1960 đoàn xe chạy vào → bóng bầu dục, đám đông → mũ cảnh sát, đồng hồ, ba biểu tượng → lịch đen 'Black Friday = ngày tồi tệ' + Khỉ ngạc nhiên.<br>- S05: băng rôn 'Big Friday: thất bại' + X → sổ + nơ → chấm lan khắp bản đồ + địa cầu.<br>- S06: điện thoại + tin đồn → X + dòng thời gian 1865/1961.<br>- S07: lịch đen, sổ bị X, ba biểu tượng, Khỉ thích → logo, cảm ơn, ĐĂNG KÝ, nhãn AI sát mép dưới.<br>check/contact_ui.png và PRS-A06: không chữ, Khỉ hay nút nào nằm dưới vùng giao diện che. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 25 khung hình: crossfade 16, cut 7, zoom_through 2, đúng storyboard (timeline transition_in). Khung chuyển cảnh trong contact.png mờ dần sạch: 34 (ảnh bìa → phố), 373 (phố → sổ, zoom_through), 564 (sổ → thanh năm), 720, 925 (dòng thời gian → mây sét), 1055, 1240, 1530, 1702 (bản đồ → lịch tháng), 1781 (lịch → phố 1960, zoom_through), 2074, 2207, 2307, 2503, 2638, 2806, 3097, 3286 (sang màn kết). Không giật, không khung kẹt hai cảnh. Các cut (S02-01→S02-02, S03-03→S03-04, S04-02-b→S04-03, S04-05→S04-06, S06-01→S06-02…) giữ nguyên nền và đối tượng chung, chỉ thêm lớp. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật):<br>- 109 (3,63 s): nhãn % và chữ dịch nghĩa đã có, giữa câu 'giảm giá Black Friday, nghĩa là Thứ Sáu Đen'.<br>- 278 (9,27 s): lịch đen dưới mây, chữ 'Sao lại "đen"?' giữa câu hỏi; Khỉ vào 9,40 s.<br>- 502 (16,73 s): mực đỏ đủ, mực đen đang vào đúng 'tiền lãi bằng mực đen'.<br>- 637 (21,23 s): ô cuối vừa hoá đen đúng 'chuyển sang có lãi'.<br>- 818 (27,27 s): mốc 1961 đã có, 1981 vào 27,43 s đúng 'một nghìn chín trăm tám mươi mốt'.<br>- 1143 (38,10 s): ngày 24/9/1869 trên lịch cũ khi đang đọc ngày tháng.<br>- 1435 (47,83 s): giá sụp, 163/133 đủ ngay sau 'Giá sụp'.<br>- 1611 (53,70 s): nhãn Philadelphia khi đọc tên thành phố.<br>- 1824 (60,80 s): đoàn xe đã vào đúng 'đổ về trung tâm mua sắm'.<br>- 1971 (65,70 s): đám đông vừa trồi lên đúng 'vỉa hè chật ních'.<br>- 2136 (71,20 s): biểu tượng tắc đường, tai nạn đang bật theo lời.<br>- 2243 (74,77 s): Khỉ ngạc nhiên đúng 'một ngày tồi tệ'.<br>- 2400 (80,00 s): băng rôn 'Big Friday'; X vào 81,27 s 'chẳng ai gọi theo'.<br>- 2717 (90,57 s): chấm lan khắp bản đồ, địa cầu vào 90,70 s.<br>- 3006 (100,20 s): X và dòng thời gian 1865/1961 sau 'Điều này cũng sai'.<br>- 3187 (106,23 s): ba biểu tượng đang bật theo 'kẹt xe, chen lấn… cảnh sát'.<br>Không hình nào muộn quá 0,5 s. Chuyển động có easing; kim đồng hồ quay đều. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: 'Vì sao gọi là / Thứ Sáu ĐEN?', 'Black Friday / = Thứ Sáu Đen', 'Sao lại "đen"?', 'chuyện sổ sách?', 'lỗ = đỏ, lãi = đen', 'từ đỏ sang đen', 'sớm nhất khoảng 1981', '1961: đã có tên', '1981: sổ sách', 'đen = tai hoạ', 'Thứ Sáu 24/9/1869', 'gom vàng, đẩy giá', 'giá vàng sụp', 'Philadelphia, / thập niên 1950–1960', 'ngày sau Lễ Tạ ơn', 'kẹt cứng, chật ních', 'tắc đường, tai nạn, / trộm vặt', 'Black Friday', '= ngày tồi tệ', '"Big Friday": / thất bại', 'một câu chuyện / đẹp hơn', 'lan khắp nước Mỹ, / rồi ra thế giới', 'lời đồn', '1865: / bỏ chế độ nô lệ', '1961: / tên Black Friday', 'cách nhau gần 100 năm', 'đen vì kẹt xe, / không vì tiền lãi', 'Cảm ơn bạn đã xem!'. Dấu chồng (ặ, ổ, ỗ, ẻ), gạch nối '–' và ngoặc kép đúng, không ô vuông, không font dự phòng. PRS-A06 (đo DOM) đạt. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc ở S01-02 (ảnh bìa không tính), ngạc nhiên ở S04-05/06, thích lắm ở S07-01. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (302/512 px, logo 540/1024 px). Khỉ ở góc phải dưới, không che lịch, sổ hay chữ, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907/trắng). Cửa hàng, túi đồ, băng rôn không tên hay logo thương hiệu. Không logo góc, không intro. |
