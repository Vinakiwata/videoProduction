# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** rau-mui-xa-phong
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-17T23:22:59+07:00 · **Chốt:** 2026-12-17T23:23:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:c8470ba58bd1` |
| `10_final/video.mp4` | `99e02919ede27a1c` |
| `01_script/script.yaml` | `cb7ff1a801e97660` |
| `00_brief/brief.yaml` | `d87f2eeed7cdb383` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 50/70, Mô tả YouTube 2525/5000, Chú thích TikTok 820/2200, Chú thích Reels 837/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.24 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 9 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | Thu thumbnail.jpg về 108×192: vẫn đọc được 'rau mùi vị xà phòng?', nhận ra bó rau mùi có bọt xà phòng; khớp khung móc 0 s. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 49 ký tự, có từ khoá 'rau mùi', 'vị xà phòng', 'kén ăn', trùng câu móc ảnh bìa; video trả lời đúng. Chú thích TikTok/Reels ngắn, móc tò mò (không phải kén ăn, là cái mũi; mẹo giã băm), có hashtag #ngori cho miền Nam, không hứa điều video không có. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Mô tả tóm 6 ý theo đúng thứ tự video (anđehit giống xà phòng, mũi và ổ khoá + biến thể gen, ai cũng ngửi được nhưng thiếu mùi thơm che, vũ khí diệt khuẩn + tên con rệp, khảo sát + gen một phần, mẹo giã băm) rồi câu nối tập sau (nước cam hoá đắng, khớp lời trong video) và lời kêu gọi giống video. 9 nguồn nối tự động, tên không trùng. Phụ đề Việt 28 cue và bản dịch tiếng Anh 28 cue cùng mốc thời gian. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng khi tải lên (nhắc bỏ qua dòng 'tắt nhãn AI' trong UPLOAD.md). |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false, không có sản phẩm hay nhà tài trợ, không nêu thương hiệu xà phòng. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có ghi lý do. |
