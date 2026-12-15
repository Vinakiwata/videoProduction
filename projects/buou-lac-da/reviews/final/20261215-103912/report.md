# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** buou-lac-da
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-15T10:39:12+07:00 · **Chốt:** 2026-12-15T10:39:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:e30eb3b45717` |
| `09_mix/manifest.json` | `9ef90d42eaebbb57` |
| `01_script/script.yaml` | `e8e4325378f7ad02` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 47.500s, tiếng 47.500s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 16 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: phụ đề master trùng từng chữ với script.yaml (223/223 từ, FIN-A08 đạt). Lời vào từ 0,07 s. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png: móc 'không một giọt nước!' với bướu soi rỗng ngay khung 0 → 'không uống!' 1,8 s → 'ở đâu?' 3,6 s → loại dạ dày, bướu (5,4–10,3 s) → manh mối bướu xẹp, uống 100 lít (10,3–16,5 s) → 'giọt máu!' 16,5 s → lời giải hồng cầu 6 bước (18,3–39,0 s) → chốt hoàng hôn → gấu Bắc Cực → màn kết. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity: đoạn tĩnh dài nhất 3,7 s (sơ đồ giọt nước nhỏ, 35,3 s) < 4 s; freezedetect d=3 không đoạn nào. Đã sửa trước render: bản sao hồng cầu trôi lạc ra ngoài mạch. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi chữ đọc rõ ('không một giọt nước!', 'Động vật kỳ lạ #10', 'ở đâu?', 'dạ dày? sai!', 'hồng cầu tròn: vỡ!', 'phồng gấp đôi, không vỡ', 'THEO DÕI'). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án bỏ từ 08/12/2026, tự gắn trên nền tảng. Khung cuối 47,4 s có logo, lời cảm ơn, nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: 6 nguồn; câu hỏi chính 3,6 s; 2 giả thuyết sai; 2 manh mối; lời giải 6 bước, mỗi bước một câu hỏi nhỏ; không lý lịch. Trừ 1: 'máu có thể bị hỏng' là cách nói giản lược.<br>- Hình ảnh 18/20: lạc đà theo bản duyệt, hình hồng cầu rõ, Khỉ 3 lần. Trừ 2: cảnh ốc đảo dùng lại hai lần; mạch máu đơn giản.<br>- Âm thanh 18/20: giọng nhanh hơn 15% (5,1 âm tiết/giây), chọn lượt lên xuống nhiều nhất, −14,0 LUFS, SFX thấp hơn giọng ≥ 17 dB, phụ đề khớp 223/223. Trừ 2: chưa có tai người nghe ngữ điệu sau khi đổi cách chọn lượt.<br>- Nhịp độ 19/20: đổi hình mỗi 2–4 s, câu hỏi chính 3,6 s, ngắt câu 0,15 s, 47,5 s. Trừ 1: đoạn giọt nước nhỏ 3,7 s ít đổi.<br>- Hoàn thiện 15/20: gói theo chuẩn kênh. Trừ 5: hồng cầu vỡ nhấp nháy nên có lúc mờ; nhãn sơ đồ không có tấm nền; lạc đà còn cứng dáng.<br>3 việc cải thiện: (1) chủ dự án nghe để xác nhận giọng nhấn nhá hơn; (2) vẽ hoạt ảnh bước chân lạc đà; (3) thêm chuyển động cho sơ đồ cuối. |
