# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-30T14:20:50+07:00 · **Chốt:** 2026-11-30T14:21:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:54dd8450367e` |
| `09_mix/manifest.json` | `e568413dd424a5cd` |
| `01_script/script.yaml` | `87243fec5835333a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 95.900s, tiếng 95.900s, lệch 0.000s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 19 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 3.9 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 19/19 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (358/358 từ, FIN-A08 đạt), kể cả câu mở đã sửa theo kiểm chứng 'con tàu thép chở đầy hàng, nặng hơn hai trăm nghìn tấn'. Ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (23 khung hình + khung cuối). Mạch đi một chiều:<br>- móc: đinh thép chìm — tàu chở đầy hàng hơn 200.000 tấn = 500 máy bay 400 tấn vẫn nổi — bí mật trong thân tàu, cuối video là lúc tàu chìm (0–17 s);<br>- cơ chế: tàu chiếm chỗ đẩy nước dạt → nước đẩy ngược lên → Ác-si-mét: lực đẩy = sức nặng nước bị chiếm chỗ → chìm dần tới khi hai lực bằng nhau (17–37 s);<br>- phép tính: 195.000 m³ = 78 bể bơi → khối thép đặc 29 m chìm → thân rỗng phần lớn là không khí → 'nổi nhờ chiếm đủ nhiều nước' (37–60 s);<br>- đời thật: vạch tải trọng, nước ngọt chìm sâu hơn (60–70 s);<br>- bí mật cuối: nước chiếm chỗ không khí → Titanic 16 khoang, thủng 5 → thử giấy bạc → bình luận → màn kết (70–95,9 s).<br>Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 3,9 s (64,8–68,7 s, cảnh cửa sông sau khi tàu trượt vào — sóng trôi nhẹ), kế đến 3,7 s (83,8–87,5 s, thuyền giấy bạc đã nhận 3 đồng xu), 3,3 s (26,3–29,6 s, cân Ác-si-mét) — không đoạn nào trong dải cảnh báo 4–8 s; FIN-A09 và RND-A04 đạt. Cứ 2–4 s có cue mới hoặc chuyển cảnh; tàu, sóng, bọt, mũi tên lực chuyển động liên tục. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: 'đinh thép: chìm', 'hơn 200.000 tấn', '= 500 máy bay 400 tấn', 'bí mật trong thân tàu', 'cuối video: khi nào chìm?', 'tàu chiếm chỗ của nước', 'nước đẩy ngược lên', 'Ác-si-mét tìm ra', 'sâu hơn: đẩy mạnh hơn', 'bằng nhau: tàu nổi', '195.000 m³', '78 bể bơi Olympic', 'thép đặc: cạnh 29 m', 'phần lớn là không khí', 'trung bình: nhẹ hơn nước', 'nổi nhờ chiếm đủ nhiều nước', 'vạch tải trọng', 'tới vạch: dừng', 'nước ngọt: chìm sâu hơn', 'khi nào chìm?', 'nước chiếm chỗ không khí', '16 khoang, chịu được 4 / thủng 5 khoang: chìm', 'vo chặt: chìm', 'gấp thuyền: nổi', 'chở được bao nhiêu xu?', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất: nhãn 48 px 'nước bị chiếm chỗ', 'sức nặng', 'lực đẩy' — vẫn đọc được; viên giấy bạc, thuyền và đồng xu trong chậu khá nhỏ. Tiếng: master −14,0 LUFS, đỉnh thực −1,5 dBTP (loudnorm 2 lượt, stereo, AAC 192 kbit/s 48 kHz); giọng −16,4 LUFS trước chuẩn hoá; MIX-A08 đạt (SFX ≤ giọng − 3 LU). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 95,9 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 88/100.<br>- Nội dung 19/20: cơ chế đầy đủ (chiếm chỗ → nước đẩy lên → Ác-si-mét → cân bằng), phép tính khép lại (195.000 m³, 78 bể, khối thép 29 m chìm), câu chốt 'nổi không phải vì nhẹ', đời thật (vạch tải trọng, nước ngọt), bí mật cuối (Titanic) và thí nghiệm ở nhà; 12 nguồn (Britannica ×2, ĐH McGill, IEEE, Bộ GTVT Canada, RMG…); câu mở đã sửa theo kiểm chứng của chủ dự án. Trừ 1 vì chưa nói vạch tải trọng giữ lại phần nổi dự trữ để tàu không ngập khi sóng lớn (lý do của 'phải dừng').<br>- Hình ảnh 17/20: cảnh biển/mặt cắt dưới nước thật, mặt cắt tàu nổi đúng mặt nước, mũi tên lực, cân, khối thép rơi, tàu 16 khoang chúi, Khỉ 3 lần. Trừ 3: khung nền xanh trơn (khối nước, lưới bể, vạch tải trọng, chậu giấy bạc 82–92 s) còn trống nửa dưới; thuyền và đồng xu nhỏ.<br>- Âm thanh 17/20: giọng thật VieNeu Xuân Vĩnh +2,5 nửa cung, −14 LUFS, SFX đúng sự kiện (bubble khi vật chìm, pop, click). Trừ 3: tôi chỉ kiểm bằng đo (đỉnh âm tiết 0,86–1,07, mức), chưa nghe tai; chủ dự án nghe lại phát âm 'Ác-si-mét', 'Titanic', 'Olympic' trên điện thoại.<br>- Nhịp độ 17/20: không đoạn tĩnh ≥ 4 s, 2–4 s có thay đổi. Trừ 3: 95,9 s vẫn dài hơn đích 90 s; phần 0–17 s móc khá dài (3 câu).<br>- Hoàn thiện 18/20: phụ đề khớp 100%, nhãn AI, màn kết, −14 LUFS, 1080×1920. Trừ 2: phụ đề và chữ trên hình đôi khi nói cùng ý (dư chữ trên điện thoại nhỏ).<br>Ba việc nên cải thiện: (1) khung sơ đồ nền trơn nên đặt lên cảnh (bàn bếp cho thí nghiệm, bến cảng cho vạch tải trọng) để không trống nửa dưới; (2) rút móc còn 2 câu để video ≤ 90 s; (3) phóng to vật nhỏ ở thí nghiệm (thuyền, đồng xu) cho điện thoại. |
