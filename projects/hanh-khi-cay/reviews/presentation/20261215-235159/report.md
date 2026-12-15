# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-15T23:51:59+07:00 · **Chốt:** 2026-12-15T23:52:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:51144972e3fa` |
| `00_brief/brief.yaml` | `e7750165805757c7` |
| `05_timeline/timeline.yaml` | `212372f79ccde917` |
| `02_design/storyboard.yaml` | `8b17a2030630c57f` |
| `06_animation/assets.yaml` | `55c1c91b0d1ca034` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 16 khung hình, 1808 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 19 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 68 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 68 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 68 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 37 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Xem check/contact.png (khung mốc đầu/giữa/cuối mỗi khung hình và giữa mỗi chuyển cảnh) đối chiếu 02_design/frames: 16 khung đúng bố cục storyboard, chữ trong vùng an toàn có tấm nền, Khỉ ở góc phải, không phần tử nào bị cắt; khung đầu S02-02 (11,4 s) và S04-02 (34,5 s) trống trước lượt vào là đúng luật. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | Chuyển cảnh mượt: crossfade ở 6,4 s, 14,6 s, 21,4 s, 28,8 s, 37,8 s, 42,7 s, 46,7 s, 50,0 s, 53,5 s, 57,0 s; cut ở 2,7 s, 11,4 s, 26,4 s, 34,5 s, 52,5 s (khoảng ngắt giữ nguyên cảnh hành yên, không chữ). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm (29/11/2026) và sẽ xem bản cuối. Người duyệt đối chiếu khung mốc với giọng thật: hình mới vào đúng câu ở mọi khung (sương 2,7 s, chất thứ ba 6,4 s, khí cay 11,4 s, dao nén 14,6 s, chuột chũi 21,4 s, lựu đạn 26,4 s, mắt 28,8 s, nước mắt 34,5 s, hành cười 37,8 s, dao sắc 42,7 s, tủ lạnh 46,7 s, hành yên 50,0 s, dứa 53,5 s), chữ vào ≤ 0,3 s sau đầu câu. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | Font Be Vietnam Pro nhúng base64, chữ tiếng Việt đủ dấu ('thêm chất thứ ba', 'lựu đạn!'); không ký tự thiếu font. |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần: thắc mắc S01-02 (sương gì?), ngạc nhiên S03-02 (lựu đạn), vui S04-03 (hành không cay mắt); màn kết có logo và nút THEO DÕI. presentation lint SẠCH. |
