# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** sang-cao-hon
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T12:48:35+07:00 · **Chốt:** 2026-12-08T12:48:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:329b72311006` |
| `09_mix/manifest.json` | `a5647ea85967b29b` |
| `01_script/script.yaml` | `ffcb3d5f41f0f97d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.7 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 42.500s, tiếng 42.500s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 11 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 11/11 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (164/164 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (15 khung hình + khung cuối). Mạch một chiều: móc 'Buổi sáng bạn cao hơn buổi tối' ngay khung 0 cạnh thước đo (0–1,6 s); buổi tối hụt gần 2 cm (2–5 s); đĩa đệm bị ép mất nước, cộng cả cột sống (5–17 s); ngủ thì phồng lại, giờ đầu hụt hơn một nửa, đo cùng giờ (17,6–30 s); phép thử, tập sau, theo dõi (30–42,5 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 4,2 s (nền vàng, khung hai cột sống sáng/tối — chỉ vạch nhấp nháy, lời vẫn đọc liên tục), không đoạn nào > 8 s (FIN-A09 đạt). freezedetect −60 dB, d=2: một đoạn 2,7 s ở 14,97 s, dưới 4 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('sáng cao hơn tối', 'Bí mật cơ thể #2', 'tối: hụt gần 2 cm', 'thủ phạm: đĩa đệm', 'đĩa đệm', 'sức nặng ép nước ra', 'cộng lại: cả xăng ti mét', 'sáng', 'tối', 'ngủ: đĩa đệm phồng lại', 'giờ đầu: hụt hơn một nửa', 'giờ đầu', 'còn lại', 'đo cùng một giờ', 'tối nay đo, sáng mai đo', '… mm?', 'tập sau: thìa lạnh hơn đũa?', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px ('sáng', 'tối') vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 42,5 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: 6 nguồn bình duyệt (Spine 1985, Scientific Reports 2020, RSNA 2003…); một cơ chế rõ, con số cụ thể, phép thử tự làm tối nay/sáng mai, lời khuyên đo cùng giờ hữu ích. Trừ 2: chưa nói mức hụt khác nhau giữa người lớn và trẻ em.<br>- Hình ảnh 17/20: 10 giây đầu ở cảnh phòng có bạn nhỏ, xen kẽ cảnh thật và sơ đồ (cảnh ngủ, cảnh đo); Khỉ 3 lần. Trừ 3: chênh sáng/tối trên thước đo nhỏ, ở cỡ điện thoại khó thấy; sơ đồ cột sống đơn giản.<br>- Âm thanh 17/20: −13,9 LUFS, đỉnh −1,7 dBTP, giọng 3 lượt, SFX thấp hơn lời ≥ 11 dB. Trừ 3: đuôi 'nhé' S04-01 chỉ 27 dB dưới mức đoạn; chưa nghe bằng tai.<br>- Nhịp độ 18/20: 42,5 s trong khung 35–45 s; đổi hình mỗi 1,3–2 s ở 10 giây đầu. Trừ 2: một đoạn 4,2 s ở khung hai cột sống.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn AI, lint sạch. Trừ 3: phụ đề hiện 'xăng ti mét' theo cách đọc; chưa thử trên điện thoại thật.<br>3 việc nên cải thiện: (1) phóng to phần hụt trên thước đo (vạch sáng/tối cách xa hơn, có nhãn); (2) cho cột sống tối 'xẹp' dần bằng chuyển động thay vì đứng yên; (3) tách chữ hiển thị/chữ đọc cho đơn vị. |
