# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T21:33:39+07:00 · **Chốt:** 2026-12-08T21:35:34+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 92/100

9 mục: 8 đạt, 1 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### RND-A04 · [Nghiêm trọng] Không đứng hình quá 4 giây
- **Hiện trạng:** Hình đứng yên quá 4s: từ 203.0s (5.2s)
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:5aa964941a05` |
| `07_presentation/presentation.json` | `1ef54e6c2a3a5730` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1920x1080 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ❌ Trượt | Hình đứng yên quá 4s: từ 203.0s (5.2s) |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 9155 khung = timeline (9155). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.2 dB (khung 9014, S08-03-a), trung bình 51.7 dB ≥ 40 dB; PSNR màu 35.3–45.0 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 12 khung mỗi 25 s từ video_silent.mp4 (1920×1080, 30 fps, 305,17 s) và so với check/contact.png của 07: cùng cảnh, cùng nhãn (vd. 25 s '5°C mà dễ chịu?', 50 s 'độ ẩm trên 85%', 75 s hộp hơi nước 'chưa tới vài phần trăm', 275 s 'tập sau: nồm' có vệt nước tường mới), cùng vị trí nhãn góc trên trái. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | Bitrate trung bình 1048432 bit/s cho 1080p30 nội dung phẳng; xem khung mưa dày (50 s cầu Long Biên) và kính mờ (275 s) không thấy vỡ khối, cạnh nét sắc. |
