# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-01T08:01:21+07:00 · **Chốt:** 2026-12-01T08:02:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:dd6835f67b7d` |
| `07_presentation/presentation.json` | `9e4d86f5dedf1358` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3373 khung = timeline (3373). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.8 dB (khung 3313, S06-03-a), trung bình 49.7 dB ≥ 40 dB; PSNR màu 35.6–40.1 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Bản render lại sau khi vẽ lại người (1/12/2026). Trích 6 khung từ MP4 ở 0,5 / 15 / 25 / 31 / 64 / 98 s (/tmp/vr_all.png) và so với contact.png của 07 (117 khung mốc): khớp từng khung — ảnh bìa bé gái hai búi + gấu bông quay mặt ra, Khỉ thắc mắc không che gấu; em bé nằm nôi mở miệng cười, chân đạp nối dây đồ chơi treo; em bé thức, mở mắt, đeo chụp tai trong máy chụp 'Science, 2025: 26 em bé đang thức'; não có hồi hải mã + ảnh lạ có dấu tích; bé trai xếp bằng với tay tới hộp đồ chơi '2. chưa có lời'; mẹ và bé gái vẫy tay trên sofa, tường xanh lá 'hỏi: rồi sao nữa?'. Mặt, mắt có đốm sáng, má hồng, tay đọc rõ ở cỡ 360 px. RND-A06 (PSNR độ sáng ≥ 40 dB ở mọi khung mốc) và RND-A04 (không đứng hình > 4 s) đạt. Chữ hai dòng ngắt đúng storyboard. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3373 khung (112,4 s) = timeline (RND-A05), bitrate trung bình 0,48 Mb/s (hình phẳng, ít chi tiết). Soi vùng cắt cỡ thật 700×500 ở cảnh chi tiết nhất (61 s, kệ thư viện nhiều gáy sách đang trượt, /tmp/vr_crop.png): cạnh gáy sách sắc, không vỡ khối, không nhoè màu ở chỗ hai màu tương phản. |
