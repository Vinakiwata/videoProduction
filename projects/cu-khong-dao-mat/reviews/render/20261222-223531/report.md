# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-22T22:35:31+07:00 · **Chốt:** 2026-12-22T22:36:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:ba91b5def554` |
| `07_presentation/presentation.json` | `258b85230a3d4d6f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2183 khung = timeline (2183). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 48.5 dB (khung 2137, S05-05-a), trung bình 50.7 dB ≥ 40 dB; PSNR màu 37.5–42.7 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung 0; 7; 13; 34; 42; 51; 55; 67 s và so với contact.png của 07: cùng bố cục và màu; khung 0 đủ chữ móc, nhãn loạt, ô X quang, Khỉ (là ảnh bìa); trời đêm chuyển sắc không có dải màu. RND-A06 đo PSNR độ sáng ≥ 40 dB. Lần đầu RND-A04 đo đứng hình 4,6 s ở 40,7 s (mẹo 1); đã tăng chuyển động động mạch ở 06 và render lại từ khung 1186, nay đạt. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 2183 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Vùng cắt cỡ thật 560×520 ở 1 s (chữ 'mắt hình ống?', nhãn loạt, mắt cú): viền chữ và mắt sắc, không vỡ khối; hạt sao nhỏ giữ nguyên. |
