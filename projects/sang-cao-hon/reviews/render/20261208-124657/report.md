# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** sang-cao-hon
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T12:46:57+07:00 · **Chốt:** 2026-12-08T12:47:25+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:bd37df3d63f8` |
| `07_presentation/presentation.json` | `bd8c35fedd1b44c3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1275 khung = timeline (1275). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.0 dB (khung 1215, S04-03-a), trung bình 49.6 dB ≥ 40 dB; PSNR màu 35.7–40.0 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung từ MP4 và so với contact.png của 07: khớp từng khung — phòng sáng + chữ móc + nhãn loạt; phòng tối 'hụt gần 2 cm'; cột sống hiện trên lưng; đĩa bị ép; hai cột sống; bạn nhỏ ngủ; đĩa phồng; cột giờ đầu; đo cùng giờ; câu hỏi '… mm?'; thìa và đũa; màn kết có nhãn AI. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 1080×1920, 1275 khung (42,5 s) = timeline (RND-A05). PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 12 s (/tmp/sc/crop.png — đĩa đệm, mũi tên, giọt nước): nét sạch, không vỡ khối. freezedetect (−60 dB, 2 s): một đoạn 2,7 s ở 14,97 s (hai cột sống sáng/tối, chỉ vạch nhấp nháy) — dưới 4 s. |
