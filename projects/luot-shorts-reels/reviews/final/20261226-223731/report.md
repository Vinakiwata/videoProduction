# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-26T22:37:31+07:00 · **Chốt:** 2026-12-26T22:37:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:1807a9d6fb09` |
| `09_mix/manifest.json` | `d4409e702894dea4` |
| `01_script/script.yaml` | `6d9b377fbda6c02b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 60.800s, tiếng 60.800s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 15/15 đoạn giọng; 250 từ phụ đề = 250 từ kịch bản (bản Reels). |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem: điện thoại là máy đánh bạc → chán hay cực hay → hộp chim → mổ nút có hạt → bộ đếm 10, chim nghỉ → bộ đếm nhảy, chim mổ mãi → hết hạt vẫn mổ → máy đánh bạc → não im với bát cơm → não bùng sáng với hộp quà → cột video trôi → bảng tin chọn riêng → hai phim não → sách có trang cuối, bảng tin không đáy → về lại điện thoại → AI đoán chữ → kết. Một mạch, mỗi khung một ý. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: đoạn tĩnh dài nhất 3,7 s (dưới 4 s). Lần dựng đầu có đoạn 6,6–11,3 s ở cảnh hộp chim (chim chỉ gật 6 px) nên đã thêm chim gật mạnh hơn, quầng đèn, tờ ghi chép nhích; dựng lại 06→10. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, nhãn loạt 48 px; số trên bộ đếm (10, 3, ?) đọc được; hình thu nhỏ (mèo, bóng, bát, sao, mặt buồn) nhận ra. Tiếng -14,0 LUFS, đỉnh -1,9 dBFS, LRA 3,2 LU; SFX thấp hơn giọng ≥ 14 dB; giọng tempo 1,04. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 88/100. Nội dung 18/20: câu móc khẳng định nghe như sai có 'bạn' (1,75 s), lời hứa 'hộp nuôi chim bồ câu' trước 10 s, thí nghiệm cụ thể, móc lại 'Lạ hơn nữa' bằng nghiên cứu chụp não 2021; 7 nguồn; trừ 2 vì phần dopamine còn hơi khái quát. Hình ảnh 18/20: mọi khung tràn mép (0% khung hai cạnh phẳng), khung đầu nói được ý khi tắt tiếng, chim và bộ đếm rõ; trừ 2 vì phòng ngủ dùng lại cho 6 khung (bàn tay vẽ lại lần ba tối 26/12/2026 theo số đo thật: cổ tay hẹp hơn bàn tay, gò ngón cái liền gót tay, ngón cái hai đốt có móng gập quanh khớp gốc, bốn ngón chỉ lộ gờ ở mép phải; chim một khối liền không lìa cổ). Âm thanh 17/20: 15 đoạn đủ âm tiết (0,89–1,08), S01-01 và S02-02 chọn lại lượt; trừ 3 vì chưa nghe bằng tai cách đọc 'đô pa min', 'ây ai'. Nhịp độ 18/20: 60,8 s, 18 khung, đổi khung trung bình 3,4 s, tĩnh dài nhất 3,7 s; trừ 2 vì hai khung não liền nhau cùng bố cục. Hoàn thiện 17/20: phụ đề khớp 100% từ; trừ 3 vì vài chỗ ngắt dòng giữa cụm và chim trong ô kính ở S01-03 hơi nhỏ. Ba việc cải thiện: (1) chủ dự án nghe 'dopamine' và 'AI'; (2) đa dạng không gian thay cho phòng ngủ lặp lại; (3) đổi góc nhìn điện thoại thay cho cùng một tư thế cầm máy. |
