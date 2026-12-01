# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-29T15:09:01+07:00 · **Chốt:** 2026-11-29T15:09:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:adf6469b6ca4` |
| `10_final/video.mp4` | `1958a4a03f79c897` |
| `01_script/script.yaml` | `6bb041854d187688` |
| `00_brief/brief.yaml` | `5da9e63a441015ce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 55/70, Mô tả YouTube 3294/5000, Chú thích TikTok 295/2200, Chú thích Reels 276/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.16 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 14 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 154 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi phóng lên xem (/tmp/mb3/thumb_s.png): câu 'Máy bay / 400 tấn / sao bay được?' ba dòng vàng trên tấm nền xanh đậm vẫn đọc được. Máy bay ngóc mũi và Khỉ thắc mắc nhận ra được, trời xanh và đường băng đúng chủ đề. Video trả lời đúng câu hỏi trên ảnh bìa, không câu view. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Máy bay nặng 400 tấn sao bay được? ✈️ Bí mật ở đôi cánh' dài 55 ký tự (≤ 70). Mở đầu trùng câu hỏi ảnh bìa, có từ khoá người ta gõ ('máy bay nặng', 'sao bay được'). Vế 'Bí mật ở đôi cánh' đúng kết luận trong video ('việc nâng là của đôi cánh', 104 s). Chú thích TikTok móc bằng so sánh 300 ô tô và ý 'động cơ không nâng máy bay' (trả lời ở 96–107 s); Reels nhắc 'một hiểu lầm nhiều người vẫn tin' (trả lời ở 44–57 s). Không ghi 'xem hết'. Hashtag YouTube 4, TikTok 4, Reels 3 (≤ 5), trúng chủ đề (#maybay, #khoahoc) và kênh (#khikhampha); YouTube có #shorts. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem. Mô tả mở bằng đúng câu móc của video (400 tấn, hơn 300 ô tô), rồi tóm tắt đúng thứ tự 6 ý: bàn tay ngoài cửa xe → cánh bẻ dòng khí/mái chèo, lực nâng → áp suất và hiểu lầm mép sau → 7%, 500 m², 700 kg, gần 4 triệu N → tốc độ gấp ba nâng gấp chín, gần 300 km/h, cánh tà → động cơ đẩy chưa tới 1/3. Kết bằng đúng lời kêu gọi trong video. Số liệu khớp lời đọc; không câu lặp, không sai chính tả. Đủ 14 nguồn kèm link (PKG-A06); tên rút gọn ở TikTok/Reels không trùng ('NASA Glenn Research Center, Boeing, Boeing Images, FLYING Magazine, Aviation Week, Toyota Brunei'). Có ghi công font và 'tiếng động, hình minh hoạ tự tạo'. Tên hãng chỉ xuất hiện trong danh sách nguồn (trích dẫn tài liệu số liệu), không ở lời, hình hay tiêu đề. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac (VieNeu-TTS chạy trên máy chủ dự án). metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật 'AI use / Nội dung thay đổi hoặc tổng hợp' (YouTube), 'Nội dung do AI tạo' (TikTok), 'AI info' (Instagram), kèm căn cứ Luật 134/2025/QH15. Trên hình có thêm nhãn ở màn kết (FIN-C05). |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video không giới thiệu sản phẩm, thương hiệu hay nhà tài trợ; máy bay, ô tô vẽ chung chung, không logo; lời gọi 'máy bay chở khách cỡ lớn', không nêu tên hãng (video mẫu chủ dự án gửi có nêu Boeing 747, bản này cố ý không). metadata paid_promotion: false, UPLOAD.md ghi 'Quảng cáo trả phí: Không'. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md bước 4 hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung vật lý THPT (lực nâng, áp suất), văn phong nghiêm túc vừa phải, phù hợp quyết định này. |
