# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-27T22:23:27+07:00 · **Chốt:** 2026-12-27T22:24:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:0440a65c029d` |
| `07_presentation/presentation.json` | `5b7ad568c06c39e7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1810 khung = timeline (1810). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 49.6 dB (khung 1764, S05-04-a), trung bình 50.5 dB ≥ 40 dB; PSNR màu 35.3–39.7 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Đối chiếu khung trích (0 s, 37 s, 46 s) với contact.png của 07: cùng bố cục và màu. Khung 0 đủ chữ '7 đốt, bằng cổ bạn?', nhãn loạt 'Động vật kỳ lạ #23', hươu cả thân với 7 đốt cổ vàng, Khỉ thắc mắc (là ảnh bìa); 37 s hươu mờ có 7 đốt cổ trắng và đốt T1 vàng, Khỉ ngạc nhiên; 46 s hươu dạng chân cúi uống nước nằm trong vùng an toàn, gợn nước. RND-A04 đạt (bản dựng lại có mây trôi ở mọi cảnh đồng cỏ; lần đầu đứng hình 4,0 s từ 45,6 s nên đã cho mây trôi ngang ở cảnh uống nước), RND-A06 PSNR độ sáng ≥ 40 dB. Đo mảng phẳng sát mép (dải 1/40 cạnh, độ lệch chuẩn < 2): 0/61 khung có hai cạnh đối diện phẳng (lần đầu 4 khung màn kết, đã thêm dây cờ mép trên, bút chì và tẩy mép dưới). |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | 1810 khung (bản Reels, giữ nguyên 1705 khung đầu, dựng lại màn kết với logo Khỉ Khám Phá), CRF 18, yuv420p, 1080×1920, 30 fps. Xem cỡ thật khung 0 (lông lưới hươu, sừng, mắt), 37 s (hươu mờ trong suốt) và 46 s (chân dạng, viền cong): nét, không vỡ khối, không răng cưa ở mép viền cong. |
