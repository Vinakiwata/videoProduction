# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-24T23:11:06+07:00 · **Chốt:** 2026-12-24T23:11:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:d17d86284433` |
| `09_mix/manifest.json` | `4f4bc8752e70fc70` |
| `01_script/script.yaml` | `e6d43f71177cbaf7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 59.200s, tiếng 59.200s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 14 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md khớp 14/14 đoạn giọng; 243 từ phụ đề = 243 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png như người xem: nhà cắt đôi, sóng xuyên tường → hai con sóng cùng chạy → tường chặn ánh sáng → kính lúp sóng li ti → sóng dài bằng bút chì → tường gạch và cửa gỗ cho sóng dài qua → kim loại dội sóng → bê tông, tủ sắt, gương → bếp có lò và bộ phát → mặt cắt lò → Wi-Fi chập chờn → về lại nhà cắt đôi → tập sau → kết. Một mạch, mỗi khung một ý. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không đoạn vàng hay đỏ; đoạn tĩnh dài nhất 3,6 s (48,3–51,9 s, chốt có vòng sóng đập). RND-A04 đạt. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, kể cả nhãn loạt 48 px. Tiếng -14,0 LUFS, đỉnh -1,9 dBFS, LRA 2,1 LU; SFX thấp hơn giọng ≥ 18 dB; giọng tốc độ gốc 1,04. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 88/100. Nội dung 18/20: câu móc khẳng định nói với 'bạn', câu hỏi nghịch lý và lời hứa 'độ dài của mỗi con sóng' trước giây 12, so sánh cầm nắm được (bút chì), móc lại 'Lạ hơn nữa' với lò vi sóng; 7 nguồn NASA, EPA, Jisc, Cisco; trừ 2 vì ý 'vật liệu chặn tuỳ độ dài sóng' còn trừu tượng. Hình ảnh 18/20: mọi khung tràn mép (0% khung có mảng phẳng sát mép sau khi sửa), sóng Wi-Fi một kiểu xuyên suốt; trừ 2 vì kính lúp chưa thấy rõ sóng li ti ở cỡ điện thoại. Âm thanh 18/20: đã chọn lại lượt đủ chữ cho 5 đoạn; trừ 2 vì chưa nghe bằng tai. Nhịp độ 18/20: 59,2 s, đổi khung trung bình 3,5 s, không đoạn tĩnh > 3,6 s; trừ 2 vì khung đầu 2,9 s. Hoàn thiện 16/20: phụ đề khớp 100% từ, logo và lời mời theo tên kênh mới; trừ 4 vì một chỗ ngắt dòng giữa cụm và Khỉ nhỏ ở cảnh bếp. Ba việc cải thiện: (1) phóng to gợn sóng trong kính lúp; (2) thêm hình thỏ/ốc kiểu so sánh vui cho ý vật liệu; (3) thử kết thúc vòng lặp ở tập sau. |
