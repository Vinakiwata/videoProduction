# Báo cáo kiểm duyệt — Web trình chiếu

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `presentation` · checklist "Kiểm duyệt web trình chiếu" v2
- **Bắt đầu:** 2026-12-10T09:45:51+07:00 · **Chốt:** 2026-12-10T09:45:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `07_presentation` | `dir:d9986a051ee4` |
| `00_brief/brief.yaml` | `fcafee274203d5dc` |
| `05_timeline/timeline.yaml` | `1bab85b0c484fdb6` |
| `02_design/storyboard.yaml` | `c192eab7776f269d` |
| `06_animation/assets.yaml` | `68a32af85806a4ab` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PRS-A01 | Cấu trúc | presentation.json khớp đầu vào (timeline, storyboard, hình, giọng) | Chặn | auto | ✅ Đạt | presentation.json khớp đầu vào: 12 khung hình, 1191 khung. |
| PRS-A02 | Cấu trúc | Mọi hình có trong assets/ và trùng hash với 06_animation | Chặn | auto | ✅ Đạt | 17 hình có trong assets/ và trùng hash với 06_animation. |
| PRS-A03 | Nhận diện | Font nhận diện có file, có giấy phép và trình duyệt nạp được | Chặn | auto | ✅ Đạt | Font Be Vietnam Pro: 4 file kèm giấy phép, trình duyệt đã nạp. |
| PRS-A04 | Kỹ thuật | Dựng thử không lỗi JS/console, đúng khung của brief, không khung đen hay trống | Chặn | auto | ✅ Đạt | Dựng thử 50 khung mốc 1080×1920: không lỗi JS hay console, không khung đen/trống. |
| PRS-A05 | Kỹ thuật | Tất định — tua xuôi, tua ngược cho ảnh trùng hash điểm ảnh | Chặn | auto | ✅ Đạt | Tất định: 50 khung chụp xuôi rồi ngược trùng hash điểm ảnh. |
| PRS-A06 | Hiển thị | Chữ không tràn box và nằm trong vùng an toàn của các nền tảng đã chọn (đo trong DOM) | Nghiêm trọng | auto | ✅ Đạt | Chữ nằm gọn trong box và trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px) ở 50 khung mốc. |
| PRS-A07 | Chuyển động | Mọi vòng lặp và chuyển động lớp có công thức; cảnh có loop phải chạy bằng lớp | Nghiêm trọng | auto | ✅ Đạt | Mọi vòng lặp phần tử và 24 chuyển động lớp đều có công thức; cảnh có loop đều chạy bằng lớp. |
| PRS-A08 | Cấu trúc | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại | Chặn | auto | ✅ Đạt | Tờ kiểm và tờ ảnh khung mốc khớp bản dựng hiện tại. |
| PRS-C01 | Bố cục | Bố cục từng khung hình khớp storyboard (vị trí, thứ tự lớp, nền) | Chặn | Claude | ✅ Đạt | Khung dọc 1080×1920. So check/contact.png (khung mốc chụp hai lượt xuôi rồi ngược, 0 lỗi JS) với 02_design/frames và ảnh ghép hình thật: vị trí, lớp và nền khớp storyboard. Khung 0 (0,00 s) đã đủ: tôm tít duỗi càng đấm nứt kính bể, chữ móc 'đấm vỡ kính bể!' 80 px, nhãn loạt 'Động vật kỳ lạ #2'. |
| PRS-C02 | Chuyển cảnh | Chuyển cảnh mượt, đúng loại đã khai | Nghiêm trọng | Claude | ✅ Đạt | 12 khung hình theo storyboard: cắt cứng trong 13,7 giây đầu (bể ↔ bàn tay ↔ tốc độ ↔ lò xo), crossfade sang câu hỏi (13,70 s), bong bóng (16,63 s), cắt cứng sang loé sáng (19,50 s), crossfade vỏ ốc (22,93 s), bể vỡ 1998 (25,57 s), lời mời (30,60 s), sứa (33,97 s), màn kết (36,57 s): khung chuyển cảnh mờ dần đúng; khung đầu của sơ đồ cắt cứng (5,73 s, 19,50 s) trống 1 khung trước lượt vào là được phép, đến khung thứ 2 sơ đồ đã hiện (scale_in 0,3 s); không khung trống giữa chừng (PRS-A04). |
| PRS-C03 | Chuyển động | Chuyển động tự nhiên, khớp lời đọc | Chặn | Claude | ✅ Đạt | Chủ dự án giao việc chấm và sẽ xem bản cuối. Đối chiếu khung mốc với giọng thật (timeline + phụ đề): khung 0 có lời ngay; bàn tay 2,17 s cùng 'cỡ bàn tay', Khỉ ngạc nhiên 3,63 s cùng 'như viên đạn'; tốc độ 5,73 s cùng 'ba phần nghìn giây'; lò xo 9,53 s; câu hỏi 13,70 s; bong bóng 16,63 s cùng 'xé nước ra'; loé sáng 19,50 s cùng 'cú thứ hai'; vỏ ốc 22,93 s; bể vỡ 25,57 s cùng 'năm 1998'; lời mời 30,60 s; sứa 33,97 s; màn kết 36,57 s. |
| PRS-C04 | Hiển thị | Chữ đúng font nhận diện, đọc rõ, không lỗi dấu tiếng Việt | Chặn | Claude | ✅ Đạt | check_manifest.fonts: trình duyệt nạp 'Be Vietnam Pro' 700 và 800, font nhúng base64 (OFL). Dấu tiếng Việt đủ ở mọi khung chữ ('đấm vỡ kính bể!', 'Động vật kỳ lạ #2', 'lò xo yên ngựa', 'cú thứ hai, loé sáng!', 'vỡ vỏ ốc, vỏ cua', 'Cảm ơn bạn đã xem!'). |
| PRS-C05 | Nhận diện | Linh vật và thương hiệu đúng luật kênh | Nghiêm trọng | Claude | ✅ Đạt | Khỉ phản ứng 3 lần (DSN-A11): ngạc nhiên S01-02, thắc mắc S02-03, vui S04-01. Màn kết có logo, không nhãn AI (quyết định chủ dự án). PNG giữ tỉ lệ. Khỉ ở cạnh, không che tôm tít hay bàn tay. |
