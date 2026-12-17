# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** san-xyanua
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-17T18:05:26+07:00 · **Chốt:** 2026-12-17T18:06:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:cc6f23ec5bf6` |
| `07_presentation/presentation.json` | `68719d9d39459b1c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2139 khung = timeline (2139). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.3 dB (khung 2092, S06-05-a), trung bình 49.9 dB ≥ 40 dB; PSNR màu 35.9–41.6 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Render lại sau khi sửa biên độ ngang của chuyển động. Trích 36 khung, cứ 2 s một khung (/tmp/sx_strip2.png): két hai ngăn nằm giữa ở mọi khung S02-01→S03-02, không còn lệch phải;, so với contact.png của 07: cùng bố cục, chữ, Khỉ, từ khung móc 'sắn, củ mì sinh ra xyanua' tới cảnh kết; render lint SẠCH (số khung 2139 = timeline, PSNR độ sáng ≥ 40 dB). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | Bitrate trung bình 1,00 Mbit/s (CRF 18). Cắt cỡ thật ở 1 s (rổ sắn, hơi nước trong suốt) và 29 s (két vỡ, hạt men bám hạt vàng, khí xám): gradient mịn, mép tròn sạch, không vỡ khối. freezedetect (4 s, 0,002) không báo đoạn đứng hình nào. |
