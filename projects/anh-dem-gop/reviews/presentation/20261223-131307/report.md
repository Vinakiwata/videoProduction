# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** anh-dem-gop
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-23T13:13:07+07:00 · **Chốt:** 2026-12-23T13:13:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:40aa632f89bd` |
| `00_brief/brief.yaml` | `466ea4ce092e0951` |
| `05_timeline/timeline.yaml` | `8b5fd30147d75c7a` |
| `02_design/storyboard.yaml` | `36ccc142545670e7` |
| `06_animation/assets.yaml` | `70aa1f00fa8b554b` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 1762 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 51 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 51 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 51 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 30 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames: 17 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; Khỉ góc trái dưới ở S01-01, S04-01, S05-01/02 không che điện thoại; chữ, nhãn loạt và nút THEO DÕI trong vùng an toàn. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 2,27; 7,40; 12,30; 15,10; 18,13; 22,43; 25,47; 29,37; 35,43; 39,47; 41,77; 43,50; 48,60; 51,43; 52,03; 55,70 s; không có khung chuyển trùng hình lạ. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: chồng ảnh sau điện thoại từ 0 s đúng 'không phải là một tấm ảnh'; lưới 15 tấm 2,27 s đúng 'Khi bạn bấm nút… mười lăm tấm'; tay rung 7,40 s đúng 'Sao không chụp một tấm'; tia sáng vào cảm biến 12,30 s 'hứng ánh sáng'; ảnh nhoè 15,10 s 'bị nhoè'; ảnh tối nhiễu 18,13 s 'hạt nhiễu'; hàng ảnh trên bàn 22,43 s 'nhiều tấm nhanh'; ảnh trượt vào chồng 25,47 s 'xếp các tấm cho khớp'; nhiễu mờ 29,37 s; đường rung 35,43 s 'đo xem tay bạn run'; tay và đá 39,47 s 'Tay càng vững'; đồi sao 41,77 s 'chụp sao trời', nhãn 4 phút 43,50 s; chốt về cảnh đầu 48,60 s; teaser Wi-Fi 52,03 s. Chủ dự án xem lại ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'không phải 1 tấm?', 'Đời thường kỳ lạ #2', 'lâu = nhoè', 'nhiễu mờ đi', 'vững = lâu', '4 phút / 1 ảnh', 'Cảm ơn bạn đã xem!'. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Lạ hơn nữa' (35,6 s), vui ở câu chốt (48,8 s), cộng logo màn kết; không che chữ hay màn hình điện thoại. |
