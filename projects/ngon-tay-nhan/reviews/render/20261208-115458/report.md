# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T11:54:58+07:00 · **Chốt:** 2026-12-08T11:55:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:244e2d7225de` |
| `07_presentation/presentation.json` | `f065ec056153909b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1199 khung = timeline (1199). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.0 dB (khung 1039, S04-02-a), trung bình 48.8 dB ≥ 40 dB; PSNR màu 34.6–39.6 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 đều trên 0–40 s (/tmp/nt/sheet.png) và so với contact.png của 07: khớp từng khung — bồn tắm + chữ móc 2 dòng + nhãn loạt; hai bàn tay 'đứt thần kinh'; 'da ngấm nước phồng lên?'; mặt cắt mạch máu; thịt xẹp; ngâm tay + kính lúp; nhặt bi; hai nghiên cứu; câu hỏi số phút; mây 100 voi; màn kết có nhãn AI. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 1080×1920, 1199 khung (39,97 s) = timeline (RND-A05), bitrate trung bình khoảng 0,9 Mb/s. PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 21,5 s (/tmp/nt/crop.png — bàn tay nhúng chậu, nếp nhăn mảnh, mép nước trong suốt): nét sạch, không vỡ khối. freezedetect (−60 dB, 2 s): 0 đoạn đứng hình. |
