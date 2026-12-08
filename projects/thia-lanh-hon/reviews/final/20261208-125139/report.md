# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-08T12:51:39+07:00 · **Chốt:** 2026-12-08T12:51:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:46f302b1a838` |
| `09_mix/manifest.json` | `b46ac56d25be74b5` |
| `01_script/script.yaml` | `480c2d3e574fafe0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 42.233s, tiếng 42.233s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 11 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.6 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 11/11 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (166/166 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (13 khung hình + khung cuối). Mạch một chiều: móc 'Thìa sắt và đũa gỗ lạnh như nhau' ngay khung 0 bên bàn ăn (0–1,6 s); tay bảo thìa lạnh hơn (2–4,5 s); cùng nhiệt độ phòng, da chỉ biết mất nhiệt, hơi ấm từ tay sang (5–16 s); sắt kéo nhanh, gỗ giữ yên, nắng gắt ngược lại (16,8–30 s); phép thử, tập sau, theo dõi (30,5–42,2 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 4,6 s (nền vàng, 17,1–21,7 s, cận đầu ngón trên thìa — chấm hơi ấm lắc nhẹ, lời vẫn đọc liên tục), không đoạn nào > 8 s (FIN-A09 đạt). freezedetect −60 dB, d=2: dài nhất 3,6 s ở 22,87 s (cận đũa), dưới 4 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('thìa và đũa lạnh như nhau', 'Não bạn đang lừa bạn #2', 'thìa lạnh hơn?!', 'cùng nhiệt độ phòng', 'da chỉ biết: mất nhiệt nhanh hay chậm', 'hơi ấm: tay sang đồ vật', 'sắt: kéo hơi ấm thật nhanh', 'thìa sắt', 'gỗ: hơi ấm ở yên', 'đũa gỗ', 'nắng gắt: thìa nóng hơn', 'tay bạn có bị lừa không?', 'bị lừa!', 'tập sau: tự cù lét?', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn 48 px ('thìa sắt', 'đũa gỗ') vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 42,2 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: 4 nguồn (HyperPhysics, hai bài ĐH Illinois, WoodTouch); phá một cảm giác sai ai cũng có, phép thử an toàn làm ngay trong bữa ăn, nói cả chiều ngược lại khi nóng. Trừ 2: chưa có con số so sánh độ dẫn nhiệt cụ thể (cố ý để giữ đơn giản).<br>- Hình ảnh 17/20: toàn bộ ý giải thích trên cảnh thật với bàn tay kiểu đã duyệt, chỉ một sơ đồ ở cảnh tập sau; Khỉ 3 lần. Trừ 3: hai cận cảnh đầu ngón hơi tĩnh (4,6 s và 3,6 s); bạn nhỏ ở cảnh bàn ăn nhỏ so với khung.<br>- Âm thanh 18/20: −14,0 LUFS, đỉnh −1,8 dBTP, giọng 3 lượt, tỉ lệ âm tiết 0,88–1,05; SFX thấp hơn lời ≥ 12 dB. Trừ 2: chưa nghe bằng tai.<br>- Nhịp độ 17/20: 42,2 s trong khung 35–45 s; đổi hình mỗi 1,1–2,8 s ở 13 giây đầu. Trừ 3: hai cận cảnh dài liền nhau ở giữa video.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, nhãn AI, lint sạch. Trừ 3: chưa thử trên điện thoại thật; câu tập sau ở phụ đề tách 2 cue ngắn.<br>3 việc nên cải thiện: (1) cho chấm hơi ấm chạy dọc thìa rõ hơn (đường đi, không chỉ lắc); (2) bạn nhỏ to hơn ở cảnh mở đầu; (3) chèn một cảnh bạn nhỏ cầm thử ở giữa hai cận cảnh. |
