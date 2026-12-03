# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-29T10:12:36+07:00 · **Chốt:** 2026-11-29T10:12:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:d71d080323de` |
| `10_final/video.mp4` | `2fb7f88b947ae52d` |
| `01_script/script.yaml` | `50cbbbc4408e90a9` |
| `00_brief/brief.yaml` | `e26343beb491ebb8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 51/70, Mô tả YouTube 1282/5000, Chú thích TikTok 329/2200, Chú thích Reels 275/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.14 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 4 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 136 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi phóng lên xem: câu 'Vì sao / bầu trời / màu xanh?' ba dòng vàng trên tấm nền xanh đậm vẫn đọc được. Khỉ thắc mắc và dấu hỏi nhận ra được, nền trời xanh và đồng cỏ đúng chủ đề. Không câu view: video trả lời đúng câu hỏi trên ảnh bìa. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao bầu trời màu xanh mà hoàng hôn lại đỏ cam? 🌅' dài 52 ký tự (≤ 70). Mở đầu trùng câu hỏi ảnh bìa, có từ khoá người ta hay gõ ('vì sao bầu trời màu xanh', 'hoàng hôn đỏ'). Video có trả lời cả hai ý: đáp án ở 28,9 s, hoàng hôn ở 37–45 s. Chú thích TikTok/Reels móc tò mò, câu 'vì sao không phải màu tím' có trả lời ở 31,4 s. Không ghi 'xem hết', vì đáp án không nằm ở cuối. Hashtag YouTube 4, TikTok 4, Reels 3 (≤ 5), trúng chủ đề (#bautroi, #khoahoc) và kênh (#khikhampha); YouTube có #shorts. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt. Mô tả có câu móc trùng lời mở đầu, rồi tóm tắt đúng thứ tự video: nắng nhiều màu → sóng dài/ngắn → phân tử khí, tán xạ → sóng ngắn tán xạ mạnh nên trời xanh → tím mạnh hơn nhưng nắng ít tím, mắt nhạy xanh → hoàng hôn đi qua lớp khí dày, xanh bị tán xạ hết, còn đỏ cam. Kết bằng đúng lời kêu gọi trong video. Có đủ 4 nguồn kèm link (PKG-A06): NOAA SciJinks, NWS Flagstaff, Royal Museums Greenwich, NOAA SPC Corfidi; tên rút gọn ở TikTok/Reels không trùng nhau. Có ghi công font Be Vietnam Pro (OFL) và 'tiếng động, hình minh hoạ tự tạo'. Không chapters, không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine recording, source vieneu-mac (VieNeu-TTS chạy trên máy chủ dự án). metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật 'AI use / Nội dung thay đổi hoặc tổng hợp' (YouTube), 'Nội dung do AI tạo' (TikTok), nhãn 'AI info' (Instagram), kèm căn cứ Luật 134/2025/QH15. Trên hình có thêm nhãn ở màn kết (FIN-C05). |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video không nhắc sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false, UPLOAD.md ghi 'Quảng cáo trả phí: Không'. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md bước 4 hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Văn phong nghiêm túc vừa phải, linh vật thân thiện nhưng nội dung là vật lý THPT, phù hợp quyết định này. |
