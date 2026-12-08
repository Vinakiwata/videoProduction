# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T11:56:48+07:00 · **Chốt:** 2026-12-08T11:56:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:2dd74de8277c` |
| `09_mix/manifest.json` | `fde61bdc4a048f73` |
| `01_script/script.yaml` | `23a0e93ad3698934` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 39.967s, tiếng 39.966s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 11 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 11/11 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (157/157 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (15 khung hình + khung cuối). Mạch một chiều: móc 'Ngón tay nhăn khi tắm không phải vì ngấm nước' ngay khung 0 trên cảnh bồn tắm (0–1,9 s); bằng chứng đứt thần kinh vẫn phẳng (2,3–6 s); bác bỏ da phồng (6–9,5 s); thần kinh co mạch máu, thịt xẹp, da nhăn (10–17 s); phép thử của bác sĩ, thí nghiệm nhặt bi, nghiên cứu còn tranh luận (18–29 s); câu hỏi số phút, tập sau, theo dõi (29–40 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 3,2 s — không nền vàng (4–8 s) hay đỏ (> 8 s) (FIN-A09 đạt). freezedetect −60 dB, d=2 trên bản render: 0 đoạn đứng hình (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('ngón tay nhăn: không phải vì ngấm nước', 'Bí mật cơ thể #1', 'đứt thần kinh: vẫn phẳng', 'bình thường', 'đứt thần kinh', 'da ngấm nước phồng lên?', 'thần kinh ra lệnh: mạch máu co lại', 'mạch máu', 'dây thần kinh', 'thịt xẹp, da nhăn', 'phép thử của bác sĩ', 'nhặt đồ ướt nhanh hơn?', 'như gai lốp xe', 'còn đang tranh luận', '2013', '2014', 'ngâm mấy phút thì nhăn?', '… phút?', 'mây nặng 100 voi', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px ('da nhăn', 'như gai lốp xe') vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 39,9 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 18/20: 6 nguồn (PubMed 1977, Nature News 2013, PLoS ONE 2014, Microvasc Res 2003, Clin Auton Res 2004, PopSci); sửa một hiểu lầm ai cũng có bằng bằng chứng (đứt thần kinh); giữ chừng mực ở giả thuyết bám đồ ướt. Trừ 2: chưa có phép thử người xem tự làm ngay ngoài lời hỏi số phút.<br>- Hình ảnh 17/20: cảnh thật có nhân vật suốt 11,6 s đầu, bàn tay vẽ lại tự nhiên theo 5 vòng góp ý của chủ dự án; Khỉ 3 lần. Trừ 3: hai sơ đồ mặt cắt (11,6–17,9 s) vẫn mang tính sơ đồ; icon 'da phồng' đơn giản.<br>- Âm thanh 18/20: −14,0 LUFS, đỉnh −1,2 dBTP, giọng 3 lượt chọn tốt nhất, SFX thấp hơn lời ≥ 15 dB. Trừ 2: người duyệt chưa nghe bằng tai (kiểm bằng số đo), chủ dự án nghe ở bản cuối.<br>- Nhịp độ 18/20: 40,0 s trong khung 35–45 s; 10 giây đầu đổi hình mỗi 0,9–1,9 s; không đoạn tĩnh > 3,2 s. Trừ 2: đoạn cơ chế hai câu liền nhau trên cùng một sơ đồ mặt cắt.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn AI, lint mọi cổng sạch. Trừ 3: phụ đề tiếng Anh làm ở bước đóng gói; chưa thử trên điện thoại thật.<br>3 việc nên cải thiện: (1) cho người xem một phép thử tự làm trong video; (2) sơ đồ mặt cắt thêm hình đời thường (bàn tay thật) cạnh bên; (3) chủ dự án nghe kiểm ngữ điệu câu S02-02. |
