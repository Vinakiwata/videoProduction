# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ech-dong-bang
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-10T16:27:29+07:00 · **Chốt:** 2026-12-10T16:27:31+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:45053d0731f9` |
| `10_final/video.mp4` | `d4f39ab8267c7fd2` |
| `01_script/script.yaml` | `0cc8cbca95656e8d` |
| `00_brief/brief.yaml` | `2ab87cda860e27e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 48/70, Mô tả YouTube 2039/5000, Chú thích TikTok 237/2200, Chú thích Reels 260/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.18 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 5 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 trùng khung 0 của master (PKG-A05): ếch gỗ đông cứng mắt trắng trong rừng tuyết, chữ móc 'đóng băng rồi sống lại!' 80 px. Thu về 108×192 (/tmp/cm/th.png): chữ vàng trên tấm nền xanh đậm vẫn đọc được, con ếch và rừng tuyết nhận ra; nhãn loạt 'Động vật kỳ lạ #5' nhỏ nhưng thấy; nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Có loài ếch đóng băng cả mùa đông rồi sống lại 🐸' (48 ký tự ≤ 70), dạng khẳng định lạ; có từ khoá 'ếch', 'đóng băng'; trùng câu móc đầu video; video chứng minh bằng nghiên cứu ở Alaska và NPS. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem: câu móc; tóm tắt đúng thứ tự video: ếch gỗ Bắc Mỹ, âm 45 °C, dưới lá → băng len vào, mắt trắng, tim ngừng → gan tiết đường, băng ngoài tế bào, 100 lần → 7 tháng, 60% → tan từ trong ra, chưa biết vì sao; lời mời bình luận, tập sau 'con vật có mồ hôi màu đỏ', lời kêu gọi giống video. 5 nguồn không trùng tên. tiktok.txt/reels.txt 1–2 câu có emoji, 5 hashtag mỗi nền tảng có #dongvatkyla. Phụ đề tiếng Anh subtitles.en.srt 43 cue = 43 cue tiếng Việt, mỗi dòng ≤ 50 ký tự. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trong video và chữ đăng từ 08/12/2026 (kênh không còn brand.ai_disclosure), tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Không tự tải lên nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về ếch gỗ; không thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false theo brief (học sinh trung học và người lớn tò mò). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. An toàn: không khuyến khích bắt hay làm đông lạnh động vật; câu đường máu người chỉ để so sánh. |
