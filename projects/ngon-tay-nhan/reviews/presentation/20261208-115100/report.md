# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T11:51:00+07:00 · **Chốt:** 2026-12-08T11:51:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:8ad166b2cdb6` |
| `00_brief/brief.yaml` | `ac802a6bdd202382` |
| `05_timeline/timeline.yaml` | `e6a24d3bb4129245` |
| `02_design/storyboard.yaml` | `370a7b752e0ae2b5` |
| `06_animation/assets.yaml` | `7eedf86f4a8fbf63` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 15 khung hình, 1199 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 15 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 59 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 59 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 59 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 22 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạn nhỏ trong bồn vẫy tay nhăn, chữ móc 2 dòng (58 px) trên tấm nền, nhãn loạt 'Bí mật cơ thể #1'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 15 khung hình theo storyboard: cắt cứng trong 10 giây đầu (bồn tắm ↔ hai bàn tay), crossfade khi sang sơ đồ (11,70 s), sang cảnh ngâm tay (18,00 s), nhặt bi (21,60 s), hai nghiên cứu (26,17 s), lời mời (29,20 s), tập sau (33,43 s), màn kết (36,17 s): các khung chuyển cảnh mờ dần sạch trong contact.png. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; hai bàn tay 0,93 s giữa câu móc; 'đứt thần kinh' 2,30 s cùng câu 2; 'da ngấm nước phồng lên?' 6,03 s cùng câu 3; mặt cắt mạch máu 11,70 s ở 'mạch máu'; 'thịt xẹp, da nhăn' 14,43 s; phép thử bác sĩ 17,87 s; nhặt bi 21,47 s; 'còn đang tranh luận' 26,03 s; câu hỏi số phút 29,07 s; 'mây nặng 100 voi' 33,30 s; màn kết 36,03 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('ngón tay nhăn', 'đứt thần kinh: vẫn phẳng', 'thịt xẹp, da nhăn', 'nhặt đồ ướt nhanh hơn?', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02-b, đọc sách S03-01-a, vui S04-01-a. Màn kết có logo. PNG giữ tỉ lệ (≤ 259/512 px). Khỉ ở góc, không che bàn tay, chậu nước hay bong bóng bình luận. |
