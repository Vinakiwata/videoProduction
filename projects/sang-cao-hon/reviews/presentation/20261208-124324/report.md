# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** sang-cao-hon
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T12:43:24+07:00 · **Chốt:** 2026-12-08T12:43:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:f84280767deb` |
| `00_brief/brief.yaml` | `e572e2c612345a6a` |
| `05_timeline/timeline.yaml` | `85a15c7d53608141` |
| `02_design/storyboard.yaml` | `bbcfb92e0a6270eb` |
| `06_animation/assets.yaml` | `5fad34a8cb5b52f1` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 15 khung hình, 1275 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 16 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 63 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 63 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 63 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 16 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: bạn nhỏ đứng sát thước đo, vạch vàng trên đầu, chữ móc 'sáng cao hơn tối', nhãn loạt 'Bí mật cơ thể #2'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 15 khung hình theo storyboard: cắt cứng trong 10 giây đầu (phòng sáng ↔ phòng tối ↔ cột sống hiện trên lưng), crossfade khi sang sơ đồ (11,00 s; 13,10 s), sang cảnh ngủ (17,77 s), sơ đồ đĩa phồng (19,57 s), giờ đầu (21,73 s), đo cùng giờ (25,97 s), lời mời (30,10 s), tập sau (34,50 s), màn kết (38,70 s): khung chuyển cảnh mờ dần sạch trong contact.png. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; buổi tối 'hụt gần 2 cm' 1,97 s cùng câu 2; Khỉ ngạc nhiên 3,23 s; 'thủ phạm: đĩa đệm' 5,30 s; cột sống trên lưng + nhãn 'đĩa đệm' 7,03 s; đĩa bị ép 10,87 s; hai cột sống 12,97 s; ngủ 17,63 s; đĩa phồng 19,43 s; cột giờ đầu 21,60 s; đo cùng giờ + Khỉ đọc sách 25,83 s; '… mm?' + Khỉ vui 29,97 s; thìa và đũa 34,37 s; màn kết 38,57 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('sáng cao hơn tối', 'tối: hụt gần 2 cm', 'thủ phạm: đĩa đệm', 'ngủ: đĩa đệm phồng lại', 'giờ đầu: hụt hơn một nửa', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02-b, đọc sách S03-03-a, vui S04-01-a. Màn kết có logo. PNG giữ tỉ lệ (≤ 259/512 px). Khỉ ở cạnh trái/phải, không che bạn nhỏ, thước đo hay bong bóng. |
