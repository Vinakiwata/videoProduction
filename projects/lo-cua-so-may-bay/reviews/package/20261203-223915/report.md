# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-03T22:39:15+07:00 · **Chốt:** 2026-12-03T22:39:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:9de748e75078` |
| `10_final/video.mp4` | `194dc745607d42e1` |
| `01_script/script.yaml` | `26b1b0fd03f7a119` |
| `00_brief/brief.yaml` | `d9ee2f401179c597` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 55/70, Mô tả YouTube 2165/5000, Chú thích TikTok 324/2200, Chú thích Reels 304/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.15 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 8 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 (149 KB), giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/lc/th.png): 'CỬA SỔ MÁY BAY' trắng và 'BỊ THỦNG?' vàng trên dải xanh đậm viền vàng vẫn đọc được, nằm trong vùng an toàn; cửa sổ máy bay với kính lúp viền vàng soi lỗ, Khỉ thắc mắc và logo. Không ảnh thật, không logo hãng. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Cửa sổ máy bay bị thủng? Lỗ nhỏ ấy đang giữ bạn an toàn' dài 55 ký tự (≤ 70), có từ khoá người ta gõ tìm ('cửa sổ máy bay', 'thủng', 'lỗ'); trùng câu hỏi trên ảnh bìa; video trả lời đúng điều tiêu đề hứa (lỗ trên lớp giữa giữ lớp dự phòng nguyên sức) — không hứa quá. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.595 ký tự cả nguồn, hashtag; dưới giới hạn 5.000 ký tự). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự: khoang bơm khí như núi 2.400 m, hơn 300 kg mỗi ô A4, lặp lại; Comet 1954, bo tròn, dự phòng; ba lớp; lỗ cân bằng áp suất, lớp giữa là khiên dự phòng; hơi ẩm → câu hỏi bình luận → lời kêu gọi giống trong video. 8 nguồn đủ tên và đường dẫn; tên rút gọn ở TikTok/Reels không trùng nhau (Gizmodo, Fortune, IFLScience, FAA 14 CFR 25.775, EASA CS 25.841, AOPA, FAA Lessons Learned, Business Insider). Chú thích TikTok/Reels 1–2 câu, emoji vừa phải; 'xem hết' đúng vì câu trả lời ở nửa sau. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. Không lỗi chính tả. Phụ đề tiếng Anh subtitles.en.srt (03/12, chủ dự án yêu cầu): 42 cue dịch từng cue, trùng từng mốc thời gian với subtitles.vi.srt (package build kiểm, lệch là dừng); đọc lại cả 42 cue: đúng nghĩa lời đọc, số viết bằng chữ số (2,400 metres, 300 kilograms, 1954, A4), dòng ≤ 48 ký tự, tối đa 2 dòng; tên Khỉ giữ nguyên. UPLOAD.md thêm bước tải phụ đề Tiếng Anh trên YouTube. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về cửa sổ máy bay; không nêu hãng máy bay hay nhà sản xuất (Comet là tên dòng máy bay lịch sử trong bài học an toàn của FAA, không quảng bá); không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn; nhắc tai nạn Comet bằng lời, không hình tai nạn. |
