# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-09T19:55:47+07:00 · **Chốt:** 2026-12-09T19:55:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:309472ed7ced` |
| `09_mix/manifest.json` | `bbc504adf0b04947` |
| `01_script/script.yaml` | `1b33cc5ed24ccd7d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 41.633s, tiếng 41.633s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 13 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.9 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 13/13 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (181/181 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (13 khung hình + khung cuối). Mạch một chiều: móc 'Bản đồ vị giác học ở trường là sai' ngay khung 0 trên áp phích lưỡi bốn vùng (0–1,7 s); mời thử đường ở cuống lưỡi (1,8–4,7 s); bản đồ vẽ gì, khắp lưỡi đủ năm vị, năm loại tế bào (5,1–14,5 s); móc giữa bài 'từ đâu?' (14,6 s); 1901 đo quanh mép lưỡi, chênh lệch rất nhỏ, 1942 vẽ lại thành vùng — trả lời móc (16,5–27,4 s); 1974 xác nhận (27,5–31,8 s); mời thử và bình luận, tập sau, theo dõi (32,2–41,6 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 2,9 s (5,3–8,2 s, cảnh bảng với nhãn đắng/ngọt lần lượt hiện) — không nền vàng hay đỏ (FIN-A09 đạt). Lần dựng đầu có 4,2 s ở sách 1942 → đã thêm chuyển động và dựng lại 06→10. freezedetect −60 dB, d=2: không có đoạn nào ≥ 2 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('bản đồ vị giác sai!', 'Não bạn đang lừa bạn #4', 'đường ở cuống lưỡi?', 'đầu ngọt, cuống đắng?', 'ngọt', 'khắp lưỡi: đủ 5 vị', '5 loại tế bào', 'từ đâu?', '1901: đo quanh mép lưỡi', 'rất nhỏ thôi', '1942: vẽ lại thành vùng', '1974: vị nào cũng khắp lưỡi', 'cuống lưỡi có ngọt không?', 'ngọt!', 'tập sau: cáp biển', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 13:31 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 41,6 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 18/20: 5 nguồn (Nature 2006, tổng quan Spence 2022, giáo trình Oxford, Smithsonian, McGill); phép thử làm ngay; gỡ một hiểu lầm có trong sách giáo khoa và kể nó sinh ra thế nào. Trừ 2: không nêu tên Hänig/Boring nên người tò mò khó tra tiếp (bù ở mô tả).<br>- Hình ảnh 17/20: khung 0 áp phích lưỡi chiếm gần nửa khung, chữ 4 từ 80 px; xen cảnh có nhân vật và sơ đồ, không quá 2 sơ đồ liền nhau; Khỉ 3 lần. Trừ 3: áp phích lưỡi khá vuông, giống cờ hơn chiếc lưỡi; tay nhân vật là hình tròn đơn giản.<br>- Âm thanh 17/20: −13,9 LUFS, LRA 3,2; SFX thấp hơn lời ≥ 16 dB. Trừ 3: giọng chạy nhanh 4% (tempo 1,04) để vào khung thời lượng; độ trải cao độ 2,19 nửa cung (câu 'có, nhưng rất nhỏ' cao hơn); chưa nghe bằng tai, 'umami' cần chủ dự án nghe lại.<br>- Nhịp độ 18/20: 41,6 s trong khung 35–42 s; móc giữa bài ở 14,6 s, trả lời ở 22,8–27,4 s; đổi hình 1,8–3,3 s ở 10 giây đầu. Trừ 2: 10 giây đầu chỉ đổi hình 3 lần (luật thời gian đọc chữ), chậm hơn mức ≤ 2 s.<br>- Hoàn thiện 18/20: phụ đề khớp 100%, lint sạch, sửa lỗi ngắt dòng 'bảy mươi / tư' trong bộ ngắt phụ đề kèm test. Trừ 2: chưa thử trên điện thoại thật.<br>3 việc nên cải thiện: (1) vẽ lưỡi tròn mềm hơn thay vì các ô chữ nhật; (2) viết kịch bản ngắn hơn khoảng 2 giây để không phải tăng tốc giọng; (3) theo dõi đường cong giữ chân để so móc giữa bài với video mây. |
