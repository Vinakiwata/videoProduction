# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T12:02:06+07:00 · **Chốt:** 2026-12-08T12:02:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:2e0ee6e7ab93` |
| `07_presentation/presentation.json` | `0d10499d112b0825` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1232 khung = timeline (1232). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.8 dB (khung 514, S03-02-a), trung bình 49.2 dB ≥ 40 dB; PSNR màu 35.7–41.6 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 17 khung từ MP4 đều trên 0–41 s (/tmp/mv/sheet.png) và so với contact.png của 07: khớp từng khung — sân cỏ + chữ móc + nhãn loạt; cận mặt bạn nhỏ, voi trong mây; khối 1 km + '500 tấn'; đàn 100 voi + '500 : 5 = 100 voi'; kính lúp sợi tóc; giọt rơi cạnh thước; khí ấm; triệu giọt thành hạt mưa; câu hỏi số voi; thước đo tập sau; màn kết có nhãn AI. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 1080×1920, 1232 khung (41,07 s) = timeline (RND-A05). PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 9,8 s (/tmp/mv/crop.png — đàn voi nhỏ, mắt và vòi từng con): nét sạch, không vỡ khối. freezedetect (−60 dB, 2 s): một đoạn 2,9 s ở 34,4 s (thước đo tập sau, chỉ vạch nhấp nháy) — dưới 4 s. |
