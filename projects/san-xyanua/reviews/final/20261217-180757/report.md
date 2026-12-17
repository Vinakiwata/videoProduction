# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** san-xyanua
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T18:07:57+07:00 · **Chốt:** 2026-12-17T18:08:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:4be2999dedac` |
| `09_mix/manifest.json` | `b06f0174fc3a3bb1` |
| `01_script/script.yaml` | `6fbcf2ade03aa6a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.7 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 71.300s, tiếng 71.300s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 20 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.4 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: phụ đề khớp kịch bản ở mọi đoạn (274/274 từ), đủ 20 đoạn giọng cùng khoảng ngắt S06-03. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: sắn, củ mì sinh ra xyanua → say sắn → sao vẫn ăn được? → 3 bước tháo ngòi → mìn hai ngăn → tách riêng hai ngăn → nguyên vẹn là vô hại → tế bào vỡ → sinh khí xyanua → cắn sống là trúng mìn → 1. bóc vỏ → 2. ngâm nước → 3. luộc mở vung → lá gấp 10 lần → giã, luộc kỹ → đắng thì bỏ → đến cơ sở y tế → luộc sắn nhớ mở vung. Chỗ dễ khựng: két hai ngăn là hình ẩn dụ, cần nghe lời mới biết đó là tế bào sắn. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: đoạn tĩnh dài nhất 3,4 s, dưới 4 s, không có đoạn vàng hay đỏ. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, kể cả 'sắn, củ mì sinh ra xyanua'. Giọng −16 LUFS từng đoạn, lệch 0,14 LU; master −14,0 LUFS, đỉnh −1,7 dBFS. Chủ dự án nghe trên loa điện thoại khi nhận bản cuối. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (một cơ chế, ba bước có lý do dùng được ngay, nối tập tỏi, gọi cả tên củ mì; két hai ngăn là ẩn dụ cần lời đi kèm); Hình ảnh 17/20 (khúc sắn, nồi, bếp quê rõ; tế bào vẽ ẩn dụ, chuột và người nhà còn đơn giản); Âm thanh 18/20 (tỉ lệ âm tiết 0,88–1,27 sau khi chọn lại lượt câu cuối, độ to lệch 0,14 LU); Nhịp 18/20 (71,3 s, đoạn tĩnh dài nhất 3,4 s, móc giữa video ở 47 s); Hoàn thiện 18/20 (đã render lại sau khi sửa biên độ ngang). Tổng 89. Ba việc cần cải thiện: tế bào nên có thêm hình củ sắn bị cắt phóng vào để rõ đang ở trong củ; người và con vật vẽ chi tiết hơn; chủ dự án nghe câu cuối 'Theo dõi Khỉ Khám Phá'. |
