# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T08:15:22+07:00 · **Chốt:** 2026-12-08T08:15:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:fd844372769b` |
| `09_mix/manifest.json` | `7c20707a3c1c47c7` |
| `01_script/script.yaml` | `e971bb8159e80b4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 40.300s, tiếng 40.300s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 12 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 12/12 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (140/140 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. Ba đoạn im (lượt nghe) không có phụ đề. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (17 khung hình + khung cuối). Mạch một chiều: móc 'Não bạn sẽ nghe thấy một câu không hề có thật' ngay khung 0 (0–2,5 s); thử thách 'bật tiếng lên' + dấu hỏi (2,5–5,1 s); lượt 1 (5,1 s); đọc câu thật + lượt 2 + 'âm thanh y nguyên' (6,7–13,8 s); đọc câu khác + lượt 3 + 'não tự thêm vào' (13,8–21,0 s); câu thật + dấu tích (21,0–24,5 s); vì sao: chỉ còn nhịp, não lấp chỗ trống (24,5–32,6 s); 'trời đẹp hay tôi mệt?' + màn kết (32,6–40,3 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: không có nền vàng hay đỏ — đoạn ít thay đổi dài nhất 2,7 s là màn kết (37,5–40,2 s), kế đến 1,5 s ở khung câu thật (23,0–24,5 s). freezedetect −60 dB, d = 2 s: không đoạn đứng hình nào (FIN-A05 đạt). 10 giây đầu đổi hình mỗi 1,0–1,6 s. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('não bạn sẽ nghe ra câu không có thật', 'bật tiếng lên!', '?', 'lượt 1', thẻ 'Hôm nay trời đẹp quá' và 'Hôm nay tôi mệt quá' 80 px, 'âm thanh y nguyên', 'não tự thêm vào', 'câu thật:', 'chỉ còn nhịp', 'não đoán, rồi lấp chỗ trống', 'lượt cuối, bạn nghe gì?', 'trời đẹp hay tôi mệt?', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất: nhãn 48 px 'lượt 2', 'lượt 3', 'chỉ còn nhịp' — đọc được nhưng nhỏ. Tiếng: master −13,9 LUFS, đỉnh −1,4 dBFS, LRA 3,1 LU; giọng nhiễu −3,4 LU dưới giọng, ba lượt giống nhau từng mẫu. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 40,3 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: thí nghiệm tự làm ngay trong video, đúng thiết kế nghiên cứu (chữ đọc trước tiếng — Sohoglu/Davis, Cambridge); giải thích hai ý gọn có nguồn (Shannon 1995, Deutsch). Trừ 2: hiệu ứng lượt 3 ('tôi mệt') chưa thử trên người nghe thật với chính đoạn âm này — lời nói thận trọng 'Nếu bạn vừa nghe ra'.<br>- Hình ảnh 17/20: 10 giây đầu ở trong phòng ngủ với bạn nhỏ đeo tai nghe, cảnh gần ↔ rộng, Khỉ 3 lần; thẻ câu 80 px rõ. Trừ 3: khung 'câu thật:' trước dấu tích (21,0–22,6 s) gần như trống trên nền xanh đậm; sơ đồ não lấp chỗ trống hơi rối (nếp não cắt qua ô trống); nhãn 'lượt 2/3' nhỏ.<br>- Âm thanh 16/20: giọng vào ngay, −13,9 LUFS, phụ đề không lộ đáp án; giọng nhiễu đo đạt (mất cao độ 0,70 → 0,07, còn nhịp 0,89, ba lượt y hệt). Trừ 4: phần tương tác phụ thuộc mức nhiễu mà người duyệt không nghe được — chủ dự án phải nghe lượt 1 (khó hiểu?) và lượt 2 (rõ ra?) trước khi đăng.<br>- Nhịp độ 18/20: 40,3 s đúng mục tiêu, móc trong 2 giây, lượt nghe đầu ở giây 5, đổi hình ≤ 1,6 s trong 10 giây đầu, không đoạn tĩnh > 2,7 s. Trừ 2: ba đoạn im 1,6 s có 0,5 s lặng sau giọng nhiễu — cần người xem thật để biết dài hay vừa.<br>- Hoàn thiện 18/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI, phụ đề tiếng Anh; tính năng giọng nhiễu có test. Trừ 2: lần mix đầu giọng nhiễu quá to (MIX-A08 bắt), phải hạ trong sfx.yaml.<br>Ba việc nên cải thiện nhất: (1) nghe lại lượt 1–3 trên điện thoại trước khi đăng, chỉnh số dải nếu cần; (2) khung 'câu thật' thêm hình (thẻ 'tôi mệt' bị gạch) cho đỡ trống; (3) vẽ lại sơ đồ não lấp chỗ trống gọn hơn (bỏ nếp não chỗ ô trống). |
