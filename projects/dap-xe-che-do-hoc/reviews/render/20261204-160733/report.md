# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-04T16:07:33+07:00 · **Chốt:** 2026-12-04T16:08:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:6407a2f8c2e7` |
| `07_presentation/presentation.json` | `ce90f5cce0954ed9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1694 khung = timeline (1694). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.9 dB (khung 1634, S05-02-a), trung bình 48.7 dB ≥ 40 dB; PSNR màu 35.4–41.8 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 đều trên 0–56,5 s (/tmp/dx/fr/sheet.png) và so với contact.png của 07: khớp từng khung — khung 0 là cảnh đạp xe có chữ móc 'đạp xe 20 phút: não bật chế độ học' + bong bóng não (ảnh bìa động); não + công tắc 'khoa học đo được'; tim bơm máu lên não; BDNF; hai tế bào và kết nối mới; cột đọc hiểu; hai thanh 'học từ mới nhanh hơn 20%' (nghỉ / chạy nước rút); 'đạp sau 4 tiếng: nhớ lâu hơn' có Khỉ; công thức đạp 20 phút rồi học; bạn nhỏ ở bàn 'vẫn nói được' có Khỉ ngầu; sáng học, chiều đạp; 'mỗi người một khác'; 'mai thử không?' + bong bóng '20 phút' + Khỉ vui; màn kết logo + Cảm ơn bạn đã xem! + THEO DÕI + nhãn AI. Chữ hai dòng ngắt đúng storyboard. freezedetect −60 dB, d = 2 s trên toàn video: một đoạn 2,97 s ở 27,87 s (khung hai thanh, còn chấm chạy và cờ), dưới ngưỡng 4 s của RND-A04 (đạt). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 1694 khung (56,47 s) = timeline (RND-A05), bitrate trung bình 0,91 Mb/s. PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 4 s (/tmp/dx/fr/crop.png — não trắng có nếp xanh, công tắc vàng, nét đứt vàng): mép tròn sắc, nét đứt không vỡ khối, mảng trắng và nền xanh phẳng không bậc màu. |
