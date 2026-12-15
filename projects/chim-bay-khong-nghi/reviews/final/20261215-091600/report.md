# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-15T09:16:00+07:00 · **Chốt:** 2026-12-15T09:16:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:6a058eb084bd` |
| `09_mix/manifest.json` | `b92c680197f661f2` |
| `01_script/script.yaml` | `6523d4f6326f1044` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 73.767s, tiếng 73.766s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 17 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: phụ đề master trùng từng chữ với script.yaml (294/294 từ, FIN-A08 đạt). Lời vào từ 0,07 s. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png: móc '13.560 km không đáp!' với chim bay + đường bay ngay khung 0 → '5 tháng tuổi' 3,5 s → câu hỏi 'lấy sức từ đâu?' ~8 s → loại 2 giả thuyết (9,9–20,8 s) → 2 manh mối (20,8–36,5 s) → lời giải mỡ, nội tạng, tim, đốt mỡ, cân (36,5–58,9 s) → mọc lại → quay về chim bay 63,2 s → lạc đà → màn kết. Không khung trống hay rối. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity: đoạn tĩnh dài nhất 2,2 s (màn kết). Sửa một lần: cảnh biển trống 4,2 s ít đổi ở 10,1 s (QC lần đầu) → chim bay lượn rộng hơn, sóng trôi; dựng lại 06–10. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi chữ đọc rõ ('13.560 km không đáp!', 'Động vật kỳ lạ #8', 'lấy sức từ đâu?', 'đậu trên biển? không!', 'mỡ hơn nửa cơ thể', '485 g, còn 215 g', 'THEO DÕI'). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án bỏ từ 08/12/2026, tự gắn trên nền tảng. Khung cuối 73,7 s có logo, lời cảm ơn, nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 19/20: 5 nguồn (Guinness, Te Ara, IFLScience dẫn The Auk 1998, ĐH Groningen, BirdLife Tasmania); mạch bí ẩn đủ: 2 điều lạ → câu hỏi ~8 s → loại 2 giả thuyết → 2 manh mối → lời giải 5 bước → quay lại câu móc. Trừ 1: '485 → 215 g' là số trung bình (đã nói 'trung bình').<br>- Hình ảnh 17/20: chim theo bản duyệt, 10 cảnh + 4 sơ đồ xen kẽ, Khỉ 3 lần. Trừ 3: hai lớp cánh đổi pha có lúc chồng mờ; sơ đồ nội tạng và bản đồ còn đơn giản.<br>- Âm thanh 18/20: −13,9 LUFS, SFX thấp hơn giọng ≥ 14 dB, phụ đề khớp 294/294 từ. Trừ 2: chưa có tai người nghe ngữ điệu.<br>- Nhịp độ 18/20: đổi hình mỗi 2–6 s, câu hỏi chính ~8 s, cơ chế ở 54% phần nội dung, tĩnh dài nhất 2,2 s. Trừ 2: 74 s vẫn dài với Shorts.<br>- Hoàn thiện 16/20: gói theo chuẩn kênh. Trừ 4: khung chim bay ở giữa nhịp vỗ cánh trông như hai đôi cánh; nhãn sơ đồ không có tấm nền như cảnh.<br>3 việc cải thiện: (1) vẽ khung cánh giữa để vỗ cánh mượt; (2) sơ đồ nội tạng chi tiết hơn (nhãn mề, gan, ruột); (3) giữ câu hỏi chính trước giây 7. |
