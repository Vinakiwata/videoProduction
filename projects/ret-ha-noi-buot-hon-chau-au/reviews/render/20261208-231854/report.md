# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T23:18:54+07:00 · **Chốt:** 2026-12-08T23:20:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:5c16213eb896` |
| `07_presentation/presentation.json` | `fa8550dae0c79bdf` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1920x1080 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 9155 khung = timeline (9155). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.2 dB (khung 9014, S08-03-a), trung bình 51.5 dB ≥ 40 dB; PSNR màu 35.3–44.3 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | 16 khung mỗi 20 s của video_silent.mp4 vừa render (305,17 s) khớp contact.png của 07: 20 s Paris + '5°C mà dễ chịu?', 60 s hộp hơi nước 'khoan đã!', 100 s người áo len ướt + kính lúp, 120 s núi tuyết → biển → Hà Nội, 140 s hai người + gió xoắn, 200 s nhà ống, 260 s ba lớp áo + Khỉ ngầu, 300 s nồm. Thứ tự và nhãn đúng. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | Bitrate 824.247 bit/s cho 1080p30 hình phẳng; khung mưa dày (100 s, 240 s) và nền xanh đậm không vỡ khối, chữ và viền người sắc nét. |
