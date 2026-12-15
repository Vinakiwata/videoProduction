# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-15T21:53:11+07:00 · **Chốt:** 2026-12-15T21:54:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:a4a49d4ea655` |
| `07_presentation/presentation.json` | `f1ff8df626214546` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2155 khung = timeline (2155). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.4 dB (khung 2107, S05-06-a), trung bình 51.3 dB ≥ 40 dB; PSNR màu 35.8–44.3 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 14 khung từ MP4 ở 0,5 / 7 / 13 / 19 / 26 / 34 / 40 / 48 / 54 / 58 / 62 / 63,8 / 66 / 70 s (/tmp/ot_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 ớt + lửa + chữ móc + nhãn loạt; não + Khỉ thắc mắc; chìa khoá giả; huy chương; hai đĩa; khiên + Khỉ; địa cầu; tàu lượn; dầu nước; sữa; ớt bốc khói; khoảng ngắt 63,8 s không chữ; tỏi; màn kết. Chữ hai dòng ngắt đúng. render lint SẠCH (2155 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: không đoạn đứng hình nào ≥ 3 s. H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps, dựng 260 s; không vỡ khối ở cảnh lửa bập bùng và hạt rơi. |
