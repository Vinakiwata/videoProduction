# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-29T20:36:23+07:00 · **Chốt:** 2026-11-29T20:36:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:836899afdcf2` |
| `00_brief/brief.yaml` | `d4d745f744853dbc` |
| `05_timeline/timeline.yaml` | `c5ba6d233f51d337` |
| `02_design/storyboard.yaml` | `5e71494f470bd1f0` |
| `06_animation/assets.yaml` | `c0ed7124140bad01` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 21 khung hình, 3166 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 35 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 97 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 97 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 97 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 17 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (97 khung mốc) và tờ giữa khung (/tmp/sx_prs.png, 21 khung) với 02_design/frames và ảnh ghép hình thật (/tmp/sx_ghep.png): vị trí, lớp và nền khớp storyboard.<br>- S01-00: ảnh bìa đủ từ khung 0 ('1 TRIỆU', 'VỆ TINH AI?!', Trái Đất, dòng vệ tinh, vệ tinh lớn, Khỉ ngạc nhiên, logo). S01-01: giấy phép + dấu, nhãn ngày; tên lửa + vành vệ tinh dày quanh Trái Đất. S01-02: vệ tinh Starmind, wifi gạch, chip AI, 'trung tâm dữ liệu AI trên trời'.<br>- S02: Trái Đất + chấm thưa 'hiện có khoảng 17.000' → khối nhỏ so với lưới 60, Khỉ ngạc nhiên (giữ qua đoạn lặng S02-03) → quỹ đạo 'Starmind, 500–1.000 km'.<br>- S03: nhà kho máy chủ + điện thoại hỏi → cột điện, giọt nước 'tốn điện, tốn nước' → ngày đêm 'nắng gần như liên tục' → vệ tinh + laser 'khoảng 175 kW mỗi vệ tinh'.<br>- S04: nhiệt kế 'vũ trụ không "lạnh"?' + Khỉ thắc mắc → hai ô toả nhiệt 'chỉ toả nhiệt bằng bức xạ' → tấm tản nhiệt + 4 sân bóng rổ '1 MW cần khoảng 1.600 m²' → quỹ đạo đan nhau 'bay sát nhau tăng tới 10.000 lần' → ba biển phản đối + kế hoạch 'kế hoạch rác: chưa duyệt'.<br>- S05: dòng thời gian 5 mốc hiện lần lượt → 'được phép, chưa chắc làm được' + ba thẻ câu hỏi.<br>- S06: Trái Đất + vành vệ tinh, 'Bạn nghĩ sao? Bình luận nhé!', bong bóng, Khỉ vui → màn kết logo, 'Cảm ơn bạn đã xem!', nút THEO DÕI, 'Giọng đọc tạo bằng AI' sát mép dưới. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 21 khung hình: crossfade 17, cut 4, đúng storyboard (timeline transition_in). Khung chuyển cảnh mờ dần sạch (/tmp/sx_tr.png và contact.png): 34 (ảnh bìa → giấy phép), 195 (Trái Đất → vệ tinh Starmind), 403, 550, 662, 812, 1090, 1293, 1461, 1577 (nhiệt kế → toả nhiệt), 1789, 1994, 2166, 2411 (phản đối → dòng thời gian), 2641, 2846, 3046 (sang màn kết). Không giật, không khung kẹt hai cảnh. Các cut (S01-01-a→b, S02-02→S02-03, S03-01→S03-02) giữ nguyên nền và đối tượng chung, chỉ thêm lớp. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật):<br>- 108 (3,60 s): giấy phép đã đóng dấu (2,57 s) trong cue 'cho phép SpaceX phóng tới'; 149 (4,97 s): tên lửa và vành vệ tinh dày đúng 'một triệu vệ tinh lên quỹ đạo'.<br>- 294 (9,80 s): wifi gạch và chip AI đã có, nhãn 'trung tâm dữ liệu AI trên trời' giữa câu 'cho trí tuệ nhân tạo'.<br>- 472 (15,73 s): chấm thưa + nhãn '17.000' đúng 'mười bảy nghìn vệ tinh'.<br>- 592 (19,73 s): lưới 60 khối đủ, Khỉ ngạc nhiên vào 19,93 s, trong cue 'gấp gần sáu mươi lần'.<br>- 891 (29,70 s): nhà kho, điện thoại hỏi vừa vào đúng 'nơi trí tuệ nhân tạo chạy'.<br>- 1187 (39,57 s): ngày đêm + 'nắng gần như liên tục' đúng 'tấm pin mặt trời… luôn có nắng'.<br>- 1372 (45,73 s): vệ tinh + laser trước 'tia la de' (45,77 s).<br>- 1514 (50,47 s): Khỉ thắc mắc vừa vào (49,87 s) đúng 'không hề lạnh như ta tưởng'.<br>- 1887 (62,90 s): sân bóng rổ đang vào trong cue 'rộng gần bằng bốn sân bóng rổ'.<br>- 2075 (69,17 s): nhãn '10.000 lần' đã có trước lời 'mười nghìn lần'.<br>- 2284 (76,13 s): kế hoạch + đồng hồ cát đúng 'Kế hoạch xử lý vệ tinh'.<br>- 2521 (84,03 s): mốc 2033 có, 2035 đang vào; mốc 2040 vào 85,47 s đúng lời.<br>- 2739 (91,30 s): ba thẻ câu hỏi đúng 'Giá phóng, tiền mua chip…'.<br>- 2941 (98,03 s): bình luận vừa vào đúng 'Bình luận cho Khỉ'; 3103 (103,43 s): nút THEO DÕI giữa lời CTA. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: '25/11/2026 — được phép', 'trung tâm dữ liệu AI / trên trời', 'hiện có khoảng 17.000', 'gấp gần 60 lần', '17.000', '1 triệu', 'Starmind, 500–1.000 km', 'nhà kho đầy máy tính', 'tốn điện, tốn nước', 'nắng gần như liên tục', 'khoảng 175 kW mỗi vệ tinh', 'vũ trụ không "lạnh"?', 'chỉ toả nhiệt bằng bức xạ', '1 MW cần khoảng 1.600 m²', 'bay sát nhau tăng / tới 10.000 lần', 'kế hoạch rác: chưa duyệt', 'mốc hạn của giấy phép', '2026: cấp phép', '2033: vệ tinh đầu', '2035: 10%', '2038: 50%', '2040: đủ', 'được phép, / chưa chắc làm được', 'Bạn nghĩ sao? / Bình luận nhé!', 'Cảm ơn bạn / đã xem!', 'THEO DÕI' — dấu tiếng Việt, '²', '%', ngoặc kép hiển thị đúng font, không ô vuông. Chữ ảnh bìa vẽ trong SVG cũng là Be Vietnam Pro 800. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên ở S02-02/03 (gấp 60 lần), thắc mắc ở S04-01 (vũ trụ không lạnh?), vui ở S06-01 (mời bình luận); ảnh bìa không tính. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (≤ 302/512 px, logo ≤ 1024 px). Khỉ ở góc phải dưới, không che lưới, nhiệt kế hay Trái Đất, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907/trắng). Không logo SpaceX, Amazon, Viasat hay người thật (tên hãng chỉ nằm trong lời đọc như chủ thể tin). Không logo góc, không intro. |
