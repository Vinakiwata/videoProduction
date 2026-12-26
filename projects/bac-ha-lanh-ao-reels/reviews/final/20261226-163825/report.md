# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-26T16:38:25+07:00 · **Chốt:** 2026-12-26T16:38:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:56a2ea9d20d2` |
| `09_mix/manifest.json` | `3bcb946e8be1e034` |
| `01_script/script.yaml` | `d5dc04858000a174` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 67.267s, tiếng 67.266s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 15/15 đoạn giọng; 272 từ phụ đề = 272 từ kịch bản (bản Reels). |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem: kẹo và nhiệt kế ấm → người ngậm kẹo, gió lạnh → chuông báo lạnh và huy chương → cổng xanh mở khi gió lạnh → menthol bám cổng → tín hiệu lên não quàng khăn → cổng nóng (ớt) và cổng lạnh (bạc hà) → huy chương → vườn bạc hà có sâu → túi dầu trên lá → sâu lùi, kiến bỏ đi → thang mát/buốt → cốc nước bùng tuyết → người chạy thấy mát → nhiệt kế thân nhiệt dâng → kẹo bị gạch dưới nắng → uống nước dưới bóng râm → quả hồng và chén trà → kết. Một mạch nhân quả theo bốn tầng của loạt. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: đoạn tĩnh dài nhất 3,7 s (dưới 4 s). Lần dựng đầu có 4,3 s ở cảnh thang và 4,0 s ở cảnh hồng–trà nên đã thêm kẹo xoay, mây trôi, quả hồng nhún, hơi trà mạnh hơn; dựng lại 06→10. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, nhãn loạt 48 px; nhiệt kế, cổng đóng/mở, phân tử, túi dầu nhận ra ở cỡ điện thoại. Tiếng -14,0 LUFS, đỉnh -2,0 dBFS, LRA 1,8 LU; SFX thấp hơn giọng ≥ 17 dB; giọng tempo 1,04. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 88/100. Nội dung 18/20: nghịch lý 1,4 s, lời hứa 'chuông báo lạnh… giải Nô-ben' trước giây 10, đủ bốn tầng của loạt (cơ chế, tiến hoá, con người, mẹo), nối lại tập ớt; 10 nguồn; trừ 2 vì 'Lạ hơn nữa' ở giây 42 hơi muộn. Hình ảnh 18/20: 20 khung tràn mép (0% khung hai cạnh phẳng), người vẽ đúng tỉ lệ sau khi soi cỡ thật, cổng và phân tử rõ; trừ 2 vì nền lưỡi lặp qua 4 khung và não quàng khăn còn đơn giản. Âm thanh 17/20: 15 đoạn đủ âm tiết (0,89–1,08) sau khi chọn lại 3 đoạn; trừ 3 vì chưa nghe bằng tai cách đọc 'men tôn', 'nô ben'. Nhịp độ 17/20: 67,3 s (bản Reels), 20 khung, đổi khung trung bình 3,4 s, tĩnh dài nhất 3,7 s; trừ 3 vì dài hơn mục tiêu 60 s 12%. Hoàn thiện 18/20: phụ đề khớp 100% từ; trừ 2 vì vài chỗ ngắt dòng giữa cụm. Ba việc cải thiện: (1) chủ dự án nghe 'menthol', 'Nô-ben'; (2) đưa 'Lạ hơn nữa' sớm hơn (khoảng giây 30–35) bằng cách gọn phần tiến hoá; (3) giữ độ dài sát 60 s. |
