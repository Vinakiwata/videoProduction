# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-22T16:22:36+07:00 · **Chốt:** 2026-12-22T16:23:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:d5aca7759f18` |
| `09_mix/manifest.json` | `3dede5505babfc95` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -2.2 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 68.667s, tiếng 68.666s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 13 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md: KHỚP 13/13 đoạn giọng; phụ đề master 270 từ = kịch bản 270 từ, không thiếu hay thừa câu nào. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem contact.png (mỗi 2 s) và mobile.png (17 khung) như người xem: mạch đi một chiều câu hỏi → xanh quanh năm → biểu tượng sự sống → vở kịch → hội nghề → Strasbourg 1539 → Freiburg 1554 → truyền thuyết Luther → ít cơ sở lịch sử → Windsor 1848 → bản đồ → báo → chốt → màn kết. Mỗi mốc lịch sử có nhãn năm trên màn hình. Không có chỗ phải tua lại; chỗ dễ lạc nhất là S03-02 (8,3 s, nhiều tên vùng) đã có nhãn 'Livonia: nay là Estonia, Latvia'. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | activity.png: không có đoạn đỏ (> 8 s). Ba đoạn vàng 4–8 s với ngưỡng 0,002: 0–4,2 s (cây mở đầu đung đưa và đèn nhấp nháy, lời câu hỏi chạy), 8,5–12,6 s (vòng biểu tượng quay chậm, nhãn ba nền văn hoá vào ở 9 s), 33,5–37,6 s (rừng Freiburg, biển cấm đã bật lên ở 33 s, chim và mây trôi nhẹ). Các đoạn này vẫn có thông tin mới trong lời; RND-A04 (freezedetect -60 dB, 4 s) đạt. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi nhãn đọc được, kể cả nhãn nhỏ nhất 'London Illustrated News' và 'Ai Cập, Trung Quốc, Do Thái' (48 px gốc); dấu tiếng Việt rõ. Tiếng: -14,0 LUFS, đỉnh -2,2 dBFS, LRA 2,3 LU, giọng hẹp dải động nên nghe đều ở âm lượng thấp; SFX thấp hơn giọng ≥ 14 dB. Chưa nghe bằng tai: chủ dự án nghe lại bản cuối trên điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng (nhắc trong báo cáo giao gói). |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Tổng 86/100. Nội dung 18/20: 9 khẳng định lịch sử đều có nguồn (NatGeo, HISTORY, Christianity Today, Britannica, Live Science), phân biệt rõ truyền thuyết Luther với sử liệu; trừ 2 vì mở đầu là câu hỏi chung, chưa có chi tiết bất ngờ để móc. Hình ảnh 17/20: 6 cảnh vẽ như thật (rừng đông, quảng trường nhà khung gỗ, Strasbourg một tháp nhọn, rừng Freiburg có gốc chặt, rừng đêm có nến, Windsor có cửa sổ sáng cây thông), bản đồ theo đường bờ thật; trừ 3 vì các khung minh hoạ trên nền xanh (biểu tượng, sách, báo) còn đơn giản và cây mở đầu chỉ chiếm khoảng nửa khung. Âm thanh 17/20: -14,0 LUFS, giọng đồng đều (lệch cao độ 0,83 nửa cung), câu hỏi mở đầu lên giọng; trừ 3 vì chưa nghe bằng tai các tên tiếng Anh (London Illustrated News, Estonia, Latvia, Canada) và chỉ có 4 SFX. Nhịp độ 16/20: 68,7 s, dài hơn mục tiêu 60 s khoảng 14%; ba đoạn chuyển động nhẹ 4–4,2 s (0 s, 8,5 s, 33,5 s). Hoàn thiện 18/20: phụ đề khớp 13/13, ảnh bìa có câu hỏi và Khỉ, màn kết đủ logo, lời cảm ơn, nút THEO DÕI. Ba việc nên cải thiện: (1) mở đầu bằng chi tiết bất ngờ (vd. 'Năm 1554, một thành phố cấm chặt cây thông') thay vì câu hỏi chung; (2) viết cách đọc cho mọi tên tiếng Anh trong meta.pronunciation hoặc thay bằng tên Việt hoá; (3) cho khung minh hoạ trên nền xanh một chuyển động lớn hơn (vật đổi chỗ) để không còn đoạn 4 s nhẹ. |
