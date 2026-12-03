# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-03T21:32:59+07:00 · **Chốt:** 2026-12-03T21:34:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:42cd16f7f867` |
| `07_presentation/presentation.json` | `6c7d99fb761e6b17` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3630 khung = timeline (3630). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.8 dB (khung 2572, S04-05-a), trung bình 49.9 dB ≥ 40 dB; PSNR màu 35.6–40.2 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 mỗi 7,6 s (0–114 s, /tmp/lc/rnd.png) và so với contact.png của 07 (135 khung mốc): khớp từng khung — cửa sổ cận chữ 'nhìn sát mép dưới'; vòng khoanh lỗ 'nhưng nó giữ bạn an toàn'; máy bay giữa trời; mặt cắt thân máy bay; chu kỳ bay có chấm chạy; ô cửa vuông nứt; bo tròn và hai cột; lớp trong sáng + nhãn; lớp giữa có vòng ở lỗ; khe khí có chấm đi qua lỗ; lực dồn lớp ngoài; lớp ngoài nứt; 'an toàn/hỏng trước'; 'không phải lỗi!'; bạn nhỏ chỉ lỗ; màn kết có nhãn AI. Chữ hai dòng ngắt đúng storyboard. freezedetect −60 dB, d = 2 s trên toàn video: không đoạn đứng hình nào ≥ 2 s (RND-A04 đạt). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3630 khung (121,0 s) = timeline (RND-A05), bitrate trung bình 0,48 Mb/s (nhiều mảng phẳng). PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 700×900 ở 71 s (/tmp/lc/crop.png — chấm khí chạy qua lỗ, mũi tên, khe khí trắng mờ): mép tròn sắc, khe mờ phẳng không bậc màu, không vỡ khối quanh chấm chuyển động. |
