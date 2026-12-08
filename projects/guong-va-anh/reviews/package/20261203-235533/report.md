# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** guong-va-anh
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-03T23:55:33+07:00 · **Chốt:** 2026-12-03T23:55:35+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:51f877590649` |
| `10_final/video.mp4` | `7ea1377f1847faad` |
| `01_script/script.yaml` | `6ef77a96877c616c` |
| `00_brief/brief.yaml` | `606db56dca7a7e1a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 54/70, Mô tả YouTube 2178/5000, Chú thích TikTok 314/2200, Chú thích Reels 333/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.24 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 6 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 (235 KB), giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/gv/th.png): 'GƯƠNG HAY ẢNH:' trắng và 'ĐÂU LÀ MẶT THẬT?' vàng trên dải xanh đậm viền vàng vẫn đọc được, nằm trong vùng an toàn; gương có bạn nhỏ lật và tấm ảnh chiều thật, mũi tên nối, Khỉ thắc mắc và logo. Không ảnh thật, không người nổi tiếng. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao mặt bạn trong gương và trong ảnh lại khác nhau?' dài 54 ký tự (≤ 70), giữ đúng câu chủ dự án đặt dưới dạng câu hỏi, có từ khoá người ta gõ tìm ('gương', 'ảnh', 'mặt'); khớp câu hỏi ảnh bìa; video trả lời đủ bằng ba lý do — không hứa quá. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.612 ký tự cả nguồn, hashtag; dưới giới hạn 5.000). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự: gương lật + mặt không đối xứng; thí nghiệm 1977; điện thoại 30 cm → chân mũi rộng hơn khoảng 30% so với 1,5 m, camera trước lật; thí nghiệm 2008; lời an ủi và phép thử lật ảnh → câu hỏi bình luận → lời kêu gọi giống trong video. 6 nguồn đủ tên và đường dẫn; tên rút gọn ở TikTok/Reels không trùng nhau (JPSP, Frontiers in Psychology, JAMA Facial Plastic Surgery, Rutgers University, MacRumors, Personality and Social Psychology Bulletin). Chú thích TikTok/Reels 1–2 câu, emoji vừa phải. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. Không lỗi chính tả. Phụ đề tiếng Anh subtitles.en.srt (theo yêu cầu chủ dự án ở video trước): 43 cue dịch từng cue, trùng từng mốc thời gian với subtitles.vi.srt (package build kiểm), dòng ≤ 48 ký tự, tối đa 2 dòng; tên Khỉ giữ nguyên. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video tâm lý học và ảnh chụp; điện thoại vẽ chung chung, không nêu hãng trong lời hay hình (MacRumors chỉ ở danh sách nguồn); không sản phẩm, thương hiệu, ứng dụng hay nhà tài trợ; không khuyên dịch vụ thẩm mỹ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung an toàn, tích cực về ngoại hình. |
