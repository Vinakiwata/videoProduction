# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-03T21:37:16+07:00 · **Chốt:** 2026-12-03T21:37:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:1b9b47517243` |
| `09_mix/manifest.json` | `eb1006844f1eb520` |
| `01_script/script.yaml` | `3f9317c541de0afc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 121.000s, tiếng 121.000s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (488/488 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây không phụ đề. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (31 khung hình + khung cuối). Mạch đi một chiều với câu nhử giữ người xem: móc bằng hành động cụ thể + nghịch lý + lời hứa (0–13,3 s); cửa sổ phải chịu gì — không khí loãng, núi 2.400 m, hơn 300 kg mỗi ô A4, lặp lại, bài học Comet, bo tròn và dự phòng, 'chìa khoá' (14,1–51,4 s); ba lớp và câu nhử 'sao lại khoan thủng?' (52,2–69,0 s); lỗ làm gì — khe khí, cân bằng, lực dồn lớp ngoài, khiên dự phòng, lớp ngoài nứt, hơi ẩm (69,9–100,5 s); kết — không phải lỗi, lần tới tìm nó, bình luận, màn kết (101,3–121,0 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,7 s (ô cửa vuông 36,5–40,2 s, chỉ vết nứt nhấp nháy) và 3,5 s (40,4–43,9 s) — không có nền vàng 4–8 s, không đoạn nào > 8 s (FIN-A09 đạt). RND-A04 (freezedetect −60 dB): không đoạn đứng hình nào ≥ 2 s trên cả video. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('nhìn sát mép dưới: một lỗ thủng nhỏ', 'cao 10 km mà cửa sổ thủng?', 'nhưng nó giữ bạn an toàn', 'ngoài kia: không khí loãng, không thở nổi', 'bơm khí vào khoang: như đứng trên núi', 'trong đẩy ra mạnh hơn ngoài', 'mỗi ô cỡ tờ A4: hơn 300 kg', 'lặp lại mỗi chuyến bay', '1954: máy bay Comet', 'nứt từ góc ô cửa vuông', 'chìa khoá!', '3 lớp nhựa trong', 'sao lại khoan thủng?', 'khiên dự phòng', 'không phải lỗi!', 'lần tới bay: tìm nó!', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'khoang', 'lớp trong/giữa/ngoài', 'khe', 'an toàn/hỏng trước' — đọc được nhưng nhỏ. Lỗ trên cửa sổ và vòng khoanh nhận ra được ở 400 px. Tiếng: master −14,0 LUFS, đỉnh −1,3 dBFS, LRA 2,6 LU; SFX thấp hơn giọng 16–23 dB khi trùng lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 121,0 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: câu trả lời đúng nguồn kỹ thuật (Boeing 737 qua Gizmodo, FAA qua Business Insider, 14 CFR 25.775, CS 25.841); phép tính hơn 300 kg cầm nắm được; câu nhử 'sao lại khoan thủng?' giữa bài; lời hứa ở đầu được trả ở 'không phải lỗi'. Trừ 2: phần Comet và bo tròn hơi dài so với câu hỏi chính; ý 'máy bay xuống thấp hơn' chỉ nói, không có hình.<br>- Hình ảnh 17/20: một ô cửa sổ xuyên suốt, mặt cắt ba lớp giữ nguyên vị trí qua 10 khung, chấm khí chạy qua lỗ cho thấy cơ chế, Khỉ 3 lần. Trừ 3: chuỗi 10 khung mặt cắt cùng bố cục dễ đơn điệu; nhãn lớp 48 px nhỏ trên điện thoại; phần dưới các khung sơ đồ còn trống.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng nhất (trải 1,9 nửa cung), −14,0 LUFS, 6 SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; 'a bốn', 'cô mét' cần chủ dự án nghe; phần giữa dài 31–82 s không có tiếng động.<br>- Nhịp độ 17/20: 121,0 s (mục tiêu 110 s, +10%), câu nhử đặt mỗi 15–20 s, không đoạn tĩnh ≥ 4 s. Trừ 3: dài hơn mục tiêu; đoạn S02 (bối cảnh) chiếm 37 s trước khi tới ba lớp kính.<br>- Hoàn thiện 18/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI có mặt, render một lần đạt. Trừ 2: phải sửa hai sơ đồ (chu kỳ bay, khe khí) và cảnh bạn nhỏ sau khi ghép thử.<br>Ba việc nên cải thiện nhất: (1) rút gọn phần bối cảnh để vào câu hỏi chính sớm hơn; (2) đổi góc nhìn trong chuỗi mặt cắt (phóng to lỗ, cắt cảnh sang cửa sổ thật) cho bớt đơn điệu; (3) thêm SFX nhẹ ở các câu nhử phần giữa. |
