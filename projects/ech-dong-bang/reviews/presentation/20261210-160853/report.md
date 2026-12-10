# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ech-dong-bang
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-10T16:08:53+07:00 · **Chốt:** 2026-12-10T16:08:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:893347bc375c` |
| `00_brief/brief.yaml` | `2ab87cda860e27e1` |
| `05_timeline/timeline.yaml` | `a36b10d6006238ba` |
| `02_design/storyboard.yaml` | `cb85e1f519ddca4c` |
| `06_animation/assets.yaml` | `217bb92ac7545943` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 31 khung hình, 3216 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 30 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 141 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 141 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 141 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 51 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard ở cả 31 khung. Khung 0 (0,00 s) đã đủ: ếch đông cứng mắt trắng lớn, chữ móc 'đóng băng rồi sống lại!' 80 px, nhãn loạt 'Động vật kỳ lạ #5'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 31 khung hình theo storyboard: cắt cứng trong 7 giây đầu và giữa các cặp khung cùng cảnh (S03-05→S03-06, S03-08→S03-09, S03-10→S03-11, S04-01→S04-02), crossfade ở các lần đổi ý (22,2 s mặt cắt, 42,2 s gan, 60,4 s lịch, 81,7 s mùa xuân, 101,4 s hà mã, 104,1 s màn kết): khung chuyển cảnh mờ dần đúng; khung đầu sơ đồ trống trước lượt vào là được phép; không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; ếch tan băng nhảy 2,4 s; rừng Alaska 6,5 s; âm 45 °C 11,0 s; đáy hồ 14,0 s; dưới lá 17,4 s; câu hỏi 1 ở 20,0 s; băng len 22,2 s; quanh cơ quan 25,4 s; mắt trắng 28,1 s; tim chậm 31,6 s; tim ngừng 37,3 s; câu hỏi 2 ở 40,3 s; gan tiết đường 42,2 s; chống đông 46,3 s; băng ở ngoài 50,1 s; gấp 100 lần 53,8 s; người 56,7 s; câu hỏi 3 ở 60,4 s; 7 tháng 62,3 s; âm 34 °C 67,4 s; ngày–đêm 70,4 s; tim não im lặng 75,0 s; 60% 77,9 s; câu hỏi 4 ở 81,7 s; ba bước 83,9 s; chưa ai biết 88,6 s; trứng 92,4 s; lời mời 96,1 s; hà mã 101,4 s; màn kết 104,1 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('đóng băng rồi sống lại!', 'tim ngừng nhiều tháng', 'âm 45 °C', 'chết cóng?', 'băng bao quanh cơ quan', 'mắt trắng đục', 'đường chống đông', 'tan, đông, tích đường', 'ngày sinh nhật!', 'tập sau: hà mã', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S02-05, ngạc nhiên S03-06, vui S06-01, ở góc trên trái trên nền trời, không che con ếch hay bạn nhỏ. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. |
