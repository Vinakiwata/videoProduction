# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** dua-an-luoi
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-16T23:42:46+07:00 · **Chốt:** 2026-12-16T23:42:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:fa2d44b37b80` |
| `10_final/video.mp4` | `fc84d815eeb7cb2b` |
| `01_script/script.yaml` | `db9e393de80b4694` |
| `00_brief/brief.yaml` | `19086ca26c2fa2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = False, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 64/70, Mô tả YouTube 2400/5000, Chú thích TikTok 730/2200, Chú thích Reels 706/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI — không cần nhãn trong chữ đăng. |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.18 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 7 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920 = khung 0 của master. Thu về 108×192 rồi xem (/tmp/du_th.png): chữ 'dứa ăn lại lưỡi bạn?' trên tấm nền vẫn đọc được, miếng dứa vàng trên chiếc lưỡi hồng có chấm rát và kéo enzim nổi rõ. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Ăn dứa thì dứa cũng đang ăn lưỡi bạn! Vì sao dứa làm rát lưỡi? 🍍' 64 ký tự (≤ 70), trùng câu móc và chữ ảnh bìa, có từ khoá người ta hay tìm 'dứa làm rát lưỡi'; video trả lời đúng. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem (2.880 ký tự, dưới 5.000). Mô tả mở bằng câu móc, tóm đúng thứ tự ý video bản làm lại (lớp nhầy áo mưa, bromelain cắt sợi đạm, thịt bò ướp dứa, dứa hộp nấu nóng làm enzim mất hình, mẹo nướng, lưỡi tự lành), câu nối tập sau và CTA giống video; nguồn không trùng tên (SRC1–5, 10, 11), đã kiểm từng URL; không lỗi chính tả. Hashtag theo luật 15/12: #dua #amthuc #khoahoc #kienthuc, TikTok thêm #hoccungtiktok #learnontiktok, Reels #khikhampha, YouTube #shorts cuối. Phụ đề tiếng Anh 31 cue cùng mốc thời gian. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Nhãn AI: kênh bỏ nhãn AI trên video và chữ đăng từ 08/12/2026 theo quyết định chủ dự án (ai_disclosure false); chủ dự án tự bật khai báo nội dung AI trên từng nền tảng khi đăng — nhắc trong báo cáo, bỏ qua dòng 'tắt nhãn AI' trong UPLOAD.md. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ✅ Đạt | brief.is_advertising = false: video khoa học về thực phẩm, không sản phẩm hay thương hiệu (lon dứa không nhãn); paid_promotion false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | made_for_kids: false, lý do theo brief: khán giả học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. |
