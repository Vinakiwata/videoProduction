# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-26T22:23:47+07:00 · **Chốt:** 2026-12-26T22:23:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:be18dd91c903` |
| `00_brief/brief.yaml` | `7ced0e392aa44b3b` |
| `05_timeline/timeline.yaml` | `7c4729aa34ed38c0` |
| `02_design/storyboard.yaml` | `3326eef5ed7616c6` |
| `06_animation/assets.yaml` | `3f41b2e59f586f1f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 18 khung hình, 1824 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 21 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 54 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 54 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 54 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 42 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames và tờ ghép: 18 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; Khỉ góc phải dưới ở S01-01, S04-01-a, S05-01/02 chỉ chạm mép bàn tay, không che màn hình; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn; màn kết bản Reels có logo Khỉ Khám Phá. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 2,07; 6,43; 11,37; 15,53; 19,47; 24,03; 27,30; 30,23; 34,00; 36,27; 41,53; 43,40; 46,87; 51,57; 54,43; 55,03; 57,77 s. Khung đầu mỗi cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn. Bộ đếm S02-03 cuộn số liên tục, ở khung giữa thấy số đang chuyển (cố ý, như bộ đếm nhảy). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: ô quay từ 0 s 'Ngón tay bạn đang kéo một chiếc máy đánh bạc'; chán/cực hay 2,07 s; hộp chim 6,43 s 'Chính chữ có thể ấy… chim bồ câu'; mổ nút 11,37 s; bộ đếm 10 15,53 s 'Cứ mổ đủ số lần cố định'; số nhảy 19,47 s 'Nhưng khi số lần cần mổ thay đổi'; hết hạt 24,03 s; máy đánh bạc 27,30 s; não im 30,23 s 'Trong não bạn'; não sáng 34,00 s 'Nó bùng lên'; cột video 36,27 s; chọn riêng 41,53 s 'Lạ hơn nữa'; phim não 43,40 s; sách và bảng tin 46,87 s; chốt 51,57 s; tập sau 55,03 s; màn kết 57,77 s. Chủ dự án xem bản có tiếng ở sản phẩm cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'máy đánh bạc?', 'Đời thường kỳ lạ #4', 'chán hay cực hay?', 'thưởng đều: có nghỉ', 'may rủi: mổ mãi', 'hết hạt vẫn mổ', 'quen thuộc: im', 'bất ngờ: bùng lên', 'lần vuốt nào?', 'chọn riêng: sáng hơn', 'không có trang cuối', 'bạn đang kéo cần', 'Tập sau: AI chỉ đoán', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Lạ hơn nữa' (41,7 s), vui ở câu chốt (51,8 s), cộng logo màn kết; không che chữ hay vật chính. |
