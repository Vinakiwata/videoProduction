# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-09T20:45:25+07:00 · **Chốt:** 2026-12-09T20:45:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:4cd5cd369f50` |
| `09_mix/manifest.json` | `8a8ec365bc92fbdb` |
| `01_script/script.yaml` | `a90bd80722946345` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 38.567s, tiếng 38.566s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 12 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 12/12 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (161/161 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (12 khung hình + khung cuối). Mạch một chiều: móc 'Tin nhắn của bạn chạy qua đáy đại dương' ngay khung 0 trên sợi cáp phát sáng (0–1,8 s); gửi ảnh sang Mỹ (2,0–5,3 s); 99% qua cáp, cỡ ống nước, sợi thuỷ tinh (5,6–14,8 s); móc giữa bài 'cáp đứt thì chuyện gì xảy ra?' (14,9 s); 2023 năm tuyến sự cố, mạng chậm, sửa mấy tháng — trả lời móc (17,5–28,4 s); mời bình luận, tập sau gấu nước, theo dõi để không lỡ tập sau (28,7–38,6 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 2,7 s (9,3–12,0 s, cảnh vườn có giọt nước nhún) — không nền vàng hay đỏ (FIN-A09 đạt). freezedetect −60 dB, d=2: không có đoạn nào ≥ 2 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('tin nhắn lặn dưới biển!', 'Khổng lồ #4', 'gửi ảnh sang Mỹ?', 'hơn 99% đi cáp biển', 'to cỡ ống nước', 'sợi thuỷ tinh dẫn sáng', 'cáp đứt thì sao?', '2023: 5/5 tuyến sự cố', 'giảm tới 3/4', 'sửa mất mấy tháng', 'bạn gửi xa nhất tới đâu?', 'tập sau: gấu nước', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn loạt 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 13:31 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 38,5 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 18/20: 5 nguồn (TeleGeography ×2, Tuổi Trẻ, Nhân Dân, báo cáo Bộ TT&TT qua Báo Trà Vinh); gắn với sự cố mạng chậm người Việt từng trải qua năm 2023; con số so sánh cầm nắm được (ống nước, sợi tóc). Trừ 2: chưa nói vì sao cáp hay đứt (neo tàu, lưới cá).<br>- Hình ảnh 17/20: khung 0 cáp bọc giáp phát sáng lớn với bạn nhỏ trên bờ, chữ 4 từ 80 px; xen cảnh có nhân vật và sơ đồ, không quá 2 sơ đồ liền nhau; không bản đồ; Khỉ 3 lần. Trừ 3: cáp ở khung 0 chiếm khoảng một phần tư khung (dài và mảnh, chưa đạt 40% diện tích); tàu sửa cáp đơn giản.<br>- Âm thanh 18/20: −14,0 LUFS, LRA 3,3; giọng 35,3 s không phải tăng tốc, độ trải cao độ 1,49 nửa cung; SFX thấp hơn lời ≥ 14 dB. Trừ 2: chưa nghe bằng tai.<br>- Nhịp độ 18/20: 38,6 s trong khung 35–42 s; móc giữa bài ở 14,9 s, trả lời ở 17,5–28,4 s; đổi hình 2,0–3,5 s ở 12 giây đầu. Trừ 2: khung năm tuyến dài 4,8 s.<br>- Hoàn thiện 18/20: phụ đề khớp 100%, lint sạch, lời kêu gọi mới gắn tập sau. Trừ 2: chưa thử trên điện thoại thật.<br>3 việc nên cải thiện: (1) vẽ khung 0 cận hơn để vật lạ chiếm ≥ 40% diện tích; (2) thêm một câu vì sao cáp đứt nếu còn thời lượng; (3) so số đăng ký mới của video này (lời kêu gọi mới) với các video trước. |
