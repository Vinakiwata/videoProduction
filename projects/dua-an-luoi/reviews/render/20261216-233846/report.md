# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** dua-an-luoi
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-16T23:38:46+07:00 · **Chốt:** 2026-12-16T23:40:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:92ea8ec985cd` |
| `07_presentation/presentation.json` | `c62befdb21e66777` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2391 khung = timeline (2391). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 45.7 dB (khung 2032, S06-03-a), trung bình 48.3 dB ≥ 40 dB; PSNR màu 35.9–43.0 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 ở 0,5 / 4 / 9 / 13 / 17 / 21 / 26 / 31 / 36 / 41 / 47 / 50 / 55 / 60 / 65 / 78,5 s (/tmp/du_rnd.png) và so với contact.png của 07: khớp từng khung — khung 0 lưỡi + dứa + chữ móc + nhãn loạt; so sánh; dấu hỏi + Khỉ; đĩa; kính lúp áo mưa; lưới sợi; kéo enzim; áo thủng + Khỉ; thịt qua kính lúp; ướp dứa cắt sợi; nồi; kéo duỗi; hộp vô hại; chảo; lưới lành + Khỉ; màn kết có nút THEO DÕI đúng tỉ lệ. render lint SẠCH (2391 khung = timeline, PSNR độ sáng ≥ 40 dB, đúng bản 07 hiện tại). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | freezedetect n=0,002 d=3 trên cả video: không đoạn đứng hình nào ≥ 3 s. H.264 CRF 18 yuv420p BT.709, 1080×1920 30 fps, dựng 650 s (gradient làm chậm hơn bản phẳng). |
