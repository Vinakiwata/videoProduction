# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-10T15:17:14+07:00 · **Chốt:** 2026-12-10T15:17:32+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:16a18006cf53` |
| `09_mix/manifest.json` | `da8326614b13965d` |
| `01_script/script.yaml` | `a0f4c914dfd73c96` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 100.567s, tiếng 100.566s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 29 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 29/29 mục; phụ đề master trùng từng chữ với 01_script/script.yaml (439/439 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (29 khung hình + khung cuối). Mạch một chiều: móc 'Gấu túi có vân tay giống hệt người' trên đầu ngón người và gấu túi ngay khung 0 + leo thang 'soi kính hiển vi cũng khó phân biệt' (0–4,8 s); bạch đàn, thú có túi, hai ngón cái, vân là đường gờ, vân móc/xoáy (4,9–21,5 s) → câu hỏi 1 ở 21,6 s, trả lời từ 24,8 s: nhà khoa học ở Úc, kính hiển vi điện tử, phức tạp như người; 1975 tinh tinh; gỡ tin đồn thám tử nhầm (24,8–47,3 s); chuột túi không có vân, tách hơn 100 triệu năm (47,4–55,3 s) → câu hỏi 2 ở 55,4 s, trả lời 58,1 s: tiến hoá hội tụ, cầm nắm, chọn lá (58,1–73,3 s) → câu hỏi 3 ở 73,4 s, bất ngờ: 2009 có thể giảm ma sát, rung động, chưa có lời giải (75,3–89,7 s); mời bình luận, teaser 'ếch đóng băng rồi sống lại' (94,3 s), theo dõi (89,8–100,6 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 2,8 s — không nền vàng hay đỏ (FIN-A09 đạt). freezedetect n=0,002 d=3 trên bản render: không có đoạn nào. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('vân tay như người!', 'Động vật kỳ lạ #4', 'khó phân biệt!', 'sống trên cây bạch đàn', 'thú có túi', 'hai ngón cái', 'vân tay là đường gờ nhỏ', 'vì sao lại giống?', 'giữa những năm 1990', '1975: vân tay tinh tinh', 'thám tử nhầm được?', 'chuột túi: không có vân', 'tách nhau 100 triệu năm', 'tiến hoá hội tụ', '2009: ma sát giảm?', 'mở khoá điện thoại!', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 100,6 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 90/100.<br>- Nội dung 19/20: 6 nguồn (bài gốc nhóm phát hiện — Đại học Adelaide, PBS NOVA, PBS Nature, National Geographic, Chính phủ Queensland, Snopes); gỡ một tin đồn phổ biến bằng nguồn kiểm chứng; giữ đúng độ chắc ('khó phân biệt', 'có thể giúp', 'có thể giảm ma sát', 'chưa có lời giải'). Trừ 1: chưa nói vân tay gấu túi cũng chỉ có ở đầu ngón chứ không phủ cả lòng bàn tay.<br>- Hình ảnh 18/20: gấu túi và bàn tay theo bản chủ dự án duyệt, vân tay như vân người thật ở mọi khung, 20 cảnh vẽ mới, sơ đồ không đứng liền nhau, Khỉ 3 lần không che vật chính. Trừ 2: người (nhà khoa học, bạn nhỏ) còn phẳng hơn gấu túi; quả địa cầu cách điệu đơn giản.<br>- Âm thanh 18/20: −13,95 LUFS, SFX thấp hơn giọng ≥ 15 dB; cao độ giọng trải 1,6 nửa cung (đều hơn tập trước). Trừ 2: chưa có người nghe trực tiếp.<br>- Nhịp độ 17/20: 100,6 s trong khung 90–120 s; câu hỏi móc ở 21,6 / 55,4 / 73,4 s; đổi hình trung bình 3,5 s. Trừ 3: quãng 25–56 s dài 31 s chưa có câu hỏi móc mới (thay bằng tin đồn thám tử ở 41 s).<br>- Hoàn thiện 18/20: phụ đề khớp 439/439 từ, đã sửa 6 chỗ ngắt dòng tách từ ghép (kèm test), màn kết đủ. Trừ 2: còn 'chưa / có lời giải' ngắt giữa cụm.<br>Ba việc nên cải thiện: (1) chèn câu hỏi móc ngắn ở quãng giữa nếu dài hơn 30 s; (2) vẽ người có khối hơn cho xứng với con vật chính; (3) tiếp tục bổ sung bộ không ngắt dòng cho cụm 'chưa có'. |
