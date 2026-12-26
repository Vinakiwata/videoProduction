# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-27T01:00:11+07:00 · **Chốt:** 2026-12-27T01:00:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:bbf32edec32b` |
| `10_final/video.mp4` | `146599e1e6e199ad` |
| `01_script/script.yaml` | `40c5179c5984ad68` |
| `00_brief/brief.yaml` | `e8dad6b87e39dad1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 49/70, Mô tả YouTube 879/5000, Chú thích TikTok 207/2200, Chú thích Reels 207/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.19 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 4 nguồn, không link; nguon_tham_khao.txt đủ 6 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920, 188 KB) thu về 108×192: chữ 'chúc mừng… sinh nhật?' đọc được, bàn tay cầm điện thoại có hàng ô gợi ý vàng nhận ra; nhãn loạt nhỏ nhưng còn đọc được. Ảnh đúng nội dung (0–3,1 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'AI viết câu trả lời thế nào? Nó đoán từng chữ một' 48 ký tự, là câu hỏi người ta gõ tìm kèm câu trả lời ngắn, đúng câu hỏi video nêu ở S01-02 và trả lời ở S04-01; TikTok móc bằng trải nghiệm bàn phím gợi ý 'sinh nhật'; Reels hỏi câu gốc và gợi điều lạ 'sai mà rất chắc chắn'. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts, thêm #congnghe vào hashtag.yaml của kênh. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | youtube.txt: câu móc, rồi ý chính đúng thứ tự video (bàn phím học thói quen gõ, chatbot học kho chữ, đoán từng mảnh nối vào, hàng trăm lần, chấm điểm và chút may rủi nên câu khác nhau, đôi khi sai mà chắc chắn, kiểm lại điều quan trọng) và tập sau; một dòng tên nguồn không link (Google Research, Stephen Wolfram, OpenAI, OpenAI Help — ba bài OpenAI gộp một tên; link đủ ở nguon_tham_khao.txt, PKG-A06 đạt); bình luận ghim hỏi trải nghiệm người xem. Đọc lại ba file: không lặp câu, không sai chính tả. Phụ đề tiếng Anh subtitles.en.srt 21 cue cùng mốc phụ đề tiếng Việt. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu tên hãng, sản phẩm hay mô hình AI trong video và chữ đăng (tên OpenAI, Google chỉ ở dòng nguồn tham khảo). |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
