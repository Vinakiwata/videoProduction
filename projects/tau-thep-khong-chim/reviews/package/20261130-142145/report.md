# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-30T14:21:45+07:00 · **Chốt:** 2026-11-30T14:21:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:0f57f9655783` |
| `10_final/video.mp4` | `fc1556fbd950d8df` |
| `01_script/script.yaml` | `87243fec5835333a` |
| `00_brief/brief.yaml` | `f6baec4d6655ccb2` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 53/70, Mô tả YouTube 3471/5000, Chú thích TikTok 487/2200, Chú thích Reels 467/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.19 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 12 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 182 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/t_th.png): 'TÀU 200.000 TẤN' trắng và 'SAO KHÔNG CHÌM?!' vàng trên dải xanh đậm viền vàng vẫn đọc rõ; tàu hàng đầy container nổi trên mặt biển, dưới nước cây đinh chìm với mũi tên vàng chỉ xuống — nghịch lý nhận ra ngay; Khỉ thắc mắc và logo ở góc. Tàu không tên, không logo hãng. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Con tàu nặng 200.000 tấn bằng thép, sao không chìm? 🚢' dài 53 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng câu hỏi 'TÀU 200.000 TẤN SAO KHÔNG CHÌM?!' của ảnh bìa; có từ khoá người ta gõ ('tàu', 'thép', 'không chìm'). Video trả lời đúng câu hỏi (Ác-si-mét, phép tính 195.000 m³, thân rỗng); con số 200.000 tấn đúng nguồn với tàu chở đầy hàng (hàng đã 240.000 tấn), mô tả nói rõ 'chở đầy hàng, nặng hơn 200.000 tấn'. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem. Mô tả mở bằng đúng câu móc của video (đinh chìm, tàu chở đầy hàng hơn 200.000 tấn = 500 máy bay 400 tấn nổi), rồi tóm tắt đúng thứ tự: chiếm chỗ và nước đẩy lên → Ác-si-mét, chìm tới khi cân bằng → 195.000 m³, 78 bể, khối thép 29 m → thân rỗng, 'nổi không phải vì nhẹ' → vạch tải trọng, nước ngọt → tàu chìm khi nước chiếm chỗ không khí, Titanic 16 khoang/4/ít nhất 5 → thí nghiệm giấy bạc → câu hỏi đồng xu → lời 'Theo dõi kênh…' giống CTA. Mọi con số trùng lời đọc. 12 nguồn có link, tool tự nối; không câu lặp, không lỗi chính tả. tiktok.txt và reels.txt ngắn, móc tò mò, 'cuối video' đúng (phần tàu chìm ở 70–80 s, sau đó là thí nghiệm); hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả người thật hay ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video khoa học về lực đẩy Ác-si-mét; không nêu tên tàu, hãng tàu, hãng máy bay trong video hay chữ đăng (chỉ trong danh sách nguồn), không sản phẩm hay nhà tài trợ; tàu vẽ chung chung không logo. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, thí nghiệm giấy bạc an toàn; Titanic chỉ minh hoạ khoang ngập, không cảnh thương vong. |
