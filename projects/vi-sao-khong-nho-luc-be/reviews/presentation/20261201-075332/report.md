# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-01T07:53:32+07:00 · **Chốt:** 2026-12-01T07:53:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:83558e75e165` |
| `00_brief/brief.yaml` | `b58c62611a9ac54c` |
| `05_timeline/timeline.yaml` | `a011c2ca356c1fcf` |
| `02_design/storyboard.yaml` | `c2e08912a6e88a4f` |
| `06_animation/assets.yaml` | `348d537c0cf0952a` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 25 khung hình, 3373 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 31 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 117 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 117 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 117 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 27 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (117 khung mốc chụp hai lượt xuôi rồi ngược, không lệch) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Dựng lại sau khi vẽ lại người (1/12/2026): mặt, tóc, tay của em bé, mẹ, bé gái, bé trai hiện đúng trong khung mốc của S01-00, S01-01, S02-01/02/03, S03-01, S04-04/05, S05-03; phòng khách tường xanh lá nhạt.<br>- S01: ảnh bìa đủ từ khung 0; phòng em bé + lịch; dải khung ký ức trắng/có hình; não khoá + Khỉ ngạc nhiên.<br>- S02: bé đạp đồ chơi treo nôi → lịch 7 ngày; phòng chụp não; não có hồi hải mã + ảnh lạ + dấu tích, 'từ 1 tuổi'.<br>- S03: phòng khách 'Memory, 2014'; biểu đồ 60/40; trục thời gian 7 tuổi.<br>- S04: tế bào mới; chuột con + mạch; thư viện; góc chơi + bong bóng từ → bong bóng từ cũ; sách không tên + kính lúp; chuột + tia sáng 'chiếu sáng: ký ức quay lại'.<br>- S05: đám đông 6.641 người; ký ức ghép; phòng khách 'rồi sao nữa?' + bong bóng lời của bé.<br>- S06: não lớn + Khỉ thích lắm; bình luận + Khỉ vui; màn kết. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 25 khung hình: crossfade 21, cut 4, đúng storyboard (timeline transition_in). Khung chuyển cảnh mờ dần sạch trong contact.png; các cut (khung đầu S01-00, S02-01→S02-02 cùng phòng em bé, S02-04→S02-05 cùng não, S04-04→S04-05 cùng góc chơi) giữ nguyên nền và đối tượng chung, chỉ thêm lớp; không giật, không khung kẹt hai cảnh. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026, 'chỉ hỏi tôi 2 lúc') và sẽ xem bản cuối. Người duyệt chấm bằng cách đối chiếu khung mốc với giọng thật (timeline + phụ đề ngắt theo lặng thật): lịch bật 1,13 s trong 'Hơn một nghìn ngày đầu đời'; Khỉ ngạc nhiên 10,63 s trong 'Sai rồi. Và ký ức ấy có thể vẫn còn'; lịch 7 ngày 18,03 s đúng 'Một tuần sau'; ảnh lạ 27,33 s đúng 'Bé xem ảnh lạ'; '8–9 tuổi: dưới 40%' 41,77 s trong 'Đến tám, chín tuổi'; 'tế bào mới: ký ức mờ đi' 56,93 s đúng cue đó; bong bóng từ 66,73 s trong 'vốn từ đã nhiều hơn hẳn'; 'chiếu sáng: ký ức quay lại' 79,3 s đúng 'chiếu ánh sáng vào nhóm tế bào'; bong bóng lời của bé 97,17 s đúng 'nhớ nhiều chi tiết hơn'; Khỉ vui 106,13 s trong 'Bình luận cho Khỉ biết nhé!'. Một chỗ sớm: dòng 'gần 40%' 85,7 s hiện trước lời khoảng 1,5 s (để đủ thời gian đọc). |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro 700' và '800', font nhúng base64 (OFL). Xem các khung chữ: dấu tiếng Việt đủ ('hơn 1.000 ngày đầu đời', 'hồi hải mã sáng = nhớ lâu', 'phai mạnh quanh 7 tuổi', 'sách không tên: không tìm ra', 'gần 40%: “nhớ” từ 2 tuổi trở xuống', 'không quên vì lười, vì não lớn quá nhanh'…), ký hiệu '–', '%', '·', dấu ngoặc kép cong hiển thị đúng font; không ô vuông thiếu chữ; console không lỗi (errors rỗng). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên ở S01-03 (ký ức có thể vẫn còn), thích lắm ở S06-01 (câu chốt), vui ở S06-02 (mời bình luận); ảnh bìa không tính. Màn kết có logo Khỉ Khám Phá. PNG giữ tỉ lệ, không phóng quá cỡ (≤ 281/512 px, logo 540/1024 px). Khỉ ở góc phải dưới, không che não hay bong bóng, luôn trong vùng an toàn. Nền và chữ theo brand (#0B3D91, #0078E0, chữ vàng #FFC907 và trắng trên tấm nền xanh đậm). |
