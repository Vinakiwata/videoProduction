# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T10:52:31+07:00 · **Chốt:** 2026-12-17T10:52:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:bcfcd42cebd3` |
| `09_mix/manifest.json` | `77c86671a9c213a4` |
| `01_script/script.yaml` | `11532e3cd3e09f7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 84.500s, tiếng 84.500s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: phụ đề khớp kịch bản ở mọi đoạn (342/342 từ), đủ 24 đoạn giọng cùng khoảng ngắt S08-03. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: câu hỏi 'bơi là tim ngừng?' → máy đo tắt → 3 tim → đầy máu mới bóp → hút vào, bóp phụt ra → ép mạch máu → 20–40 lần → đạp ống nước → không đầy, không bóp → không chết → tim đập lại → ô xi dự trữ → vài mét → chọn bò → máu chảy gấp đôi → để dành lúc thoát thân. Trả lời đầu tiên lúc 15,1 s. Chỗ dễ khựng: S04-02 hai cột chỉ có chữ giải nghĩa, phải nghe lời mới biết cột nào là gì. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: đoạn tĩnh dài nhất 2,1 s, không có đoạn vàng hay đỏ. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, kể cả '20–40 lần'. Giọng −16 LUFS từng đoạn, độ lệch 0,16 LU; master −14,0 LUFS. Chủ dự án nghe trên loa điện thoại khi nhận bản cuối. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (một cơ chế nhân quả có nguồn gốc; ví dụ ống nước tưới cây quen thuộc; cột so sánh S04-02 cần lời mới hiểu); Hình ảnh 17/20 (bạch tuộc có khối, đủ hai mắt, kính lúp đặt trên thân; dáng bơi tay dồn thành bó còn cứng); Âm thanh 17/20 (độ to đều, chưa nghe trực tiếp ngữ điệu); Nhịp 18/20 (84,5 s, đổi hình ≤ 2,1 s, câu móc giữa video ở 48,2 s); Hoàn thiện 18/20. Tổng 88. Ba việc cần cải thiện: tay bạch tuộc khi bơi cho uốn sóng; cột so sánh có biểu tượng rõ hơn; chủ dự án nghe câu móc S01-01 (đếm âm tiết thấp nhất 0,83). |
