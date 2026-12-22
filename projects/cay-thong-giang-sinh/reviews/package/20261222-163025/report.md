# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-22T16:30:25+07:00 · **Chốt:** 2026-12-22T16:30:38+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:8a98345f0657` |
| `10_final/video.mp4` | `9c4927652d7cddb3` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 39/70, Mô tả YouTube 2301/5000, Chú thích TikTok 255/2200, Chú thích Reels 271/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.10 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 7 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | Thu thumbnail.jpg (khung 0, 1080×1920, 98 KB) về 108×192: cây thông trang trí nhận ra ngay, câu 'vì sao cây thông?' còn đọc được nhưng nhỏ; Khỉ thắc mắc ở góc. Ảnh đúng nội dung video, không câu view. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao cây thông là cây của Giáng Sinh?' 39 ký tự, có từ khoá 'cây thông', 'Giáng Sinh', trùng câu hỏi ảnh bìa; video trả lời đúng ở 59 s. Chú thích TikTok móc bằng 'Không phải nhờ Martin Luther đâu!' đúng nội dung truyền thuyết ở 38–47 s; Reels nêu hành trình vở kịch → Windsor có trong video. Hashtag 5 mỗi nền tảng (#giangsinh, #caythong, #noel, #khoahoc, #khikhampha; YouTube có #shorts). Không gợi ý tập sau theo yêu cầu chủ dự án. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt: câu móc rồi 5 ý đúng thứ tự video (xanh quanh năm và biểu tượng sự sống; vở kịch, hội nghề, Livonia; Strasbourg 1539 và Freiburg 1554; truyền thuyết Luther; Victoria 1848, báo London Illustrated News, lan sang Anh-Mỹ-Canada), câu chốt, lời chúc và mời theo dõi giống video. Tool nối 7 nguồn kèm link (PKG-A06 đạt) và ghi công font Be Vietnam Pro, tiếng động và hình tự tạo. Đã kiểm link Scroll.in: tồn tại trong chỉ mục tìm kiếm với nội dung đúng (chuyện Luther là chuyện bịa), trang chặn trình đọc tự động. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng khi tải lên (nhắc bỏ qua dòng 'tắt nhãn AI' trong UPLOAD.md). |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu sản phẩm hay thương hiệu nào trong video và mô tả. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn tò mò), có ghi lý do trong metadata.yaml. |
