# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-03T20:00:48+07:00 · **Chốt:** 2026-12-03T20:00:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:55b530e139fc` |
| `10_final/video.mp4` | `dfe95026884616f2` |
| `01_script/script.yaml` | `385b3db9d294de42` |
| `00_brief/brief.yaml` | `829adf29dd670446` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 61/70, Mô tả YouTube 2514/5000, Chú thích TikTok 405/2200, Chú thích Reels 394/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.20 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 4 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 (195 KB), giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/mt_th.png): 'MŨI LUÔN' trắng và 'TRONG TẦM MẮT?' vàng trên dải xanh đậm viền vàng vẫn đọc được, nằm trong vùng an toàn; góc nhìn căn phòng với hai bóng mũi, vòng khoanh vàng, Khỉ thắc mắc và logo. Không ảnh thật. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Mũi bạn luôn trong tầm mắt, nhưng bạn không thấy nó — vì sao?' dài 61 ký tự (≤ 70), giữ đúng câu chủ dự án đặt, thêm câu hỏi 'vì sao?' đúng phần giải thích ba lý do; trùng câu trên ảnh bìa; video thực hiện đúng (ba phép thử, ba lý do) — không hứa quá điều video có. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.912 ký tự cả nguồn, hashtag; dưới giới hạn 5.000). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự: ba phép thử, 10–15%, lý do 1 hai mắt ghép hình, lý do 2 quá gần nhoè, lý do 3 não đoán trước, gọng kính, điểm mù, mạch máu và bóng khi khám mắt, chú ý là thấy → câu hỏi bình luận → lời kêu gọi giống trong video. 4 nguồn đủ tên và đường dẫn (bài tổng quan có DOI). Chú thích TikTok/Reels ngắn, một emoji, câu nhử khớp video ('lý do thứ ba mới kỳ lạ nhất', 'xem hết để biết'); nguồn rút gọn không trùng tên. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. Không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học thị giác; kính chỉ là ví dụ chung, không hãng; không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn; phép thử chỉ là nhắm mắt, nhìn, đưa ngón tay lại gần. |
