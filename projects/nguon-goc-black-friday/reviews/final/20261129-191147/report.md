# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T19:11:47+07:00 · **Chốt:** 2026-11-29T19:11:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:16622352f2f6` |
| `09_mix/manifest.json` | `207d4b1c11d75153` |
| `01_script/script.yaml` | `0fcf554b4f916a19` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 113.733s, tiếng 113.733s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 22 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 5.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 22/22 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (432/432 từ, FIN-A08 đạt). Đoạn lặng S04-06 đúng 0,6 s như kịch bản. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (25 khung hình + khung cuối). Mạch đi một chiều:<br>- câu hỏi: ngày mua sắm vui sao lại 'đen' (0–12 s);<br>- lời giải thích quen thuộc mực đỏ/mực đen và vì sao đáng ngờ (1981 muộn hơn tên gọi 20 năm) (12–30 s);<br>- 'đen' = tai hoạ: vụ sập giá vàng 1869 (30–50 s);<br>- nguồn gốc thật: cảnh sát Philadelphia, ngày sau Lễ Tạ ơn kẹt xe, chen lấn (50–77 s);<br>- 'Big Friday' thất bại nên có chuyện sổ sách, rồi lan ra thế giới (77–93 s);<br>- lời đồn nô lệ bị bác (93–103 s) → tóm lại → kết.<br>Chỗ dễ khựng nhất là 30 s: từ chuyện sổ sách nhảy sang năm 1869; lời 'Thật ra, chữ đen ở đây nghĩa là tai hoạ' và mây sét nối ý. Vụ 1869 (đầu cơ vàng) là đoạn khó nhất với học sinh, hình giá lên – sụp giúp nắm được ý 'tai hoạ' mà không cần hiểu kỹ thị trường vàng. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 5,1 s (45,8–50,9 s, khung giá vàng sụp S03-04: chỉ có đường đỏ mảnh vẽ xuống và nhãn số, dưới ngưỡng đo 0,002) và 4,1 s (37,1–41,2 s, khung lịch 1869: camera tiến 6 % và cờ bay, vẫn dưới ngưỡng) — nằm trong dải cảnh báo 4–8 s (nền vàng), không đoạn > 8 s; FIN-A09 đạt; RND-A04 (freezedetect) đạt sau khi thêm camera. Các đoạn kế tiếp 3,8 s. Còn lại cứ 2–4 s có thay đổi: cue mới, chuyển cảnh, mây trôi, đèn đỏ, kim đồng hồ, đám đông lắc lư. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: tiêu đề 'Vì sao gọi là Thứ Sáu ĐEN?', 'Black Friday = Thứ Sáu Đen', 'lỗ = đỏ, lãi = đen', 'sớm nhất khoảng 1981', 'Thứ Sáu 24/9/1869', 'giá vàng sụp', 'ngày sau Lễ Tạ ơn', 'Black Friday = ngày tồi tệ', 'cách nhau gần 100 năm', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất là nhãn mốc dòng thời gian (52–56 px: '1865: bỏ chế độ nô lệ', '1961: tên Black Friday') và số 163/133: đọc được nhưng sát ngưỡng. Không có chữ vẽ sẵn trong SVG ngoài nút ĐĂNG KÝ. Tiếng: master −14,0 LUFS, đỉnh −1,9 dBFS, SFX thấp hơn giọng 10–29 dB khi có lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 113,7 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (where: bottom_edge, DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 85/100.<br>- Nội dung 18/20: trả lời trọn câu hỏi của tựa đề với 4 mốc có nguồn (Britannica, HISTORY, Snopes, Fed New York, Inquirer, NPR) và gỡ 2 lời đồn; tránh khẳng định quá nguồn ('ghi lại sớm nhất', 'đầu tiên của nước Mỹ', 'khoảng giữa thế kỷ'). Trừ 2 vì đoạn 1869 trừu tượng với học sinh (đầu cơ, thị trường vàng) và không nói lý do vì sao Black Friday lan sang Việt Nam.<br>- Hình ảnh 16/20: 2 cảnh phố thật, tờ lịch đen làm sợi chỉ xuyên suốt, dòng thời gian dọc cho 2 lần bác bỏ, bản đồ Mỹ vẽ từ toạ độ thật. Trừ 4 vì nhiều khung sơ đồ nền xanh đậm vẫn còn khoảng trống lớn ở nửa dưới, biểu tượng 'tắc đường' nhỏ trông như sóng, cuốn sổ bị X ở khung tóm lại khó nhận ra.<br>- Âm thanh 16/20: giọng AI sạch, đúng chữ, −14 LUFS, 11 SFX đúng lúc. Trừ 4 vì cao độ trải 2,87 nửa cung (S02-01 cao hơn hẳn), 'Black Friday' đọc kiểu Việt hoá 'bờ lách phờ rai đây' có thể nghe lạ, không nhạc nên khô.<br>- Nhịp độ 17/20: móc ở 0 s và câu hỏi ở 6 s, nghỉ 0,6–1,0 s sau ý lớn, đoạn lặng sau lộ đáp án. Trừ 3 vì đoạn tĩnh 5,1 s và 4,1 s ở cảnh 1869, video 114 s khá dài với Shorts.<br>- Hoàn thiện 18/20: vùng an toàn 3 nền tảng, phụ đề khớp từng chữ và ngắt theo hơi (thêm luật có test), nhãn AI, master trùng byte bản mix. Trừ 2 vì một dòng phụ đề vẫn ngắt giữa dãy số dài ('khoảng năm một nghìn chín trăm / tám mươi mốt') và chưa có chữ đăng (Tool 11).<br>3 việc nên cải thiện nhất: (1) cảnh 1869 cần chuyển động lớn mang nghĩa (đồng vàng đổ, người môi giới chạy) thay vì đường mảnh — và lấp nửa dưới các khung sơ đồ; (2) thử cách đọc khác cho 'Black Friday' hoặc gửi chủ dự án nghe để chốt; (3) cân nhắc rút còn khoảng 90 giây (gộp hai câu Lễ Tạ ơn, rút đoạn lan ra thế giới). |
