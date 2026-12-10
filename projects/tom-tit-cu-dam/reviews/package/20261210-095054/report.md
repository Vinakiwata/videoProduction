# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-10T09:50:54+07:00 · **Chốt:** 2026-12-10T09:50:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:3407262b2cf2` |
| `10_final/video.mp4` | `c9313c86272397a2` |
| `01_script/script.yaml` | `7cbd7c2ed97e15a6` |
| `00_brief/brief.yaml` | `fcafee274203d5dc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 35/70, Mô tả YouTube 1583/5000, Chú thích TikTok 241/2200, Chú thích Reels 256/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.16 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 5 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 trùng khung 0 của master (PKG-A05): tôm tít (bản vẽ lại, màu chủ dự án chọn) duỗi càng đấm nứt kính bể, chữ móc 4 từ 80 px. Thu về 108×192 (/tmp/tt/th.png): 'đấm vỡ kính bể!' vàng trên nền xanh đậm vẫn đọc được, con tôm sặc sỡ và vết nứt trắng nhận ra rõ; nhãn loạt 'Động vật kỳ lạ #2' nhỏ nhưng thấy; nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Tôm tít đấm vỡ được cả kính bể cá 🦐' 36 ký tự (≤ 70), dạng khẳng định lạ, không mở bằng 'Vì sao'; có từ khoá 'tôm tít'; trùng câu móc đầu video; video chứng minh bằng sự việc 1998 và cơ chế cú đấm. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (1.875 ký tự < 5.000): câu móc; tóm tắt đúng thứ tự video: chưa tới 0,003 giây, 80 km/h → lò xo yên ngựa → bong bóng hơi, cú thứ hai, loé sáng → vỡ vỏ ốc, cua → kính bể 1998; lời mời bình luận, tập sau sứa, lời kêu gọi 'để không lỡ tập sau' giống video. 5 nguồn không trùng tên. tiktok.txt/reels.txt 1–2 câu có emoji, 5 hashtag mỗi nền tảng có #dongvatkyla, không lặp, không lỗi chính tả. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trong video và chữ đăng từ 08/12/2026 (kênh không còn brand.ai_disclosure), tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. metadata ai_disclosure: false theo quyết định đó. Báo cáo nhắc chủ dự án bỏ qua dòng 'tắt nhãn AI' trong UPLOAD.md. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về tôm tít; không thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false theo brief (học sinh trung học và người lớn tò mò). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. An toàn: không khuyến khích nuôi hay trêu động vật; vỏ ốc vỡ thành mảnh, không cảnh máu me. |
