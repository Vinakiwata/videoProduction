# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-16T08:52:46+07:00 · **Chốt:** 2026-12-16T08:52:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:1e85ab3d550a` |
| `09_mix/manifest.json` | `b1a742f8a367cdd9` |
| `01_script/script.yaml` | `2c9d14b7d10403d9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 57.900s, tiếng 57.900s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 14 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.3 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 14/14 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (224/224 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (15 khung hình + khung cuối). Mạch một chiều: hai sự thật lạ và câu hỏi 'ngủ lúc nào?' ~7 s → loại hai giả thuyết sai (9–18 s) → manh mối một mắt mở (18 s) → cơ chế nửa não ngủ, mắt canh, đổi ca (23–34 s) → lời giải ví dụ lái xe thay nhau, nửa thức lo thở, mẹ kéo con (34–48 s) → câu kết vòng về câu móc → ngắt 1 s → nối tập sau hồng hạc → theo dõi. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,3 s (52,3–54,6 s hồng hạc; 55,6–57,8 s đuôi màn kết), không đoạn nào ≥ 4 s; freezedetect 3 s không có. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('ngủ say là chết!', 'ngủ lúc nào?', 'cần ngủ 8 tiếng', 'lên bờ? không!', 'một mắt mở!', 'nửa não ngủ', 'mắt canh chừng', 'đổi ca!', 'thay nhau cầm lái', 'nhớ để thở', 'mẹ kéo con đi', 'nửa ngủ, nửa thức', 'hồng hạc!', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Động vật kỳ lạ #15' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 90/100.<br>- Nội dung 19/20: đúng khuôn loạt (hai sự thật lạ, loại giả thuyết sai, manh mối, cơ chế sau ~40%, lời giải ví dụ đời thường, câu kết vòng); nguồn PLoS ONE 2012, tổng quan PMC, Scientific American, UT Marine Science. Trừ 1: chưa nói cá heo có ngủ nằm yên ở mặt nước (logging).<br>- Hình ảnh 17/20: cá heo đúng bản duyệt, sơ đồ não chia đôi rõ. Trừ 3: cận mặt cá heo trông hơi giống hải cẩu; hồng hạc giản lược.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,6 dBFS; câu ngắn, ngắt quãng, 4,46 âm tiết/giây tính cả nghỉ, độ lệch cao độ 1,2 nửa cung; SFX thấp hơn giọng ≥ 15 dB. Trừ 2: chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 19/20: câu hỏi chính ~7 s, đổi hình 3–5 s, không đoạn tĩnh ≥ 2,3 s, ngắt 1 s trước câu nối. Trừ 1: phần giả thuyết sai hơi dài (9 s).<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết. Trừ 3: ít SFX ở nửa sau (chỉ 1 pop giữa 19–55 s).<br>3 việc cải thiện: (1) cận mặt con vật cần đặc trưng loài rõ hơn; (2) thêm điểm nhấn âm thanh ở nửa sau; (3) rút phần giả thuyết sai còn ~6 s. |
