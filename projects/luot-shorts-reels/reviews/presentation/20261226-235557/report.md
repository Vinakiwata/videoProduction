# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-26T23:55:57+07:00 · **Chốt:** 2026-12-26T23:55:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:b6cc62e2d9ca` |
| `00_brief/brief.yaml` | `8dab83af28c04e4b` |
| `05_timeline/timeline.yaml` | `a868f2c2322570f6` |
| `02_design/storyboard.yaml` | `fe4e121368de57a6` |
| `06_animation/assets.yaml` | `262a71dd433c6f7f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 18 khung hình, 2012 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 24 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 54 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 54 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 54 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 44 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames và tờ ghép: 18 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; Khỉ thắc mắc góc phải dưới ở S01-01 chỉ chạm mép tay, Khỉ ngạc nhiên nằm trên hộp A đã mờ (không che hộp B), Khỉ vui ở S04-02 chỉ chạm mép tay; chữ, nhãn loạt, nhãn hai thanh và nút THEO DÕI trong vùng an toàn; màn kết bản Reels có logo Khỉ Khám Phá. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 2,87; 7,77; 11,67; 16,03; 20,43; 25,00; 28,07; 30,30; 33,03; 35,83; 39,60; 46,03; 50,30; 55,03; 60,37; 60,97; 64,03 s. Khung đầu mỗi cảnh chưa hiện nhãn (fade vào), giữa và cuối khung có nhãn; S04-03 khung đầu chưa có thanh, giữa khung hai thanh đã chạy ra đủ. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: đồng hồ 0 s 'Bạn định xem một video thôi'; hai hộp A/B 2,87 s 'Vì sao lướt mãi…hai con chim bồ câu'; mổ nút 7,77 s; chim A 11,67 s 'Chim A:'; chim B 16,03 s 'Chim B:'; hết hạt 20,43 s 'Thôi không cho hạt nữa'; vuốt = mổ 25,00 s 'Lướt video cũng vậy'; chán/hay 28,07 s; 'video hay ở đâu' 30,30 s 'Và bạn không biết…'; não im 33,03 s, não sáng 35,83 s 'Lúc ấy dopamine bùng lên'; bảng tin 39,60 s; bạn = chim B 46,03 s 'Tóm lại'; điểm dừng 50,30 s; hai thanh 55,03 s 'Trong một thử nghiệm'; tập sau 60,97 s; kết 64,03 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở '1 video = 1 tiếng?', 'Đời thường kỳ lạ #4', 'vì sao không dừng được?', 'chim A: chắc chắn có hạt', 'chim B: lúc có lúc không', 'hết hạt: B vẫn mổ', 'vuốt = mổ nút', 'chán = không hạt', 'video hay ở đâu?', 'thích điều bất ngờ', 'dopamine bùng lên', 'không có trang cuối', 'bạn = chim B', 'tự đặt điểm dừng', 'lướt ít hơn', 'không nhắc', 'có lời nhắc', 'Tập sau: AI chỉ đoán', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Tóm lại… bạn = chim B' (46,3 s), vui ở mẹo 'tự tạo điểm dừng' (50,7 s), cộng logo màn kết; không che chữ hay vật chính. |
