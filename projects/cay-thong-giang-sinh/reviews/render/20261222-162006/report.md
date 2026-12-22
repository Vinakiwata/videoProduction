# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-22T16:20:06+07:00 · **Chốt:** 2026-12-22T16:20:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:e0bf75cc0edb` |
| `07_presentation/presentation.json` | `e12a87da28dc90fa` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2060 khung = timeline (2060). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.1 dB (khung 183, S02-01-a), trung bình 49.5 dB ≥ 40 dB; PSNR màu 37.4–44.4 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 10 khung từ video_silent.mp4 (0; 9; 21; 28,5; 34; 40; 48; 52; 55; 66 s ở bản trước, và 38,5; 48; 52; 56; 66 s ở bản dựng lại từ khung 1126) và so với contact.png của 07: cùng bố cục, màu xanh đậm #0B3D91, vàng nhận diện, cảnh tự nhiên đúng; chữ 'Strasbourg, 1539', 'Freiburg, 1554', 'Windsor, 1848', 'Cảm ơn bạn đã xem!' nét. Nền chuyển sắc trời đêm S05-01 và trời đông S02-01 không thấy dải màu. RND-A06 đã đo PSNR độ sáng ≥ 40 dB. Ảnh bìa thumbnail.png (khung 0) có câu hỏi, cây thông và Khỉ. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | manifest: CRF 18, yuv420p, 1080×1920, 30 fps, 2060 khung; dựng lại từ khung 1126 (37,5 s), giữ nguyên 1126 khung đầu của bản đã xem. Vùng cắt cỡ thật 540×540 ở 9,5 s (vòng biểu tượng quay, chữ 'biểu tượng sự sống') không có vỡ khối quanh nét chữ hay viền mặt trời. Cảnh nhiều hạt (tuyết rơi S02-01, S03-02, S05-01) xem ở khung trích không thấy nhoè khối. |
