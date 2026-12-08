# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-12-08T07:22:14+07:00 · **Chốt:** 2026-12-08T07:22:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:3c7d719bf8c4` |
| `07_presentation/presentation.json` | `36b0ab5b3f417b98` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 1514 khung = timeline (1514). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 46.8 dB (khung 294, S02-02-a), trung bình 48.2 dB ≥ 40 dB; PSNR màu 34.9–42.8 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 16 khung từ MP4 đều trên 0–50,5 s (/tmp/bt/sheet.png) và so với contact.png của 07: khớp từng khung — khung 0 là bạch tuộc đang bơi, ba tim vàng, chữ móc 'bạch tuộc: 3 tim, máu xanh' (ảnh bìa động); tim lớn có dấu hỏi '1 tim ngừng khi bơi?'; hai tim mang + nhãn 'mang', 'tim mang' (nhãn đã dời xuống dưới tim cho khỏi che); tim lớn + tám tay; tim người 4 ngăn / ba tim; phun nước; 'tim ngừng, nên thích bò' + nhịp tim + Khỉ ngạc nhiên; Cu; Fe; hai ống nghiệm + Khỉ đọc sách; biển sâu + nhiệt kế; '3? 8? 100?' + Khỉ vui; màn kết logo + Cảm ơn bạn đã xem! + THEO DÕI + nhãn AI. Chữ hai dòng ngắt đúng storyboard. freezedetect −60 dB, d = 2 s trên toàn video: không có đoạn đứng hình nào ≥ 2 s (RND-A04 đạt). Render lại sau khi sửa cát cảnh đáy biển: khung 25 s và 44,5 s (/tmp/bt/f2.png) cát phủ kín bề ngang, đá và rong trôi. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, preset veryfast, H.264 yuv420p BT.709, 1080×1920, 1514 khung (50,47 s) = timeline (RND-A05), bitrate trung bình 1,29 Mb/s. PSNR độ sáng ≥ 40 dB ở mọi khung mốc (RND-A06). Soi vùng cắt cỡ thật 540×540 ở 7,5 s (/tmp/bt/crop.png — hai lá mang trắng, hai tim cam, chấm máu xanh và trắng đang chạy, nhãn 'mang'): mép tròn sắc, chấm chạy không vỡ khối, nền xanh đậm và thân trong suốt phẳng không bậc màu. |
