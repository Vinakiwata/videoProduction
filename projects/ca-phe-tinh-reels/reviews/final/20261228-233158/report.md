# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-28T23:31:58+07:00 · **Chốt:** 2026-12-28T23:32:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:8e05e7fd3ec1` |
| `09_mix/manifest.json` | `32bf04706f999de1` |
| `01_script/script.yaml` | `45f93feacc718a16` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 72.967s, tiếng 72.966s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 19 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 19/19 đoạn giọng; 283 từ phụ đề = 283 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem lần đầu: 2 calo (phin nhỏ giọt) → 105 calo (cân nghiêng về chuối) → tỉnh hẳn? (bạn uống cà phê tỉnh, bạn ăn chuối ngáp) → lấy gì làm bạn tỉnh? → một lời nhắn (pin vẫn đầy) → adenosine → chìa và ổ khoá → mệt rồi! → chìa giả → lời nhắn bị chặn → chặn lời nhắn mệt → cà phê + ngủ 15 phút → dọn bớt chìa cũ → chỉ bị hoãn → 5 tiếng còn một nửa → ly cuối trước 6 tiếng → tập sau → kết (bản Reels: logo và câu cuối Khỉ Khám Phá). Mở bằng một vấn đề, đáp án sau giây 27, một phép so sánh xuyên suốt (chìa thật / chìa giả), một việc làm được. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: đoạn tĩnh dài nhất 3,7 s, dưới 4 s; khung 0 có giọt rơi, khói và camera tiến từ khung 0 (không còn 2 giây poster đứng yên như 4 video trước). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được; chữ móc '2 calo' 120 px rõ nhất; chìa vàng/nâu và ổ sáng/tối phân biệt được. Tiếng −14,0 LUFS, đỉnh −2,0 dBFS, LRA 2,1 LU; SFX thấp hơn giọng ≥ 15 dB; giọng tempo 1,04. Mép khung: 0/73 khung có hai cạnh đối diện phẳng. Chủ dự án nghe lại trên điện thoại (nhất là 'a đê nô xin', 'ca phê in'). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 87/100. Nội dung 18/20: mở bằng nghịch lý dính tới người xem (2 calo mà tỉnh, chuối 105 calo mà không), câu hỏi chốt 10,5 s, đáp án giữ kín tới 27 s, vòng hỏi nối tiếp (lời nhắn → chìa → chìa giả → lạ hơn nữa → cái giá), 'Tóm lại' trả trọn vấn đề, 7 nguồn; trừ 2 vì phần adenosine 12,6–27 s dài 14 s trước khi tới đáp án, người xem nóng vội có thể bỏ. Hình ảnh 17/20: phin cà phê kiểu Việt Nam, chìa vàng/nâu dễ hiểu, khung 0 chuyển động; trừ 3 vì 9 khung bên trong não cùng một nền xanh đêm, nhìn giống nhau. Âm thanh 17/20: 19 đoạn đủ âm tiết (0,86–1,07), chọn lại 3 đoạn; trừ 3 vì chưa nghe bằng tai cách đọc 'a đê nô xin', 'ca phê in'. Nhịp độ 17/20: 72,97 s, 20 khung, đổi khung trung bình 3,7 s, 10 giây đầu đổi hình 4 lần, tĩnh dài nhất 3,7 s; trừ 3 vì dài hơn mục tiêu 22%. Hoàn thiện 18/20: phụ đề khớp 100% từ, ngắt dòng theo cụm, kín mép 0%; trừ 2 vì phần đầu người nhìn nghiêng ở khung 'một lời nhắn' còn đơn giản. Ba việc cải thiện: (1) chủ dự án nghe 'a đê nô xin', 'ca phê in' trên điện thoại; (2) đa dạng nền các khung bên trong não; (3) so tỉ lệ ở lại xem của tập này với 4 tập trước để kiểm cách mở mới. |
