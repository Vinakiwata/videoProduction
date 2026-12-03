# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** vi-sao-nuoc-bien-man
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T06:20:41+07:00 · **Chốt:** 2026-11-29T06:20:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:c4e6ce2b23ca` |
| `09_mix/manifest.json` | `bf20490c11cb6c50` |
| `01_script/script.yaml` | `3ecc4bd05a9504e9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 55.200s, tiếng 55.200s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 10 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | Đối chiếu tự động phụ đề master (10_final/subtitles.srt, 20 dòng) với 01_script/script.yaml theo mốc từng đoạn giọng của timeline: cả 10 đoạn giọng khớp nguyên văn, không câu thiếu/thừa/khác chữ (10_final/qc/script_diff.md, FIN-A08). Phụ đề đã khoá theo từng đoạn giọng thật và được chủ dự án nghe duyệt ở 04 (giọng) và 09 (mix 'chốt'). Đoạn im S01-00 (ảnh bìa 1 giây) đúng kịch bản (kind: silent). Không có chênh lệch. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem tờ khung 10_final/qc/contact.png (mỗi 2 giây + khung cuối 55,17 giây) theo thứ tự như người xem lướt: câu hỏi ảnh bìa (0 giây) → sông ngọt/biển mặn (2–6) → mưa hoà tan CO2 thành axit nhẹ (8–14) → mưa bào mòn đá, muối bong ra (14–18) → sông chở 'rất ít muối' (22–24) → nước ngọt mới (26) → muối dồn về biển (28–30) → nước bay đi, muối ở lại (34) → vòng tuần hoàn 'hàng triệu năm' (38–40) → nguồn thêm đáy biển (42–46) → ôn lại Mưa/Sông/Bốc hơi (48–50) → cảm ơn + đăng ký + nhãn AI (52–55). Mỗi khung một ý, nhãn chữ trùng từ khoá lời đọc, chuỗi nhân quả đi một chiều; không chỗ nào phải tua lại mới hiểu. Lưu ý nhẹ (không gây lạc): khung 36 giây quay lại cảnh mưa trên đá cho câu 'mây lại đổ mưa' — chủ ý nối vòng tuần hoàn. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | 10_final/qc/activity.png/json: đoạn dài nhất vừa không thay đổi hình (ngưỡng 0,002) vừa không có lời mới là 2,6 giây (màn kết 52,5–55,1 giây, có chủ ý cho người xem đọc lời cảm ơn và nhãn AI); không đoạn nào ≥ 4 giây (FIN-A09). Cứ 2–5 giây có phần tử mới hoặc câu mới (mốc lời xanh trên biểu đồ). Không có đoạn 'chết'. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | 10_final/qc/mobile.png (khung giữa 13 khung hình có chữ + khung cuối, thu về rộng 400 px như điện thoại): tiêu đề, nhãn trên tấm nền ('muối', 'rất ít muối', 'nước ngọt mới', 'Muối dồn về biển', 'Nước bay đi, muối ở lại', 'hàng triệu năm', 'Nguồn thêm: đáy biển', 'Mưa/Sông/Bốc hơi', 'Cảm ơn bạn đã xem!', 'ĐĂNG KÝ') đều đọc được; nhãn AI 30 px sát mép dưới nhỏ nhưng đọc được (chủ ý kín đáo). Ngoại lệ nhỏ: chữ 'sông'/'biển' vẽ sẵn trong hình hai cốc (S01-01-b, S01-02-a) và cốc nhỏ ở S04-03-b rất nhỏ ở 400 px — đã có tiêu đề 'Sông ngọt, biển mặn?' và lời đọc mang nghĩa nên không cản hiểu; ghi vào việc cải thiện. Tiếng: giọng −14 LUFS (đỉnh −2,1 dBTP), SFX thấp hơn giọng ≥ 3 LU (MIX-A08), không nhạc nền — lời là âm to nhất ở mọi lúc; chủ dự án đã nghe bản mix trên điện thoại và chốt. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: 'Giọng đọc tạo bằng AI' ở màn kết S05-02-a — theo lựa chọn của chủ dự án (29/11 05:57) là dòng nhỏ 30 px, không nổi bật, sát mép dưới khung (y 96%), chữ trắng trên tấm nền mảnh; hiện từ 51,3 giây tới hết video 55,2 giây (3,9 giây theo mốc thật, TML-A05; DSN-A12 kiểu bottom_edge đạt). Thấy ở khung cuối 55,17 giây trong contact.png và ô 'khung cuối' của mobile.png (ở 400 px nhỏ nhưng đọc được). Nằm dưới vùng an toàn nên trong ứng dụng có thể bị chú thích/nút che — chủ dự án đã được báo đánh đổi và chọn; nhãn trong mô tả + bật khai báo AI khi tải lên là phần người xem trong app thấy, kiểm ở cổng package (Tool 11, thiết kế đã duyệt). Căn cứ Luật Trí tuệ nhân tạo 134/2025/QH15; giọng VieNeu-TTS là giọng AI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 86/100. Nội dung 18/20: chính xác theo 3 nguồn (USGS, NOAA, Britannica), chuỗi nhân quả rõ (mưa axit nhẹ → bào mòn đá → sông chở rất ít muối → bốc hơi để muối lại → tích tụ hàng triệu năm + nguồn đáy biển), có ôn lại; trừ 2 vì đơn giản hoá (không nói thành phần muối/độ mặn ~3,5%). Hình ảnh 17/20: phong cách phẳng nhất quán, màu nhận diện đúng, chữ trên tấm nền, Khỉ 3 lần đúng điểm nhấn; trừ 3 vì chữ vẽ sẵn trong cốc rất nhỏ ở cỡ điện thoại và vài khung nền xanh đậm khá trống (S05-01-a). Âm thanh 16/20: giọng AI sạch, đều, −14 LUFS, SFX đúng lúc; trừ 4 vì SFX tổng hợp nhỏ và đơn giản, không nhạc nền nên khá khô. Nhịp độ 17/20: thay đổi mỗi 2–5 giây, đoạn tĩnh dài nhất 2,6 giây; trừ 3 vì 1 giây ảnh bìa im lặng ở đầu có thể làm người lướt Shorts bỏ qua. Hoàn thiện 18/20: vùng an toàn 3 nền tảng, phụ đề khớp hơi đọc, nhãn AI, master đúng bản đã duyệt; trừ 2 vì chưa có thumbnail/metadata (Tool 11). 3 việc nên cải thiện nhất: (1) móc 1 giây đầu — cho lời hoặc một tiếng SFX bắt đầu ngay khung 0–10 thay vì im lặng; (2) vẽ lại nhãn 'sông/biển' của hai cốc thành phần tử chữ ≥ 48 px; (3) nâng mức SFX hoặc thêm lớp nhạc rất nhẹ để bớt khô (chủ dự án quyết). |
