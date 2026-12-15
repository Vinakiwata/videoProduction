# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-15T18:19:18+07:00 · **Chốt:** 2026-12-15T18:19:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:193ce1ff0495` |
| `07_presentation/presentation.json` | `1fb32a51d1850cd6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1544 khung = timeline (1544). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.4 dB (khung 1496, S05-04-a), trung bình 52.0 dB ≥ 40 dB; PSNR màu 35.9–45.8 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 11 khung từ MP4 ở 0,5 / 8 / 12 / 19 / 25 / 30 / 36 / 42 / 45,5 / 47 / 50 s (/tmp/wb_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 wombat + khối vuông + 'phân khối vuông!' + nhãn loạt; ống vs khối + Khỉ thắc mắc; lỗ vuông bị gạch; đoạn ruột cuối; bóng trong ruột + Khỉ ngạc nhiên; túi đất nặn có que kem; mặt cắt ruột; wombat bên đá + Khỉ vui; khoảng ngắt 45,5 s không chữ; cá heo; màn kết logo + nút. Chữ hai dòng ngắt đúng. render lint SẠCH (1544 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: không đoạn đứng hình nào ≥ 3 s. H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps, dựng 165 s; không vỡ khối ở cảnh khối bay và mặt cắt xoay. |
