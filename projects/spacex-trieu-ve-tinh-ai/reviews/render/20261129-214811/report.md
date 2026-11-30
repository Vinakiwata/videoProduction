# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-29T21:48:11+07:00 · **Chốt:** 2026-11-29T21:49:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:b85a2db04239` |
| `07_presentation/presentation.json` | `86e2a677b9f19d11` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3402 khung = timeline (3402). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.1 dB (khung 14, S01-00-a), trung bình 48.8 dB ≥ 40 dB; PSNR màu 33.4–40.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 24 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 3 / 6,5 / 10 / 15 / 20 / 24,8 / 27,5 / 31 / 35 / 40 / 46 / 53,5 / 58 / 63 / 68 / 73 / 77 / 82 / 88 / 96 / 100 / 106 / 111 s, xếp thành /tmp/sx_rs.png rồi so với contact.png của 07. Khớp từng khung: ảnh bìa; nhà kho giữa trời sao (3 s, Khỉ chưa vào — vào 3,77 s); giấy phép (dấu chưa đóng ở 6,5 s); Trái Đất + tên lửa (vành vệ tinh vào 9,97 s); ổ khoá; khối Starlink; lưới 100 + '× 100'; vệ tinh 175 kW; nhà máy điện 'gấp đôi!'; nhà kho 'AI rất đói điện' (đồng hồ điện vào 35,0 s); hàng nhà '100.000 hộ'; ngày đêm; lời chào; 58 s chỉ có câu hỏi (nhiệt kế vào 58,23 s); 'Sai!' + hai ô; phích; tản nhiệt; 4 sân; quỹ đạo; phản đối; dòng thời gian 3 mốc; kế hoạch; Trái Đất kết (nhãn SpaceX vào 106,0 s); màn kết + nhãn AI. Chữ hai dòng ngắt đúng storyboard ('“Xin chào, / người Trái Đất!”', 'bay sát nhau tăng / tới 10.000 lần', 'Cảm ơn bạn / đã xem!'). RND-A06 PSNR độ sáng ≥ 40 dB ở mọi khung mốc. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 3402 khung (113,40 s), bitrate trung bình 0,76 Mb/s (nền sao và mảng phẳng). Soi vùng cắt cỡ thật 700×500 ở cảnh nhiều chi tiết lặp nhất (25 s, S02-02/03: lưới 100 khối lập phương có viền trắng mảnh và lấp lánh nhấp nháy trên nền sao, /tmp/sx_crop.png): cạnh khối, viền trắng 2 px và ngôi sao lấp lánh sạch, không vỡ khối, không nhoè. Vành vệ tinh nghìn chấm (10–12 s, 102–113 s), hàng nhà nhỏ (39–43 s), vạch sân bóng rổ (76–79 s) cũng không vỡ khối. RND-A04 đạt: không đoạn đứng hình > 4 giây. |
