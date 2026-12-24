# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-24T23:09:21+07:00 · **Chốt:** 2026-12-24T23:10:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:75b4cae38811` |
| `07_presentation/presentation.json` | `7a9f2fb514b50e3a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1776 khung = timeline (1776). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 49.9 dB (khung 1727, S05-04-a), trung bình 51.9 dB ≥ 40 dB; PSNR màu 35.8–39.9 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích với contact.png của 07 ở các mốc 0; 2,9; 7,0; 13,1; 19,9; 27,7; 34,3; 41,9; 47,1; 56,0 s: cùng bố cục và màu. Khung 0 đủ chữ 'Wi-Fi là ánh sáng?', nhãn loạt, sóng Wi-Fi xuyên tường, chùm đèn dừng ở tường, Khỉ (là ảnh bìa). RND-A04 đạt (không đứng hình > 4 s), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép: 0% khung có hai cạnh đối diện phẳng (lần dựng đầu 26%, đã thêm chi tiết bếp và tường bàn). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 1776 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Vùng cắt cỡ thật 540×540 ở 30 s (sóng cam chạy qua lưới thép bê tông, tủ sắt): nét sóng và chấm trắng sắc, không vỡ khối. |
