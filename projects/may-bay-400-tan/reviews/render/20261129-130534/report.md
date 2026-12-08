# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-29T13:05:34+07:00 · **Chốt:** 2026-11-29T13:06:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:78a8c64b2037` |
| `07_presentation/presentation.json` | `1697289314ad0b09` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1721 khung = timeline (1721). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.9 dB (khung 1660, S05-03-a), trung bình 49.1 dB ≥ 40 dB; PSNR màu 35.4–43.9 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 14 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 2,4 / 5,5 / 8 / 13 / 17,5 / 22,3 / 27 / 31,2 / 35,7 / 40,5 / 45,3 / 51,5 / 56 s, xếp thành /tmp/rnd2/sheet.png rồi so với contact.png của 07. Khớp từng khung: ảnh bìa, máy bay trên đường băng, '400 tấn', mặt cắt cánh, dòng khí, lực nâng, áp suất, cột x1/x4, 'gần 300 km/h', máy bay nhìn trên + ô tạ, động cơ, bốn lực, màn kết với nhãn AI. Màu nhận diện đúng (nền #0B3D91, chữ vàng #FFC907, trời xanh tự nhiên). Chữ nét, 'Máy bay / 400 tấn / sao bay được?' ba dòng đúng storyboard. RND-A06: PSNR độ sáng thấp nhất 46,9 dB (khung 1660), trung bình 49,1 dB. RND-A04 đạt sau khi thêm chuyển động gió cho S02-01 (trước đó đứng hình 4,0 s từ 8,4 s). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 1721 khung, bitrate trung bình 0,57 Mb/s (nhiều mảng phẳng). Soi vùng cắt cỡ thật 700×500 ở cảnh nhiều hạt chuyển động nhất (22,3 s, S03-01-a: hạt áp suất chạy trên/dưới cánh, /tmp/rnd2/crop.png): chấm tròn, đường dòng mảnh 3 px và viền vàng cánh đều sạch, không vỡ khối, không nhoè quanh chấm trắng trên nền xanh đậm. Các cảnh có vạch đường băng trôi (33–38 s) và khí phụt động cơ (43–47 s) cũng không vỡ khối. |
