# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-10T15:14:16+07:00 · **Chốt:** 2026-12-10T15:15:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:8a8aa68f1d05` |
| `07_presentation/presentation.json` | `9f8d314ddfc9ff24` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3017 khung = timeline (3017). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 44.8 dB (khung 653, S02-06-a), trung bình 47.6 dB ≥ 40 dB; PSNR màu 35.9–40.7 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích khung từ MP4 và so với contact.png của 07: khớp từng khung — đầu ngón người và gấu túi + chữ móc + nhãn loạt; màn hình kính hiển vi; gấu túi trên cây; mẹ con; bàn tay; đệm ngón; hai kiểu vân; công viên; hai vân; thẻ vân tinh tinh; kính lúp; gấu túi ngủ; chuột túi; cây tiến hoá; hội tụ; hai bạn vẽ; nắm cành; chọn lá; đu xà; ma sát; ngón lướt vải; dấu hỏi; lời mời; ếch đông cứng (teaser, 95,5 s); màn kết. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 1080×1920, 3017 khung (100,57 s) = timeline (RND-A05). PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 1 s (/tmp/gt/crop.png — đường vân móc nét mảnh trên đầu ngón người và gấu túi): nét sạch, không vỡ khối, không răng cưa. freezedetect n=0,002 d=3: không có đoạn tĩnh ≥ 3 s. |
