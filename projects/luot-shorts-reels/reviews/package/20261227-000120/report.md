# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-27T00:01:20+07:00 · **Chốt:** 2026-12-27T00:01:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:473e21cd8db4` |
| `10_final/video.mp4` | `c1195cac75a72aa9` |
| `01_script/script.yaml` | `54de4045b8d020e4` |
| `00_brief/brief.yaml` | `8dab83af28c04e4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 43/70, Mô tả YouTube 968/5000, Chú thích TikTok 290/2200, Chú thích Reels 272/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.19 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 7 nguồn, không link; nguon_tham_khao.txt đủ 7 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920, 188 KB) thu về 108×192: chữ '1 video = 1 tiếng?' đọc được, đồng hồ và bàn tay cầm điện thoại nhận ra; nhãn loạt nhỏ nhưng còn đọc được. Ảnh đúng nội dung (0–2,5 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao lướt video ngắn mãi không dừng được?' 43 ký tự, đúng câu hỏi video nêu ở S01-02 và trả lời ở S04-01, có từ khoá người ta gõ tìm ('lướt video ngắn', 'không dừng được'); TikTok móc bằng trải nghiệm '1 video, 1 tiếng' và lời hứa chim bồ câu + cách dừng; Reels hỏi câu gốc và gợi 'bạn chính là chim B'. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | youtube.txt: câu móc, rồi ý chính đúng thứ tự video (chim A / chim B, thôi cho hạt B vẫn mổ, vuốt = mổ, não thích điều bất ngờ, bảng tin không trang cuối, mẹo tự nhắc mục tiêu có thử nghiệm) và tập sau; một dòng tên 7 nguồn không link, không trùng tên (link đủ ở nguon_tham_khao.txt, PKG-A06 đạt); bình luận ghim hỏi trải nghiệm của người xem. Đọc lại ba file: không lặp câu, không sai chính tả. Phụ đề tiếng Anh subtitles.en.srt 26 cue cùng mốc phụ đề tiếng Việt. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu nền tảng, ứng dụng hay thương hiệu trong video và chữ đăng. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
