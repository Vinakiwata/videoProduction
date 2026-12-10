# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** sua-bat-tu
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-10T11:32:09+07:00 · **Chốt:** 2026-12-10T11:32:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:02121294018e` |
| `00_brief/brief.yaml` | `908028a49805a2ff` |
| `05_timeline/timeline.yaml` | `6a28fd1fb92fe0e8` |
| `02_design/storyboard.yaml` | `3e4c7a4972d1dbce` |
| `06_animation/assets.yaml` | `0509e3c54d7718fb` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 30 khung hình, 3184 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 29 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 140 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 140 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 140 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 43 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard ở cả 30 khung. Khung 0 (0,00 s) đã đủ: con sứa trong suốt lớn, chữ móc 'không chết vì già!' 80 px, nhãn loạt 'Động vật kỳ lạ #3'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 30 khung hình theo storyboard: cắt cứng trong khoảng 12 giây đầu, crossfade ở các lần đổi ý (ví dụ 26,2 s sứa sáng giữa đàn, 29,1 s sứa chìm, 55,7 s phòng thí nghiệm, 79,6 s sứa lớn, 103,0 s màn kết): khung chuyển cảnh mờ dần đúng; khung đầu của sơ đồ trống 1 khung trước lượt vào là được phép; không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; quay ngược 2,2 s; bể sứa 5,7 s; móng tay út 7,9 s; dạ dày đỏ 11,9 s; phù du 17,1 s; vòng đời 19,9 s; câu hỏi 1 ở 26,2 s; co tròn 29,1 s; polyp 33,8 s; vòng lặp 41,6 s; tế bào 45,0 s; câu hỏi 2 ở 53,4 s; lọ polyp 59,8 s; gen 66,0 s; cột gấp đôi 70,9 s; câu hỏi 3 ở 79,6 s; cá 81,4 s; tàu 87,0 s; khắp nơi 90,8 s; lời mời 95,5 s; gấu túi 100,4 s; màn kết 103,0 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('không chết vì già!', 'nhỏ hơn móng tay út', 'tế bào tự đổi nghề', 'giống hệt gen, khắp nơi', 'bạn muốn về mấy tuổi?', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S02-01, thắc mắc S02-07, vui S06-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. Khỉ ở cạnh, không che con sứa hay bạn nhỏ. |
