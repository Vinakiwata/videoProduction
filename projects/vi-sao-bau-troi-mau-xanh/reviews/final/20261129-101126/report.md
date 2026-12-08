# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T10:11:26+07:00 · **Chốt:** 2026-11-29T10:12:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:01a7ea9b4068` |
| `09_mix/manifest.json` | `ee66e095ef60a1bd` |
| `01_script/script.yaml` | `50cbbbc4408e90a9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.0 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 54.733s, tiếng 54.733s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 12 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.5 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 12/12 đoạn giọng. Phụ đề master trùng từng chữ với 01_script/script.yaml (200/200 từ, FIN-A08 đạt). Đoạn lặng S03-05 đúng 0,8 giây như kịch bản. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (16 khung hình + khung cuối). Mạch đi một chiều: câu hỏi (0–5 s) → nắng nhiều màu, bước sóng (6–13 s) → phân tử, tán xạ (14–27 s) → đáp án 'Bầu trời xanh!' (28–31 s) → vì sao không tím (31–37 s) → hoàng hôn trên sơ đồ địa cầu rồi cảnh thật (37–45 s) → tóm lại (46–50 s) → kết. Chỗ dễ khựng nhất là 37,1 s: chuyển từ trời sang sơ đồ địa cầu nhìn từ vũ trụ. Chữ 'Đường đi dài hơn' và hai tia (trưa ngắn, chiều dài) giúp hiểu ngay, không cần tua lại. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json (ngưỡng 0,002, chia theo mốc lời mới): đoạn tĩnh dài nhất 3,5 giây (37,5–41,0 s, sơ đồ địa cầu đang có lời đọc), không đoạn nào 4–8 giây (nền vàng) hay > 8 giây (FIN-A09 đạt). Cứ 2–4 giây có một thay đổi: cue mới, chuyển cảnh, hoặc chấm chạy dọc sóng / mây trôi / nắng nhấp nháy. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: tiêu đề 'Vì sao bầu trời màu xanh?', các nhãn ('sóng dài', 'tán xạ', 'Đỏ đi thẳng', 'Đường đi dài hơn', 'Còn lại đỏ cam') và 'Cảm ơn bạn đã xem!' đều đọc rõ trên tấm nền. Nhỏ nhất là 'Nắng ít tím hơn xanh' / 'Mắt nhạy màu xanh' (48 px): vẫn đọc được nhưng sát ngưỡng. Không có chữ vẽ sẵn trong SVG (rút kinh nghiệm video trước). Tiếng: giọng −16,2 LUFS stem, master −14 LUFS, đỉnh −2,0 dBTP, SFX thấp hơn giọng ≥ 10 dB, nên loa ngoài vẫn nghe rõ lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 54,7 s trong mobile.png và contact.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (where: bottom_edge, DSN-A12/TML-A05 đạt); ở 400 px vẫn đọc được. Nhãn trong mô tả và khai báo 'nội dung tạo bằng AI' khi tải lên sẽ kiểm ở cổng package (Tool 11 tự thêm dòng AI theo voice_manifest.engine). |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 86/100. - Nội dung 18/20: đúng theo 4 nguồn (NOAA SciJinks, NWS Flagstaff, Royal Museums Greenwich, NOAA SPC). Chuỗi nhân quả rõ: ánh nắng nhiều màu → bước sóng → phân tử nhỏ tán xạ, sóng ngắn mạnh hơn → trời xanh. Có trả lời câu hỏi bất ngờ 'sao không tím' và mở rộng sang hoàng hôn. Trừ 2 vì đơn giản hoá: không nói tán xạ tăng rất nhanh khi bước sóng ngắn lại (luật mũ 4), 'mắt nhạy với xanh hơn' nói gọn. - Hình ảnh 17/20: phẳng, nét tròn nhất quán, bảng quang phổ làm sóng và lăng kính đúng màu thật, Khỉ 3 lần đúng điểm nhấn, chữ trên tấm nền. Trừ 3 vì vài khung sơ đồ nền xanh đậm khá trống (S03-02-a, S05-01-a trước khi icon thứ hai vào ở 48,4 s) và nhãn 48 px ở S04-01-a sát ngưỡng đọc. - Âm thanh 16/20: giọng AI sạch, đồng nhất (lệch cao độ 1,9 nửa cung), −14 LUFS, 7 SFX đúng lúc. Trừ 4 vì SFX tổng hợp đơn giản và nhỏ, không nhạc nền nên khô. - Nhịp độ 17/20: có tiếng whoosh móc ở khung 0, đoạn tĩnh dài nhất 3,5 s, nghỉ 0,6–1,0 s giữa câu. Trừ 3 vì lời đầu vào lúc 1,0 s (sau ảnh bìa) và đoạn địa cầu 37,5–41,0 s hơi đứng. - Hoàn thiện 18/20: vùng an toàn 3 nền tảng, phụ đề ngắt theo hơi thật, nhãn AI, master trùng byte bản mix. Trừ 2 vì chưa có ảnh bìa và chữ đăng (Tool 11). 3 việc nên cải thiện nhất: (1) sơ đồ dùng thêm chuyển động lớp (tia chiều 'chảy', chấm xanh rơi theo thời gian) để đoạn 37–41 s không đứng; (2) lấp khoảng trống các khung nền xanh đậm bằng cảnh hoặc chi tiết phụ; (3) nâng mức SFX hoặc thêm lớp nhạc rất nhẹ (chủ dự án quyết). |
