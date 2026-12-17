# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** sao-bien
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T21:10:34+07:00 · **Chốt:** 2026-12-17T21:10:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:f68e09c36082` |
| `09_mix/manifest.json` | `f29fd37641885867` |
| `01_script/script.yaml` | `f5b79d07326fa1ae` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 72.433s, tiếng 72.433s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 19 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: phụ đề khớp kịch bản ở mọi đoạn (290/290 từ), đủ 19 đoạn giọng cùng khoảng ngắt S05-04. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: ăn bằng dạ dày lộn ra ngoài → không răng, không hàm → vỏ khép chặt ăn bằng cách nào? → kéo co → chân ống → cơ vẹm gồng → hé một khe → lộn như lộn tất → lách qua khe → tiêu hoá bên ngoài → nước sệt → thu về → dạ dày thứ hai → 10 con mỗi ngày → không não → nước biển thay máu → đừng nhấc khỏi nước → phun cả ruột để thoát thân (hải sâm, họ hàng sao biển); mạch liền, không khung lạc. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: đoạn tĩnh dài nhất 3,4 s, dưới 4 s, không có đoạn vàng hay đỏ. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, sao biển nhận ra ngay ở cỡ nhỏ. Giọng từng đoạn −16,0 đến −16,4 LUFS; master −14,0 LUFS, đỉnh −2,2 dBFS. Chủ dự án nghe trên loa điện thoại khi nhận bản cuối. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (một cơ chế bốn bước rõ, so sánh lộn tất dễ nhớ, chi tiết không não, mẹo có lý do); Hình ảnh 17/20 (sao biển vẽ lại giống thật, khung 0 rõ; ba khung trong vỏ 32–40 s còn trừu tượng, cần lời đi kèm); Âm thanh 18/20 (độ to các câu lệch 0,4 LU, SFX thấp hơn giọng 11–25 dB); Nhịp 18/20 (không đoạn tĩnh quá 3,4 s, câu trả lời đầu ở 9 s); Hoàn thiện 17/20 (cảnh kéo co sao biển và vẹm còn nhỏ). Tổng 88/100. Cải thiện: vẽ cảnh trong vỏ chi tiết hơn; phóng to cảnh kéo co; khung 0 có thể cho dạ dày tràn rõ hơn ra ngoài vỏ. |
