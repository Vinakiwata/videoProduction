# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ca-ngua
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-17T15:43:57+07:00 · **Chốt:** 2026-12-17T15:44:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:41bb93fa7267` |
| `07_presentation/presentation.json` | `b0ac4ee76e4208be` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2094 khung = timeline (2094). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.9 dB (khung 39, S01-01-a), trung bình 48.3 dB ≥ 40 dB; PSNR màu 34.3–41.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung từ MP4 so với contact.png của 07: cùng bố cục, chữ, Khỉ ở mọi cảnh. Đã render lại hai lần (sửa đàn cá con, rồi dòng trứng); trích 14,6 s, 15,7 s, 17 s: dòng trứng nằm yên giữa ống của mẹ và túi bố; cắt cỡ thật ở 1 s và 4 s: đàn con toả ngang dưới mõm, không còn trùm lên đầu bố. render lint SẠCH (số khung 2094 = timeline, PSNR độ sáng ≥ 40 dB). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | Bitrate trung bình 1,42 Mbit/s (CRF 18). Vùng cắt cỡ thật có nhiều cá con chuyển động: nét cam sạch, gradient đầu và mõm mịn, không vỡ khối. freezedetect (4 s, 0,002) không báo đoạn đứng hình nào. |
