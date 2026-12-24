# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** pin-sac-80
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-24T22:20:05+07:00 · **Chốt:** 2026-12-24T22:20:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:c1c0f63125d6` |
| `00_brief/brief.yaml` | `725e16980f448212` |
| `05_timeline/timeline.yaml` | `219a57f4c5d580f5` |
| `02_design/storyboard.yaml` | `b82544c82bce9ecf` |
| `06_animation/assets.yaml` | `dd7462c64e526709` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 18 khung hình, 1957 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 22 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 54 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 54 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 54 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 32 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Đối chiếu check/contact.png với 02_design/frames: 18 khung đúng vị trí và lớp; cảnh tràn kín lớp dưới; vạch pin 80% và đoạn cam 80–100% nằm đúng trên màn hình điện thoại (x 27–73%), vạch 100% ở S05-01/02 cùng chỗ; Khỉ góc trái dưới ở S01-01, S05; góc phải ở S04-02 không che điện thoại; chữ và nút THEO DÕI trong vùng an toàn. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Cắt gọn ở các mốc 3,17; 7,40; 11,90; 17,37; 21,50; 25,57; 27,97; 31,87; 37,03; 40,67; 43,97; 48,97; 50,70; 54,10; 57,63; 58,23; 62,13 s; không có khung chuyển trùng hình lạ. S05-01 mở bằng fade vạch pin đầy và chữ (0,4 s) nên khung 1623 chỉ có cảnh trong 2 khung đầu. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Khung khớp lời theo phụ đề: vạch dừng 80%, đoạn cam bò ra từ 0,15 s đúng 'cố tình sạc chậm lại'; thỏ và ốc 3,17 s đúng 'Tám mươi phần trăm đầu sạc rất nhanh'; mặt cắt pin 7,40 s đúng 'Bí mật nằm ở những chỗ trống'; hạt chạy vào than chì 11,90 s đúng 'những hạt lithium'; xe buýt 21,50 s đúng 'giống xe buýt giờ cao điểm'; biểu đồ 25,57 s đúng 'hai chặng'; chặng 2 và ly nước 31,87 s đúng 'Chặng hai… rót nước chậm'; pin nóng 40,67 s đúng 'Ép thêm'; phòng đêm 43,97 s 'Lạ hơn nữa'; rạng sáng 48,97 s ngay trước 'gần sáng mới sạc nốt' (49,13 s); pin mờ dần 50,70 s 'càng nhanh hao mòn'; vạch 100% 54,10 s 'không phải lỗi'; teaser 58,23 s. Chủ dự án xem lại ở bản cuối. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng (PRS-A03 đạt); dấu tiếng Việt đúng ở 'cố tình chậm?', 'Đời thường kỳ lạ #1', '20% cuối lê thê', 'hạt lithium chui vào', 'đầy khi dòng gần 0', 'Cảm ơn bạn đã xem!'; ký tự % trong vạch pin hiển thị đúng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc ở câu móc (0 s), ngạc nhiên ở 'Lạ hơn nữa' (44,3 s), vui ở câu chốt (54,8 s), cộng logo màn kết; không che chữ hay vạch pin. |
