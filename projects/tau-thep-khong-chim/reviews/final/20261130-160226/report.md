# Báo cáo kiểm duyệt — QC tổng

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `final` · checklist "QC tổng bản master" v3
- **Bắt đầu:** 2026-11-30T16:02:26+07:00 · **Chốt:** 2026-11-30T16:02:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

16 mục: 16 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `10_final` | `dir:4e4b262c9eef` |
| `09_mix/manifest.json` | `8290e95468ea9db0` |
| `01_script/script.yaml` | `4900354431c91d50` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| FIN-A01 | Kỹ thuật | Có bản master và phụ đề | Chặn | auto | ✅ Đạt | Có đủ: 10_final/video.mp4, 10_final/subtitles.srt |
| FIN-A02 | Kỹ thuật | Định dạng master đúng khung của brief, 30 fps, H.264, yuv420p | Chặn | auto | ✅ Đạt | Đúng định dạng: 1080x1920 @ 30 fps, h264, yuv420p. |
| FIN-A03 | Kỹ thuật | Độ to −14 LUFS ±1, đỉnh thực ≤ −1 dBTP | Chặn | auto | ✅ Đạt | Độ to -14.0 LUFS (mục tiêu -14±1), đỉnh thực -1.5 dBTP (tối đa -1). |
| FIN-A04 | Kỹ thuật | Không khung đen ngoài ý muốn | Chặn | auto | ✅ Đạt | Không có đoạn đen > 0.2s (0 đoạn đen ngắn). |
| FIN-A05 | Kỹ thuật | Không đứng hình quá 4 giây | Nghiêm trọng | auto | ✅ Đạt | Không có đoạn đứng hình > 4s. |
| FIN-A06 | Kỹ thuật | Hình và tiếng dài bằng nhau | Chặn | auto | ✅ Đạt | Hình 133.667s, tiếng 133.666s, lệch 0.001s (tối đa 0.034s). |
| FIN-A07 | Toàn vẹn | Master và phụ đề trùng byte với bản đã duyệt mix (09_mix) | Chặn | auto | ✅ Đạt | Master video.mp4 và subtitles.srt trùng byte với 09_mix (bản đã duyệt mix). |
| FIN-A08 | Toàn vẹn | Phụ đề master khớp nguyên văn kịch bản (không câu thiếu, thừa, khác chữ) | Chặn | auto | ✅ Đạt | Phụ đề master khớp nguyên văn kịch bản ở cả 26 đoạn giọng, không câu thiếu/thừa. |
| FIN-A09 | Người xem | Không đoạn > 8 giây vừa không thay đổi hình vừa không có lời mới | Nghiêm trọng | auto | ✅ Đạt | Không đoạn nào > 8 giây vừa tĩnh vừa không có lời mới (dài nhất 4.0 giây, ngưỡng thay đổi 0.002). |
| FIN-A10 | Cấu trúc | Hồ sơ QC dựng từ đúng master hiện tại | Chặn | auto | ✅ Đạt | Hồ sơ QC (tờ khung, tờ điện thoại, hoạt động hình, so kịch bản) dựng từ đúng master hiện tại. |
| FIN-C01 | Toàn vẹn | Nội dung master đúng bản kịch bản đã duyệt (không thiếu/thừa câu nào) | Chặn | Claude | ✅ Đạt | 10_final/qc/script_diff.md: KHỚP 26/26 đoạn giọng; phụ đề master trùng từng chữ với 01_script/script.yaml (501/501 từ, FIN-A08 đạt) — bản làm sâu theo góp ý chủ dự án. Ảnh bìa S01-00 1 giây. Không câu thiếu, thừa hay khác chữ. |
| FIN-C02 | Người xem | Xem hết một lượt như người xem — không chỗ nào khó hiểu, gây lạc | Chặn | Claude | ✅ Đạt | Xem hết theo contact.png (mỗi 2 giây) và mobile.png (30 khung hình + khung cuối). Mạch đi một chiều:<br>- móc: đinh chìm — tàu chở đầy hàng hơn 200.000 tấn = 500 máy bay vẫn nổi — bí mật trong thân tàu, cũng quyết định số phận Titanic (0–16,7 s);<br>- vì sao nước đẩy lên: càng sâu ép càng mạnh → đáy sâu 16 m bị ép 16 tấn/m² → đáy bị đẩy lên mạnh hơn = lực đẩy → Ác-si-mét → chìm tới khi hai lực bằng nhau (16,7–42,9 s);<br>- phép tính: 195.000 m³ = 78 bể → khối thép 29 m chìm → thân rỗng → 'nổi nhờ chiếm đủ nhiều nước' (42,9–65,2 s);<br>- vạch tải trọng: tàu quan tài → luật 150 năm trước → sức nổi dự trữ (65,2–82,2 s);<br>- vì sao chia khoang: nước chiếm chỗ không khí → vách kín nước = khay đá → thủng 1 khoang vẫn nổi → có từ gần 1.000 năm → Titanic thủng 5, nước tràn qua đỉnh vách → công ước 1914 (82,2–119,3 s);<br>- thử giấy bạc → bình luận → màn kết (119,3–133,7 s).<br>Không khung trống giữa khung hình, không chữ đè nhau. |
| FIN-C03 | Người xem | Giữ chân — không đoạn > 8 giây thiếu thay đổi thị giác hoặc thông tin mới | Nghiêm trọng | Claude | ✅ Đạt | qc activity: đoạn dưới ngưỡng dài nhất 4,0 s (93,1–97,1 s, mặt cắt chỉ khoang mũi ngập — lớp nước nhấp nháy nhẹ), kế đến 3,3 s (84,2–87,5 s tàu một khoang ngập; 32,5–35,8 s cân Ác-si-mét), 3,2 s (116,0–119,2 s công ước). Không đoạn nào quá 4 s (dải cảnh báo 4–8 s chỉ chạm mép); FIN-A09 và RND-A04 đạt. Phần lớn video có tàu dập dềnh, sóng, bọt, mũi tên lực chuyển động; cứ 2–4 s có cue mới hoặc chuyển cảnh. |
| FIN-C04 | Thiết bị | Xem tốt trên điện thoại (chữ đọc được, tiếng rõ qua loa ngoài) | Nghiêm trọng | Claude | ✅ Đạt | mobile.png rộng 400 px: 'đinh thép: chìm', 'hơn 200.000 tấn', '= 500 máy bay 400 tấn', 'bí mật bên trong thân tàu', 'Titanic?', 'càng sâu, nước ép càng mạnh', 'đáy tàu sâu 16 m', '16 m', '16 tấn/m²', 'đáy bị đẩy lên mạnh hơn', '= lực đẩy', 'Ác-si-mét tìm ra', 'sâu hơn: đẩy mạnh hơn', 'bằng nhau: tàu nổi', '195.000 m³', '78 bể bơi Olympic', 'thép đặc: cạnh 29 m', 'phần lớn là không khí', 'trung bình: nhẹ hơn nước', 'nổi nhờ chiếm đủ nhiều nước', 'chở quá tải: “tàu quan tài”', 'vạch tải trọng', 'tới vạch: dừng', 'sức nổi dự trữ', 'phòng khi sóng lớn, thủng', 'khi nào chìm?', 'nước chiếm chỗ không khí', 'vách kín nước = khay đá', 'thủng 1 khoang: vẫn nổi', 'gần 1.000 năm trước', '16 khoang, chịu được 4 / thủng 5 khoang', 'nước tràn qua đỉnh vách', 'công ước an toàn trên biển, 1914', 'tàu khách phải chia khoang', 'vo chặt: chìm', 'gấp thuyền: nổi', 'chở được bao nhiêu xu?', 'Cảm ơn bạn đã xem!' đều đọc rõ. Nhỏ nhất: nhãn 48 px '16 m', 'nước bị chiếm chỗ', 'sức nặng', 'lực đẩy' — vẫn đọc được; nước ngập trong mặt cắt tàu một khoang khá khó thấy ở cỡ điện thoại. Tiếng: master −14,0 LUFS, đỉnh thực −1,5 dBTP, LRA 2,7 LU; SFX thấp hơn giọng 8–31 dB khi trùng lời (MIX-A08 đạt). |
| FIN-C05 | Pháp lý | Có kế hoạch gắn nhãn nội dung do AI tạo (giọng AI, hình AI) | Chặn | Claude | ✅ Đạt | Nhãn trên hình: khung cuối 133,6 s trong mobile.png có dòng 'Giọng đọc tạo bằng AI' 30 px sát mép dưới (DSN-A12/TML-A05 đạt), đọc được ở 400 px. Nhãn trong mô tả và khai báo khi tải lên sẽ kiểm ở cổng package. |
| FIN-C06 | Tổng thể | Bảng điểm chất lượng tổng ≥ 85/100 theo cảm nhận chuyên môn | Nghiêm trọng | Claude | ✅ Đạt | Bảng điểm 87/100.<br>- Nội dung 19/20: đi tận gốc theo góp ý chủ dự án — áp suất tăng theo độ sâu với con số 16 tấn/m², hiệu lực trên–dưới là lực đẩy, Ác-si-mét, phép tính khép lại; chuyện thật về tàu quan tài và luật vạch tải trọng; phần mới vì sao chia khoang (khay đá, thủng 1 khoang vẫn nổi, thời Tống, Titanic nước tràn qua đỉnh vách, công ước 1914); 20 nguồn (Britannica ×4, IMO, OpenStax, MIT, National Geographic…). Trừ 1: '16 tấn mỗi m²' bỏ qua áp suất khí quyển (đúng vì nó ép cả trên lẫn dưới, nhưng video không nói).<br>- Hình ảnh 17/20: cảnh dưới nước, mặt cắt tàu nổi đúng mặt nước, thuyền quan tài, thuyền mành, khay đá, tàu 16 khoang chúi dần, góc bếp mới cho thí nghiệm, Khỉ 3 lần. Trừ 3: năm khung nền xanh trơn (cân, khối nước, lưới bể, vạch tải trọng, công ước) còn trống nửa dưới; nước ngập trong mặt cắt một khoang và khoang mũi khó thấy trên điện thoại.<br>- Âm thanh 17/20: giọng thật Xuân Vĩnh, −14 LUFS, SFX đúng sự kiện. Trừ 3: chỉ kiểm bằng đo (đỉnh âm tiết 0,90–1,11, mức), chưa nghe tai; chủ dự án nghe lại 'Ác-si-mét', 'Titanic', 'Olympic'.<br>- Nhịp độ 16/20: không đoạn tĩnh quá 4 s, cứ 2–4 s có thay đổi. Trừ 4: 133,7 s là dài cho Shorts (người xem dễ lướt đi trước phần Titanic ở 101 s); bốn đoạn 3,2–4,0 s gần ngưỡng.<br>- Hoàn thiện 18/20: phụ đề khớp 100% (sửa 7 cụm ngắt bằng luật mới có test), nhãn AI, màn kết, −14 LUFS, 1080×1920. Trừ 2: chữ trên hình và phụ đề đôi khi nói cùng ý.<br>Ba việc nên cải thiện: (1) cân nhắc tách thành hai video (vì sao nổi / vì sao chia khoang) để mỗi video ≤ 90 s mà vẫn sâu; (2) đặt các khung sơ đồ nền trơn lên cảnh thật; (3) tô nước ngập đậm và tương phản hơn trong mặt cắt tàu. |
