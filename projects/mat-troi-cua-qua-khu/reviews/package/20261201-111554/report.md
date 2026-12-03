# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-01T11:15:54+07:00 · **Chốt:** 2026-12-01T11:15:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:ab98f2b67244` |
| `10_final/video.mp4` | `b47a48337c065ee8` |
| `01_script/script.yaml` | `6206ea6100c9d2f6` |
| `00_brief/brief.yaml` | `0345d6d52eac3fc5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 51/70, Mô tả YouTube 4835/5000, Chú thích TikTok 901/2200, Chú thích Reels 866/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.20 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 17 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 199 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/m_th3.png): 'BẠN CHƯA TỪNG THẤY' trắng, 'MẶT TRỜI' vàng, 'CỦA HIỆN TẠI' trắng trên dải xanh đậm viền vàng vẫn đọc rõ; bạn nhỏ hoạt hình vẫy tay trước Mặt Trời lớn, đồng hồ, Khỉ thắc mắc và logo — hiểu ngay chủ đề. Không ảnh thật, không ảnh thiên văn của NASA. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Bạn chưa bao giờ nhìn thấy Mặt Trời của hiện tại ☀️' dài 51 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng câu trên ảnh bìa; có từ khoá người ta gõ ('Mặt Trời', 'nhìn thấy'). Video trả lời đủ (ánh sáng 8 phút 20 giây, năng lượng hàng chục nghìn năm, neutrino, hoàng hôn) — không giật tít. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (4.905 ký tự cả tiêu đề, nguồn, hashtag; dưới giới hạn 5.000). Mô tả mở bằng đúng câu móc của video, rồi tóm tắt đúng thứ tự: 150 triệu km, 300.000 km/giây, bảy vòng rưỡi, 8 phút 20 giây → Mặt Trời biến mất vẫn sáng, vẫn quay, lực hút cùng tốc độ, đo năm 2017 → lõi 15 triệu độ, đi lòng vòng, 2 giây vs 170.000 năm, cũ hơn chữ viết → neutrino, 100 tỉ hạt qua móng tay, thí nghiệm dưới núi ở Ý 2014, như 100.000 năm trước → hoàng hôn đã lặn → nhắc an toàn → câu hỏi Mặt Trăng → lời kêu gọi giống trong video. Không câu lặp, chính tả đúng; 17 nguồn rút gọn không trùng tên. TikTok/Reels: 1 câu móc tò mò + emoji vừa phải, không hứa điều video không có. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thiên văn hay ảnh thí nghiệm thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về ánh sáng và Mặt Trời; chỉ nêu tên thí nghiệm, tạp chí làm dẫn chứng, không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn, có lời nhắc không nhìn thẳng Mặt Trời. |
