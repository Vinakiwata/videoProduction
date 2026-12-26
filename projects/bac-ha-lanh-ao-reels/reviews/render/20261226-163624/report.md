# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-26T16:36:24+07:00 · **Chốt:** 2026-12-26T16:37:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:92a7dd8de2b1` |
| `07_presentation/presentation.json` | `5e26d9a63fd368a7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2018 khung = timeline (2018). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 49.7 dB (khung 1972, S05-04-a), trung bình 51.5 dB ≥ 40 dB; PSNR màu 35.7–40.7 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích (0, 500, 1450) với contact.png của 07: cùng bố cục và màu. Khung 0 đủ chữ 'không hề lạnh?', nhãn loạt, kẹo sọc xanh, nhiệt kế vạch đỏ ở mức ấm, hơi lạnh và bông tuyết, Khỉ thắc mắc (là ảnh bìa); khung 500 phân tử menthol bám ba cổng mở, chấm tín hiệu vàng chạy xuống; khung 1450 người chạy có quầng mát. RND-A04 đạt (không đứng hình > 4 s), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép: 0% khung có hai cạnh đối diện phẳng. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 2018 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Vùng cắt cỡ thật 540×540 ở 16 s (gai lưỡi, màng vàng, cổng, phân tử): nét, gradient mượt, không vỡ khối, không răng cưa. |
