# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** giong-ghi-am
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-02T14:01:27+07:00 · **Chốt:** 2026-12-02T14:02:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:41a5421c9642` |
| `07_presentation/presentation.json` | `ccf6af8b72bb770e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3377 khung = timeline (3377). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.9 dB (khung 2245, S04-01-a), trung bình 48.8 dB ≥ 40 dB; PSNR màu 33.6–41.3 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 12 khung từ MP4 ở 0,5 / 6,7 / 11,7 / 26,3 / 38,3 / 47,3 / 60 / 68 / 82,7 / 93,3 / 105 / 111 s (/tmp/g_rnd.png) và so với contact.png của 07 (121 khung mốc): khớp từng khung — ảnh bìa chữ vẽ sẵn, bạn nhỏ sốc, Khỉ thắc mắc, logo; sóng nhọn 'cao hơn, mỏng hơn'; phòng thu ON AIR có gợn sóng từ micro; mặt cắt đầu có gợn sóng đi vòng vào tai '1. qua không khí'; cột âm có phần trầm cam; núm BASS + loa; thùng phuy quanh đầu bạn nhỏ bịt tai; tai giữa + Khỉ ngạc nhiên; giọng cài lén tô cam + dấu hỏi; kính lúp đoạn rung; bạn nhỏ mỉm cười 'bạn đã giật mình chưa?'; màn kết logo, nút, nhãn AI. Chữ hai dòng ngắt đúng chỗ cố định. RND-A06 (PSNR độ sáng ≥ 40 dB) đạt; RND-A04 trượt ở lần render đầu (mặt cắt đầu đứng 4,3 s vì gợn sóng chỉ rộng 1 px do data-flow="1"): đã sửa ở 06, duyệt lại 06/07, render lại hai lần và đo hoạt động hình bằng chính hàm QC trên đoạn 28,7–34,4 s (≥ 0,002 sau khi đường xương vào) trước lần render cuối; nay đạt. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 3377 khung (112,6 s) = timeline (RND-A05), bitrate trung bình 0,85 Mb/s. Soi vùng cắt cỡ thật 700×700 ở cảnh bịt tai (57,5 s, /tmp/g_crop.png — vòng rung nét đứt nhấp nháy, mặt bạn nhỏ): viền mắt, đốm sáng, má hồng, ngón tay sắc; vòng rung bán trong suốt không vỡ khối, không dải màu. |
