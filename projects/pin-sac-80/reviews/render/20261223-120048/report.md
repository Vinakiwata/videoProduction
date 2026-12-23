# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** pin-sac-80
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-23T12:00:48+07:00 · **Chốt:** 2026-12-23T12:01:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:e7de53b880e9` |
| `07_presentation/presentation.json` | `33f0537f1cf1f9b7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1954 khung = timeline (1954). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 45.8 dB (khung 802, S03-01-a), trung bình 50.5 dB ≥ 40 dB; PSNR màu 35.7–43.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung 0 và 13 s, đối chiếu contact.png của 07 ở các mốc 3,2; 11,9; 25,6; 31,9; 44,0; 49,0; 54,1; 62,1 s: cùng bố cục và màu. Khung 0 đủ chữ 'cố tình chậm?', nhãn loạt, vạch pin 80% trên điện thoại, Khỉ (là ảnh bìa). RND-A04 đạt (không đứng hình > 4 s), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép: chỉ 5% khung có hai cạnh đối diện phẳng (đoạn 50,5–53,5 s, kệ pin), so với 61–65% ở video bạch tuộc cũ và cú. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 1954 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Vùng cắt cỡ thật 540×540 ở 13 s (kính lúp, lớp than chì, hạt lithium cam chạy): viền lớp và hạt sắc, không vỡ khối quanh các chấm chuyển động. |
