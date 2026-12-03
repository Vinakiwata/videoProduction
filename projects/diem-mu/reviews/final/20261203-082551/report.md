# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** diem-mu
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-03T08:25:51+07:00 · **Chốt:** 2026-12-03T08:26:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:fbde5a62839e` |
| `09_mix/manifest.json` | `b196bcdfe492be9c` |
| `01_script/script.yaml` | `edd13926d45af110` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 114.200s, tiếng 114.200s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.9 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (444/444 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây; khoảng lặng phép thử S04-03 3 giây không phụ đề. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (26 khung hình + khung cuối). Mạch đi một chiều: móc — mỗi mắt có một chỗ mù, chưa từng thấy, não giấu (0–14 s); vì sao có lỗ — võng mạc, dây thần kinh nằm phía trước, một triệu sợi chui ra sau, điểm mù 1,5 mm, như máy ảnh đi dây trước cảm biến (14–38 s); to cỡ nào, sao không thấy — chín Mặt Trăng, hai mắt che nhau, não tô vào, đường thẳng vẫn liền (38–61 s); thử ngay — lời dặn, gợi ý đưa lại gần, 3 s để làm, chấm biến mất, tô bằng màu nền (61–81 s); Mariotte và bạch tuộc (81–100 s); kết — bức tranh não vẽ lại, câu hỏi bình luận, màn kết (100–114,2 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,9 s (phòng xưa, nến lung linh), kế đến 3,8 s và 3,0 s; không đoạn nào ≥ 4 s. Render đầu đo hai mắt 5,4 s và tấm thử 4,1 s → đã thêm chuyển động có nghĩa (tia phủ, chấm mù, gợi ý điện thoại từ S04-01, vòng quanh dấu cộng), đo bằng chính hàm QC trên bản render từng đoạn, rồi render và mix lại. FIN-A09 và RND-A04 đạt. Tấm thử cố ý giữ dấu cộng và chấm đứng yên. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('mỗi mắt có một chỗ mù', 'nhưng bạn chưa từng thấy', 'não đang giấu nó', 'võng mạc: lớp bắt sáng', 'dây thần kinh nằm phía trước', '1 triệu sợi chui ra sau', 'điểm mù: 1,5 mm', 'như dây đi trước cảm biến', 'che gần 9 Mặt Trăng', '1. hai mắt che nhau', 'chỗ này mù, mắt kia thấy', '2. não tô vào', 'đường thẳng vẫn liền', 'nhắm mắt trái, nhìn dấu +', 'đưa điện thoại lại gần', 'mắt phải nhìn dấu +', 'chấm tròn biến mất!', 'não tô bằng màu nền', 'Mariotte, những năm 1660', 'hai mẩu giấy trên tường', 'trình diễn trước triều đình', 'bạch tuộc: không có điểm mù', 'bức tranh não vẽ lại', 'chấm tròn có biến mất không?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'dây thần kinh', 'tế bào' — đọc được. Dấu cộng và chấm tròn rõ ở 400 px. Tiếng: master −13,9 LUFS, đỉnh thực −1,8 dBFS, LRA 2,8 LU; SFX thấp hơn giọng 9–33 dB khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 114,2 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 19/20: trả lời đủ tiêu đề — lỗ là chỗ dây thần kinh chui ra không có tế bào bắt sáng, to gần chín Mặt Trăng, não giấu bằng hai mắt che nhau và tô màu; có phép thử người xem làm ngay trên màn hình; lịch sử Mariotte và so sánh bạch tuộc; 9 nguồn (Britannica, Scientific American, National Geographic, Frontiers in Physiology). Trừ 1: con số chín Mặt Trăng chỉ có một nguồn (nguồn khác nói 17).<br>- Hình ảnh 17/20: 7 cảnh màu tự nhiên, bạn nhỏ và bạch tuộc dễ thương, lớp phủ khớp toạ độ, Khỉ 3 lần. Trừ 3: các khung sơ đồ còn trống phần dưới; mặt cắt mắt và bó dây giản lược nhiều; bạn nhỏ trên đồi nhỏ.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng đều (độ lệch cao độ 1,87 nửa cung), −13,9 LUFS, 12 SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; tên 'ma ri ốt' và S03-01 cần chủ dự án nghe lại.<br>- Nhịp độ 17/20: 114,2 s sát mục tiêu 110 s, không đoạn nào ít chuyển động ≥ 4 s, nhịp thở 0,4 s gọn hơn video trước. Trừ 3: tấm thử đứng gần 15 s (cố ý cho phép thử) dễ làm người không thử thấy chậm; phần lý do có 5 khung sơ đồ liền nhau.<br>- Hoàn thiện 17/20: phụ đề khớp 100% (3 cụm ngắt mới có test), chữ xuống dòng cố định, nhãn AI, màn kết, 1080×1920. Trừ 3: phải render 2 lần mới đạt hoạt động hình; vòng quanh dấu cộng sát mép tấm thử; phép thử chưa kiểm trên điện thoại thật (khoảng cách 16 cm là tính toán).<br>Ba việc nên cải thiện: (1) chủ dự án tự làm phép thử trên điện thoại để xác nhận chấm biến mất; (2) xen một cảnh có người vào chuỗi sơ đồ phần lý do, lấp phần dưới khung sơ đồ; (3) nghe kiểm tên 'ma ri ốt'. |
