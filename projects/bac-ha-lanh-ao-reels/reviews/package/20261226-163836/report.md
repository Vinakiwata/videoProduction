# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-26T16:38:36+07:00 · **Chốt:** 2026-12-26T16:38:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:fa111e2b8b91` |
| `10_final/video.mp4` | `7185e734c1ce8f3d` |
| `01_script/script.yaml` | `d5dc04858000a174` |
| `00_brief/brief.yaml` | `a9a0f1658027823e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 37/70, Mô tả YouTube 953/5000, Chú thích TikTok 432/2200, Chú thích Reels 439/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.20 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 10 nguồn, không link; nguon_tham_khao.txt đủ 10 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920) thu về 108×192: chữ 'không hề lạnh?' đọc được, viên kẹo sọc xanh và nhiệt kế nhận ra; nhãn loạt nhỏ nhưng còn đọc được. Ảnh đúng nội dung (0–1,7 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Kẹo bạc hà không lạnh, nó lừa não bạn' 36 ký tự, khẳng định nghe như sai, có 'bạn', từ khoá 'kẹo bạc hà' ở đầu; khớp câu móc và ảnh bìa; câu hỏi gốc 'Vì sao kẹo bạc hà lại mát lạnh?' mở đầu mô tả. TikTok móc bằng 'không hề lạnh' và 'chuông báo lạnh'; Reels hỏi câu gốc và gợi mẹo cuối video (mẹo thật sự ở cuối). Hashtag theo quy định kênh: #shorts #khoahoc #suthatthuvi #amthuc như các tập Vị giác kỳ lạ; danh mục Science & Technology. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Gói bản Reels (dùng reels.txt; bản đăng YouTube là gói bac-ha-lanh-ao). youtube.txt: mô tả đúng thứ tự ý của video (thân nhiệt không đổi, menthol mở cổng báo lạnh, họ hàng cổng nóng của ớt, Nobel 2021, cây làm menthol chống sâu, nước buốt hơn, thân nhiệt tăng khi bôi lúc nóng, mẹo, tập sau); một dòng tên nguồn không link (link đủ ở nguon_tham_khao.txt, PKG-A06 đạt); câu ghim bình luận hỏi sở thích người xem. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu tên hãng kẹo hay gel. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
