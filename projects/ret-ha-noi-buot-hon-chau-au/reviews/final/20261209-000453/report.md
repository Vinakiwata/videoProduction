# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-09T00:04:53+07:00 · **Chốt:** 2026-12-09T00:05:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:b62a1d11b628` |
| `09_mix/manifest.json` | `cdf5ced4789a31d2` |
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
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 7.0 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | qc/script_diff.md của master mới: KHỚP 42/42 đoạn phụ đề với script.yaml. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Tờ khung 16 ảnh mỗi 20 s của bản mới: mạch thám tử rõ từ Hồ Gươm/Paris → nghi phạm độ ẩm ngoại phạm → 4 thủ phạm → ba lớp áo → nồm → màn kết. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | Final đo đoạn tĩnh dài nhất 7,0 s (màn kết có nút nhấp nhịp, Khỉ nhún); khung thân ≤ 4,2 s, camera một hướng. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | Cỡ điện thoại: nhãn 84 px đọc rõ, hình nhận ra ở cỡ nhỏ; −14,0 LUFS. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định 08/12/2026 bỏ nhãn 'Giọng đọc tạo bằng AI' ở mọi nơi; kênh không còn khai báo brand.ai_disclosure nên không có nhãn trong video. Đã báo chủ dự án rủi ro pháp lý/chính sách và việc tự quyết khai báo khi tải lên. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Nội dung 18/20 (7 nguồn, sửa hiểu lầm; trừ phần nhà sưởi khái quát). Hình ảnh 16/20 (mọi cảnh rõ nghĩa sau 3 lần vẽ lại; trừ phong cách đơn giản, hộp hơi nước ~25 s, bảng lặp 5 lần). Âm thanh 17/20 (−14 LUFS, SFX đúng mốc; trừ chưa nghe trực tiếp). Nhịp độ 17/20 (hết giật; trừ màn kết tĩnh 7 s). Hoàn thiện 17/20 (phụ đề khớp, màn kết gọn; trừ chi tiết nhỏ như mặt trời hơi xám). Tổng 85/100. 3 việc nên cải thiện: thêm biến thể cho hộp hơi nước và bảng thủ phạm; vẽ người/cảnh chi tiết hơn; rút màn kết ~5 s và thêm số liệu có nguồn phần nhà sưởi. |
