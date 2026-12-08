# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T23:03:24+07:00 · **Chốt:** 2026-12-08T23:03:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:7a46b196171e` |
| `00_brief/brief.yaml` | `da9425add207d555` |
| `05_timeline/timeline.yaml` | `73bda0c56c430886` |
| `02_design/storyboard.yaml` | `c4f7c1265cb21e88` |
| `06_animation/assets.yaml` | `b588be50f7b81da7` |
| `@platforms` | `dir:8d37ce9cb705` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 91 khung hình, 9155 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 30 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 289 khung mốc 1920×1080: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 289 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube (video ngang) (trên 54 · dưới 120 · trái 96 · phải 96 px) ở 289 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 57 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | check/contact.png mới: cảnh phủ kín 1920×1080, nhãn trên tấm nền góc trên trái, Khỉ góc dưới phải ở khung phản ứng; S02-03 (42,8–49,2 s) nay là hộp hơi nước + 'nước dẫn nhiệt tốt?' khớp lời; S02-07 cân thăng bằng + 'dẫn nhiệt gần như bằng nhau'; màn kết đủ logo, cảm ơn, câu hỏi, nút, Khỉ, nhãn AI. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển chương dùng crossfade, trong chương là cut; khung transition trên tờ khung cho thấy hai cảnh chồng mờ đúng. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Mốc theo timeline giọng thật; nhãn bật đúng đầu đoạn (vd. 'ít hơi nước' 53,5 s khi lời nói 'càng chứa được ít hơi nước'); giữa start/mid/end có zoom chậm và bi hơi nước dịch nhẹ. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Be Vietnam Pro nhúng; dấu đúng ('chưa tới vài phần trăm', 'dẫn nhiệt gần như bằng nhau', 'chưa đủ bằng chứng'); lint SẠCH, không chữ tràn. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ PNG gốc ở 3 phản ứng + màn kết cùng logo; nhãn 'Giọng đọc tạo bằng AI' ở đáy màn kết suốt 296–305 s. |
