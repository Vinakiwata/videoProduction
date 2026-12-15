# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-16T00:04:17+07:00 · **Chốt:** 2026-12-16T00:04:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:64738bc4c1e0` |
| `09_mix/manifest.json` | `5b1818db319b85f2` |
| `01_script/script.yaml` | `6bdd5ed53157182b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 60.267s, tiếng 60.266s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 15/15 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (231/231 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (16 khung hình + khung cuối). Mạch nhân quả một chiều: nghịch lý khóc vì hành, hành bắn sương, câu hỏi 'sương gì?' ~4 s → họ hàng của tỏi, chất thứ ba, khí cay, túi bị nén phụt sương (6–21 s) → lựu đạn khí cay đuổi kẻ đào bới (21–29 s) → mắt canh gác, tự vệ rửa trôi, hành không cay mắt (29–43 s) → mẹo dao sắc cắt chậm, hành lạnh; câu kết vòng về câu móc (43–52 s) → ngắt 1 s → nối tập sau dứa → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,2 s (58,0–60,2 s, đuôi màn kết), không đoạn nào ≥ 4 s. Bản render đầu có 5,4 s đứng hình ở sơ đồ con mắt → đã tăng chuyển động ở 06, dựng lại 07–10 và duyệt lại từng cổng. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('khóc vì hành!', 'sương gì?', 'thêm chất thứ ba', 'khí cay mắt!', 'nhanh hơn dao!', 'đuổi kẻ đào bới', 'lựu đạn!', 'mắt canh gác', 'mắt tự vệ', 'hành không cay mắt!', 'dao sắc, cắt chậm', 'để hành lạnh', 'không phải vì buồn', 'tấn công vào thịt', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Vị giác kỳ lạ #3' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 90/100.<br>- Nội dung 19/20: chuỗi 4 tầng nối nhân quả, nối tập #2 (họ hàng của tỏi, mìn hai ngăn) và dẫn sang tập #4; nguồn Nature 2002, Cornell/PNAS 2025, Scientific American, McGill. Trừ 1: 'giải thưởng vui nhộn' chưa nói tên Ig Nobel.<br>- Hình ảnh 17/20: khung 0 tương phản mạnh, hành tím đỏ rõ. Trừ 3: dao nén lớp hành chưa thấy lưỡi dao cắm vào; quả dứa còn đơn giản.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,6 dBFS; câu ngắn, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s, 4,37 âm tiết/giây tính cả nghỉ; SFX thấp hơn giọng ≥ 12 dB. Trừ 2: độ lệch cao độ 3,3 nửa cung (rộng hơn tập trước); chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 19/20: câu hỏi chính ~4 s (đã sửa theo bài học tập #2), đổi hình 3–6 s, không đoạn tĩnh ≥ 2,2 s, ngắt 1 s trước câu nối. Trừ 1: S02-03 dài 6,8 s một khung.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 3: dứa ở câu nối chưa gợi được 'tấn công vào thịt'.<br>3 việc cải thiện: (1) vẽ dao cắm vào lớp hành rõ hơn; (2) tách khung dài hơn 6 s; (3) teaser có hình gợi đúng câu nối. |
