# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-03T17:03:58+07:00 · **Chốt:** 2026-12-03T17:05:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:7bc5d1a5f94b` |
| `07_presentation/presentation.json` | `eae9bb98039ee092` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3164 khung = timeline (3164). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.9 dB (khung 3104, S05-04-a), trung bình 50.0 dB ≥ 40 dB; PSNR màu 35.1–43.2 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 ở 0,5 / 3,2 / 10 / 16 / 23,3 / 33,3 / 41,7 / 46,7 / 60 / 71,7 / 76,7 / 86,7 / 93,3 / 96,7 / 100 / 104 s (/tmp/ms_rnd.png) và so với contact.png của 07 (123 khung mốc): khớp từng khung — ảnh bìa nửa màu nửa xám, chữ vẽ sẵn, Khỉ thắc mắc, logo; lời hứa; mũi tên chỉ chấm; phép thử với kim viền xanh đậm quanh chấm và chữ '20 giây' / '10 giây'; 'chớp mắt!'; nhãn 'hình không đổi 1 điểm ảnh' + Khỉ ngạc nhiên; bạn nhỏ cầm điện thoại; mẩu giấy; cạnh sắc; sắc / mờ (tế bào ô dưới chỉ loé yếu); thấu kính; màu quay lại; bãi biển + Khỉ thích lắm; bình luận + Khỉ vui; màn kết có nhãn AI. Chữ hai dòng ngắt đúng chỗ cố định. RND-A06 (PSNR độ sáng ≥ 40 dB) và RND-A04 đạt. Hai lần render trước bị RND-A04 chặn ở phép thử (đứng hình 10 s rồi 4,9 s vì kim trắng quá nhỏ, quá nhạt trên nền kem); đã đổi kim viền xanh đậm bán kính 92 và đo bằng render thử trước khi render lại. Render lần 4 sau khi chủ dự án báo cánh tay phi thực tế: cánh tay vẽ lại (xem khung 61 s, /tmp/ms_arm.png — cẳng tay thon về cổ tay, mu bàn tay, ngón cái, bốn ngón khác độ dài) và thêm mẩu giấy nhấp nhẹ. freezedetect −60 dB: đoạn tĩnh dài nhất 3,23 s (bản xám 36,3 s); đoạn cánh tay không còn đứng hình; trong phép thử không đoạn nào ≥ 2 s. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3164 khung (105,47 s) = timeline (RND-A05), bitrate trung bình 0,60 Mb/s. Soi vùng cắt cỡ thật 700×700 quanh chấm nhìn ở 16 s (/tmp/ms_crop.png — hình thử dải chuyển màu + kim quay): dải chuyển màu trời–biển mịn, không thấy bậc màu hay vỡ khối; kim và quạt mờ nét sạch, chấm nhìn tròn đều. |
