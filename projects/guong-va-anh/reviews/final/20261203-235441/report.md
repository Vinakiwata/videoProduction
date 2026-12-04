# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** guong-va-anh
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-03T23:54:41+07:00 · **Chốt:** 2026-12-03T23:55:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:f5e1e1f128a1` |
| `09_mix/manifest.json` | `44cd46be27dd38de` |
| `01_script/script.yaml` | `6ef77a96877c616c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.7 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 122.167s, tiếng 122.166s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 24 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.8 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 24/24 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (486/486 từ, FIN-A08 đạt). Ảnh bìa S01-00 1 giây không phụ đề. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (35 khung hình + khung cuối). Mạch đi một chiều với câu nhử giữ người xem: trải nghiệm quen + câu hỏi + lời hứa 'lý do thứ ba bất ngờ' (0–11,4 s); lý do 1 gương lật, giơ tay, mặt không đối xứng, chi tiết đổi bên (12,2–31,7 s); câu nhử 'lật thôi, sao lạ?', thí nghiệm 1977 (32,5–53,8 s); lý do 2 điện thoại, 30 cm, mũi rộng hơn khoảng 30%, để xa phóng to, bẫy camera trước (54,6–84,2 s); lý do 3 não tô đẹp mặt mình, thí nghiệm 2008, lời an ủi (85,0–108,0 s); phép thử lật ảnh, bình luận, màn kết (108,8–122,2 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,8 s (60,4–64,2 s, đầu nghiêng có tia nhấp nháy) và 3,3 s (72,3–75,6 s, để xa rồi phóng to) — không có nền vàng 4–8 s, không đoạn nào > 8 s (FIN-A09 đạt). RND-A04 (freezedetect −60 dB): không đoạn đứng hình nào ≥ 2 s trên bản render cuối (bản đầu bị bắt 4,23 s, đã sửa ở cổng 06). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('gương: khá ổn', 'nhìn ảnh: hơi lạ, hơi lệch?', 'đâu là mặt thật?', 'gương lật!', 'không ai đối xứng hoàn toàn', '4 chi tiết lệch', 'đổi bên hết!', 'người khác thấy chiều không lật', 'não thích cái quen', 'mình: ảnh lật / bạn bè: ảnh thật', 'tự chụp: gần 30 cm', '30 cm: mũi rộng hơn khoảng 30%', 'chụp xong: ảnh bị lật lại', 'phần đông chọn bản đẹp hơn', 'không phải bạn xấu đi', 'gương hay ảnh?', 'Cảm ơn bạn đã xem!'). Nhỏ nhất: nhãn 48 px 'tay phải', 'tay trái?', 'ảnh thật', 'ảnh lật', '30 cm', '1,5 m', 'kém hơn', 'mặt thật', 'đẹp hơn' — đọc được nhưng nhỏ. Kẹp tóc và nốt ruồi đổi bên nhận ra được ở 400 px; khuôn mặt icon trong dãy mặt và hai tấm ảnh nhỏ. Tiếng: master −13,9 LUFS, đỉnh −1,7 dBFS, LRA 3,4 LU; SFX thấp hơn giọng 17–22 dB khi trùng lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 122,1 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 18/20: ba lý do đều có nguồn bình duyệt (JPSP 1977, JAMA Facial Plastic Surgery 2018, PSPB 2008, Frontiers 2010); ba phép thử người xem tự làm; lời hứa đầu được trả ở lý do 3; kết an ủi tích cực về ngoại hình. Trừ 2: phần camera trước chỉ dựa trên một trang công nghệ; ý gương 'lật trái phải' giản lược (không nói lật trước sau).<br>- Hình ảnh 17/20: một bạn nhỏ xuyên suốt có chi tiết lệch rõ, cắt mặt gương → mặt thật cho thấy ngay chi tiết nhảy bên; Khỉ 3 lần. Trừ 3: khuôn mặt icon trong dãy mặt và hai tấm ảnh nhỏ trên điện thoại; dãy 'kém hơn → đẹp hơn' khác nhau ít, phải dựa vào nhãn; nửa dưới nhiều khung sơ đồ còn trống.<br>- Âm thanh 17/20: giọng Xuân Vĩnh đồng nhất (trải 1,2 nửa cung), −13,9 LUFS, 6 SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo; câu nhử S03-01 cần chủ dự án nghe ngữ điệu; phần giữa 1–49 s và 68–116 s không có tiếng động.<br>- Nhịp độ 17/20: 122,2 s (mục tiêu 110 s, +11%), câu nhử đặt đều, không đoạn tĩnh ≥ 4 s. Trừ 3: dài hơn mục tiêu; lý do 2 dài 30 s, dài nhất bài.<br>- Hoàn thiện 18/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI có mặt. Trừ 2: phải render hai lần vì khung so mũi đứng hình 4,23 s ở bản đầu.<br>Ba việc nên cải thiện nhất: (1) phóng to khuôn mặt trong sơ đồ (dãy mặt, hai tấm ảnh) và làm khác biệt 'kém hơn/đẹp hơn' rõ hơn; (2) rút gọn lý do 2 để về gần 110 s; (3) render thử từng đoạn sơ đồ trước khi render toàn bài để bắt khung tĩnh sớm. |
