# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** diem-mu
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-03T08:23:41+07:00 · **Chốt:** 2026-12-03T08:24:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:1e5dde633181` |
| `07_presentation/presentation.json` | `f0b8a7b9df465d2f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3426 khung = timeline (3426). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.8 dB (khung 3365, S06-03-a), trung bình 49.7 dB ≥ 40 dB; PSNR màu 35.4–41.6 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 12 khung từ MP4 ở 0,5 / 2,3 / 10 / 19,3 / 29,3 / 40,7 / 49 / 63,3 / 73,3 / 90 / 98,3 / 102 s (/tmp/d_rnd.png) và so với contact.png của 07 (112 khung mốc): khớp từng khung — ảnh bìa chữ vẽ sẵn, con mắt, kính lúp soi đáy mắt, Khỉ thắc mắc, logo; kính lúp soi mắt bạn nhỏ; cây cọ tô mảng tối; võng mạc phóng to có chấm sáng xuyên lớp dây; vòng khoanh 'điểm mù: 1,5 mm'; chín Mặt Trăng; tia phủ hai mắt; tấm thử với vòng quanh dấu cộng và gợi ý điện thoại; chấm tròn đang mờ; hai mẩu giấy trên tường đá; bạch tuộc + thẻ so sánh; khung tranh quanh khung cảnh. Chữ hai dòng ngắt đúng chỗ cố định. RND-A06 (PSNR độ sáng ≥ 40 dB) và RND-A04 đạt. Render đầu đo được 2 đoạn ít chuyển động ≥ 4 s (hai mắt 5,4 s, tấm thử 4,1 s): đã thêm chuyển động có nghĩa ở 06 (và gợi ý điện thoại từ S04-01 ở 02), đo lại bằng chính hàm QC trên bản render từng đoạn, rồi render lại; nay đoạn dài nhất 3,9 s. Render lần ba chỉ đổi chữ ảnh bìa (52/43 px trong vùng an toàn); đã xem lại khung 0. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3426 khung (114,2 s) = timeline (RND-A05), bitrate trung bình 0,81 Mb/s. Soi vùng cắt cỡ thật 700×700 ở đáy biển (97 s, /tmp/d_crop.png — bạch tuộc dập dềnh, bong bóng nổi, tia nắng nhấp nháy): mắt, đốm sáng, xúc tu sắc; bong bóng nét mảnh không vỡ khối; tia nắng bán trong suốt không dải màu. |
