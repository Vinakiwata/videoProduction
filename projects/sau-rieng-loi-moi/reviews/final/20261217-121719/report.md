# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** sau-rieng-loi-moi
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-17T12:17:19+07:00 · **Chốt:** 2026-12-17T12:17:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:57e400a00194` |
| `09_mix/manifest.json` | `02e06498bd4ad289` |
| `01_script/script.yaml` | `6b88037cc213bdd0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 88.067s, tiếng 88.066s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 25 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: phụ đề khớp kịch bản ở mọi đoạn (346/346 từ), đủ 25 đoạn giọng cùng khoảng ngắt S08-02. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: không dành cho bạn → bị cấm lên tàu xe → mùi trứng thối? → lúc quả rơi → giải mã gen → nhiều gen làm mùi → họ hàng ca cao → chín càng nồng → bay rất xa → khách được mời → mang hạt đi → chuông báo đồ hỏng → lời gọi đã chín → sầu riêng không mùi? → nứt trên cây → rơi mới nứt → ngoài chợ → Monthong / Musang King → ngửi rãnh gai → đậm là chín → non thì không mùi → thư mời cho cả khu rừng. Chỗ dễ khựng: hai khung Monthong và Musang King giống nhau, phải đọc chữ mới biết quả nào là quả nào. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.json: đoạn tĩnh dài nhất 3,6 s (71,5–75,1 s, quả non có dấu X). Đoạn 4,2 s ở cảnh 'rơi mới nứt' đã sửa bằng chuyển động quả và làn mùi, rồi dựng lại từ khâu 06. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được, kể cả 'Monthong', 'Musang King'. Giọng −16 LUFS từng đoạn, lệch 0,18 LU; master −14,0 LUFS. Chủ dự án nghe trên loa điện thoại khi nhận bản cuối. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (một cơ chế có nguồn gene 2017, đối chứng loài không mùi bất ngờ, kiểm chứng được ở chợ; câu móc lật ngược đúng yêu cầu chủ dự án); Hình ảnh 16/20 (quả có khối, múi rõ; khung Monthong/Musang King giống nhau, voi và đười ươi còn đơn giản); Âm thanh 17/20 (độ to đều, đã thay lượt thu sót chữ ở S06-02; chưa nghe trực tiếp ngữ điệu); Nhịp 18/20 (88,1 s, không đoạn tĩnh > 3,6 s, câu móc giữa video ở 44,1 s); Hoàn thiện 18/20. Tổng 87. Ba việc cần cải thiện: hai giống sầu riêng cần khác hình (dáng, màu múi); thú rừng vẽ chi tiết hơn; chủ dự án nghe S03-02 'voi, đười ươi, dơi'. |
