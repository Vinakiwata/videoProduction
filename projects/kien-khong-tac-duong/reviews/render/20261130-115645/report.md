# Báo cáo kiểm duyệt — Render khung hình

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `render` · checklist "Kiểm duyệt render khung hình" v3
- **Bắt đầu:** 2026-11-30T11:56:45+07:00 · **Chốt:** 2026-11-30T11:57:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

9 mục: 9 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `08_render` | `dir:446d117b633c` |
| `07_presentation/presentation.json` | `42ae8994556bb080` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| RND-A01 | Cấu trúc | Có video render | Chặn | auto | ✅ Đạt | Có đủ: 08_render/video_silent.mp4 |
| RND-A02 | Kỹ thuật | Đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| RND-A03 | Kỹ thuật | Không có khung đen ngoài ý muốn (> 0,2 giây) | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| RND-A04 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| RND-A05 | Đồng bộ | Số khung hình = tổng khung của timeline (không rớt, không thừa khung) | Chặn | auto | ✅ Đạt | Video có đúng 3411 khung = timeline (3411). |
| RND-A06 | Chất lượng hình | Khung mốc trong video giống trang trình chiếu 07 (PSNR độ sáng ≥ 40 dB) | Nghiêm trọng | auto | ✅ Đạt | 12 khung mốc giống trang 07: PSNR độ sáng thấp nhất 43.0 dB (khung 244, S01-02-a), trung bình 46.7 dB ≥ 40 dB; PSNR màu 34.5–39.5 dB (giới hạn của yuv420p). |
| RND-A07 | Cấu trúc | Video dựng từ đúng bản trình chiếu hiện tại | Chặn | auto | ✅ Đạt | Video dựng từ đúng bản trình chiếu hiện tại (build_hash khớp). |
| RND-C02 | Chất lượng hình | Lấy mẫu khung tại mỗi đầu cảnh — giống ảnh chụp từ web trình chiếu | Nghiêm trọng | Claude | ✅ Đạt | Trích 25 khung từ MP4 (scale in_color_matrix=bt709) ở 0,5 / 3 / 8 / 13,5 / 18 / 24 / 27 / 32 / 38 / 43 / 48 / 52 / 57 / 63 / 68 / 72 / 78 / 82 / 86 / 91 / 95 / 100 / 106 / 110 / 113 s, xếp thành /tmp/k_rs.png rồi so với contact.png của 07. Khớp từng khung: ảnh bìa, phố kẹt + dấu hỏi, dòng kiến, thẻ úp đang bật (13,5 s), đường đua, biển 30, xe dồn cục, cột xe + đồng hồ bấm giờ + 'phanh mạnh hơn', sóng + đèn phanh to dần (38 s), kính lúp, cầu kiến, cột 80%, thẻ 1 + hàng kiến, thẻ 2 + ba làn, thẻ 3 + kiến chờ, đèn điều tiết, thẻ 4 + kiến trong ổ gà, ba ổ gà, biểu đồ 30%, 'nhường một chút', hai xe máy, vòng đua xe xanh, bốn thẻ, màn kết + nhãn AI. Chữ hai dòng ngắt đúng storyboard ('kiến: gần như / không tắc', '4. lấp ổ gà / bằng thân mình!', '1 xe chạy đều: / hết sóng tắc', 'Cảm ơn bạn / đã xem!'). Không còn dòng kiến hay xe tràn ra ngoài ô. RND-A06 PSNR độ sáng ≥ 40 dB ở mọi khung mốc. |
| RND-C03 | Chất lượng hình | Bitrate đủ cao, không vỡ khối (blocking) ở cảnh chuyển động nhiều | Nghiêm trọng | Claude | ✅ Đạt | CRF 18, H.264 yuv420p BT.709, 3411 khung (113,7 s), bitrate trung bình 1,45 Mb/s (nhiều kiến chuyển động trên nền đất có chi tiết). Soi vùng cắt cỡ thật 700×500 ở cảnh nhiều chi tiết chuyển động nhất (7 s, S01-02: hai dòng kiến chạy ngược chiều trên đất cát, lá, sỏi, /tmp/k_crop.png): chân và râu kiến sắc nét, mép lá và đốm đất sạch, không vỡ khối, không nhoè. Phố kẹt (nhiều cửa sổ nhỏ, đèn phanh nhấp nháy) và ba làn kiến cũng không vỡ khối. RND-A04 đạt: không đoạn đứng hình > 4 giây. |
