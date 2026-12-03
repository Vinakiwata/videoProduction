# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-01T08:04:36+07:00 · **Chốt:** 2026-12-01T08:04:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:4d6d88c09c8f` |
| `09_mix/manifest.json` | `e85abac419eccdcc` |
| `01_script/script.yaml` | `ec4526961112f2f1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.7 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 112.433s, tiếng 112.433s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (425/425 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (25 khung hình + khung cuối). Mạch đi một chiều:<br>- móc: hơn 1.000 ngày đầu đời không nhớ gì — 'Sai rồi', ký ức có thể vẫn còn (0–13,7 s);<br>- em bé vẫn nhớ: thí nghiệm đồ chơi treo nôi, 1 tuần sau vẫn nhớ → chụp não 26 em bé (Science 2025), hồi hải mã sáng = nhớ lâu, từ 1 tuổi (13,7–34,7 s);<br>- phai khi nào: ghi lời kể lúc 3 tuổi (Memory 2014) → 5–7 tuổi hơn 60%, 8–9 tuổi dưới 40% → phai mạnh quanh 7 tuổi (34,7–49,7 s);<br>- vì sao: não lớn quá nhanh, tế bào mới làm ký ức mờ ở chuột → như vừa viết vừa xếp thư viện → chưa có lời, không dùng từ mới để kể → sách không tên → chiếu sáng, ký ức quay lại ở chuột (49,7–83,1 s);<br>- ký ức đầu đời có thật không: 6.641 người, gần 40% → ký ức ghép từ ảnh, lời kể → mẹo 'rồi sao nữa?' (83,1–100,1 s);<br>- câu chốt → bình luận → màn kết (100,1–112,4 s).<br>Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 4,6 s (27,7–32,3 s, não có hồi hải mã + ảnh lạ — chỉ có lớp sáng nhấp nháy nhẹ và dòng 'từ 1 tuổi' hiện ở 31,1 s), kế đến 4,3 s (45,4–49,7 s trục thời gian 7 tuổi), 4,1 s (85,8–89,9 s đám đông), 3,9 s (35,0–38,9 s phòng khách). Ba đoạn trong dải cảnh báo 4–8 s, không đoạn nào quá 8 s; FIN-A09 và RND-A04 đạt (S05-03 đã sửa sau lần render đầu). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('hơn 1.000 ngày đầu đời', 'không nhớ gì trước 3 tuổi', 'ký ức vẫn còn?', 'thí nghiệm đồ chơi treo nôi', '1 tuần sau: vẫn nhớ', 'Science, 2025: 26 em bé đang thức', 'hồi hải mã sáng = nhớ lâu', 'Memory, 2014: ghi lời kể lúc 3 tuổi', '5–7 tuổi: hơn 60%', '8–9 tuổi: dưới 40%', 'phai mạnh quanh 7 tuổi', '1. não lớn quá nhanh', 'tế bào mới: ký ức mờ đi', 'vừa viết, vừa xếp lại', '2. chưa có lời', 'sách không tên: không tìm ra', 'chiếu sáng: ký ức quay lại', '6.641 người', 'gần 40%: “nhớ” từ 2 tuổi trở xuống', 'ký ức ghép từ ảnh, lời kể', 'hỏi: “rồi sao nữa?”', 'không quên vì lười, vì não lớn quá nhanh', 'ký ức sớm nhất: mấy tuổi?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px '0–2 tuổi', '3 tuổi', 'hồi hải mã', 'Rồi sao nữa?' — vẫn đọc được; người trong cảnh (vẽ lại 1/12/2026) đọc rõ ở 400 px: mắt có đốm sáng, má hồng, tóc có kiểu, bàn tay vẫy có viền, em bé trong máy chụp mở mắt. Tiếng: master −14,0 LUFS, đỉnh thực −1,7 dBTP, LRA 2,5 LU; SFX thấp hơn giọng 16–34 dB khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 112,4 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100 (chấm lại sau khi vẽ lại người theo yêu cầu chủ dự án, 1/12/2026).<br>- Nội dung 19/20: đúng lời dặn 'kỹ, dẫn chứng khoa học, thu hút' — 5 nghiên cứu gốc có tên tạp chí và năm trên màn hình (Science 2025, Memory 2014, Science 2014, Psychological Science 2002 và 2018, Science Advances 2023), 16 nguồn; mạch có lời hứa và gỡ hiểu lầm ('Sai rồi'), hai lý do kèm phép so sánh (thư viện, sách không tên), điều bất ngờ (ký ức quay lại ở chuột; 40% ký ức đầu đời có thể là ghép), mẹo cho phụ huynh. Trừ 1: kết quả trên chuột chưa nói rõ là chưa kiểm chứng được trên người.<br>- Hình ảnh 17/20: 6 cảnh (phòng em bé có dây nối chân với đồ chơi, phòng chụp não, phòng khách, góc chơi, thư viện, ảnh bìa); người vẽ lại dễ thương, biểu cảm (mắt to có đốm sáng, má hồng, tóc có kiểu, dáng ngồi có vai, tay, chân, giày), mặt đọc rõ ở cỡ điện thoại; sơ đồ rõ, Khỉ 3 lần. Trừ 3: 12 khung nền xanh trơn vẫn trống nửa dưới (não, biểu đồ, chuột, đám đông); người vẫn chiếm phần nhỏ khung, chưa có cận cảnh khuôn mặt.<br>- Âm thanh 17/20: giọng thật Xuân Vĩnh, −14 LUFS, SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo (đỉnh âm tiết 0,77–1,09), chưa nghe tai; chủ dự án nghe lại ở bản cuối.<br>- Nhịp độ 17/20: 112,4 s, cứ 2–4 s có thay đổi. Trừ 3: ba đoạn 4,1–4,6 s ít chuyển động (não hồi hải mã, trục thời gian, đám đông).<br>- Hoàn thiện 18/20: phụ đề khớp 100% (sửa 6 cụm ngắt bằng luật mới có test), nhãn AI, màn kết, −14 LUFS, 1080×1920. Trừ 2: dòng 'gần 40%' hiện sớm hơn lời khoảng 1,5 s.<br>Ba việc nên cải thiện: (1) thay nền xanh trơn bằng cảnh (phòng thí nghiệm, lớp học) cho các khung sơ đồ; (2) thêm cận cảnh khuôn mặt em bé ở khung chính (nay người đã đẹp nhưng còn nhỏ trong khung); (3) thêm chuyển động có nghĩa cho khung não/trục thời gian (tia sáng chạy, bong bóng vỡ dần). |
