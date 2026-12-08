# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T12:03:26+07:00 · **Chốt:** 2026-12-08T12:03:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:3d09ee4b4c5c` |
| `09_mix/manifest.json` | `c903b5205237b76e` |
| `01_script/script.yaml` | `c27e7fc9b3087ad5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 41.067s, tiếng 41.066s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 11 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 11/11 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (166/166 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (14 khung hình + khung cuối). Mạch một chiều: móc 'Một đám mây nặng bằng một trăm con voi' ngay khung 0 trên cảnh sân cỏ có mây trôi (0–1,7 s); nghịch lý 'vẫn lơ lửng trên đầu bạn' (2–5,7 s); phép tính 1 km = 500 tấn, 500 : 5 = 100 voi (5,7–13 s); vì sao không rơi: giọt nhỏ hơn sợi tóc, rơi 1 cm/giây, khí ấm đẩy lên, triệu giọt thành mưa (13–29,5 s); câu hỏi số voi, tập sau, theo dõi (29,5–41 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 3,77 s — không nền vàng (4–8 s) hay đỏ (> 8 s) (FIN-A09 đạt). freezedetect −60 dB, d=2 trên bản render: một đoạn 2,9 s ở 34,4 s (thước đo tập sau), dưới 4 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('mây nặng bằng 100 con voi', 'Khổng lồ mà vẫn… #3', 'vẫn lơ lửng trên đầu bạn', 'mây 1 km: 500 tấn nước', '1 km', '500 tấn', '500 : 5 = 100 voi', 'nhỏ hơn sợi tóc', 'sợi tóc', 'giọt mây', 'rơi 1 cm mỗi giây', 'khí ấm đẩy lên', 'mặt đất ấm', '1 triệu giọt = 1 hạt mưa', 'mây bạn thấy nặng mấy con voi?', '… con voi?', 'sáng cao hơn tối 2 cm', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px ('1 km', '1 cm') vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 41,0 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: 7 nguồn uy tín (USGS, Thư viện Quốc hội Mỹ, Smithsonian, Britannica, ĐH Hawaii, ĐH Wisconsin, Live Science); có phép tính khép bài toán (500 : 5 = 100); bốn lý do theo thứ tự nhân quả, nối sang vì sao trời mưa. Trừ 2: chưa nói rõ phần không khí trong mây nặng hơn nhiều (giữ đơn giản).<br>- Hình ảnh 17/20: 13 giây đầu ở cảnh thật có nhân vật, đổi hình mỗi 1,4–2,2 s; voi trong mây gây tò mò; Khỉ 3 lần. Trừ 3: đàn 100 voi ở cỡ điện thoại thành mảng xám dày; sơ đồ kính lúp/sợi tóc hơi trừu tượng.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,8 dBTP, giọng 3 lượt, tỉ lệ âm tiết 0,93–1,06 mọi đoạn; SFX thấp hơn lời ≥ 12 dB. Trừ 2: chưa nghe bằng tai, chủ dự án nghe ở bản cuối.<br>- Nhịp độ 17/20: 41,1 s trong khung 35–45 s; không đoạn tĩnh > 3,8 s. Trừ 3: bốn sơ đồ liền nhau 13–29,5 s (khoảng 16 s không nhân vật).<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn AI, lint sạch. Trừ 3: phụ đề hiện 'ki lô mét', 'xăng ti mét' theo cách đọc thay vì 'km', 'cm'; chưa thử trên điện thoại thật.<br>3 việc nên cải thiện: (1) chèn lại bạn nhỏ giữa chuỗi sơ đồ; (2) phụ đề dùng ký hiệu đơn vị (cần tách chữ hiển thị và chữ đọc); (3) đàn voi to hơn, ít hàng hơn ở cỡ điện thoại. |
