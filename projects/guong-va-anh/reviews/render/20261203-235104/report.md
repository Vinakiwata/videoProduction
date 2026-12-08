# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** guong-va-anh
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-03T23:51:04+07:00 · **Chốt:** 2026-12-03T23:52:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:5459ac9365ea` |
| `07_presentation/presentation.json` | `06c837fd2d322f87` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3665 khung = timeline (3665). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.8 dB (khung 3605, S06-03-a), trung bình 48.6 dB ≥ 40 dB; PSNR màu 34.5–41.9 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 mỗi 7,6 s (0–114 s, /tmp/gv/rnd.png) và so với contact.png của 07 (153 khung mốc): khớp từng khung — tấm ảnh 'hơi lạ, hơi lệch?'; ba ô 1-2-3; mặt cận có trục 'không ai đối xứng hoàn toàn'; mặt lật có vòng khoanh 'đổi bên hết!'; gương + ảnh 'lật thôi, sao lạ?'; hai tấm ảnh 1977; dấu chọn; điện thoại; hai khuôn mặt 2018; để xa rồi phóng to; ảnh lưu bị lật; bộ não; dãy mặt có nhãn; tấm ảnh 'không phải bạn xấu đi'; lật ảnh; gương + ảnh + bình luận + Khỉ vui. Chữ hai dòng ngắt đúng storyboard. Lần render đầu RND-A04 trượt (khung so mũi đứng 4,23 s ở 67,6–71,9 s) → thêm chuyển động lớp ở 06, render lại; freezedetect −60 dB, d = 2 s trên toàn video bản mới: không đoạn đứng hình nào ≥ 2 s (RND-A04 đạt). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3665 khung (122,17 s) = timeline (RND-A05), bitrate trung bình 0,81 Mb/s. PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 700×900 ở 25 s (/tmp/gv/crop.png — mặt cận với bốn vòng khoanh nét đứt mờ dần, má hồng, viền da mảnh): mép tròn sắc, vòng nét đứt không vỡ khối, mảng da và tóc phẳng không bậc màu. |
