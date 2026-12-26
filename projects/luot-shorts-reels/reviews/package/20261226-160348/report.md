# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-26T16:03:48+07:00 · **Chốt:** 2026-12-26T16:03:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:2f8fbf205a15` |
| `10_final/video.mp4` | `8346cf126e9d5839` |
| `01_script/script.yaml` | `6d9b377fbda6c02b` |
| `00_brief/brief.yaml` | `7ced0e392aa44b3b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 44/70, Mô tả YouTube 798/5000, Chú thích TikTok 297/2200, Chú thích Reels 301/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.22 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 7 nguồn, không link; nguon_tham_khao.txt đủ 7 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920) thu về 108×192: chữ 'máy đánh bạc?' đọc được, điện thoại có hàng ô vàng và bàn tay nhận ra; nhãn loạt nhỏ nhưng còn đọc được. Ảnh đúng nội dung (0–2,1 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ngón tay bạn đang kéo một chiếc máy đánh bạc' 44 ký tự, khẳng định nghe như sai, có 'bạn', khớp câu móc và ảnh bìa; câu hỏi gốc 'Vì sao lướt Shorts mãi không dừng được?' ở đầu mô tả làm từ khoá. TikTok móc bằng 'mỗi lần vuốt là một lần kéo cần' và lời hứa chim bồ câu; Reels hỏi câu gốc. Hashtag theo quy định kênh: #shorts #khoahoc #suthatthuvi #cothenguoi (TikTok, Reels bỏ #shorts); danh mục Science & Technology. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Gói bản Reels (dùng reels.txt; youtube.txt giữ để đối chiếu, bản đăng YouTube là gói luot-shorts). youtube.txt: mô tả có câu hỏi gốc, ý chính đúng thứ tự video (thí nghiệm chim bồ câu, thưởng may rủi bền nhất như máy đánh bạc, dopamine, video chọn riêng, bảng tin không trang cuối) và tập sau; một dòng tên nguồn không link (link đủ ở nguon_tham_khao.txt, PKG-A06 đạt); câu ghim bình luận hỏi trải nghiệm chính người xem. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu nền tảng hay thương hiệu trong video; máy đánh bạc vẽ chung. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
