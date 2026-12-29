# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-29T16:00:52+07:00 · **Chốt:** 2026-12-29T16:01:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:2316bbf6422d` |
| `09_mix/manifest.json` | `97ef01b6ca178b23` |
| `01_script/script.yaml` | `a2dc6bb9964b6b0c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 74.000s, tiếng 74.000s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 19 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.0 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 19/19 đoạn giọng; 301 từ phụ đề = 301 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem lần đầu: 0 tiếng meo (hai mèo lớn im lặng) → im lặng (mèo hoang) → meo! meo! meo! (mèo nhà kêu với người) → học kêu meo từ đâu? → mèo con kêu suốt → gọi mẹ → mùi, dáng, chạm mũi → bạn là mèo mẹ → kêu là được đáp → gọi mẹ, giữ lại gọi bạn → tiếng khóc trong tiếng gừ → 50 người nghe thử → bỏ tiếng khóc: bớt gấp → mỗi nhà một kiểu meo → chớp mắt thật chậm → mèo chớp lại → tập sau → kết. Mở bằng một vấn đề, câu hỏi chốt 7,7–11,6 s, đáp án 'bạn giống như mèo mẹ' sau giây 26, 'Tóm lại' trả trọn vấn đề, một việc làm được (chớp mắt chậm). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: đoạn tĩnh dài nhất 3,0 s (59,1–62,1 s, mặt người nheo mắt chớp chậm), dưới 4 s; khung 0 có đuôi vẫy, đầu nghiêng và camera tiến từ khung 0. Lần dựng đầu khung voi tĩnh 4,5 s, đã thêm tai quạt và voi nhỏ đung đưa. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được; chữ móc '0 tiếng meo' 100 px rõ nhất; mèo cam/xám/trắng phân biệt được; 'meo!' trong bóng thoại đọc được. Tiếng −14,0 LUFS, đỉnh −2,2 dBFS, LRA 2,5 LU; SFX thấp hơn giọng ≥ 14 dB; giọng tempo 1,04. Mép khung: 0/74 khung có hai cạnh đối diện phẳng. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 87/100. Nội dung 18/20: mở bằng nghịch lý dính tới người xem (mèo lớn không kêu meo với nhau mà kêu với bạn cả ngày), câu hỏi chốt 7,7 s, đáp án giữ kín tới 26 s, vòng hỏi nối tiếp (mèo con → bạn là mèo mẹ → kêu là được đáp → lạ hơn nữa tiếng khóc trong tiếng gừ → mỗi nhà một kiểu), 'Tóm lại' trả trọn vấn đề, 7 nguồn; trừ 2 vì phần 'mỗi nhà một kiểu meo' 53,8–58,8 s hơi rời so với mạch chính. Hình ảnh 18/20: mèo vẽ chung một hàm, ổ mèo con, bóng mèo mẹ mờ sau chân người, gai tiếng khóc trong sóng gừ dễ hiểu; trừ 2 vì khung chớp mắt S05-02 mặt người phẳng và khung 50 người khá tĩnh về màu. Âm thanh 17/20: 19 đoạn đủ âm tiết (0,89–1,07), chọn riêng lượt CTA; trừ 3 vì chưa nghe bằng tai ngữ điệu các từ tượng thanh 'meo', 'gừ gừ'. Nhịp độ 17/20: 74,0 s (bản Reels, câu kết 'Theo dõi Khỉ Khám Phá'), 20 khung, đổi khung trung bình 3,7 s, tĩnh dài nhất 3,0 s; trừ 3 vì dài hơn mục tiêu (giữ theo luật độ dài do nội dung quyết định). Hoàn thiện 17/20: phụ đề khớp 100%, mép kín 0%, màn kết đủ; trừ 3 vì nhãn 'Tập sau: voi nghe bằng gì?' xuống dòng lẻ chữ 'gì?'. 3 việc nên cải thiện: (1) nhãn tập sau ngắn hơn để không lẻ chữ; (2) chủ dự án nghe 'meo', 'gừ gừ'; (3) so giữ chân sau 7 ngày với 2 tập trước luật mới. |
