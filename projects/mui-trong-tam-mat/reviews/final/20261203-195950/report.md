# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-03T19:59:50+07:00 · **Chốt:** 2026-12-03T20:00:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:2a8864a6cfb5` |
| `09_mix/manifest.json` | `8f5bec1a217ad46e` |
| `01_script/script.yaml` | `385b3db9d294de42` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 127.967s, tiếng 127.966s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 30 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 30/30 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (499/499 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây; hai khoảng lặng 1,5 s cho phép thử không phụ đề. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (33 khung hình + khung cuối). Mạch đi một chiều với câu nhử giữ người xem: móc bí ẩn + lời hứa (0–9,7 s); ba phép thử — nhắm từng mắt, 10–15%, hai bóng mũi, '3 lý do, cái cuối lạ nhất' (9,7–38,3 s); lý do 1 hai mắt ghép hình, nối với hai bóng vừa thấy, 'một mắt vẫn mờ nhạt?' (38,3–59,7 s); lý do 2 quá gần, ngón tay tách đôi, 'lý do 3 lạ nhất' (59,7–75,6 s); lý do 3 não đoán trước, gọng kính, điểm mù, mạch máu, bóng mạch máu khi khám mắt, vết mờ suốt đời (75,6–110,6 s); kết trả lời hứa, bình luận, màn kết (110,6–128,0 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 4,7 s (tầm nhìn hình quạt 19,7–24,4 s, chỉ lát cam nhấp nháy) và 4,6 s (mặt nghiêng 60,2–64,8 s) — nền vàng 4–8 s, không đoạn nào > 8 s (FIN-A09 đạt). RND-A04 (freezedetect −60 dB): không đoạn đứng hình nào ≥ 2 s trên cả video. Hai đoạn vàng là sơ đồ — nên thêm chuyển động mang nghĩa ở video sau. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('chắn giữa tầm mắt suốt đời', 'nhắm một mắt', 'khối mờ đó là mũi', 'mũi đổi bên!', 'mũi che 10 đến 15% tầm nhìn mỗi mắt', 'để ý hai góc dưới', 'hai bóng mũi trong suốt', '3 lý do: cái cuối lạ nhất', '1. mũi đứng giữa hai mắt', 'hai bóng, hai mắt', 'mắt này bị che, mắt kia thấy', 'ghép lại: mũi trong suốt', 'một mắt: vẫn mờ nhạt?', '2. quá gần để nhìn rõ', 'ngón tay sát mũi: nhoè, tách đôi', 'lý do 3: lạ nhất', 'não đoán trước bạn sắp thấy gì', 'khám mắt: bóng mạch máu hiện ra', 'không giấu: vết mờ suốt đời', 'Khỉ đã hứa rồi!', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'mắt phải thấy', 'mắt trái', 'mạch máu', 'nhìn rõ từ đây' — đọc được. Khối mũi nhoè nhận ra được ở 400 px. Tiếng: master −14,0 LUFS, đỉnh thực −1,8 dBFS, LRA 2,4 LU; SFX thấp hơn giọng 14–19 dB khi trùng lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 127,9 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 18/20: dựa trên bài tổng quan bình duyệt mới nhất đúng chủ đề (Neuropsychologia 2026); ba phép thử người xem tự làm được; ba lý do có mạch tò mò (lời hứa đầu – trả cuối, câu nhử giữa các lý do, chi tiết bất ngờ về bóng mạch máu). Trừ 2: câu nhử 'lý do cuối cùng kỳ lạ nhất' hơi cường điệu so với lý do 2; phép thử hai bóng mũi không phải ai cũng thấy ngay (đã nói 'có thể').<br>- Hình ảnh 17/20: góc nhìn từ mắt nhất quán một căn phòng, khối mũi hình nêm đúng thực tế, sơ đồ hai mắt đúng hình học, Khỉ 3 lần. Trừ 3: phần dưới các khung sơ đồ còn trống; hai ngón tay nhoè còn giống cột hơn ngón tay; tám góc nhìn liền giống nhau dễ đơn điệu.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng nhất (trải 2,0 nửa cung), −14,0 LUFS, 6 SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; câu đùa cuối cần chủ dự án nghe ngữ điệu; ít SFX ở phần giữa dài (14,5–116,8 s không có tiếng động).<br>- Nhịp độ 18/20: 128,0 s (mục tiêu 120 s, +6,6%), câu nhử đặt đều mỗi 15–20 s, không đoạn đứng hình. Trừ 2: hai đoạn sơ đồ ít chuyển động 4,6–4,7 s.<br>- Hoàn thiện 18/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI có mặt, render một lần đạt nhờ render thử trước. Trừ 2: phải sửa màu một sơ đồ sau khi đã duyệt thiết kế.<br>Ba việc nên cải thiện nhất: (1) thêm vài SFX nhẹ ở các câu nhử để đánh dấu nhịp phần giữa; (2) lấp phần dưới các khung sơ đồ và thêm chuyển động mang nghĩa cho tầm nhìn hình quạt, mặt nghiêng; (3) đa dạng góc nhìn (đổi góc máy, phóng to khối mũi) để chuỗi góc nhìn căn phòng bớt đơn điệu. |
