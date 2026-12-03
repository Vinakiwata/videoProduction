# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-29T15:04:24+07:00 · **Chốt:** 2026-11-29T15:05:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:6226de2e5165` |
| `07_presentation/presentation.json` | `8e89f46d24cbd2f9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3521 khung = timeline (3521). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.9 dB (khung 3459, S07-02-a), trung bình 49.0 dB ≥ 40 dB; PSNR màu 35.4–44.6 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 21 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 3,9 / 7,9 / 12 / 20,5 / 28 / 37 / 41 / 48 / 54 / 60 / 64 / 68 / 73 / 81 / 86 / 88 / 93 / 104 / 110 / 116 s, xếp thành /tmp/mb3/rs.png rồi so với contact.png của 07. Khớp từng khung: ảnh bìa, '400 tấn' + khối 300 ô tô, 'Vì sao?', mũi tên 4 triệu N, bàn tay trong gió, dòng khí, lực nâng, áp suất, hiểu lầm mép sau + dấu hỏi, X + vệt thực tế, cột 7%, máy bay nhìn trên + ô tạ, phép tính, hai ô hợp nhất, cột 30/90 km/h, đồ thị, 'gần 300 km/h', cánh tà, động cơ + Khỉ, bốn lực, màn kết với nhãn AI. Màu nhận diện đúng (nền #0B3D91, chữ vàng #FFC907, trời xanh tự nhiên). Chữ nét; 'Máy bay / 400 tấn / sao bay được?' ba dòng, 'hiểu lầm: / gặp nhau ở mép sau?' hai dòng đúng storyboard. RND-A06: 12 khung mốc, PSNR độ sáng thấp nhất 46,9 dB (khung 3459), trung bình 49,0 dB. RND-A04 (đoạn tĩnh) đạt. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 3521 khung (117,37 s), bitrate trung bình 0,46 Mb/s (nhiều mảng phẳng). Soi vùng cắt cỡ thật 700×500 ở cảnh nhiều hạt chuyển động (41 s, S04-01-a: hạt áp suất chạy trên/dưới cánh, /tmp/mb3/crop.png): chấm tròn, đường dòng mảnh và viền vàng cánh đều sạch, không vỡ khối, không nhoè quanh chấm trắng trên nền xanh đậm. Khối 300 ô tô nhỏ trên tấm nền (3,9–7 s, soi cắt cỡ thật /tmp/mb3/crop2.png), vạch đường phố và bánh xe quay (15–20 s), gợn nước (30–34 s), vạch đường băng (87–89 s) cũng không vỡ khối. |
