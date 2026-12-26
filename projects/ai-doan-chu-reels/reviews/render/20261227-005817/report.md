# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-27T00:58:17+07:00 · **Chốt:** 2026-12-27T00:58:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:45ea97007285` |
| `07_presentation/presentation.json` | `71088f2185258510` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1854 khung = timeline (1854). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 49.7 dB (khung 1808, S05-04-a), trung bình 51.5 dB ≥ 40 dB; PSNR màu 34.7–40.0 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích (0 s, 27 s, 47 s) với contact.png của 07: cùng bố cục và màu. Khung 0 đủ chữ 'chúc mừng… sinh nhật?', nhãn loạt, điện thoại có ô gợi ý vàng ngay trên đầu ngón cái, Khỉ thắc mắc (là ảnh bìa); 27 s đoàn tàu mảnh chữ chạy, toa không lộ qua đầu máy; 47 s điện thoại nhỏ, dấu bằng, màn hình lớn có dòng chữ đang hiện. RND-A04 đạt (lần đầu đứng hình 4,9 s từ 46,0 s nên đã thêm dòng chữ hiện dần và dấu bằng nhún), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép: 0% khung có hai cạnh đối diện phẳng (lần đầu 60% vì tường trống và bàn trơn, đã thêm kệ sách mép trên và đồ vật mép dưới). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 1854 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Xem cỡ thật 1080 px khung 0 (bàn phím, ô gợi ý, bàn tay) và 27 s (đoàn tàu đang chạy): nét, không vỡ khối, không răng cưa ở mép bo góc. |
