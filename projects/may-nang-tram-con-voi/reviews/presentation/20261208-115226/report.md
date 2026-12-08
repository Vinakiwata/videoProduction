# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T11:52:26+07:00 · **Chốt:** 2026-12-08T11:52:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:50c03e7bd92c` |
| `00_brief/brief.yaml` | `ca7311ab2cc657c0` |
| `05_timeline/timeline.yaml` | `484d5128313a71f9` |
| `02_design/storyboard.yaml` | `2faf17b2d354dc00` |
| `06_animation/assets.yaml` | `21b59b8922fa47ac` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 14 khung hình, 1232 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 15 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 56 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 56 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 56 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 18 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạn nhỏ ngồi gốc cây chỉ lên mây, chữ móc 2 dòng trên tấm nền, nhãn loạt 'Khổng lồ mà vẫn… #3'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 14 khung hình theo storyboard: cắt cứng trong 13 giây đầu (sân rộng ↔ cận mặt ↔ khối 1 km ↔ đàn voi), crossfade khi sang sơ đồ (13,13 s), giữa các sơ đồ (17,13 s; 21,30 s; 25,43 s), sang lời mời (29,63 s), tập sau (33,83 s), màn kết (37,37 s): khung chuyển cảnh mờ dần sạch trong contact.png. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; cận mặt + voi trong mây 2,13 s cùng câu 2; Khỉ ngạc nhiên 3,53 s; khối 1 km 5,70 s, '500 tấn' 7,30 s; '500 : 5 = 100 voi' 9,33 s; kính lúp sợi tóc 13,0 s; giọt rơi cạnh thước 17,0 s; khí ấm 21,17 s; hạt mưa 25,30 s; câu hỏi số voi 29,50 s; 'sáng cao hơn tối 2 cm' 33,70 s; màn kết 37,23 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('mây nặng bằng 100 con voi', 'vẫn lơ lửng trên đầu bạn', 'nhỏ hơn sợi tóc', 'khí ấm đẩy lên', 'Cảm ơn bạn đã xem!'); dấu '…' trong nhãn loạt hiển thị đúng. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02-b, đọc sách S03-01-a, vui S04-01-a. Màn kết có logo. PNG giữ tỉ lệ (≤ 259/512 px). Khỉ ở cạnh phải/góc, không che bạn nhỏ, kính lúp hay bong bóng bình luận. |
