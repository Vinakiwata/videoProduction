# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-09T22:49:20+07:00 · **Chốt:** 2026-12-09T22:49:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:7ef501f7b9a6` |
| `09_mix/manifest.json` | `ea49e74c1c2c5b4f` |
| `01_script/script.yaml` | `2e1f17ebec6adda4` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.4 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 39.867s, tiếng 39.866s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 13 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.2 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 13/13 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (160/160 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (13 khung hình + khung cuối). Mạch một chiều: móc 'Gấu nước sống sót được ngoài không gian' ngay khung 0 trên gấu nước giữa vũ trụ (0–1,7 s); bé hơn hạt cát (2,0–4,5 s); gấu nước là gì, ở ngay ngoài sân (4,8–11,2 s); móc giữa bài 'làm sao chúng sống được ngoài vũ trụ?' (11,5 s); thí nghiệm 2007, 10 ngày chân không, nhỏ nước tỉnh lại, bí mật co thành viên, đông đá 30 năm — trả lời móc (13,9–30,4 s); mời bình luận siêu năng lực, tập sau tôm tít, theo dõi để không lỡ tập sau (30,7–39,9 s). |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn tĩnh dài nhất 3,2 s (21,0–24,2 s, cảnh nhỏ nước có giọt rơi nhún) — không nền vàng hay đỏ (FIN-A09 đạt). freezedetect −60 dB, d=2: không có đoạn nào ≥ 2 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('sống sót ngoài vũ trụ!', 'Động vật kỳ lạ #1', 'bé hơn hạt cát', 'chưa tới 1 mm 8 chân', 'rêu ngoài sân', 'sống sao được?', '2007: bay lên vũ trụ', '10 ngày chân không', 'nhỏ nước: tỉnh lại!', 'co thành viên', 'đông đá 30 năm', 'siêu năng lực nào?', 'tập sau: tôm tít', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất là nhãn loạt 48 px vẫn đọc được. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trên hình, trong mô tả và khai báo từ 08/12/2026 13:31 (kênh không còn brand.ai_disclosure, DSN-A12 tự bỏ qua); chủ dự án tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Khung cuối 39,8 s chỉ có logo, lời cảm ơn và nút THEO DÕI. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 89/100.<br>- Nội dung 18/20: 5 nguồn (bài gốc Current Biology 2008, ESA, Scientific American, Cell Press, Viện Nghiên cứu Địa cực Nhật Bản); thí nghiệm thật đầy bất ngờ; gắn với đời thường (rêu ngoài sân); hai điều kinh ngạc nối nhau (vũ trụ, đông đá 30 năm). Trừ 2: chưa nói rõ tia vũ trụ làm nhiều con chết (chỉ nói 'nhiều con tỉnh lại').<br>- Hình ảnh 18/20: khung 0 gấu nước hoạt hình lớn chiếm gần nửa khung, chữ 4 từ 80 px; gấu nước dễ thương, không ghê; xen cảnh và sơ đồ, không quá 2 sơ đồ liền nhau; Khỉ 3 lần. Trừ 2: bộ đồ phi hành gia trong sơ đồ hạt cát nhỏ, khó nhận ra.<br>- Âm thanh 18/20: −14,0 LUFS, LRA 2,4; giọng 34,3 s không phải tăng tốc, độ trải cao độ 1,76 nửa cung; SFX thấp hơn lời ≥ 16 dB. Trừ 2: chưa nghe bằng tai ('mi li mét' cần chủ dự án nghe).<br>- Nhịp độ 18/20: 39,9 s trong khung 35–42 s; móc giữa bài ở 11,5 s (sát mốc 12 s), trả lời 13,9–30,4 s; đổi hình 2,0–3,7 s ở 11 giây đầu. Trừ 2: khung tàu vũ trụ dài 4,0 s.<br>- Hoàn thiện 17/20: phụ đề khớp 100%, lint sạch, mở loạt mới có số tập và lời kêu gọi gắn tập sau. Trừ 3: chưa thử trên điện thoại thật; khung đầu S01-02 trống 1 khung trước khi sơ đồ hiện.<br>3 việc nên cải thiện: (1) vẽ bộ đồ phi hành gia to và rõ hơn trong sơ đồ so sánh; (2) cho sơ đồ hiện ngay từ khung đầu khi cắt cứng ở 10 giây đầu; (3) theo dõi số đăng ký mới của tập 1 loạt Động vật kỳ lạ để so với bạch tuộc. |
