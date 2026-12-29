# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-29T15:59:20+07:00 · **Chốt:** 2026-12-29T15:59:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:470a466da2cf` |
| `07_presentation/presentation.json` | `0cf0a7f756d6b959` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2220 khung = timeline (2220). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 45.8 dB (khung 1232, S04-01-a), trung bình 49.6 dB ≥ 40 dB; PSNR màu 35.3–39.6 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích (0; 1,5; 26; 42,5; 68 s) với contact.png của 07: cùng bố cục và màu. Khung 0 đủ chữ '0 tiếng meo', hai mèo đối mặt (là ảnh bìa); 1,5 s camera đã tiến gần, đuôi đổi góc (khung 0 có chuyển động); 26 s mèo ở cửa, người ngồi ghế; 42,5 s sóng gừ có gai khóc, rèm sát mép trên, chăn kẻ ô sát mép dưới; 68 s đàn voi, tai quạt, voi nhỏ đung đưa; 73 s màn kết logo Khỉ Khám Phá. RND-A04 đạt (lần đầu khung voi đứng 4,1 s, đã cho tai voi quạt), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép: 0/74 khung có hai cạnh đối diện phẳng (lần đầu 4/74 ở phòng ngủ, đã thêm rèm và chăn). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 2220 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Xem khung 0 (lông vằn, ria mèo, gạch), 42,5 s (sóng gừ trắng trên nền tối, chấm sao) và 68 s (vòng sóng trên cát): nét, không vỡ khối, không răng cưa. |
