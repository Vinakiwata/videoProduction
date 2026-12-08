# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T08:13:09+07:00 · **Chốt:** 2026-12-08T08:13:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:04378fe91dc0` |
| `07_presentation/presentation.json` | `f02509d256cf1a30` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1209 khung = timeline (1209). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.0 dB (khung 1149, S05-02-a), trung bình 48.6 dB ≥ 40 dB; PSNR màu 35.8–38.8 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 đều trên 0–40,3 s (/tmp/ag/sheet.png) và so với contact.png của 07: khớp từng khung — cảnh gần bạn nhỏ giữ tai nghe + chữ móc; loa 'bật tiếng lên!'; dấu hỏi + cột sóng 'lượt 1'; thẻ 'Hôm nay trời đẹp quá' + 'lượt 2'; hai dải y nguyên; thẻ 'Hôm nay tôi mệt quá' + 'lượt 3'; bịt tai + vòng sáng + Khỉ ngạc nhiên; 'câu thật:' + dấu tích; sóng rõ → chỉ còn nhịp; não lấp chỗ trống; bong bóng 'trời đẹp hay tôi mệt?' + Khỉ vui; màn kết logo + Cảm ơn bạn đã xem! + THEO DÕI + nhãn AI. Chữ hai dòng ngắt đúng storyboard. freezedetect −60 dB, d = 2 s trên toàn video: không có đoạn đứng hình nào ≥ 2 s (RND-A04 đạt). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 1209 khung (40,3 s) = timeline (RND-A05), bitrate trung bình 1,02 Mb/s. PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 5,6 s (/tmp/ag/crop.png — cột sóng vàng/trắng đang nhảy trên bảng xanh đậm, áo cam phía sau): mép cột tròn sắc, không vỡ khối, nền phẳng không bậc màu. |
