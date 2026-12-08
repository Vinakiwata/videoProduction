# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-03T19:54:44+07:00 · **Chốt:** 2026-12-03T19:56:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:dc906fc27138` |
| `07_presentation/presentation.json` | `27c278f1e12c8360` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3839 khung = timeline (3839). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.0 dB (khung 3778, S06-04-a), trung bình 49.4 dB ≥ 40 dB; PSNR màu 34.3–43.0 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 ở 0,5 / 4 / 14 / 17,3 / 31,7 / 44 / 46,7 / 66 / 70 / 81,7 / 91,7 / 103,3 / 108,3 / 118,3 / 122,7 / 127,3 s (/tmp/mt_rnd.png) và so với contact.png của 07 (157 khung mốc): khớp từng khung — ảnh bìa (chữ vẽ sẵn, hai bóng mũi, vòng khoanh, Khỉ thắc mắc, logo); vòng dấu hỏi 'chắn giữa tầm mắt suốt đời'; khối mũi góc trái rồi góc phải; hai vòng góc dưới với hai bóng mũi; nhãn 'mắt phải thấy'/'mắt trái thấy'; hai ngón tay nhoè; mũi nhoè ở rìa; quả bóng bất ngờ; bạn nhỏ đeo kính; bóng mạch máu dưới đèn khám; vết mờ đặc; 'Khỉ đã hứa rồi!' + Khỉ thích lắm; bình luận + Khỉ vui; màn kết có nhãn AI. Chữ hai dòng ngắt đúng chỗ cố định. RND-A04, A05, A06, A07 đạt; freezedetect −60 dB trên cả video: không có đoạn đứng hình nào ≥ 2 s (đã render thử trước đoạn mặt nghiêng: dài nhất 1,77 s). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3839 khung (127,97 s) = timeline (RND-A05), bitrate trung bình 1,10 Mb/s. Soi vùng cắt cỡ thật 700×900 góc dưới trái ở 14 s (/tmp/mt_crop.png — khối mũi dải chuyển màu trên sàn gỗ và bàn): dải chuyển màu mịn, không bậc màu hay vỡ khối; mép bàn, chân bàn sắc nét. |
