# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-30T15:57:54+07:00 · **Chốt:** 2026-11-30T15:59:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:44cb425e615d` |
| `07_presentation/presentation.json` | `73320f5bc119f872` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 4010 khung = timeline (4010). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 45.3 dB (khung 281, S01-02-b), trung bình 49.4 dB ≥ 40 dB; PSNR màu 33.4–40.3 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 6 khung từ MP4 ở 7 / 22,9 / 53,9 / 92,5 / 111 / 122 s (/tmp/r_all.png) và so với contact.png của 07 (134 khung mốc): khớp từng khung — tàu trên biển 'hơn 200.000 tấn'; thước 16 m + lực đẩy + '16 tấn/m²' đang bật; tàu nổi bên trái, khối thép đang rơi; mặt cắt dưới nước; tàu 16 khoang chúi + khay nghiêng 'nước tràn qua đỉnh vách'; góc bếp + chậu + thuyền 'gấp thuyền: nổi'. RND-A06 (PSNR độ sáng ≥ 40 dB ở mọi khung mốc) đạt. Chữ hai dòng ngắt đúng storyboard ('nước tràn qua / đỉnh vách'). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 4010 khung (133,7 s) = timeline (RND-A05), bitrate trung bình 0,79 Mb/s (cảnh phẳng, ít chi tiết). Soi vùng cắt cỡ thật 700×500 ở khung nhiều chi tiết nhỏ nhất (9,5 s, lưới 500 máy bay trắng trên nền xanh, /tmp/r_crop.png): từng máy bay sắc cạnh, không vỡ khối, không nhoè màu ở viền trắng; vệt sáng trong mờ hiển thị đúng. |
