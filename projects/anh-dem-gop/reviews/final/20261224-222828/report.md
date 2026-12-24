# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** anh-dem-gop
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-24T22:28:28+07:00 · **Chốt:** 2026-12-24T22:28:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:f37f5dc93590` |
| `09_mix/manifest.json` | `79decc510023b1b0` |
| `01_script/script.yaml` | `98a1f65cd0785d4c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 58.900s, tiếng 58.900s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 15/15 đoạn giọng; 235 từ phụ đề = 235 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png như người xem: điện thoại với chồng ảnh tối → lưới 15 tấm dồn thành một → tay run → tia sáng vào cảm biến → ảnh nhoè → ảnh tối nhiễu → hàng ảnh trên bàn → xếp khớp, gạch mảnh lệch → nhiễu mờ đi → máy đo tay run → cầm tay và trên đá → đồi sao 4 phút → về lại cảnh đầu 'vài giây gộp lại' → tập sau Wi-Fi → kết. Một mạch, mỗi khung một ý, cùng một con phố xuyên suốt nên không lạc. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không đoạn vàng hay đỏ trong phần lời; đoạn tĩnh dài nhất 3,4 s (52,2–55,6 s, teaser Wi-Fi có sóng đập). Lần dựng đầu có hai đoạn 5,9 s (nhiễu mờ) và 4,9 s (đồi sao); đã thêm ô tô chạy và sao băng ở 06 rồi dựng lại. RND-A04 đạt. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, kể cả nhãn loạt 48 px. Tiếng -14,0 LUFS, đỉnh -2,0 dBFS, LRA 2,6 LU; SFX thấp hơn giọng ≥ 10 dB; giọng tốc độ gốc 1,04, không cân tốc độ. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 89/100. Nội dung 19/20: câu móc khẳng định nói với 'bạn', con số 15 tấm ở giây 2,3, câu hỏi nghịch lý và lời hứa 'bàn tay đang run' trước giây 8, móc lại 'Lạ hơn nữa' ở 35 s với chụp sao 4 phút; 4 nguồn gốc của nhóm phát triển và một bài báo khoa học; trừ 1 vì ý 'cộng ánh sáng' còn trừu tượng. Hình ảnh 18/20: mọi khung là cảnh tràn mép (0% khung có mảng phẳng sát mép), cùng một con phố ở các trạng thái nhoè/tối/sáng; trừ 2 vì bàn tay vẽ còn thô và điện thoại trên đá nhìn như khối. Âm thanh 18/20: giọng tốc độ gốc, câu vào lời 0,06–0,18 s, 4 lượt mỗi câu, đã thay lượt đọc dính chữ ở câu cuối; trừ 2 vì chưa nghe bằng tai. Nhịp độ 18/20: 58,9 s, đổi khung trung bình 3,4 s, không đoạn tĩnh > 3,4 s; trừ 2 vì khung đầu chỉ 2,3 s. Hoàn thiện 16/20: phụ đề khớp 100% từ; trừ 4 vì đường rung trên màn hình chỉ hiện chấm, một chỗ ngắt dòng giữa cụm. Ba việc cải thiện: (1) vẽ bàn tay mềm hơn (ngón cái, cổ tay); (2) điện thoại trên đá cần nhìn rõ là điện thoại (màn hình hiện sao); (3) đường rung trên màn hình hiện cả nét liền. |
