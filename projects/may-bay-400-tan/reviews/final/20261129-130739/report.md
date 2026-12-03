# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-29T13:07:39+07:00 · **Chốt:** 2026-11-29T13:07:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:eae3e4c04945` |
| `09_mix/manifest.json` | `8298f6b1ffa3f7c1` |
| `01_script/script.yaml` | `1bc75f074e2148a0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 57.367s, tiếng 57.366s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 12 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.1 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 12/12 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (206/206 từ, FIN-A08 đạt). Đoạn lặng S03-03 đúng 0,6 s như kịch bản. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (15 khung hình + khung cuối). Mạch đi một chiều: - nghịch lý 400 tấn mà bay được (0–7 s); - cánh cong, chếch lên → bẻ dòng khí xuống → lực nâng (7–19 s); - cùng lực đó là chênh áp suất (20–29 s); - tốc độ x2 → nâng x4 → chạy đà gần 300 km/h → cánh hơn 500 m², 700 kg/m² (29–42 s); - động cơ chỉ đẩy tới (43–47 s) → tóm lại bốn lực (47–53 s) → kết. Chỗ dễ khựng nhất là 7,0 s: phóng từ máy bay vào mặt cắt cánh trừu tượng. Nhãn 'cánh cong, chếch lên' hiện ở 8,3 s và mũi tên gió giúp hiểu ngay, không cần tua lại. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc_manifest/activity: đoạn tĩnh dài nhất 3,13 s (ngưỡng 0,002, chia theo mốc lời mới), không đoạn 4–8 s (nền vàng) hay > 8 s (FIN-A09 đạt). Trước đó render đã bắt đoạn đứng 4,0 s ở S02-01; đã thêm chuyển động gió và dựng lại. Cứ 2–4 s có một thay đổi: cue mới, chuyển cảnh, hoặc hạt khí / vạch đường băng / khí phụt chạy liên tục. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: tiêu đề ba dòng, '400 tấn', 'lực nâng', 'áp suất thấp/cao', 'nhanh x2, nâng x4', 'gần 300 km/h', '1 m² gánh 700 kg', 'Cảm ơn bạn đã xem!' đều đọc rõ trên tấm nền. Nhỏ nhất là 'tốc độ x1/x2' (48 px): đọc được nhưng sát ngưỡng. Không có chữ vẽ sẵn trong SVG (nút ĐĂNG KÝ 64 px trong hình vẫn rõ). Tiếng: master −14,0 LUFS, đỉnh −1,8 dBTP, SFX thấp hơn giọng ≥ 15 dB, nên loa ngoài vẫn nghe rõ lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 57,3 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (where: bottom_edge, DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 86/100. - Nội dung 18/20: đúng theo NASA Glenn (Lift, Bernoulli and Newton, Lift Equation, Turbine) và số liệu Boeing (396,9 t; 524,9 m²). Nói rõ hai cách giải thích là một lực, tránh thuyết sai 'thời gian đi bằng nhau'. Có số cụ thể dễ nhớ (x2 → x4, gần 300 km/h, 700 kg/m²). Trừ 2 vì đơn giản hoá: 'động cơ không nâng' bỏ qua thành phần nhỏ khi ngóc mũi; không nói vì sao khí trên cánh chạy nhanh hơn. - Hình ảnh 17/20: máy bay chung chung nhất quán, mặt cắt cánh NACA chồng khít đường dòng, hạt khí nhanh/chậm minh hoạ đúng ý, Khỉ 3 lần. Trừ 3 vì máy bay mini ở cột x1/x4 và sơ đồ bốn lực nhỏ, đường dòng có gấp khúc nhẹ ở mép trước, vài khung nền xanh đậm khá trống (S02-01-a). - Âm thanh 16/20: giọng AI sạch, đồng nhất (lệch cao độ 1,88 nửa cung), −14 LUFS, 7 SFX đúng lúc. Trừ 4 vì SFX tổng hợp đơn giản, không nhạc nên khô; CTA đọc nhanh (5,26 âm tiết/s). - Nhịp độ 17/20: whoosh móc ở khung 0, đoạn tĩnh dài nhất 3,13 s, nghỉ 0,6–1,0 s giữa câu. Trừ 3 vì lời đầu vào lúc 1,0 s (sau ảnh bìa), video 57,4 s gần trần 60 s. - Hoàn thiện 18/20: vùng an toàn 3 nền tảng, phụ đề ngắt theo hơi thật và không cắt giữa đơn vị, nhãn AI, master trùng byte bản mix. Trừ 2 vì chưa có ảnh bìa và chữ đăng (Tool 11). 3 việc nên cải thiện nhất: (1) phóng to máy bay ở sơ đồ x1/x4 và bốn lực; làm mượt đường dòng ở mép trước; (2) thêm chi tiết phụ cho khung nền xanh đậm; (3) nâng mức SFX hoặc thêm nhạc rất nhẹ (chủ dự án quyết). |
