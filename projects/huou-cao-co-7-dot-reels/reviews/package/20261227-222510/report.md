# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-27T22:25:10+07:00 · **Chốt:** 2026-12-27T22:25:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:e50260ce5020` |
| `10_final/video.mp4` | `b33910126737af91` |
| `01_script/script.yaml` | `974fc5ee7461badc` |
| `00_brief/brief.yaml` | `fe80a9ae0eab5310` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 9 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, nguon_tham_khao.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 53/70, Mô tả YouTube 1099/5000, Chú thích TikTok 235/2200, Chú thích Reels 239/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.25 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube nêu tên mọi nguồn, không chèn link; nguon_tham_khao.txt đủ link (góp ý tối ưu 23/12/2026) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt nêu tên 7 nguồn, không link; nguon_tham_khao.txt đủ 8 link. |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg (khung 0, 1080×1920, 246 KB) thu về 108×192: chữ '7 đốt, bằng cổ bạn?' đọc được, hươu cả thân với đốt cổ vàng nhận ra, Khỉ thắc mắc; nhãn loạt nhỏ nhưng còn đọc được. Ảnh đúng nội dung (0–4,4 s). |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cổ hươu cao cổ dài 2 mét mà chỉ có 7 đốt, bằng cổ bạn' 54 ký tự, nghịch lý có từ khoá 'cổ hươu cao cổ', 'đốt', trùng câu ảnh bìa và câu mở S01-01; TikTok móc bằng nghịch lý và hứa bí mật độ dài từng đốt (S02-02); Reels nối với việc sờ gáy (S05-01); bản này đăng Reels trang Khỉ Khám Phá, video có câu cuối và logo Khỉ Khám Phá, phụ đề tiếng Anh đổi theo. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts, #dongvat đã ghi vào hashtag.yaml của kênh. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | youtube.txt: câu móc, rồi ý chính đúng thứ tự video (7 đốt người cao hơn một phân, hươu mỗi đốt khoảng 25 phân như thước kẻ, gần mọi loài thú 7 đốt trừ lười và lợn biển, gen lo nhiều việc, người lệch số đốt kéo theo bệnh nặng, đốt lưng thứ nhất như đốt cổ thứ tám với xa thêm 50 phân, dạng chân uống nước, sờ đốt C7) và tập sau; một dòng tên nguồn không link (Giraffe Conservation Foundation, Snopes, Galis và cộng sự, Galis, Springer, Đại học Tokyo, Radiopaedia — hai bài Galis và cộng sự gộp một tên, bài Galis 1999 một tác giả nên ghi riêng; link đủ 8 nguồn ở nguon_tham_khao.txt, PKG-A06 đạt). Đọc lại không thấy lỗi chính tả hay câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Theo quyết định 08/12/2026 của chủ dự án: không đóng nhãn trong video; chủ dự án tự bật khai báo AI trên từng nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nêu tên hãng hay sản phẩm trong video và chữ đăng. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids = false theo khán giả brief (học sinh trung học và người lớn), có lý do trong metadata.yaml. |
