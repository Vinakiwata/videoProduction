# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** sua-bat-tu
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-10T11:38:39+07:00 · **Chốt:** 2026-12-10T11:39:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:10fad2ade762` |
| `07_presentation/presentation.json` | `8d3b0ab40431e4bd` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3184 khung = timeline (3184). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 45.7 dB (khung 2391, S05-01-a), trung bình 48.2 dB ≥ 40 dB; PSNR màu 35.8–46.0 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung từ MP4 và so với contact.png của 07: khớp từng khung — sứa bất tử lớn + chữ móc 'không chết vì già!' + nhãn loạt (1 s); Khỉ thắc mắc giữa đàn sứa (27 s); 'cực kỳ hiếm' (50 s); cột gấp đôi gen (72 s); sứa khắp nơi (92 s); màn kết logo + 'Cảm ơn bạn đã xem!' + THEO DÕI (104 s). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 1080×1920, 3184 khung (106,13 s) = timeline (RND-A05). PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 1 s (/tmp/sb/rf/crop.png — chuông trong suốt, kênh toả tia, xúc tu trắng): nét sạch, không vỡ khối. freezedetect n=0,002 d=3: lần render đầu bắt đoạn tĩnh 4,13 s ở 71,8 s (sơ đồ cột) → đã thêm nhịp sáng cho cột và nảy icon mạnh hơn ở 06, dựng lại 07 và render lại: nay không còn đoạn tĩnh ≥ 3 s. |
