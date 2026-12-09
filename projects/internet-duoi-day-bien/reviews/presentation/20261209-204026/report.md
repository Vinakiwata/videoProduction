# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-09T20:40:26+07:00 · **Chốt:** 2026-12-09T20:40:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:76b2d2e43734` |
| `00_brief/brief.yaml` | `200cfba3a77628b6` |
| `05_timeline/timeline.yaml` | `3f826e97b62938e0` |
| `02_design/storyboard.yaml` | `cd853ff77caf1c58` |
| `06_animation/assets.yaml` | `efed190b067f2f5f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 12 khung hình, 1157 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 17 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 52 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 52 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 52 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 24 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: sợi cáp phát sáng lớn dưới đáy biển, bạn nhỏ cầm điện thoại trên bờ, chữ móc 'tin nhắn lặn dưới biển!' 80 px, nhãn loạt 'Khổng lồ #4'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 12 khung hình theo storyboard: cắt cứng trong 12 giây đầu (biển ↔ cận mặt ↔ hai bờ ↔ vườn), crossfade sang mặt cắt cáp (12,03 s), cáp đứt (14,93 s), năm tuyến (17,53 s), mạng chậm (22,27 s), tàu sửa (26,0 s), lời mời (28,73 s), gấu nước (32,30 s), màn kết (35,40 s): khung chuyển cảnh mờ dần đúng, không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; cận gửi ảnh 1,97 s cùng câu 2; Khỉ ngạc nhiên 3,6 s cùng 'lặn qua đáy biển'; hai bờ 5,63 s cùng '99%'; vườn 9,10 s cùng 'ống nước tưới cây'; mặt cắt 12,03 s cùng 'sợi thuỷ tinh'; cáp đứt 14,93 s cùng câu hỏi; năm tuyến 17,53 s cùng '2023'; mạng chậm 22,27 s; tàu 26,0 s; lời mời 28,73 s; gấu nước 32,30 s; màn kết 35,40 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('tin nhắn lặn dưới biển!', 'gửi ảnh sang Mỹ?', 'sợi thuỷ tinh dẫn sáng', 'cáp đứt thì sao?', '2023: 5/5 tuyến sự cố', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02, thắc mắc S02-04, vui S04-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. Khỉ ở cạnh, không che mặt bạn nhỏ hay chỗ cáp đứt. |
