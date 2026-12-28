# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-28T23:30:33+07:00 · **Chốt:** 2026-12-28T23:31:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:388e90317957` |
| `07_presentation/presentation.json` | `e5b93be8f4e6a8ae` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 2189 khung = timeline (2189). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 47.5 dB (khung 49, S01-01-a), trung bình 50.3 dB ≥ 40 dB; PSNR màu 35.3–41.3 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích (0 s, 1,5 s, 30 s, 41 s) với contact.png của 07: cùng bố cục và màu. Khung 0 đủ chữ '2 calo' 120 px, ly phin nhỏ giọt, khói (là ảnh bìa); 1,5 s camera đã tiến gần và giọt đã rơi (khung 0 có chuyển động); 30 s bốn ổ khoá xám có chìa nâu cắm, chìa vàng lơ lửng; 41 s người gục ngủ, đồng hồ, z. RND-A04 đạt, RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép (dải 1/40 cạnh, độ lệch chuẩn < 2): 0/73 khung có hai cạnh đối diện phẳng (lần đầu 31/73 khung, đã thêm dây cờ và thước kẻ ở cảnh bàn, rèm và chăn ở phòng tối). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 2189 khung (bản Reels, giữ nguyên 2071 khung đầu, dựng lại màn kết với logo Khỉ Khám Phá), CRF 18, yuv420p, 1080×1920, 30 fps. Xem cỡ thật khung 0 (giọt cà phê, phin, kính ly), 30 s (chìa và ổ trên nền nhiều chấm nhỏ) và 41 s: nét, không vỡ khối ở nền chấm, không răng cưa. |
