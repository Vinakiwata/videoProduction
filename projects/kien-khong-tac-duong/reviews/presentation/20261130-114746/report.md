# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-30T11:47:46+07:00 · **Chốt:** 2026-11-30T11:47:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:9832b2b175af` |
| `00_brief/brief.yaml` | `17142a6d93bd53b1` |
| `05_timeline/timeline.yaml` | `7db26e2620a2fa7a` |
| `02_design/storyboard.yaml` | `01b3f3c4d0021ebc` |
| `06_animation/assets.yaml` | `143dafb8c55dfed9` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 25 khung hình, 3411 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 38 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 117 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 117 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 117 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 29 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (117 khung mốc) và tờ cuối mỗi khung (/tmp/k_prs.png, 25 khung) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard.<br>- S01: ảnh bìa đủ từ khung 0 ('VÌ SAO / KIẾN KHÔNG / KẸT XE?!', đường kiến, phố kẹt, Khỉ thắc mắc, logo); phố kẹt + dấu hỏi 'kẹt xe… không lý do?'; hai dòng kiến 'kiến: gần như không tắc'; '4 luật của kiến' với bốn thẻ úp (thẻ 4 vào ngay sau mốc chụp cuối) và 'luật cuối: khó tin!'.<br>- S02: đường đua 22 xe 'Nhật Bản, 2008: 22 xe' → biển 30 'đi đều 30 km/h' → xe dồn cục '… vẫn đứng khựng!' → cột xe + đồng hồ bấm giờ 'chậm một nhịp', 'phanh mạnh hơn' → sóng cam + bóng ma 'sóng ngược: 15 km/h', '“tắc đường ma”' → kính lúp 'không ai có lỗi', 'cái tắc tự sinh ra'.<br>- S03: cầu kiến '25.000 kiến qua cầu' → cột 40/80% 'kiến: 80% vẫn chạy', 'gấp đôi con người' → thẻ 1 'không ích kỷ' + hàng kiến nối đuôi → thẻ 2 ba làn 'không cần chỉ huy' → thẻ 3 'chờ khi đông' + kiến chờ → đèn điều tiết 'từng xe nhập làn'.<br>- S04: thẻ 4 'lấp ổ gà bằng thân mình!' + kiến nằm trong ổ gà → ba ổ gà 'vừa khít từng lỗ' → biểu đồ 'thiếu vá: mồi giảm 30%'.<br>- S05–S06: 'nhường một chút, cả đàn nhanh hơn' → hai xe máy 'giữ khoảng cách đều' → vòng đua xe xanh '1 xe chạy đều: hết sóng tắc' → bốn thẻ ngửa 'bạn chọn luật nào?' + bình luận + Khỉ vui → màn kết logo, 'Cảm ơn bạn đã xem!', THEO DÕI, 'Giọng đọc tạo bằng AI'.<br>Lần chụp đầu thấy dòng kiến ba làn và xe cao tốc tràn ra ngoài ô (bản sao của lớp trôi lặp); đã cắt mọi SVG theo viewBox, chụp lại thì hết tràn. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 25 khung hình: crossfade 21, cut 4, đúng storyboard (timeline transition_in). Khung chuyển cảnh mờ dần sạch trong contact.png; các cut (S02-01→S02-02-a cùng đường đua, S02-03→S02-04→S02-05 cùng cột xe, S04-02 không có) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật, không khung kẹt hai cảnh. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): dấu hỏi 2,67 s trong cue 'chẳng thấy tai nạn'; dòng kiến 5,63 s đúng 'Trong khi đó'; bốn thẻ 13,0–14,2 s đúng 'Kiến có bốn luật'; biển 30 22,9 s đúng 'đi đều ba mươi cây số'; cụm xe dồn 25,3 s đúng 'Vậy mà một lúc sau'; đồng hồ bấm giờ 29,4 s đúng 'thời gian phản ứng'; đèn phanh 31,0–33,0 s đúng 'phanh mạnh hơn xe trước'; sóng 34,6 s đúng 'khuếch đại'; bóng ma 39,3 s đúng 'Đó là tắc đường ma'; kính lúp 41,2 s đúng 'không ai muốn tắc'; cột 80% 49,5 s trước lời 'tám mươi phần trăm'; thẻ 1/2/3 54,9 / 60,6 / 67,4 s đúng 'Luật thứ nhất/hai/ba'; đèn điều tiết 69,5 s đúng câu đèn điều tiết (69,1 s); thẻ 4 74,1 s; kiến rơi vào ổ gà 77,9 s đúng 'nằm xuống lấp kín'; 'cả đàn nhanh hơn' 90,5 s; vòng đua 97,6 s đúng 'Ở Mỹ'; Khỉ vui 107,4 s đúng 'Bình luận cho Khỉ'; nút THEO DÕI 110,5 s giữa lời CTA. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: 'kẹt xe… không lý do?', 'kiến: gần như không tắc', '4 luật của kiến', 'Nhật Bản, 2008: 22 xe', 'đi đều 30 km/h', '… vẫn đứng khựng!', 'chậm một nhịp', 'sóng ngược: 15 km/h', '“tắc đường ma”', 'không ai có lỗi', '25.000 kiến qua cầu', 'kiến: 80% vẫn chạy', '1. không ích kỷ', '2. tự chia 3 làn', '3. chờ khi đông', 'đèn điều tiết cao tốc', '4. lấp ổ gà / bằng thân mình!', 'thiếu vá: mồi giảm 30%', 'nhường một chút,', 'cả đàn nhanh hơn', 'giữ khoảng cách đều', '1 xe chạy đều: / hết sóng tắc', 'bạn chọn luật nào?', 'Cảm ơn bạn / đã xem!', 'THEO DÕI' — dấu tiếng Việt, '…', '“”', '%' hiển thị đúng font, không ô vuông. Chữ ảnh bìa, số trên thẻ và biển 30 vẽ trong SVG cũng là Be Vietnam Pro 800. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên ở S01-02 (kiến gần như không tắc), ngạc nhiên ở S04-01 (lấp ổ gà bằng thân mình), vui ở S06-01 (mời bình luận); ảnh bìa không tính. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc phải dưới, không che dòng kiến hay ổ gà, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907/trắng). Không logo hãng xe, không người thật. Không logo góc, không intro. |
