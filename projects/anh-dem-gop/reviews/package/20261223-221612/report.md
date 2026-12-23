# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** anh-dem-gop
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-23T22:16:12+07:00 · **Chốt:** 2026-12-23T22:16:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:94c6be6b3f97` |
| `10_final/video.mp4` | `b642b87ba0d070dc` |
| `01_script/script.yaml` | `f6cf955cfd0bf958` |
| `00_brief/brief.yaml` | `466ea4ce092e0951` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 46/70, Mô tả YouTube 449/5000, Chú thích TikTok 158/2200, Chú thích Reels 157/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.22 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 3 nguồn, không link; nguon_tham_khao.txt đủ 4 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920) thu về 108×192: chữ 'không phải 1 tấm?' đọc được, điện thoại có ảnh phố sáng trên màn hình và chồng ảnh viền trắng phía sau nhận ra; nhãn loạt nhỏ nhưng còn đọc được. Ảnh đúng nội dung (0–2,3 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ảnh đêm bạn vừa chụp không phải là một tấm ảnh' 46 ký tự, câu khẳng định nói với 'bạn' theo luật đặt tên, có từ khoá 'ảnh đêm', 'chụp'; khớp câu móc và ảnh bìa; video trả lời ở 2,3–7 s và 22–35 s. TikTok móc bằng '15 tấm gộp lại' (có ở 2,3 s); Reels móc bằng câu hỏi vì sao. bộ hashtag cố định #khoahoc #suthatthuvi + hashtag ngách #congnghe theo channels/khi-kham-pha/hashtag.yaml, YouTube thêm #shorts (4 thẻ). |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | youtube.txt theo góp ý tối ưu 23/12/2026: mô tả 2 dòng có câu hỏi gốc "vì sao…" làm từ khoá, ý chính của video và tập sau; một dòng tên nguồn, không link (link đầy đủ và ghi công ở nguon_tham_khao.txt, PKG-A06 đạt); có câu hỏi để ghim bình luận gắn với đời sống người xem. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; video không nêu sản phẩm hay thương hiệu. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
