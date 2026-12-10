# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-10T21:08:36+07:00 · **Chốt:** 2026-12-10T21:08:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:24b2ea7f3c24` |
| `00_brief/brief.yaml` | `3742816006a09885` |
| `05_timeline/timeline.yaml` | `ff388b9dad105aac` |
| `02_design/storyboard.yaml` | `eebec62cd822364c` |
| `06_animation/assets.yaml` | `ab5aee82087e1b92` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 17 khung hình, 2057 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 21 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 79 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 79 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 79 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 29 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard ở cả 17 khung. Khung 0 (0,00 s) đã đủ: hà mã đỏ loáng trên bờ, chữ móc 'mồ hôi đỏ như máu!' 80 px, nhãn loạt 'Động vật kỳ lạ #6'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 17 khung hình theo storyboard: cắt cứng ở 2,2 s (cận mặt) và S03-03→S03-04 (cùng cảnh lọ), crossfade ở các lần đổi ý (5,8 s sông, 9,7 s nắng, 15,6 s đánh nhau, 25,4 s gạc, 40,0 s chống nắng, 52,9 s câu chốt, 62,6 s cá mập, 65,4 s màn kết): khung chuyển cảnh mờ dần đúng; không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; cận mặt 2,2 s; hai bí ẩn 5,8 s; nắng 9,7 s; đánh nhau 15,6 s; 'Vì sao?' 21,6 s; gạc 25,4 s; ba giọt 30,1 s; hai lọ 34,4 s; 'giải cả hai bí ẩn' 37,3 s; kem chống nắng 40,0 s; kháng sinh 44,5 s; vết thương 49,3 s; lớp áo bảo vệ 52,9 s; lời mời 57,9 s; cá mập 62,6 s; màn kết 65,4 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('mồ hôi đỏ như máu!', 'màu đỏ đang cứu nó!', 'bí ẩn 1: không cháy nắng?', 'vết thương', 'trong suốt, đỏ, rồi nâu', 'kháng sinh bôi sẵn', 'lớp áo bảo vệ', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): thắc mắc S02-04, ngạc nhiên S03-04, vui S05-01, không che hà mã hay lọ màu. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. |
