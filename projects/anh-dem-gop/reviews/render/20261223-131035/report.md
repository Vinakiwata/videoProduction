# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** anh-dem-gop
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-23T13:10:35+07:00 · **Chốt:** 2026-12-23T13:11:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:b6ea5bd8aba3` |
| `07_presentation/presentation.json` | `e5bf9d08e93879e9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1762 khung = timeline (1762). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.6 dB (khung 144, S01-02-a), trung bình 50.0 dB ≥ 40 dB; PSNR màu 35.7–41.1 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích với contact.png của 07 ở các mốc 0; 2,3; 7,4; 12,3; 18,5; 25,5; 35,4; 41,8; 48,6; 55,7 s: cùng bố cục và màu. Khung 0 đủ chữ 'không phải 1 tấm?', nhãn loạt, điện thoại hiện ảnh sáng, chồng ảnh tối phía sau, Khỉ (là ảnh bìa). RND-A04 đạt (không đứng hình > 4 s), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép: 0% khung có hai cạnh đối diện phẳng. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 1762 khung, CRF 18, yuv420p, 1080×1920, 30 fps. Vùng cắt cỡ thật 540×540 ở 18,5 s (hạt nhiễu màu nhấp nháy trên phố tối, cửa sổ, đèn đường): hạt tròn sắc, không vỡ khối quanh các chấm nhỏ. |
