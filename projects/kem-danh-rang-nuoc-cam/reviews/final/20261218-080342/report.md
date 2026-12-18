# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** kem-danh-rang-nuoc-cam
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-18T08:03:42+07:00 · **Chốt:** 2026-12-18T08:03:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:0b91f9436b91` |
| `09_mix/manifest.json` | `dad2e62128971250` |
| `01_script/script.yaml` | `c767f228585721cb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.9 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 73.433s, tiếng 73.433s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 20 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 2.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | script_diff.md và đối chiếu bằng script: phụ đề khớp kịch bản 293/293 từ, đủ 20 đoạn giọng cùng khoảng ngắt S05-04. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem mobile.png theo thứ tự như người xem: nước cam hoá đắng? → chất tạo bọt → sao đổi vị? → ngọt giảm, đắng tăng → mười nghìn nụ vị giác → tế bào ngọt kém nhạy → rửa trôi lớp đệm → đắng gắt lên → khó chịu thế? → thích ngọt, ghét đắng → ngọt đè đắng → cân lật ngược → ngậm một phút → đường kém ngọt, axit đắng hơn → bưởi cũng vậy → uống trước, chờ một giờ → bảo vệ men răng → không SLS → lạnh mà không lạnh?; mạch ý liền. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | final build: đoạn tĩnh dài nhất 2,1 s, dưới 4 s, không đoạn vàng hay đỏ. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png ở 400 px: mọi nhãn đọc được. Giọng từng đoạn −16,0 đến −16,4 LUFS; master −14,0 LUFS, đỉnh −1,9 dBFS. Chủ dự án nghe lại 'SLS' và ba câu đọc nhanh trên loa điện thoại. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Chủ dự án quyết định từ 08/12/2026 không đóng nhãn trong video; tự bật khai báo nội dung AI trên từng nền tảng khi đăng. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Chấm theo người xem — Nội dung 18/20 (đúng bốn tầng của loạt, trả lời ở 9 s, thí nghiệm có số liệu, mẹo răng miệng có nguồn ADA); Hình ảnh 16/20 (cốc cam và bồn rửa mặt rõ; tế bào ngọt mờ trông như xám, khó nhận ra 'ngọt'; cân hai khối chưa có nhãn hình); Âm thanh 17/20 (độ to đều, SFX thấp hơn giọng 14–28 dB); Nhịp 18/20 (21 khung trong 73 s, tĩnh dài nhất 2,1 s); Hoàn thiện 17/20 (mặt nhăn lớn ở S03-01 đơn giản). Tổng 86/100. Cải thiện: thêm biểu tượng cục đường và giọt đắng lên hai khối cân; giữ màu cam khi tế bào ngọt mờ đi; vẽ mặt người biểu cảm hơn. |
