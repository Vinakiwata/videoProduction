# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-03T16:28:53+07:00 · **Chốt:** 2026-12-03T16:28:55+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:2b159a47382c` |
| `10_final/video.mp4` | `5891d548c79ef4f7` |
| `01_script/script.yaml` | `41870d76a335247d` |
| `00_brief/brief.yaml` | `f40e514f99ec6d8f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 54/70, Mô tả YouTube 2513/5000, Chú thích TikTok 480/2200, Chú thích Reels 465/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.16 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 7 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/ms_th.png): 'NHÌN 20 GIÂY,' trắng và 'MÀU BIẾN MẤT?' vàng trên dải xanh đậm viền vàng vẫn đọc được, nằm trong vùng an toàn; hình chia đôi nửa màu nửa xám với chấm nhìn giữa, Khỉ thắc mắc và logo — hiểu ngay chủ đề. Không ảnh thật. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Nhìn chằm chằm 20 giây, màu sắc sẽ biến mất? Thử ngay!' dài 54 ký tự (≤ 70), giữ đúng câu chủ dự án đặt, thêm dấu hỏi và lời mời thử; trùng câu trên ảnh bìa; video thực hiện đúng (phép thử 20 giây có đếm giờ) và nói trung thực rằng không phải ai cũng thấy màu mất hết — không hứa quá điều video có. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.862 ký tự cả tiêu đề, nguồn, hashtag; dưới giới hạn 5.000). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự các ý: phép thử 20 giây, màn xám và mẹo cầm gần, Troxler 1804, thôi báo thứ không đổi (mẩu giấy), mắt rung nhẹ, rìa + mảng mờ nhạt, não lấp bằng màu xung quanh, thí nghiệm hình đứng yên, chớp mắt màu quay lại → câu hỏi bình luận → lời kêu gọi giống trong video. 7 nguồn đủ tên và đường dẫn; tác giả SRC6 đã đối chiếu trên PMC và sửa đúng 'Anstis & Greenlee (2014), i-Perception'. Chú thích TikTok/Reels ngắn, một emoji, gợi ý thử và kể số giây; nguồn rút gọn không trùng tên (Wikipedia gộp một lần). Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. Không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về thị giác; điện thoại vẽ chung chung không hãng; không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn; hình thử tĩnh, không nhấp nháy. |
