# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-08T08:15:50+07:00 · **Chốt:** 2026-12-08T08:15:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:b7823ea2341f` |
| `10_final/video.mp4` | `58d971a983e967c1` |
| `01_script/script.yaml` | `e971bb8159e80b4b` |
| `00_brief/brief.yaml` | `152ee762582b93ce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 47/70, Mô tả YouTube 1907/5000, Chú thích TikTok 423/2200, Chú thích Reels 400/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.13 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 6 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, giống khung 0 của master (PKG-A05) — khung 0 là cảnh động có chữ móc. Thu về 108×192 rồi xem (/tmp/ag/thumb_small.png): 'não bạn sẽ nghe ra câu không có thật' vàng trên tấm nền xanh đậm vẫn đọc được (nhỏ nhưng rõ), nằm trong vùng an toàn; bạn nhỏ đeo tai nghe cam nổi rõ — hình nói ngay chủ đề 'nghe'. Không ảnh thật, không logo hãng. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Não bạn sẽ nghe thấy một câu không hề có thật 🎧' dài 47 ký tự (≤ 70); dạng khẳng định về chính người xem (luật tiêu đề theo số liệu kênh), không mở bằng 'Vì sao'; có từ khoá ('não', 'nghe', 'ảo giác' trong hashtag); trùng chữ móc khung 0 và câu đầu; video thực hiện lời hứa bằng thí nghiệm tự làm và nói thận trọng — không hứa quá. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.273 ký tự cả nguồn, hashtag; dưới 5.000). Mô tả mở bằng câu móc + lời mời bật tiếng, rồi tóm tắt đúng thứ tự: lượt 1 nghe mù; lượt 2 đọc câu thật, rõ hơn dù âm y nguyên; lượt 3 đọc câu khác, 'nếu bạn nghe ra tôi mệt'; vì sao (chỉ còn nhịp và độ to, não đoán và lấp chỗ trống, nghiên cứu Cambridge); ghi rõ đoạn âm tạo từ giọng của video → câu hỏi bình luận 'trời đẹp hay tôi mệt' → lời kêu gọi giống trong video. 6 nguồn đủ tên và đường dẫn; tên rút gọn ở TikTok/Reels không trùng nhau. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. Chú thích TikTok/Reels 1–2 câu, nhắc bật tiếng, có emoji vừa phải. Phụ đề tiếng Anh subtitles.en.srt 12 cue trùng mốc tiếng Việt (package build kiểm), UPLOAD.md có bước thêm tiếng Anh. Không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac; đoạn giọng nhiễu cũng tạo từ giọng AI đó (mô tả ghi rõ). metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học nhận thức; tai nghe, điện thoại vẽ chung chung, không hãng; không ứng dụng hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung an toàn: trò nghe vô hại, mức âm giọng nhiễu thấp hơn giọng đọc. |
