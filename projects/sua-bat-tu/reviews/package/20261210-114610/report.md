# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** sua-bat-tu
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-10T11:46:10+07:00 · **Chốt:** 2026-12-10T11:46:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:5041bccf271e` |
| `10_final/video.mp4` | `2c8da12da71a1440` |
| `01_script/script.yaml` | `4616102df6533960` |
| `00_brief/brief.yaml` | `908028a49805a2ff` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 39/70, Mô tả YouTube 2443/5000, Chú thích TikTok 301/2200, Chú thích Reels 319/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.26 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 7 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 trùng khung 0 của master (PKG-A05): sứa bất tử lớn trong suốt (dạ dày đỏ cam, xúc tu trắng), chữ móc 'không chết vì già!' 80 px. Thu về 108×192 (/tmp/sb/th.png): chữ vàng trên nền xanh đậm vẫn đọc được, con sứa nhận ra rõ; nhãn loạt 'Động vật kỳ lạ #3' nhỏ nhưng thấy; nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Có loài sứa không bao giờ chết vì già 🪼' (39 ký tự ≤ 70), dạng khẳng định lạ, không mở bằng 'Vì sao'; có từ khoá 'sứa', 'không chết'; trùng câu móc đầu video; video chứng minh bằng vòng đời quay ngược, chuyện lọ polyp 1980s và bộ gen 2022. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem: câu móc; tóm tắt đúng thứ tự video: cỡ 4,5 mm, 90 xúc tu → vòng đời một chiều vs co thành cục tròn, một ngày rưỡi thành polyp → tế bào tự đổi nghề → lọ sứa bị quên 1980s → giải mã gen 2022, gấp đôi gen sửa ADN → vẫn chết được → lan theo nước dằn tàu biển; lời mời bình luận, tập sau gấu túi, lời kêu gọi giống video. 7 nguồn, không trùng tên (đã bỏ mục SRC8 trùng bài Smithsonian và có link sai). tiktok.txt/reels.txt 1–2 câu có emoji, 5 hashtag mỗi nền tảng có #dongvatkyla, không lặp, không lỗi chính tả. Phụ đề tiếng Anh subtitles.en.srt 40 cue = 40 cue tiếng Việt, mỗi dòng ≤ 50 ký tự. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trong video và chữ đăng từ 08/12/2026 (kênh không còn brand.ai_disclosure), tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Không tự tải lên nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về sứa bất tử; không thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false theo brief (học sinh trung học và người lớn tò mò). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. An toàn: không khuyến khích bắt hay nuôi sứa; cảnh cá ăn sứa chỉ là hình minh hoạ, không máu me. |
