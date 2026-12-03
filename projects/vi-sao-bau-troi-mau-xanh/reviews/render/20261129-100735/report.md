# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-29T10:07:35+07:00 · **Chốt:** 2026-11-29T10:09:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:8070f8e99e9d` |
| `07_presentation/presentation.json` | `a497b5c179158b0a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1642 khung = timeline (1642). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.3 dB (khung 1578, S05-02-a), trung bình 49.3 dB ≥ 40 dB; PSNR màu 35.5–42.1 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 14 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 3,6 / 8 / 11,9 / 17 / 20 / 25,4 / 30 / 34,5 / 40 / 42 / 44 / 48,5 / 53 giây, xếp thành tờ /tmp/rnd/sheet.png rồi so với contact.png của 07. Khớp từng khung: thumbnail câu hỏi + Khỉ, lăng kính 7 màu, sóng dài/ngắn, phân tử + sóng đỏ, tán xạ, tia đỏ đi thẳng, 'Bầu trời xanh!', cột so sánh + mắt, địa cầu + tia chiều, chấm xanh rơi, hoàng hôn, icon ngày/chiều, màn kết. Màu nhận diện đúng (#0B3D91 nền, vàng #FFC907 chữ). Chữ nét, 'Nhiều màu như cầu vồng' ngắt hai dòng đúng storyboard. Trời chuyển sắc là dải phẳng nên không banding. RND-A06: PSNR độ sáng thấp nhất 47,3 dB (khung 1578), trung bình 49,3 dB. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1642 khung, bitrate trung bình 0,61 Mb/s (nhiều mảng phẳng). Soi vùng cắt cỡ thật 600×600 ở cảnh nhiều chi tiết nhất: 22,7 giây, S03-03-a, 40 phân tử trắng và 20 mũi tên xanh đang vẽ (/tmp/rnd/crop.png). Mép tròn của chấm và nét mũi tên sạch, không vỡ khối, không viền nhoè quanh chấm trắng trên nền xanh đậm. Các cảnh có chuyển động lớp (chấm chạy dọc sóng 10–14 giây, mây trôi, vệt nắng nhấp nháy 42,7–45,6 giây) cũng không vỡ khối. |
