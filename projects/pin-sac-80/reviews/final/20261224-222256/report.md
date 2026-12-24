# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** pin-sac-80
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-24T22:22:56+07:00 · **Chốt:** 2026-12-24T22:23:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:a529086d7b2c` |
| `09_mix/manifest.json` | `1db07c9f61c8c9fe` |
| `01_script/script.yaml` | `ab22f221d099f618` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 65.233s, tiếng 65.233s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 15 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 15/15 đoạn giọng; 259 từ phụ đề = 259 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png và mobile.png như người xem: vạch pin dừng 80% → thỏ và ốc → bên trong viên pin → hạt lithium vào than chì → còn chỗ → xe buýt chật → biểu đồ 2 chặng → chặng 1 → chặng 2 + ly nước → dấu tích 100% → pin nóng → phòng đêm 80% → rạng sáng 100% → pin hao mòn → điện thoại 100% 'không phải lỗi' → tập sau ảnh đêm → kết. Mạch một chiều, mỗi khung một ý, không chỗ phải tua lại. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không đoạn vàng hay đỏ, đoạn tĩnh dài nhất 3,8 s (45,1–48,9 s phòng đêm, chỉ có sao nhấp nháy và màn hình sáng thở) và 3,5 s (37,1–40,6 s biểu đồ, dấu tích sáng tắt); RND-A04 đạt. Còn lại đổi hình mỗi 2–5 s. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, kể cả nhãn loạt 48 px và chữ '80%', '100%' trong vạch pin. Tiếng -14,0 LUFS, đỉnh -2,3 dBTP, LRA 2,6 LU; SFX thấp hơn giọng ≥ 15 dB; giọng tốc độ gốc 1,04, không cân tốc độ. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 89/100. Nội dung 19/20: câu móc khẳng định nói với 'bạn' và gỡ hiểu lầm 'sạc hỏng' trước giây 9, lời hứa ở giây 9 ('chỗ trống bên trong viên pin'), móc lại 'Lạ hơn nữa' ở 44 s, 6 nguồn (Battery University, Apple, Argonne); trừ 1 vì đoạn hai chặng sạc hơi thiên giải thích kỹ thuật. Hình ảnh 18/20: mọi khung là cảnh tràn mép (đo mảng phẳng chỉ 5% khung), vạch pin to rõ ở ảnh bìa, hạt lithium có mặt cười; trừ 2 vì ba khung biểu đồ giống nhau và phòng thí nghiệm dùng lại 3 lần. Âm thanh 18/20: giọng tốc độ gốc, câu vào lời 0,05–0,21 s, 4 lượt mỗi câu; trừ 2 vì chưa nghe bằng tai. Nhịp độ 17/20: 65,2 s cho mục tiêu 60 s, đổi khung trung bình 3,6 s; trừ 3 vì khung phòng đêm 5 s ít chuyển động (3,8 s gần tĩnh). Hoàn thiện 17/20: phụ đề khớp 100% từ; trừ 3 vì hai chỗ ngắt dòng giữa cụm và màn hình rạng sáng không có chữ. Ba việc cải thiện: (1) phòng đêm cần chuyển động rõ hơn (đồng hồ quay kim, vạch pin nhấp nháy); (2) tách câu dài ở kịch bản để phụ đề không ngắt giữa cụm; (3) biểu đồ có thêm nhãn hình (thỏ ở chặng 1, ốc ở chặng 2) để nối lại hình ảnh mở đầu. |
