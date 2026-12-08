# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-08T11:57:32+07:00 · **Chốt:** 2026-12-08T11:57:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:51e74772e999` |
| `10_final/video.mp4` | `e8cb29a3da5e37dc` |
| `01_script/script.yaml` | `23a0e93ad3698934` |
| `00_brief/brief.yaml` | `ac802a6bdd202382` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 54/70, Mô tả YouTube 1802/5000, Chú thích TikTok 286/2200, Chú thích Reels 278/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.18 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 6 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, giống khung 0 của master (PKG-A05) — khung 0 là cảnh động có chữ móc. Thu về 108×192 rồi xem (/tmp/nt/thumb_small.png): bạn nhỏ trong bồn vẫy bàn tay nhăn nhận ra ngay; chữ móc 58 px ở cỡ này chỉ còn đọc lờ mờ (ghi vào việc cải thiện: Shorts lấy ảnh bìa từ khung, ở cỡ lưới vẫn thấy hình bàn tay và bồn tắm rõ); nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Ngón tay nhăn khi ngâm nước không phải vì ngấm nước 🖐️' dài 52 ký tự (≤ 70), dạng khẳng định (luật tiêu đề của kênh), có từ khoá người ta gõ tìm ('ngón tay nhăn', 'ngâm nước'); trùng chữ móc trên ảnh bìa; video trả lời đủ bằng cơ chế + bằng chứng; không hứa quá (nói rõ giả thuyết bám đồ ướt còn tranh luận). |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (dưới 5.000 ký tự). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự: không phải da phồng; thần kinh co mạch máu, thịt xẹp, da nhăn; phép thử của bác sĩ; thí nghiệm nhặt bi và nghiên cứu khác; lời hỏi số phút, hứa tập sau, theo dõi giống video. 6 nguồn không trùng tên. tiktok.txt và reels.txt 1–2 câu, emoji vừa phải, ≤ 5 hashtag mỗi nền tảng; YouTube có #shorts. Không lỗi chính tả. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video sinh lý học; không sản phẩm, hãng sữa tắm, bồn tắm hay nhà tài trợ; không lời khuyên y tế. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Cảnh tắm kín đáo (chỉ đầu, vai, tay trên bọt). |
