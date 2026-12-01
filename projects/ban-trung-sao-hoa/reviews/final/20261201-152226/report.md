# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-01T15:22:26+07:00 · **Chốt:** 2026-12-01T15:22:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:3770d053ef05` |
| `09_mix/manifest.json` | `9133559dde893fd2` |
| `01_script/script.yaml` | `c7484a1859560bd0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 111.400s, tiếng 111.400s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 25 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.9 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 25/25 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (438/438 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (26 khung hình + khung cuối). Mạch đi một chiều: móc — 24 km/giây, chưa đầy 9 phút băng qua Trái Đất, vẫn hạ cánh trúng hố 45 km, làm sao? (0–13 s); bí mật 1 cùng chạy — Trái Đất gần 30 km/giây, tên lửa đã chạy sẵn, ném bóng trên xe khách, đẩy thêm rồi thả trôi, chỉ thêm khoảng 3 km/giây (13–39 s); bí mật 2 ngắm trước — không ngắm chỗ đang đứng, ngắm chỗ sẽ tới, chuyền bóng, không bay thẳng, tắt máy, 472 triệu km / 203 ngày, đi trước 45° / 26 tháng (39–72 s); bí mật 3 nắn đường — ăng ten, tín hiệu hơn 2 phút, 3 lần nắn, vùng hạ cánh chừng 8 km, Sao Hỏa đuổi kịp tàu (72–98 s); kết — ba thẻ, câu hỏi bình luận, màn kết (98–111,4 s). Huy hiệu 1–2–3 giúp người xem biết đang ở bí mật nào. Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,9 s (16,7–20,6 s, câu 'Trái Đất lao quanh…' — hai hành tinh vẫn quay chậm), kế đến 3,3 s và 3,0 s; không đoạn nào ≥ 4 s. Lần QC đầu đo ba đoạn 4,0–5,3 s (khung không bay thẳng, thanh tốc độ, ăng ten) → đã thêm chuyển động có nghĩa (dấu X nhấp nháy, chấm tàu to hơn, tàu trên thanh nhích, sóng ăng ten dày hơn), render và mix lại, rồi đo lại. FIN-A09 và RND-A04 đạt. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('24 km mỗi giây', 'chưa đầy 9 phút', 'hố rộng 45 km', 'làm sao bắn trúng?', 'cùng chạy', 'Trái Đất: gần 30 km/giây', 'tên lửa đã chạy sẵn', 'như ném bóng trên xe', 'chỉ cần đẩy thêm', 'chỉ thêm khoảng 3 km/giây', 'bí mật 2: ngắm trước', 'ngắm chỗ nó sẽ tới', 'như chuyền bóng', 'không bay thẳng: lượn nửa elip', 'tắt máy, Mặt Trời uốn cong', '472 triệu km', '203 ngày', 'đi trước 45°', '26 tháng một lần', 'nắn đường', 'ăng ten theo dõi', 'tín hiệu: hơn 2 phút', '3 lần nắn đường', 'vùng hạ cánh: chừng 8 km', 'Sao Hỏa đuổi kịp tàu!', ba thẻ, 'bạn sẽ gửi gì?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'Trái Đất: 30', '+ 3' — vẫn đọc được. Huy hiệu số và các bạn nhỏ rõ mặt ở 400 px. Tiếng: master −13,9 LUFS, đỉnh thực −1,8 dBFS, LRA 2,8 LU; SFX thấp hơn giọng 12–25 dB khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 111,4 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: trả lời đúng câu hỏi tiêu đề bằng ba bí mật dễ nhớ (cùng chạy, ngắm trước, nắn đường), mỗi bí mật một ví dụ đời thường (ném bóng trên xe khách, chuyền bóng) và số liệu thật của Perseverance; gỡ hiểu lầm bay thẳng; cú lật cuối có nguồn (Sao Hỏa đuổi kịp tàu); 16 nguồn chủ yếu NASA/JPL. Trừ 1: câu 'chưa đầy 9 phút' là phép tính từ số NASA, không có nguồn trực tiếp ghi sẵn.<br>- Hình ảnh 17/20: 8 cảnh, bốn bạn nhỏ dễ thương, hệ Mặt Trời quay thật, lớp phủ khớp toạ độ chính xác, Khỉ 3 lần. Trừ 3: khung thanh tốc độ và ba thẻ còn trống phần dưới; tàu và Sao Hỏa ở khung đuổi kịp hơi nhỏ trên điện thoại; ăng ten vẽ còn đơn giản.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng đều (độ lệch cao độ 1,47 nửa cung), −13,9 LUFS, SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; S03-01 đếm âm tiết thấp (0,77) cần chủ dự án nghe lại.<br>- Nhịp độ 18/20: 111,4 s sát mục tiêu 110 s, không đoạn nào ít chuyển động ≥ 4 s, cứ 2–4 s có thay đổi. Trừ 2: phần bí mật 2 dài nhất (33 s) với nhiều khung cùng nền sơ đồ quỹ đạo.<br>- Hoàn thiện 18/20: phụ đề khớp 100% (sửa 5 cụm ngắt bằng luật mới có test), chữ xuống dòng cố định, nhãn AI, màn kết, 1080×1920. Trừ 2: vài chữ vào sớm hơn lời 0,5–1,5 s ('làm sao bắn trúng?', '203 ngày').<br>Ba việc nên cải thiện: (1) phóng to tàu và Sao Hỏa ở khung đuổi kịp, lấp phần dưới khung thanh tốc độ; (2) xen một cảnh có người vào giữa chuỗi khung sơ đồ quỹ đạo của bí mật 2; (3) chủ dự án nghe kiểm S03-01. |
