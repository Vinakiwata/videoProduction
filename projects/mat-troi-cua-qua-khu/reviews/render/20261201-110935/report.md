# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-01T11:09:35+07:00 · **Chốt:** 2026-12-01T11:10:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:bc8219a814b7` |
| `07_presentation/presentation.json` | `d96e79a57c50e86f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3576 khung = timeline (3576). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 44.7 dB (khung 1606, S03-05-a), trung bình 49.4 dB ≥ 40 dB; PSNR màu 34.0–41.2 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 12 khung từ MP4 ở 0,5 / 7 / 15 / 31 / 46 / 60 / 74 / 79 / 89 / 97 / 100 / 114 s (/tmp/mr_all.png) và so với contact.png của 07 (131 khung mốc): khớp từng khung — ảnh bìa chữ vẽ sẵn, bạn nhỏ vẫy Mặt Trời, đồng hồ, Khỉ thắc mắc, logo; 'hơi ấm: hàng chục nghìn năm' trên đồi chiều có tia nắng; '300.000 km mỗi giây' chuỗi chấm sáng từ Mặt Trời xuống Trái Đất; 'lực hút: tốc độ ánh sáng' với vòng sóng (đã đặt xuống dòng cố định sau khi lần render đầu thấy chữ 'sáng' rơi một mình); 'chưa tới 1 mm đã va' đường zíc zắc trong mặt cắt; trục thời gian '170.000 năm trước'; tia neutrino thẳng giữa zíc zắc; bàn tay mưa hạt '100 tỉ hạt qua móng tay'; hai cột 'trước'/'hôm nay'; hoàng hôn vòng Mặt Trời thật dưới chân trời; khúc xạ; trời đêm + bình luận + Khỉ vui. RND-A06 (PSNR độ sáng ≥ 40 dB ở mọi khung mốc) và RND-A04 (không đứng hình > 4 s — đã thêm chuyển động cho khung khúc xạ sau lần render đầu báo 4,9 s ở 98,7 s) đạt. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3576 khung (119,2 s) = timeline (RND-A05), bitrate trung bình 0,79 Mb/s (nhiều sao và chấm chuyển động). Soi vùng cắt cỡ thật 700×600 ở mặt cắt Mặt Trời có đường zíc zắc mảnh (71 s, /tmp/mr_crop.png): nét trắng 3 px sắc, vân sóng mờ trên nền cam không vỡ khối, không dải màu; cảnh sao (vũ trụ, trời đêm) chấm nhỏ còn rõ, không nhoè. |
