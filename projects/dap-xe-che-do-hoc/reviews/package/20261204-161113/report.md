# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-04T16:11:13+07:00 · **Chốt:** 2026-12-04T16:11:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:e98a0df2b772` |
| `10_final/video.mp4` | `7e743353e4ef2b58` |
| `01_script/script.yaml` | `2db70f5d247c67e5` |
| `00_brief/brief.yaml` | `9027007687afcab9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 43/70, Mô tả YouTube 2274/5000, Chú thích TikTok 415/2200, Chú thích Reels 395/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.21 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 7 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, giống khung 0 của master (PKG-A05) — khung 0 là cảnh động có chữ móc, đúng luật 'móc 2 giây'. Thu về 108×192 rồi xem (/tmp/dx/thumb_small.png): 'đạp xe 20 phút: não bật chế độ học' vàng trên tấm nền xanh đậm vẫn đọc được, nằm trong vùng an toàn; bạn nhỏ đội mũ bảo hiểm đạp xe, bong bóng não. Không ảnh thật, không người nổi tiếng, không hãng xe. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube "Đạp xe 20 phút, não bạn bật 'chế độ học' 🧠🚴" dài 43 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; có từ khoá người ta gõ tìm ('đạp xe', 'não', 'học'); trùng chữ móc trên ảnh bìa; video trả lời đủ bằng cơ chế + ba thí nghiệm + công thức — không hứa quá ('có thể giúp', có câu 'mỗi người một khác'). |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.658 ký tự cả nguồn, hashtag; dưới 5.000). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự: máu và ô xy; BDNF và kết nối mới; thí nghiệm đi bộ nhanh 20 phút (ghi rõ đi bộ, không phải đạp xe); chạy nước rút → từ mới nhanh hơn 20%; đạp 4 tiếng sau khi học; công thức 'vẫn nói được', sáng học chiều đạp; 'mỗi người một khác' → câu hỏi bình luận với từ khoá dễ gõ "20 phút" → lời kêu gọi giống trong video. 7 nguồn đủ tên và đường dẫn; tên rút gọn ở TikTok/Reels không trùng nhau. Hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. Chú thích TikTok/Reels 1–2 câu, có emoji vừa phải và lời mời bình luận "20 phút". Phụ đề tiếng Anh subtitles.en.srt 18 cue trùng mốc tiếng Việt (package build kiểm), UPLOAD.md có bước thêm tiếng Anh. Không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về vận động và trí nhớ; xe đạp, mũ bảo hiểm vẽ chung chung, không nêu hãng trong lời hay hình; không sản phẩm, thương hiệu, ứng dụng hay nhà tài trợ; không khuyên thực phẩm chức năng. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung an toàn: nhân vật đội mũ bảo hiểm, cường độ 'vừa sức, vẫn nói được'. |
