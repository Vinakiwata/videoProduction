# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-12-04T16:10:20+07:00 · **Chốt:** 2026-12-04T16:10:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:2fc218e14db4` |
| `09_mix/manifest.json` | `a0bae31952061b72` |
| `01_script/script.yaml` | `2db70f5d247c67e5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -13.9 LUFS (mục tiêu -14±1), đỉnh thực -1.8 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 56.467s, tiếng 56.466s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 13 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.7 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 13/13 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (225/225 từ, FIN-A08 đạt). Không bìa tĩnh: phụ đề đầu tiên bắt đầu từ khung 0 cùng lời. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png và mobile.png (15 khung hình + khung cuối). Mạch đi một chiều: móc 'Hai mươi phút đạp xe có thể giúp bạn học nhanh hơn' ngay khung 0 trên cảnh đạp xe chuyển động (0–3,3 s); 'khoa học đo được' (3,3–6,4 s); cơ chế: máu và ô xy, BDNF, kết nối mới (6,4–20 s); ba thí nghiệm: đi bộ 20 phút → đọc hiểu, chạy nước rút → từ mới nhanh hơn 20%, đạp sau 4 tiếng → nhớ lâu hơn (20–36 s); công thức đạp 20 phút rồi học, vẫn nói được, sáng học chiều đạp, mỗi người một khác (36–50 s); CTA 'mai thử không?' + bong bóng '20 phút' + màn kết (50–56,5 s). Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: một nền vàng 4,7 s (26,0–30,7 s, khung hai thanh 'học từ mới nhanh hơn 20%': chỉ chấm chạy và cờ nhỏ đổi, lời vẫn đọc liên tục) — không đoạn nào > 8 s (FIN-A09 đạt). Đoạn thấp khác: 11,5–15,4 s (BDNF, giọt rơi nhỏ) 3,9 s. RND-A04 freezedetect −60 dB, d=2: chỉ một đoạn 2,97 s ở 27,87 s, dưới 4 s (FIN-A05 đạt). |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: mọi chữ trên tấm nền đọc rõ ('đạp xe 20 phút: não bật chế độ học', 'khoa học đo được', 'máu và ô xy lên não', 'BDNF: phân bón cho não', 'kết nối mới để ghi nhớ', '20 phút đi bộ nhanh', 'tập trung hơn, đọc hiểu tốt hơn', 'học từ mới nhanh hơn 20%', 'đạp sau 4 tiếng: nhớ lâu hơn', 'đạp 20 phút rồi học', 'vẫn nói được', 'sáng học, chiều đạp', 'mỗi người một khác', 'mai thử không?', '20 phút', 'Cảm ơn bạn đã xem!', 'THEO DÕI'). Nhỏ nhất: nhãn 48 px 'nghỉ', 'đi bộ', 'chạy nước rút', 'sáng', 'chiều' — đọc được nhưng nhỏ; icon mũi tên sách→xe→não ở khung 4 tiếng nhỏ. Tiếng: master −13,9 LUFS, đỉnh −1,8 dBFS, LRA 3,0 LU; SFX thấp hơn giọng 19–26 dB khi trùng lời. |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 56,4 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 86/100.<br>- Nội dung 18/20: 7 nguồn (Hillman 2009, Winter 2007, van Dongen 2016, Kuhne 2021, Ferris 2007, Frontiers Mol Neurosci 2023, American University); ba thí nghiệm cụ thể có con số; công thức làm được ngay ('vẫn nói được'); có câu giữ chừng mực 'mỗi người một khác'. Trừ 2: thí nghiệm đi bộ là đi bộ nhanh, không phải đạp xe (lời nói rõ nhưng tiêu đề nghiêng về đạp xe); BDNF giản lược thành 'phân bón'.<br>- Hình ảnh 17/20: khung 0 là cảnh đạp xe động có chữ móc và bong bóng não, làm luôn ảnh bìa; bạn nhỏ xuất hiện lại ở bàn học và cảnh kết, Khỉ 3 lần. Trừ 3: nửa dưới các khung sơ đồ (S01-02 đến S04-02) trống nhiều; khung 4 tiếng có icon nhỏ; hai thanh 'nhanh hơn 20%' ít nói bằng hình.<br>- Âm thanh 18/20: giọng Xuân Vĩnh vào ngay 0,02 s, −13,9 LUFS, 4 SFX đúng sự kiện. Trừ 2: chỉ kiểm bằng đo (đỉnh âm tiết, mép), chủ dự án cần nghe ngữ điệu câu móc; 1–32 s không có tiếng động nào.<br>- Nhịp độ 16/20: 56,5 s (mục tiêu 55 s, +3%), móc trong 2 giây đầu, CTA ở 50 s. Trừ 4: một đoạn ít chuyển động 4,7 s (26,0–30,7 s) và 3,9 s (11,5–15,4 s) đúng vùng người xem Shorts hay lướt đi.<br>- Hoàn thiện 17/20: lint mọi công đoạn sạch, phụ đề khớp từng chữ, nhãn AI có mặt, phụ đề tiếng Anh. Trừ 3: luật móc 2 giây mới kiểm bằng code tay (script_hook), chưa nằm trong checklist.<br>Ba việc nên cải thiện nhất: (1) mỗi khung sơ đồ cần một chuyển động lớn trong 2 giây đầu (thanh chạy đua, giọt BDNF rơi to hơn) để không có đoạn ít chuyển động > 3 s; (2) dùng nửa dưới khung sơ đồ (đưa hình xuống giữa, hoặc thêm Khỉ phản ứng); (3) thêm 1–2 SFX nhẹ ở đoạn 5–30 s để giữ tai người nghe. |
