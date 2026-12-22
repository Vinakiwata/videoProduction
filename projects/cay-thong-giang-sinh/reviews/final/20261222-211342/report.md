# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-22T21:13:42+07:00 · **Chốt:** 2026-12-22T21:13:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:dd9b22ab0d6c` |
| `09_mix/manifest.json` | `87260cef37b88c7f` |
| `01_script/script.yaml` | `c597754945d4855b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.3 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 65.300s, tiếng 65.300s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 14 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md KHỚP 14/14 đoạn giọng; 255 từ phụ đề = 255 từ kịch bản. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png như người xem: móc (Luther phát minh? + con dấu) → thành phố cấm chặt thông → lời hứa sân khấu → kịch treo táo → xanh giữa mùa đông → hội thợ → Strasbourg 1539 → Freiburg 1554 → 'Còn chuyện Luther?' → con dấu lên sách → báo Luân Đôn 1848 → Windsor → bản đồ → chốt → kết. Câu móc được khép lại ở 43,5 s và 55,8 s; không chỗ phải tua lại. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không đoạn vàng hay đỏ; đoạn tĩnh dài nhất 3,8 s. Đổi khung ở 0; 3,97; 7,50; 12,03; 17,30; 23,03; 27,43; 31,80; 36,93; 41,60; 43,47; 44,07; 48,57; 52,53; 55,83; 60,37 s, mỗi 3–6 s một hình mới; sân khấu 7,5–17,3 s đã tăng chuyển động. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png 400 px: mọi nhãn đọc được, kể cả 'cây thông treo táo', 'thời trung đại' (56 px) và chữ con dấu. Tiếng -14,0 LUFS, đỉnh -2,3 dBFS, LRA 2,1 LU; SFX thấp hơn giọng ≥ 19 dB. Giọng ở tốc độ gốc 1,04, không còn kéo 1,10–1,21 như bản trước. Chủ dự án nghe lại trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 89/100. Nội dung 19/20: mở bằng phá một niềm tin phổ biến (Luther) và điều lạ thứ hai trong 7 s, lời hứa trước giây 10, móc lại giữa video; 8 nguồn, sửa tên báo sai của bản trước; trừ 1 vì nửa sau (1848, lan sang Mỹ) ít bất ngờ hơn. Hình ảnh 17/20: 6 cảnh như thật, con dấu làm điểm nhấn xuyên suốt; trừ 3 vì khung sách, báo, bản đồ trên nền xanh còn đơn giản. Âm thanh 18/20: giọng tốc độ gốc đồng đều, chọn 1 trong 4 lượt, bỏ hai lượt có tiếng hít thở đầu câu, không còn tên tiếng Anh tự đọc; trừ 2 vì chưa nghe bằng tai. Nhịp độ 18/20: 65,3 s, không đoạn tĩnh > 3,8 s, mỗi 3–6 s một hình mới; trừ 2 vì dài hơn 60 s mục tiêu 9%. Hoàn thiện 17/20: phụ đề khớp 14/14, ảnh bìa có câu móc và con dấu; trừ 3 vì ảnh bìa thu nhỏ chữ câu hỏi còn nhỏ. Ba việc nên cải thiện: (1) chữ câu móc trên ảnh bìa to hơn (≥ 96 px); (2) khung minh hoạ trên nền xanh nên có cảnh nền thật; (3) nửa sau cần thêm một điều bất ngờ để giữ người tới cuối. |
