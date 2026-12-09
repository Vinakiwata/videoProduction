# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-09T22:44:16+07:00 · **Chốt:** 2026-12-09T22:44:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:1bfd7dac489a` |
| `00_brief/brief.yaml` | `e9bc4e5a9195300f` |
| `05_timeline/timeline.yaml` | `4096d804b0f11ca7` |
| `02_design/storyboard.yaml` | `7aa7fb5baeebe931` |
| `06_animation/assets.yaml` | `92c064d8bb2bc127` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 13 khung hình, 1196 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 17 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 57 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 57 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 57 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 24 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: gấu nước hoạt hình lớn giữa vũ trụ, Trái Đất phía dưới, chữ móc 'sống sót ngoài vũ trụ!' 80 px, nhãn loạt 'Động vật kỳ lạ #1'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 13 khung hình theo storyboard: cắt cứng trong 11,5 giây đầu (vũ trụ ↔ hạt cát ↔ kính lúp ↔ sân rêu), crossfade sang câu hỏi giữa vũ trụ (11,47 s), tàu vũ trụ (13,87 s), khay (17,87 s), nhỏ nước (20,73 s), co thành viên (24,30 s), khối băng (27,77 s), lời mời (30,67 s), tôm tít (34,30 s), màn kết (36,77 s): khung chuyển cảnh mờ dần đúng; khung đầu S01-02 (1,97 s) trống trước lượt vào đầu tiên là được phép, không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; hạt cát 2,0 s cùng 'bé hơn hạt cát'; kính lúp 4,8 s cùng 'chưa tới một milimét'; sân rêu 8,5 s, Khỉ ngạc nhiên 9,3 s; 'sống sao được?' 11,5 s cùng câu hỏi; tàu vũ trụ 13,9 s cùng '2007'; khay 17,9 s cùng 'mười ngày'; nhỏ nước 20,7 s; co thành viên 24,3 s cùng 'bí mật'; khối băng 27,8 s; lời mời 30,7 s; tôm tít 34,3 s; màn kết 36,8 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('sống sót ngoài vũ trụ!', 'Động vật kỳ lạ #1', 'chưa tới 1 mm 8 chân', 'rêu ngoài sân', 'nhỏ nước: tỉnh lại!', 'đông đá 30 năm', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S02-02, thắc mắc S02-03, vui S04-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. Khỉ ở cạnh, không che gấu nước hay bạn nhỏ. |
