# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-08T12:52:16+07:00 · **Chốt:** 2026-12-08T12:52:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:1b9623b6c319` |
| `10_final/video.mp4` | `b3b82377675da4dd` |
| `01_script/script.yaml` | `480c2d3e574fafe0` |
| `00_brief/brief.yaml` | `02ad116e595ffbfa` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 34/70, Mô tả YouTube 1377/5000, Chú thích TikTok 292/2200, Chú thích Reels 273/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.15 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 4 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, giống khung 0 của master (PKG-A05) — khung 0 là cảnh động có chữ móc. Thu về 108×192 rồi xem (/tmp/th/thumb_small.png): 'thìa và đũa lạnh như nhau' vàng trên tấm nền xanh đậm vẫn đọc được, bạn nhỏ bên bàn ăn nhận ra; thìa và đũa trên bàn nhỏ ở cỡ này (ghi vào việc cải thiện); nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Thìa sắt và đũa gỗ lạnh như nhau 🥄' dài 34 ký tự (≤ 70), dạng khẳng định (luật tiêu đề của kênh), có từ khoá người ta gõ tìm ('thìa sắt', 'đũa gỗ', 'lạnh'); trùng câu móc trên ảnh bìa; video giải thích ngay vì sao tay thấy khác; không hứa quá. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (1.697 ký tự, dưới 5.000). Mô tả mở bằng câu móc của video, rồi tóm tắt đúng thứ tự: cùng nhiệt độ phòng; da chỉ biết mất nhiệt, hơi ấm chảy từ tay sang; sắt nhanh, gỗ chậm; nắng gắt ngược lại; lời mời thử, hứa tập sau, theo dõi giống video. 4 nguồn không trùng tên. tiktok.txt và reels.txt 1–2 câu, emoji vừa phải, ≤ 5 hashtag mỗi nền tảng; YouTube có #shorts. Không lỗi chính tả. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI. Hình là minh hoạ 2D tự vẽ, không giả ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video vật lý đời sống; thìa, đũa không thương hiệu; không sản phẩm hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. An toàn: phép thử ở nhiệt độ phòng; phần nắng gắt chỉ kể, không mời chạm. |
