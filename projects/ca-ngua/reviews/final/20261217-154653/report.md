# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ca-ngua
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T15:46:53+07:00 · **Chốt:** 2026-12-17T15:47:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:6c42b5251c05` |
| `09_mix/manifest.json` | `3ff9401648aece52` |
| `01_script/script.yaml` | `aac46db76a830df8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 69.800s, tiếng 69.800s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 19 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: phụ đề khớp kịch bản ở mọi đoạn (276/276 từ), đủ 19 đoạn giọng cùng khoảng ngắt S06-03. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: bố đang đẻ con → tới 1.000 con → sao bố mang bầu? → không chỉ là cái túi → mẹ bơm trứng vào túi bố → túi khép lại → như nhau thai → bố thở cho con → chất béo, can xi → đúng độ mặn → hormone của mẹ → chung gene mang thai → mẹ làm lứa mới → hôm sau mang bầu tiếp → đẻ liên tục → rất ít sống sót → kể họ nghe về cá ngựa. Chỗ dễ khựng: dòng trứng ở S02-01 nhỏ trên điện thoại, phải nhờ chữ 'mẹ bơm trứng vào túi bố'. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: không còn đoạn tĩnh ≥ 2,5 s; đoạn tĩnh dài nhất 2,2 s. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, kể cả 'tới 1.000 con'. Giọng −16 LUFS từng đoạn, lệch 0,17 LU; master −14,0 LUFS, đỉnh −1,8 dBFS. Chủ dự án nghe trên loa điện thoại khi nhận bản cuối. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (một cơ chế túi như nhau thai, có câu móc giữa video prolactin, có chi tiết đáng chia sẻ; ý 'gene chung' hơi trừu tượng); Hình ảnh 17/20 (cá ngựa đúng giải phẫu, có khối; dòng trứng nhỏ trên điện thoại; mặt cắt túi cần chữ mới hiểu là bên trong túi); Âm thanh 18/20 (giọng đạt ngay lượt đầu, tỉ lệ âm tiết 0,87–1,07, độ to lệch 0,17 LU); Nhịp 18/20 (69,8 s, không đoạn tĩnh > 2,2 s, móc giữa video ở 35 s); Hoàn thiện 18/20. Tổng 89. Ba việc cần cải thiện: dòng trứng to hơn; thêm hình viền túi quanh mặt cắt để người xem biết đang ở trong túi; so số liệu bản 70 s này với các tập 85–90 s để chốt độ dài. |
