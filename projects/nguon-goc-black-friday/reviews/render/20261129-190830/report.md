# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-29T19:08:30+07:00 · **Chốt:** 2026-11-29T19:09:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:136a37f16626` |
| `07_presentation/presentation.json` | `2f64ffd0658d9f73` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3412 khung = timeline (3412). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.4 dB (khung 3346, S07-02-a), trung bình 49.2 dB ≥ 40 dB; PSNR màu 35.5–44.4 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 23 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 3,6 / 9 / 16,8 / 21,5 / 28 / 32 / 38 / 43 / 48 / 53,5 / 58 / 61 / 66 / 71,5 / 75 / 80,5 / 85 / 90,5 / 95 / 100,5 / 106,5 / 112 s, xếp thành /tmp/bf/rs.png rồi so với contact.png của 07. Khớp từng khung: ảnh bìa, nhãn % và 'Black Friday = Thứ Sáu Đen', mây đen + lịch đen, sổ mực đỏ/đen, thanh năm ô cuối đen, dòng thời gian 1961/1981, mây sét, lịch cũ + toà nhà (cờ bay), giá lên, giá sụp 163/133, bản đồ Philadelphia, lịch tháng 11, phố 1960 kẹt xe và đám đông, cảnh sát + biểu tượng, 'Black Friday = ngày tồi tệ' + Khỉ, 'Big Friday: thất bại', sổ + nơ, chấm lan, tin đồn, dòng thời gian 1865/1961, tóm lại, màn kết với nhãn AI. Màu nhận diện đúng (nền #0B3D91, chữ vàng #FFC907, lịch đen #1B1B1F, mực đỏ #D32F2F). Chữ nét; chữ hai dòng ngắt đúng storyboard. RND-A06: 12 khung mốc, PSNR độ sáng thấp nhất 47,4 dB (khung 3346), trung bình 49,2 dB. RND-A04: đã bắt khung toà nhà 1869 đứng yên 4,1 s ở bản dựng đầu → thêm cờ bay (không đủ) rồi camera tiến chậm 6 % ở storyboard, dựng lại từ thiết kế; nay đạt. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 3412 khung (113,73 s), bitrate trung bình 0,36 Mb/s (nhiều mảng phẳng). Soi vùng cắt cỡ thật 700×500 ở cảnh nhiều chi tiết chuyển động (66 s, S04-03-a: hàng xe, đám đông lắc lư, vạch qua đường, /tmp/bf/crop.png): viền xe, đầu người tròn, vạch trắng sạch, không vỡ khối, không nhoè. Lưới cửa sổ nhà gạch (59–83 s), chấm lan trên bản đồ (88–93 s), mực viết tay nét mảnh (15–18 s) cũng không vỡ khối. |
