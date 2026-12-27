# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-27T22:24:54+07:00 · **Chốt:** 2026-12-27T22:25:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:a422abb7e779` |
| `09_mix/manifest.json` | `3094e1d3fcbf84e4` |
| `01_script/script.yaml` | `974fc5ee7461badc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 60.333s, tiếng 60.333s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 14 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 14/14 đoạn giọng; 250 từ phụ đề = 250 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem lần đầu: 7 đốt, bằng cổ bạn? (hươu cả thân, 7 đốt vàng) → cổ dài nhờ đâu? (người đứng cạnh hươu) → cổ bạn: 7 đốt nhỏ → 1 đốt dài như thước kẻ → không thêm đốt (hai hàng 7 hạt ngắn/dài) → gần như đều 7 (chuột, người, hươu, cá voi; lười và lợn biển có dấu hỏi) → 1 gen, nhiều việc → số 7 bị khoá → đốt cổ thứ 8? (T1 sáng) → với xa thêm 50 phân → dạng chân uống nước → sờ đốt cổ thứ 7 → tập sau → kết (bản Reels: logo và câu cuối Khỉ Khám Phá). Một câu hỏi, một phép so sánh xuyên suốt (cổ bạn ↔ cổ hươu cùng 7 đốt), một việc làm được (sờ gáy); chỉ nhìn nhãn vẫn hiểu ý chính. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: đoạn tĩnh dài nhất 3,1 s (5,8 s), dưới 4 s. Lần dựng đầu có 4,3 s (0 s) và 4,4 s (4,5 s) ở hai khung hươu vì 7 hạt nhấp nháy quá nhỏ so với khung, trước đó render đo đứng hình 4,0 s ở cảnh uống nước; đã cho mây trôi ngang ở cả 5 cảnh đồng cỏ, dựng lại 06→10. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, nhãn loạt 48 px; 7 đốt cổ vàng trên cổ hươu, số 7 dưới mỗi con thú, khoá số 7, đốt T1 vàng nhận ra được. Tiếng −14,0 LUFS, đỉnh −2,2 dBFS, LRA 2,4 LU; SFX thấp hơn giọng ≥ 15 dB; giọng tempo 1,04. Mép khung: 0/61 khung có hai cạnh đối diện phẳng. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 87/100. Nội dung 18/20: mở bằng nghịch lý so với chính cổ người xem (0 s), câu hỏi xong 7,9 s, so sánh cổ bạn ↔ cổ hươu xuyên suốt, giải thích vì sao số 7 bị khoá, ý lạ đốt T1, việc làm được cuối bài (sờ đốt C7); 8 nguồn; trừ 2 vì thiếu câu 'Tóm lại' gói ý trước phần T1 và ý gen hơi trừu tượng. Hình ảnh 17/20: hươu vẽ theo tỉ lệ thật (một khối liền, lông lưới, chân mọc liền thân) sau hai lần chủ dự án góp ý; mọi khung tràn mép; trừ 3 vì 5 cảnh lớp học liền nhau dùng chung bảng xanh và cảnh thước kẻ có đốt xương giống cuộn giấy. Âm thanh 17/20: 14 đoạn đủ âm tiết (0,89–1,00), chọn lại lượt câu kêu gọi; trừ 3 vì chưa nghe bằng tai. Nhịp độ 18/20: 60,33 s, 15 khung, đổi khung trung bình 4,0 s, tĩnh dài nhất 3,1 s; trừ 2 vì khung 'số 7 bị khoá' dài 6,3 s. Hoàn thiện 17/20: phụ đề khớp 100% từ, ngắt dòng theo cụm; trừ 3 vì mây trôi là chuyển động phụ, chưa mang nghĩa. Ba việc cải thiện: (1) chủ dự án nghe toàn bài trên điện thoại; (2) vẽ đốt sống hươu rõ hình xương hơn ở cảnh thước kẻ; (3) đa dạng bối cảnh thay cho 5 khung bảng xanh liền nhau. |
