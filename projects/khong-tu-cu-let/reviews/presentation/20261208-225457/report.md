# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-08T22:54:57+07:00 · **Chốt:** 2026-12-08T22:54:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d2ad1198de50` |
| `00_brief/brief.yaml` | `71f17b0edbd28ef5` |
| `05_timeline/timeline.yaml` | `4d571b405c54032a` |
| `02_design/storyboard.yaml` | `324087c1607d831d` |
| `06_animation/assets.yaml` | `66a5e55d452ad1f2` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 13 khung hình, 1208 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 14 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 57 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 57 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 57 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 15 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: cận bàn tay + lông vũ lớn, chữ móc 'không tự cù lét được!' 80 px, nhãn loạt 'Não bạn đang lừa bạn #3'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 13 khung hình theo storyboard: cắt cứng trong 7,7 giây đầu (bàn tay ↔ sofa ↔ bàn tay ↔ sofa), crossfade sang não (7,83 s), tín hiệu (10,13 s), bạn bè cù (14,27 s), rô bốt (18,03 s), đồng hồ (21,27 s), não lọc (25,03 s), lời mời (30,10 s), tập sau (33,73 s), màn kết (36,47 s): khung chuyển cảnh mờ dần sạch trong contact.png. |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; 'thử ngay' 1,97 s cùng câu 2; Khỉ ngạc nhiên 3,67 s; 'tiểu não đoán trước' 5,83 s; não 7,70 s; tín hiệu 10,00 s; bạn bè cù 14,13 s; 'rô bốt cù thì sao?' 17,90 s; 'chậm 0,2 giây' 21,13 s; não lọc + Khỉ đọc sách 24,90 s; câu hỏi + 'được!' + Khỉ vui 29,97 s; lưỡi 33,60 s; màn kết 36,33 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('không tự cù lét được!', 'tiểu não đoán trước', 'người khác cù: nhột thật!', 'chậm 0,2 giây: nhột trở lại!', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02-b, đọc sách S03-03-a, vui S04-01-a. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ (≤ 259/512 px). Khỉ ở cạnh, không che bàn tay hay bạn nhỏ. |
