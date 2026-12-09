# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-09T20:46:01+07:00 · **Chốt:** 2026-12-09T20:46:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:a715133fd9df` |
| `10_final/video.mp4` | `2e4c4498c673bf5f` |
| `01_script/script.yaml` | `a90bd80722946345` |
| `00_brief/brief.yaml` | `200cfba3a77628b6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 41/70, Mô tả YouTube 1701/5000, Chú thích TikTok 208/2200, Chú thích Reels 215/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.16 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 5 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 trùng khung 0 của master (PKG-A05): sợi cáp bọc giáp phát sáng dưới đáy biển, bạn nhỏ cầm điện thoại trên bờ, chữ móc 4 từ 80 px. Thu về 108×192 (/tmp/ib/th.png): 'tin nhắn lặn dưới biển!' vàng trên nền xanh đậm vẫn đọc được, sợi cáp với xung sáng nhận ra rõ; nhãn loạt nhỏ nhưng thấy; nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Tin nhắn của bạn chạy qua đáy đại dương 🌊' 42 ký tự (≤ 70), dạng khẳng định lạ, không mở bằng 'Vì sao'; có từ khoá 'tin nhắn', 'đáy đại dương'; trùng câu móc đầu video; video chứng minh đúng điều tiêu đề nói (với tin nhắn ra nước ngoài, nói rõ ở câu 2). |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.068 ký tự < 5.000): câu móc; tóm tắt đúng thứ tự video: 99% qua cáp biển → cỡ ống nước, sợi thuỷ tinh → sự cố 2023 năm tuyến, lưu lượng giảm 3/4 → sửa bằng tàu chuyên dụng, mấy tháng; lời mời bình luận, tập sau gấu nước, lời kêu gọi mới 'để không lỡ tập sau' giống video. 5 nguồn không trùng tên. tiktok.txt/reels.txt 1–2 câu có emoji, 5 hashtag mỗi nền tảng, không lặp, không lỗi chính tả. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trong video và chữ đăng từ 08/12/2026 (kênh không còn brand.ai_disclosure), tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. metadata ai_disclosure: false theo quyết định đó. Báo cáo nhắc chủ dự án bỏ qua dòng 'tắt nhãn AI' trong UPLOAD.md. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về cáp quang biển; không nêu tên nhà mạng, hãng điện thoại hay ứng dụng; không nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false theo brief (học sinh trung học và người lớn tò mò). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. An toàn: không có hành động nguy hiểm; không bản đồ, không đường biên quốc gia. |
