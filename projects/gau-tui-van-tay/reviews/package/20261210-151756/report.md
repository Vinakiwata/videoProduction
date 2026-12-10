# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-10T15:17:56+07:00 · **Chốt:** 2026-12-10T15:17:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:0f91c17d19c8` |
| `10_final/video.mp4` | `f599f0a0dd176f4e` |
| `01_script/script.yaml` | `a0f4c914dfd73c96` |
| `00_brief/brief.yaml` | `ba9305f38fcf1081` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 36/70, Mô tả YouTube 2124/5000, Chú thích TikTok 249/2200, Chú thích Reels 305/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.15 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 6 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 trùng khung 0 của master (PKG-A05): đầu ngón người và đầu ngón gấu túi cùng vân móc, chữ móc 'vân tay như người!' 80 px. Thu về 108×192 (/tmp/gt/th.png): chữ vàng trên nền xanh đậm vẫn đọc được, hai đầu ngón và đường vân nhận ra rõ; nhãn loạt 'Động vật kỳ lạ #4' nhỏ nhưng thấy; nằm trong vùng an toàn. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Gấu túi có vân tay giống hệt người 🐨' (36 ký tự ≤ 70), dạng khẳng định lạ, không mở bằng 'Vì sao'; có từ khoá 'gấu túi', 'vân tay'; trùng câu móc đầu video; video chứng minh bằng kính hiển vi điện tử và bài gốc 1997. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem: câu móc; tóm tắt đúng thứ tự video: thú có túi, hai ngón cái → vân là đường gờ, vân móc/xoáy → nhà khoa học Úc 1990s, kính hiển vi điện tử → 1975 tinh tinh, tin đồn cảnh sát nhầm chưa có vụ nào → chuột túi không có, tách 100 triệu năm → tiến hoá hội tụ, chọn lá → 2009 ma sát, chưa có lời giải; lời mời bình luận, tập sau ếch đóng băng rồi sống lại, lời kêu gọi giống video. 6 nguồn không trùng tên, link đúng bài. tiktok.txt/reels.txt 1–2 câu có emoji, 5 hashtag mỗi nền tảng có #dongvatkyla, không lặp, không lỗi chính tả. Phụ đề tiếng Anh subtitles.en.srt 37 cue = 37 cue tiếng Việt, mỗi dòng ≤ 50 ký tự. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: chủ dự án quyết định bỏ nhãn trong video và chữ đăng từ 08/12/2026 (kênh không còn brand.ai_disclosure), tự gắn nhãn AI bằng công cụ của nền tảng khi tải lên. Không tự tải lên nền tảng. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về gấu túi; không thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false theo brief (học sinh trung học và người lớn tò mò). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. An toàn: không khuyến khích bắt hay nuôi gấu túi; không cảnh ghê. |
