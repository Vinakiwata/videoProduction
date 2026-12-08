# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T21:58:36+07:00 · **Chốt:** 2026-12-08T21:59:07+07:00

## Kết luận: ❌ KHÔNG ĐẠT — điểm chất lượng 96/100

16 mục: 15 đạt, 1 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## ❗ Phải sửa trước khi đi tiếp

### FIN-A09 · [Nghiêm trọng] Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới
- **Hiện trạng:** Đoạn > 8 giây không thay đổi hình và không có lời mới: 102.6–111.1 giây (8.5) — thêm chuyển động hoặc tách khung.
- **Cách sửa:** Xem hiện trạng, sửa sản phẩm rồi duyệt lại.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:5ca5b577d072` |
| `09_mix/manifest.json` | `9c4c1ae63e3c2d64` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1920x1080 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 305.167s, tiếng 305.166s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 42 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ❌ Trượt | Đoạn > 8 giây không thay đổi hình và không có lời mới: 102.6–111.1 giây (8.5) — thêm chuyển động hoặc tách khung. |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | qc/script_diff.md: KHỚP 42/42 đoạn giữa phụ đề master và script.yaml (bản chủ dự án duyệt, chỉ đổi số thành chữ theo changes.md). |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png (tờ 64 khung): mạch thám tử rõ — nghi phạm độ ẩm (33–75 s) bị đóng dấu 'chưa đủ bằng chứng', rồi 4 thủ phạm theo thứ tự áo ẩm (84–130 s), gió (131–160 s), nhà (164–207 s), cơ thể (212–243 s), phá án (247–282 s), tập sau nồm (285 s), màn kết (296 s). Mỗi chương mở bằng nhãn từ khoá. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không có nền đỏ (> 8 s); đoạn tĩnh dài nhất 7,0 s là màn kết cuối (298–305 s, nền vàng) có nút ĐĂNG KÝ nhấp nhịp và Khỉ nhún; phần thân mỗi khung ≤ 4,2 s và đổi nhãn/cảnh; đoạn 283,5 s đã sửa (trước 8,4 s). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở cỡ ~400 px: mọi nhãn 84 px đọc được ('độ ẩm trên 85%', '12°C × 24 giờ vs 5°C × 30 phút'); trong hình không có chữ vẽ sẵn nhỏ; độ to −14,0 LUFS, giọng không có nhạc nền đè. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn 'Giọng đọc tạo bằng AI' 30 px ở màn kết (296–305 s, khung cuối 305,1 s có nhãn); brand.ai_disclosure; mô tả đăng và công tắc nội dung AI khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Nội dung 18/20: có nguồn 7 mục, góc sửa hiểu lầm độ ẩm, thí nghiệm tự làm; trừ vì phần nhà sưởi châu Âu nêu khái quát không số liệu. Hình ảnh 16/20: đã vẽ lại địa danh nhận ra ngay (Hồ Gươm – Tháp Rùa, cầu Long Biên, tháp Eiffel, phố tuyết châu Âu); trừ vì các cảnh còn lại vẫn đơn giản, bảng điều tra lặp 5 lần. Âm thanh 17/20: −14,0 LUFS, 33 SFX đúng mốc; trừ vì chưa nghe trực tiếp, chỉ kiểm bằng số. Nhịp độ 17/20: camera chỉ zoom chậm khi đổi cảnh, vòng lặp chậm ≥ 1,6 s nên hết giật; khung ≤ 4,2 s; trừ vì màn kết tĩnh 7 s. Hoàn thiện 17/20: phụ đề khớp 42/42, nhãn AI đủ; trừ vì sơ đồ sợi len ẩm mũi tên nhiệt hơi rối. Tổng 85/100. 3 việc nên cải thiện: (1) vẽ cảnh giàu chi tiết hơn, có người lớn hơn/biểu cảm và ít lặp bảng điều tra; (2) thêm chuyển động mang nghĩa trong cảnh (chấm nhiệt chạy, áo xẹp dần) thay vì chỉ camera; (3) rút màn kết còn ~5 s và thêm số liệu có nguồn cho phần nhà sưởi. |
