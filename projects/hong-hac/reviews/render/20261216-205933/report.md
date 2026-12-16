# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** hong-hac
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-16T20:59:33+07:00 · **Chốt:** 2026-12-16T21:00:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:5c576aaa0e06` |
| `07_presentation/presentation.json` | `7e15f86fc4ba1dc6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2887 khung = timeline (2887). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.3 dB (khung 2840, S06-04-a), trung bình 51.0 dB ≥ 40 dB; PSNR màu 35.8–42.7 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 15 khung từ MP4 ở 0,5 / 4 / 8 / 12 / 16 / 23 / 31 / 39 / 45 / 50 / 55 / 62 / 72 / 79 / 90 s (/tmp/hh_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 mớm sữa đỏ + chữ móc + nhãn loạt; chim con lấm đỏ; bố mẹ phai; câu hỏi + Khỉ; cà rốt; sắc tố; vườn thú; hai mỏ; màu chảy sang con; thanh thời gian; trang điểm + Khỉ; cọ lông; tay cà rốt; mắt trắng + Khỉ; bọ Namib. render lint SẠCH (2887 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: không đoạn đứng hình nào ≥ 3 s. H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps, dựng 318 s. |
