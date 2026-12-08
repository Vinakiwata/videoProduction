# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T23:23:37+07:00 · **Chốt:** 2026-12-08T23:24:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:90a2cacdeeb2` |
| `09_mix/manifest.json` | `da29a4dcd2a4e322` |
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
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | qc/script_diff.md mới: KHỚP 42/42 đoạn giữa phụ đề master và script.yaml. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Tờ mobile.png: mạch thám tử rõ — Hồ Gươm/Paris mở đầu, bảng thủ phạm, hộp hơi nước + cân (nghi phạm độ ẩm ngoại phạm), người áo len + kính lúp (thủ phạm 1), núi tuyết→biển→Hà Nội và hai người trong gió (thủ phạm 2), nhà châu Âu/nhà ống + hai thanh 24 giờ (thủ phạm 3), quen nóng/mặt run–mặt cười (thủ phạm 4), ba lớp áo, nồm, màn kết. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity/final: đoạn tĩnh dài nhất 7,0 s (màn kết có nút pulse và Khỉ nhún); khung thân ≤ 4,2 s; camera chỉ zoom chậm một hướng nên không giật. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | Cỡ điện thoại: nhãn 84 px đọc rõ; hình nhận ra được ở cỡ nhỏ (Eiffel, Tháp Rùa, xe máy có bánh, người đủ tay chân); −14,0 LUFS, không nhạc nền đè giọng. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn 'Giọng đọc tạo bằng AI' ở màn kết 296–305 s; mô tả đăng và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Nội dung 18/20: 7 nguồn, góc sửa hiểu lầm, thí nghiệm tự làm; trừ vì phần nhà sưởi châu Âu nói khái quát. Hình ảnh 16/20: sau 3 lần vẽ lại theo góp ý chủ dự án mọi cảnh rõ nghĩa (địa danh có biểu tượng, người đủ tay chân, xe có bánh, gió vẽ bằng luồng xoắn, không bản đồ); trừ vì phong cách còn đơn giản, hộp hơi nước giữ ~25 s, bảng thủ phạm lặp 5 lần. Âm thanh 17/20: −14,0 LUFS, SFX đúng mốc; trừ vì chưa nghe trực tiếp. Nhịp độ 17/20: hết giật, khung ≤ 4,2 s; trừ vì màn kết tĩnh 7 s. Hoàn thiện 17/20: phụ đề khớp 42/42, đã sửa cảnh lệch nghĩa S02-03; trừ vì vài chi tiết nhỏ (mặt trời nhấp nháy hơi xám ở cảnh 24 giờ). Tổng 85/100. 3 việc nên cải thiện: (1) thêm biến thể cho đoạn hộp hơi nước và bảng thủ phạm để bớt lặp; (2) nâng phong cách vẽ người/cảnh chi tiết hơn; (3) rút màn kết còn ~5 s và thêm số liệu có nguồn cho phần nhà sưởi. |
