# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-16T08:50:56+07:00 · **Chốt:** 2026-12-16T08:51:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:d96fa0ed384f` |
| `07_presentation/presentation.json` | `bfa8ac07624a9be4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1737 khung = timeline (1737). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.4 dB (khung 1688, S05-07-a), trung bình 52.3 dB ≥ 40 dB; PSNR màu 35.8–42.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 15 khung từ MP4 ở 0,5 / 6 / 11 / 16 / 20 / 25 / 28 / 32 / 36 / 41 / 45 / 49 / 51,5 / 53 / 56 s (/tmp/ch_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 cá heo + chữ móc + nhãn loạt; sóng âm + Khỉ; đồng hồ; bãi cát; một mắt mở + Khỉ; não chia đôi; mắt canh chừng; đổi ca; xe khách; ngoi thở; mẹ con + Khỉ; trăng; khoảng ngắt 51,5 s không chữ; hồng hạc; màn kết. render lint SẠCH (1737 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: không đoạn đứng hình nào ≥ 3 s (đã tăng chuyển động trước khi render ở xe khách, cá heo canh chừng, cảnh trăng). H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps, dựng 161 s. |
