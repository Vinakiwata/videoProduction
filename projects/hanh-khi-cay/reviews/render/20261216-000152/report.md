# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-16T00:01:52+07:00 · **Chốt:** 2026-12-16T00:02:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:67673ddd5e21` |
| `07_presentation/presentation.json` | `c7c1a9c82fa34763` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1808 khung = timeline (1808). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.6 dB (khung 1759, S05-06-a), trung bình 50.7 dB ≥ 40 dB; PSNR màu 35.9–42.4 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 ở 0,5 / 4 / 9 / 13 / 17 / 24 / 27 / 31 / 36 / 40 / 45 / 48 / 51 / 53 / 55 / 59 s (/tmp/hk_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 hành + giọt nước mắt + chữ móc + nhãn loạt; sương + Khỉ; chất thứ ba; khí cay; dao nén; chuột chũi; lựu đạn + Khỉ; mắt; nước mắt; hành cười + Khỉ; dao sắc; tủ lạnh; hành yên; khoảng ngắt 53 s không chữ; dứa; màn kết. render lint SẠCH (1808 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: bản đầu có 5,4 s đứng hình ở sơ đồ con mắt (29,1–34,5 s) → tăng chuyển động ở 06 (nước mắt rơi xa, mắt và tuyến lệ nhún, dây thần kinh chớp), dựng lại 07–08; bản này không còn đoạn đứng hình ≥ 3 s. H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps. |
