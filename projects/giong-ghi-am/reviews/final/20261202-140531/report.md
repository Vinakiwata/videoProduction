# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** giong-ghi-am
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-02T14:05:31+07:00 · **Chốt:** 2026-12-02T14:05:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:7ce6185f6dfa` |
| `09_mix/manifest.json` | `5781d9a2a0cfeeaa` |
| `01_script/script.yaml` | `f61c2bc685db1ae5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 112.567s, tiếng 112.566s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (446/446 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (27 khung hình + khung cuối). Mạch đi một chiều: móc — nghe lại ghi âm giật mình, cao hơn mỏng hơn, người dẫn phát thanh cũng sốc, điện thoại không ghi sai (0–20 s); hai con đường — không khí, xương sọ, xương cộng thêm âm trầm, micro mất phần trầm, vặn nhỏ nút bass, người khác nghe như micro (20–53 s); thử ngay — bịt tai, thùng phuy, to lên 20 dB, cơ nhỏ nhất cơ thể, nhỏ đi 20 dB (53–76 s); tâm lý — vì bất ngờ, 80 người chấm giọng có cả giọng của họ, tự chấm hay hơn, 1966 lộ sự hồi hộp, chỉ chưa quen (76–101 s); kết — giọng bạn bè vẫn nghe, câu hỏi bình luận, màn kết (101–112,6 s). Bạn nhỏ trong phòng ngủ mở đầu sốc, giữa bài bịt tai, cuối mỉm cười: vòng cảm xúc khép lại. Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,1 s (46,3–49,4 s, núm vặn bass — núm quay chậm, sóng loa nhấp nháy), kế đến 2,5 s (đuôi màn kết) và 2,2 s; không đoạn nào ≥ 4 s. Render đầu có khung mặt cắt đầu đứng 4,3–5,7 s (gợn sóng chỉ rộng 1 px do data-flow="1") → đã sửa ở 06, làm đường xương rõ hơn, đo lại bằng chính hàm QC trên bản render thử từng đoạn, render và mix lại. FIN-A09 và RND-A04 đạt. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('đây là giọng mình sao?', 'cao hơn, mỏng hơn', 'cả người dẫn / phát thanh cũng sốc', 'điện thoại không ghi sai', 'hai con đường', '1. qua không khí', '2. qua xương sọ', 'xương cộng thêm âm trầm', 'micro: mất phần trầm', 'như vặn nhỏ nút bass', 'người khác nghe như micro', 'thử: bịt tai rồi nói', 'ồm như trong thùng phuy', 'to lên tới 20 dB', 'cơ nhỏ nhất cơ thể', 'giọng mình nhỏ đi khoảng 20 dB', 'vì bất ngờ', '80 người chấm giọng', 'có cả giọng của họ', 'tự chấm hay hơn', 'từ năm 1966', 'lộ cả sự hồi hộp', 'chỉ chưa quen', 'giọng bạn bè vẫn nghe', 'bạn đã giật mình chưa?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'trầm', 'cao', 'BASS', 'người khác', 'tự chấm' — đọc được. Bạn nhỏ rõ mặt ở 400 px; Khỉ ở khung tai giữa nhỏ. Tiếng: master −14,0 LUFS, đỉnh thực −1,5 dBFS, LRA 3,2 LU; SFX thấp hơn giọng 8–34 dB khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 112,5 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 19/20: trả lời đủ câu hỏi tiêu đề ở ba lớp — vật lý (hai con đường, xương thêm âm trầm, micro thì không), tự kiểm chứng (bịt tai), sinh lý (cơ nhỏ nhất) và tâm lý (bất ngờ, nghiên cứu 2013 và 1966); gỡ hiểu lầm 'điện thoại ghi sai'; 13 nguồn có bài bình duyệt; bỏ chuyện Beethoven vì chỉ là lời đồn. Trừ 1: nguồn 1966 dẫn qua bản tóm tắt, chưa đọc bài gốc.<br>- Hình ảnh 17/20: 7 cảnh có bạn nhỏ dễ thương (thêm tư thế cầm điện thoại, bịt tai), mặt cắt đầu với hai đường gợn sóng, lớp phủ khớp toạ độ, Khỉ 3 lần. Trừ 3: các khung sơ đồ nền xanh còn trống phần dưới; Khỉ ở khung tai giữa nhỏ; tai giữa và mặt cắt đầu giản lược nhiều.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng đều (độ lệch cao độ 1,63 nửa cung), −14,0 LUFS, 10 SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; S02-07 đếm âm tiết cao (1,14) cần chủ dự án nghe lại.<br>- Nhịp độ 17/20: 112,6 s sát mục tiêu 110 s, không đoạn nào ít chuyển động ≥ 4 s. Trừ 3: 13,3 s lặng chèn (24 đoạn × nhịp thở) làm phần giữa hơi chậm; chuỗi 7 khung sơ đồ liền nhau ở phần hai con đường (S01-04 đến S02-06).<br>- Hoàn thiện 17/20: phụ đề khớp 100% (4 cụm ngắt mới có test), chữ xuống dòng cố định, nhãn AI, màn kết, 1080×1920. Trừ 3: phải render 3 lần mới đạt hoạt động hình; gợn sóng ở các cảnh nhỏ trên điện thoại; thanh dB lúc nhấp nháy có khoảnh khắc mất phần cam.<br>Ba việc nên cải thiện: (1) xen một cảnh có người vào giữa chuỗi sơ đồ phần hai con đường, lấp phần dưới khung sơ đồ; (2) giảm nhịp thở xuống 0,4 s khi video nhiều đoạn ngắn; (3) chủ dự án nghe kiểm S02-07. |
