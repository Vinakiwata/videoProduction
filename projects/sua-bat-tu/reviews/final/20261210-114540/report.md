# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** sua-bat-tu
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-10T11:45:40+07:00 · **Chốt:** 2026-12-10T11:45:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:069242db44ca` |
| `09_mix/manifest.json` | `a48e9f794679a855` |
| `01_script/script.yaml` | `4616102df6533960` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.6 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 106.133s, tiếng 106.133s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 30 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 30/30 mục; phụ đề master trùng từng chữ với 01_script/script.yaml (432/432 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (30 khung hình + khung cuối). Mạch một chiều: móc 'Có loài sứa không bao giờ chết vì già' trên sứa lớn ngay khung 0 + leo thang 'quay ngược về thời bé' (0–5,6 s); bể sứa, nhỏ hơn móng tay út, dạ dày đỏ, ăn phù du (5,7–19,8 s); vòng đời một chiều → móc 1 'nó làm gì khác?' (19,9–29,0 s), trả lời trong 5 s: co thành cục tròn → polyp → sứa mới giống hệt gen, lặp mãi mãi (29,1–45,0 s); tế bào tự đổi nghề, cực kỳ hiếm → móc 2 'ai phát hiện?' (45,0–55,6 s), trả lời: lọ polyp 1980s bị quên → tự biến ngược (55,7–63,2 s); điều kinh ngạc nửa sau: giải mã gen 2022, gấp đôi gen sửa ADN, hiểu thêm lão hoá (63,3–79,5 s); móc 3 'sống mãi?' → vẫn chết được vì cá ăn, chỉ không chết vì già (79,6–86,9 s); lan theo tàu biển, giống hệt gen khắp nơi (87,0–95,4 s); hỏi bình luận 'bạn muốn về mấy tuổi?', teaser gấu túi, theo dõi để không lỡ tập sau (95,5–106,1 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 3,7 s (56,0–59,7 s, phòng thí nghiệm có người đứng nói) — không nền vàng hay đỏ (FIN-A09 đạt). Lần dựng trước có 4,5 s ở 91,0–95,5 s (sứa khắp nơi) và 4,1 s ở sơ đồ cột → đã tăng chuyển động ở 06 và dựng lại 07–10. freezedetect n=0,002 d=3: không có đoạn nào. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('không chết vì già!', 'Động vật kỳ lạ #3', 'nhỏ hơn móng tay út', 'dạ dày đỏ, 90 xúc tu', 'nó làm gì khác?', '1,5 ngày: thành polyp', 'tế bào tự đổi nghề', 'ai phát hiện?', '1980s: nuôi rồi quên', '2022: giải mã gen', 'gấp đôi gen sửa ADN', 'vẫn chết được', 'giống hệt gen, khắp nơi', 'bạn muốn về mấy tuổi?', 'tập sau: gấu túi', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn loạt 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 106,1 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 19/20: 7 nguồn từ 6 nơi (đã bỏ một mục trùng có link sai) (Natural History Museum London, AMNH, Boero — Royal Society of Biology, Pascual-Torner et al. PNAS 2022, Phys.org, Smithsonian); 3 ý chính với 3 câu hỏi móc, mỗi câu trả lời trong ≤ 5 s; nói rõ giới hạn 'vẫn chết được'. Trừ 1: 'gấp đôi gen' là đơn giản hoá (nhiều bản sao gen sửa ADN và bảo vệ).<br>- Hình ảnh 18/20: sứa vẽ thật (chuông trong suốt, dạ dày đỏ cam, xúc tu trắng), sơ đồ không quá 2 liền nhau, Khỉ 3 lần. Trừ 2: người và phòng thí nghiệm còn phẳng, cảnh 56–60 s ít chuyển động (3,7 s).<br>- Âm thanh 17/20: −14,0 LUFS, LRA 2,8 LU, SFX thấp hơn giọng ≥ 18 dB. Trừ 3: cao độ giọng lệch 3,29 nửa cung giữa các đoạn, S02-07 (câu hỏi 1) thấp 108,5 Hz — chủ dự án nghe lại.<br>- Nhịp độ 17/20: 106,1 s trong khung 90–120 s, câu hỏi móc ở 26,2 / 53,4 / 79,6 s (mỗi ~27 s), đổi hình trung bình 3,5 s. Trừ 3: đoạn 45–55 s nhiều thông tin liên tiếp.<br>- Hoàn thiện 18/20: phụ đề khớp 432/432 từ, ngắt dòng đúng cụm, màn kết đủ. Trừ 2: phụ đề tiếng Anh chưa kiểm bằng người bản ngữ.<br>Ba việc nên cải thiện: (1) đồng đều cao độ giọng, tạo lại câu lệch; (2) thêm chuyển động cho cảnh có người đứng nói; (3) chèn một hình 'dừng thở' sau cụm thông tin dày 45–55 s. |
