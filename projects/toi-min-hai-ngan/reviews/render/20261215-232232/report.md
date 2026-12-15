# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-15T23:22:32+07:00 · **Chốt:** 2026-12-15T23:23:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:54d621902574` |
| `07_presentation/presentation.json` | `6fdf0aea5c21aed0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1909 khung = timeline (1909). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.6 dB (khung 1859, S05-06-a), trung bình 51.1 dB ≥ 40 dB; PSNR màu 35.9–42.9 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 15 khung từ MP4 ở 0,5 / 6 / 11 / 19 / 24 / 28 / 32 / 36 / 40 / 45 / 50 / 54 / 56 / 58 / 62 s (/tmp/toi_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 tép tỏi + sóng mùi + chữ móc + nhãn loạt; ống thông; củ tỏi dấu hỏi + Khỉ; vỡ vách; sâu trong đất; cắn là nổ + Khỉ; cơ thể; phổi; bàn chải + Khỉ; thớt; táo; tép yên; khoảng ngắt 56 s không chữ; hành; màn kết. Chữ hai dòng ngắt đúng. render lint SẠCH (1909 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: bản đầu có 4,9 s đứng hình ở cảnh ống thông (4,7–9,5 s) → tăng chuyển động ở 06 (hơi thở bay rộng và chớp, ống và giường nhún), dựng lại 07–08; bản này không còn đoạn đứng hình ≥ 3 s. H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps. |
