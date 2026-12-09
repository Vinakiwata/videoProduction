# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-09T19:44:00+07:00 · **Chốt:** 2026-12-09T19:44:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:aa70c5dc4c1f` |
| `00_brief/brief.yaml` | `b61098446bcb99b8` |
| `05_timeline/timeline.yaml` | `4b1d442c9b621db8` |
| `02_design/storyboard.yaml` | `c424a0d68474fecf` |
| `06_animation/assets.yaml` | `03760e3a4a1db0f4` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 13 khung hình, 1249 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 17 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 59 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 59 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 59 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 19 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: áp phích lưỡi bốn vùng chiếm gần nửa khung, chữ móc 'bản đồ vị giác sai!' 80 px, nhãn loạt 'Não bạn đang lừa bạn #4'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 13 khung hình theo storyboard: cắt cứng trong 8,3 giây đầu (bảng ↔ cận mặt ↔ bảng), crossfade sang lưỡi đầy chấm (8,30 s), nụ vị (11,37 s), móc giữa bài (14,60 s), 1901 (16,50 s), biểu đồ (20,60 s), sách 1942 (22,77 s), 1974 (27,50 s), lời mời (32,20 s), tập sau (35,40 s), màn kết (37,83 s): khung chuyển cảnh mờ dần đúng, không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; cận thìa đường 1,83 s cùng 'Thử ngay đi'; Khỉ ngạc nhiên 3,43 s cùng 'vẫn thấy ngọt'; nhãn 'đắng', 'ngọt' trên áp phích cùng câu 5,1–8,2 s; lưỡi đầy chấm 8,3 s cùng 'mọi vùng có nụ vị giác'; nụ vị 11,4 s; 'từ đâu?' 14,6 s cùng câu hỏi; 1901 16,5 s; biểu đồ 20,6 s cùng 'chênh lệch'; 1942 22,8 s; 1974 27,5 s; bong bóng 'ngọt!' 32,5 s; tập sau 35,4 s; màn kết 37,8 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('bản đồ vị giác sai!', 'đường ở cuống lưỡi?', 'đầu ngọt, cuống đắng?', 'khắp lưỡi: đủ 5 vị', '1974: vị nào cũng khắp lưỡi', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02, thắc mắc S02-04, vui S04-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. Khỉ ở cạnh, không che mặt bạn nhỏ hay áp phích chính. |
