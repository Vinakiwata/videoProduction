# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-29T20:43:15+07:00 · **Chốt:** 2026-11-29T20:43:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:1777f3081577` |
| `07_presentation/presentation.json` | `7e420d89a01ecb19` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3166 khung = timeline (3166). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.3 dB (khung 648, S02-03-a), trung bình 48.5 dB ≥ 40 dB; PSNR màu 33.4–41.3 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 21 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 3,6 / 5,5 / 9,5 / 14 / 20 / 24 / 30 / 34,5 / 40 / 46,5 / 50,5 / 56 / 64,5 / 69 / 77 / 84 / 91 / 96,5 / 100 / 104 s, xếp thành /tmp/sx_rs.png rồi so với contact.png của 07. Khớp từng khung: ảnh bìa, giấy phép + dấu, tên lửa + vành vệ tinh, Starmind + wifi gạch + chip, Trái Đất (14 s, trước khi chấm thưa vào 15,23 s), lưới 60 + Khỉ ngạc nhiên, quỹ đạo, nhà kho + điện thoại hỏi, cột điện + giọt nước, ngày đêm, laser, nhiệt kế + Khỉ thắc mắc, hai ô toả nhiệt, tản nhiệt + 4 sân, quỹ đạo đan nhau, phản đối + kế hoạch, dòng thời gian (2035 vừa vào ở 84 s), ba thẻ câu hỏi, Trái Đất kết, bình luận + Khỉ vui, màn kết + nhãn AI. Chữ hai dòng ngắt đúng storyboard ('trung tâm dữ liệu AI / trên trời', 'bay sát nhau tăng / tới 10.000 lần', 'được phép, / chưa chắc làm được', 'Bạn nghĩ sao? / Bình luận nhé!', 'Cảm ơn bạn / đã xem!'). RND-A06 PSNR độ sáng ≥ 40 dB ở mọi khung mốc. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 3166 khung (105,53 s), bitrate trung bình 0,56 Mb/s (nền sao và mảng phẳng). Soi vùng cắt cỡ thật 700×500 ở cảnh nhiều hạt chuyển động nhất (4,8 s, S01-01-b: hàng nghìn chấm vệ tinh vàng–trắng lấp lánh trên vành quanh Trái Đất, lửa tên lửa, /tmp/sx_crop.png): chấm tròn rõ, viền lục địa và mây sạch, không vỡ khối, không nhoè. Sao nhấp nháy trên nền đêm, lưới 60 khối (18–21 s) và vệt laser chạy (43–47 s) cũng không vỡ khối. RND-A04 đạt: không đoạn đứng hình > 4 giây. |
