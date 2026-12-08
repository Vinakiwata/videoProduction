# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T07:23:58+07:00 · **Chốt:** 2026-12-08T07:24:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:d1d0c80ea02e` |
| `09_mix/manifest.json` | `2718b882800a9155` |
| `01_script/script.yaml` | `a8dc5574c4fab8c2` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 50.467s, tiếng 50.466s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 13 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 13/13 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (199/199 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (13 khung hình + khung cuối). Mạch đi một chiều: móc 'Bạch tuộc có ba trái tim, và máu màu xanh' ngay khung 0 trên cảnh bạch tuộc đang bơi, ba tim đập (0–2,7 s); vòng tò mò tim lớn có dấu hỏi (2,7–6,0 s); ba tim chia việc: hai tim mang, tim lớn, so với tim người (6,0–18,5 s); trả vòng tò mò: phun nước, tim ngừng, thích bò (18,5–26,9 s); máu xanh: Cu, Fe, hai ống nghiệm, biển lạnh (26,9–42,1 s); lời mời bình luận một con số + màn kết (42,1–50,5 s). Không khung trống giữa khung hình, không chữ đè nhau; sau bản render đầu đã sửa cát cảnh đáy biển lộ cạnh vuông. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: không có nền vàng hay đỏ — đoạn ít thay đổi dài nhất 2,7 s là màn kết (47,7–50,4 s, nút THEO DÕI nhịp). freezedetect −60 dB, d = 2 s: không đoạn đứng hình nào (FIN-A05 đạt). So video đạp xe (4,7 s ở khung hai thanh): mỗi sơ đồ có chuyển động lớn (bạch tuộc vọt, tim đập 12–16 px, chấm máu chạy). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('bạch tuộc: 3 tim, máu xanh', '1 tim ngừng khi bơi?', '2 tim mang: lấy ô xy', 'tim lớn: bơm khắp cơ thể', 'chia việc cho 3 tim', 'phun nước: áp lực tăng', 'tim ngừng, nên thích bò', 'đồng', 'Cu', 'người: sắt, máu đỏ', 'Fe', 'chất chứa đồng', 'hợp biển lạnh, ít ô xy', 'bạn muốn mấy trái tim?', '3? 8? 100?', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất: nhãn 48 px 'mang', 'tim mang', 'người: 4 ngăn', 'bạch tuộc: 3 tim', 'có ô xy', 'thiếu ô xy' — đọc được nhưng nhỏ. Tiếng: master −14,0 LUFS, đỉnh −1,5 dBFS, LRA 2,5 LU; SFX thấp hơn giọng 15–26 dB khi trùng lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 50,4 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 18/20: 7 nguồn (J Exp Biol 1987, Frontiers in Zoology 2015, Britannica, RSC, Live Science dẫn nhà sinh học Kirt Onthank, Smithsonian, Indiana Public Media); hai sự thật lạ + một vòng tò mò được trả đúng hẹn ở 23 s; bất ngờ phụ (máu gần như không màu khi thiếu ô xy). Trừ 2: 'tim mang' và 'áp lực' giản lược; không nói rõ tim lớn ngừng bao lâu (nguồn chỉ ghi vài khoảnh khắc).<br>- Hình ảnh 17/20: bạch tuộc hoạt hình xuyên suốt ba cảnh (bơi, bò, biển sâu), khung 0 động kiêm ảnh bìa, Khỉ 3 lần. Trừ 3: hồng cầu vẽ màu cam vì bảng màu kênh không có đỏ (chữ ghi 'máu đỏ'); nhãn 48 px trong sơ đồ hơi nhỏ trên điện thoại; sơ đồ tim lớn trong suốt nhìn hơi giống sứa ở cỡ nhỏ.<br>- Âm thanh 18/20: giọng vào ngay 0,07 s, −14,0 LUFS, 6 SFX đúng sự kiện (3 tiếng ở đoạn 5–30 s). Trừ 2: chỉ kiểm bằng đo; câu 'Còn máu xanh là nhờ đồng' thấp giọng hơn cả bài 1,9 nửa cung — chủ dự án nghe lại.<br>- Nhịp độ 18/20: 50,5 s (mục tiêu 48 s, +5%), móc trong 2 giây đầu, vòng tò mò trả ở 23 s, không đoạn tĩnh nào > 2,7 s. Trừ 2: khung 'Còn máu xanh là nhờ đồng' chỉ 1,7 s, đổi hình hơi gấp.<br>- Hoàn thiện 17/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI, phụ đề tiếng Anh. Trừ 3: lỗi cát cảnh đáy biển chỉ bắt được ở QC sau bản render đầu (lẽ ra bắt ở tờ ghép tĩnh — lớp trôi cần xem ở nhiều thời điểm); luật móc 2 giây vẫn kiểm bằng code tay, chưa nằm trong checklist.<br>Ba việc nên cải thiện nhất: (1) khi ghép thử cảnh có lớp trôi (rise), chụp thêm khung ở nửa chu kỳ để thấy chỗ nối; (2) nhãn trong sơ đồ dùng 56 px thay 48 px cho dễ đọc trên điện thoại; (3) xin duyệt thêm màu đỏ cho vật thể sinh học (máu, hồng cầu) giống ngoại lệ quang phổ. |
