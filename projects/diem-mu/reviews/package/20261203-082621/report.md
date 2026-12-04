# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** diem-mu
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-03T08:26:21+07:00 · **Chốt:** 2026-12-03T08:26:22+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:7dda00589884` |
| `10_final/video.mp4` | `c8c4c50343604807` |
| `01_script/script.yaml` | `edd13926d45af110` |
| `00_brief/brief.yaml` | `3cc80b977295c98e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 50/70, Mô tả YouTube 3601/5000, Chú thích TikTok 398/2200, Chú thích Reels 380/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.19 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 9 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/th_big.png): 'MẮT BẠN CÓ' trắng và 'MỘT LỖ THỦNG?' vàng trên dải xanh đậm viền vàng vẫn đọc rõ, nằm trong vùng an toàn (đã thu nhỏ dải chữ sau khi bản đầu chạm mép phải); con mắt lớn và kính lúp soi đáy mắt có lỗ nhạt, Khỉ thắc mắc và logo — hiểu ngay chủ đề. Không ảnh thật. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Mắt bạn có một lỗ thủng, và não đang giấu nó đi 👁️' dài 50 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng ý câu trên ảnh bìa; video trả lời đủ (lỗ là chỗ dây thần kinh chui ra, não giấu bằng hai mắt và tô màu, người xem tự tìm thấy) — 'lỗ thủng' được giải thích ngay, không giật tít gây hoảng. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (3.670 ký tự cả tiêu đề, nguồn, hashtag; dưới giới hạn 5.000). Mô tả mở bằng đúng câu móc của video, rồi tóm tắt đúng thứ tự các ý trong video với đúng con số (khoảng một triệu sợi, 1,5 mm, gần chín Mặt Trăng, những năm 1660), hướng dẫn phép thử đúng như video, Mariotte và bạch tuộc đúng lời đọc (không thêm chuyện đồng xu) → câu hỏi bình luận → lời kêu gọi giống trong video. Không câu lặp, chính tả đúng; 9 nguồn rút gọn không trùng tên. TikTok/Reels: 1 câu móc + emoji vừa phải; 'gần 9 Mặt Trăng' và phép thử đều có trong video. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về mắt và não; máy ảnh, điện thoại vẽ chung chung không hãng; không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn; điểm mù được nói rõ là bình thường ở mọi người. |
