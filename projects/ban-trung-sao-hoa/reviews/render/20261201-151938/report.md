# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-01T15:19:38+07:00 · **Chốt:** 2026-12-01T15:20:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:38f5f4956f03` |
| `07_presentation/presentation.json` | `5b1b3a05dd3f3a5b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3342 khung = timeline (3342). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.0 dB (khung 3282, S05-03-a), trung bình 49.8 dB ≥ 40 dB; PSNR màu 33.7–40.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 12 khung từ MP4 ở 0,5 / 6 / 11 / 26 / 34 / 44 / 47 / 53 / 62 / 75 / 92 / 96 s (/tmp/br_all.png) và so với contact.png của 07 (116 khung mốc): khớp từng khung — ảnh bìa chữ vẽ sẵn, Sao Hỏa có vệt tốc độ và bia ngắm, tên lửa, Khỉ thắc mắc, logo; Sao Hỏa lướt ngang trước Trái Đất + đồng hồ 'chưa đầy 9 phút'; hố + tàu tự hành + Khỉ ngạc nhiên 'làm sao bắn trúng?'; xe khách hai bạn nhỏ với quả bóng giữa, cây ngoài cửa; nửa elip có chấm tàu 'chỉ cần đẩy thêm'; chỗ hẹn có bia và Sao Hỏa chạy tới; sân bóng chuyền vào dấu X; đường thẳng gạch + nửa elip; '472 triệu km'; ăng ten có sóng; vùng hạ cánh + Khỉ thích lắm; 'Sao Hỏa đuổi kịp tàu!'. RND-A06 (PSNR độ sáng ≥ 40 dB ở mọi khung mốc) và RND-A04 (không đứng hình > 4 s) đạt ngay lần render đầu. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3342 khung (111,4 s) = timeline (RND-A05), bitrate trung bình 0,72 Mb/s (render lại sau khi tăng chuyển động ở ba khung). Soi vùng cắt cỡ thật 700×700 ở xe khách (26 s, /tmp/br_crop.png — cây ngoài cửa đang trôi, mặt hai bạn nhỏ): viền mắt, đốm sáng, má hồng sắc; cây trôi không vỡ khối; cảnh sao (hệ Mặt Trời) chấm nhỏ còn rõ, không nhoè. |
