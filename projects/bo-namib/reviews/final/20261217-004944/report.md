# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** bo-namib
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T00:49:44+07:00 · **Chốt:** 2026-12-17T00:49:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:e360a0a678b9` |
| `09_mix/manifest.json` | `8f5961e43391b13d` |
| `01_script/script.yaml` | `a3059b6578de2436` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.1 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 88.233s, tiếng 88.233s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 22 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: phụ đề khớp kịch bản ở mọi đoạn (346/346 từ), đủ 22 đoạn giọng cùng khoảng ngắt S08-04. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: một mạch liền từ câu hỏi 'trồng cây chuối để uống nước?' → nước từ biển → bọ biết trước sương → nghiêng 23° → kính lúp thấy giọt lăn vào miệng → 20 lít → thí nghiệm → hạn hán → lưới Ma rốc → khép. Câu hỏi móc được trả lời lần đầu ở 13,3 s ('Nước đến từ biển'). Chỗ dễ khựng: S06-01 'hiểu lầm lưng có u' chỉ một câu, có hình hộp kính đi kèm. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: đoạn tĩnh dài nhất 2,1 s, không có đoạn vàng hay đỏ. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, kể cả số '6.300 lít', '23 độ'. Giọng −16 LUFS từng đoạn, độ lệch giữa các đoạn 0,18 LU; master −14,0 LUFS. Chủ dự án nghe trên loa điện thoại ở bước nhận bản cuối. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (một cơ chế kể nhân quả, số liệu có nguồn, ví dụ 20 lít dễ hình dung; ý 'hiểu lầm lưng có u' hơi nhanh); Hình ảnh 17/20 (bọ có khối, mạch kính lúp rõ; dáng người ở cảnh 20 lít và cá ngựa teaser còn đơn giản); Âm thanh 17/20 (độ to đều, chưa nghe trực tiếp ngữ điệu); Nhịp 18/20 (88,2 s, đổi hình ≤ 2,1 s, móc giữa video ở 24,5 s); Hoàn thiện 18/20. Tổng 88. Ba việc cần cải thiện: vẽ người/vật phụ có khối như con chính; teaser tập sau nên có chuyển động lớn hơn; chủ dự án kiểm phát âm 'Na míp'. |
