# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-11-30T13:09:42+07:00 · **Chốt:** 2026-11-30T13:09:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:cb19adbc00ff` |
| `00_brief/brief.yaml` | `f6baec4d6655ccb2` |
| `05_timeline/timeline.yaml` | `92ce861f663331dc` |
| `02_design/storyboard.yaml` | `267fb8033001f7ee` |
| `06_animation/assets.yaml` | `32b1cef4f3effd88` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 24 khung hình, 2877 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 35 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 108 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 108 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 108 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 28 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (108 khung mốc) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard.<br>- S01: ảnh bìa đủ từ khung 0 ('TÀU 200.000 TẤN / SAO KHÔNG / CHÌM?!', tàu nổi, đinh chìm, Khỉ thắc mắc, logo); cốc nước + đinh rơi chạm đáy; tàu trượt vào biển + 'hơn 200.000 tấn'; lưới 500 máy bay + Khỉ ngạc nhiên; thân tàu bí ẩn trên mặt cắt biển; tàu nghiêng có ổ khoá.<br>- S02: thân tàu hạ xuống nước, mũi tên dạt nước; mũi tên lực đẩy vàng; cân hai đĩa + hai nhãn; tàu hạ dần + lực đẩy mọc; hai mũi tên bằng nhau + 'bằng nhau: tàu nổi'.<br>- S03: khối nước + '195.000 m³' + '78 bể bơi Olympic' nối sang lưới bể bơi; khối thép nổi rồi rơi xuống đáy cạnh tàu; khoang không khí wipe vào + hai dòng chữ; câu chốt + Khỉ thích lắm.<br>- S04: vạch tải trọng, nước dâng tới vạch, 'tới vạch: dừng'; cửa sông.<br>- S05: khoang mũi ngập; tàu 16 khoang ngang chuyển sang chúi có tảng băng (đã thay dải nước mờ chữ nhật bằng bọt khí ở mũi); viên giấy bạc chìm; thuyền nổi + ba đồng xu.<br>- S06: bình luận + Khỉ vui; màn kết logo, 'Cảm ơn bạn đã xem!', nút THEO DÕI, nhãn AI sát mép dưới.<br>Không khung giữa/cuối nào trống (PRS-A04 đạt), lỗi JS 0. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 24 khung hình: crossfade 18, cut 6, đúng storyboard (timeline transition_in). Khung chuyển cảnh mờ dần sạch trong contact.png; các cut (S01-02-a→b cùng biển và tàu, S02-01→S02-02 và S02-04-a→b cùng mặt cắt tàu, S03-01→S03-02 cùng dòng '78 bể bơi Olympic', S05-03-a→b cùng chậu nước) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật, không khung kẹt hai cảnh. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): đinh chạm nước 1,7 s trong cue 'Thả một cây đinh thép… nó chìm ngay'; tàu trượt vào 3,9 s đúng 'Vậy mà một con tàu thép'; lưới máy bay 7,5 s đúng 'bằng năm trăm chiếc máy bay' (7,57 s); ổ khoá 13,8 s đúng 'Và cuối video'; tàu hạ xuống 17,2 s đúng 'Khi tàu hạ xuống nước'; cân 25,9 s trong 'Ác-si-mét đã tìm ra lực đẩy ấy bằng đúng'; hai lực bằng nhau 32,5 s đúng 'Tới khi lực đẩy bằng sức nặng'; '195.000 m³' 38,4 s đúng 'chừng một trăm chín mươi lăm nghìn'; khối thép rơi 48,0 s trong '…nên chìm'; 'tới vạch: dừng' 61,3 s đúng 'Chất hàng tới vạch ấy'; tàu chúi 77,7 s đúng 'Tảng băng làm thủng'; thuyền 83,0 s đúng 'Gấp chính miếng ấy'; Khỉ vui 89,8 s đúng 'Bình luận cho Khỉ biết nhé'. Lệch ≤ 0,5 s ở mọi mốc. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: 'đinh thép: chìm', 'hơn 200.000 tấn', '= 500 máy bay 400 tấn', 'bí mật trong thân tàu', 'cuối video: khi nào chìm?', 'Ác-si-mét tìm ra', 'nước bị chiếm chỗ', 'sâu hơn: đẩy mạnh hơn', 'bằng nhau: tàu nổi', '195.000 m³' (ký tự ³ có trong font), '78 bể bơi Olympic', 'thép đặc: cạnh 29 m', 'trung bình: nhẹ hơn nước', 'nổi nhờ chiếm đủ nhiều nước', 'vạch tải trọng', 'nước ngọt: chìm sâu hơn', 'nước chiếm chỗ không khí', '16 khoang, chịu được 4 / thủng 5 khoang: chìm', 'gấp thuyền: nổi', 'chở được bao nhiêu xu?' — dấu tiếng Việt đủ, không ký tự thay thế, chữ trong tấm nền xanh đậm, không tràn (vp.measure sạch). contact_ui.png (giao diện nền tảng che nhiều nhất): không chữ, Khỉ, nút nào bị che. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên ở S01-02 (tàu nặng bằng 500 máy bay mà nổi), thích lắm ở S03-05 (câu chốt), vui ở S06-01 (mời bình luận); ảnh bìa không tính. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc phải dưới trên mặt nước, không che tàu hay chữ, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907/trắng). |
