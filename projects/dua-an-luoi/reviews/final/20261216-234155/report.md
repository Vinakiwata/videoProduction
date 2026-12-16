# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** dua-an-luoi
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-16T23:41:55+07:00 · **Chốt:** 2026-12-16T23:42:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:08172c0e6d50` |
| `09_mix/manifest.json` | `88fd6cf0feece8bc` |
| `01_script/script.yaml` | `db9e393de80b4694` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 79.700s, tiếng 79.700s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 18 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 18/18 đoạn giọng; phụ đề master trùng từng chữ với script.yaml (318/318 từ). Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và khung trích render (/tmp/du_rnd.png) như người xem lần đầu: một câu hỏi (vì sao dứa tươi rát, hộp không) và một cơ chế (kéo enzim cắt lưới sợi đạm) đi liền: lưỡi → kính lúp áo mưa → kéo cắt → áo thủng rát → thịt bò ướp dứa mềm (cùng sợi đạm, ví dụ quen với người Việt) → nồi nấu → kéo duỗi hỏng → hộp vô hại → mẹo nướng → lưới tự dệt lại → câu kết về đúng cảnh lưỡi. Không ý ngoài lề; mỗi cảnh cơ chế đặt trong kính lúp trên chính vật thật nên luôn biết đang xem gì. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 2,1 s (77,5–79,6 s đuôi màn kết); không đoạn nào ≥ 4 s; freezedetect 3 s ở render không có. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('dứa ăn lại lưỡi bạn?', 'tấm áo mưa', 'enzim cắt đạm', 'ướp dứa, thịt mềm', 'nóng làm kéo hỏng', 'nướng qua là hết rát', 'Cảm ơn bạn đã xem!', 'THEO DÕI'); nhãn loạt 'Vị giác kỳ lạ #4' đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: kênh bỏ nhãn AI trên video từ 08/12/2026 theo quyết định chủ dự án (không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); khung cuối không có nhãn, đúng quyết định. Chủ dự án tự gắn nhãn AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100 (chấm theo người xem, sau khi chủ dự án chê bản trước).<br>- Nội dung 18/20: một cơ chế giải thích từng bước, mọi phần nối nhân quả, bằng chứng quen với người Việt (ướp thịt bò với dứa), lời hứa ở đầu được trả bằng mẹo nướng. Trừ 2: câu 'enzim cũng là sợi đạm cuộn' hơi trừu tượng.<br>- Hình ảnh 17/20: hình có khối và đổ sáng, một mạch kính lúp liền trên vật thật, lưỡi/dứa/thịt nhận ra ngay. Trừ 3: vẫn là minh hoạ vẽ bằng mã, chưa giống ảnh thật; cảnh kéo duỗi khá đơn giản.<br>- Âm thanh 18/20: −13,9 LUFS, đỉnh −1,4 dBFS; độ to từng đoạn lệch 1,1 LU; không sót chữ. Trừ 2: chủ dự án chưa nghe xác nhận.<br>- Nhịp độ 18/20: 79,7 s, câu trả lời đầu tiên 15,3 s, không đoạn tĩnh ≥ 2,1 s. Trừ 2: không có câu móc giữa video riêng (chuỗi nhân quả tự kéo).<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn loạt, màn kết (đã sửa lỗi nút THEO DÕI bị bẹp phát hiện khi chụp kiểm). Trừ 3: phụ đề hiện 'brô mê lanh' theo phiên âm; vài dòng ngắt giữa cụm.<br>3 việc cải thiện: (1) thêm một câu móc giữa video; (2) phụ đề hiện đúng tên khoa học; (3) tiếp tục nâng chi tiết hình (kết cấu bề mặt). |
