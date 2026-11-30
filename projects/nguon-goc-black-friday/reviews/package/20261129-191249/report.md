# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-29T19:12:49+07:00 · **Chốt:** 2026-11-29T19:12:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:2be7c5ad0615` |
| `10_final/video.mp4` | `9a33569b5fbf8166` |
| `01_script/script.yaml` | `0fcf554b4f916a19` |
| `00_brief/brief.yaml` | `62ac65dd2bcf5a18` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 63/70, Mô tả YouTube 2915/5000, Chú thích TikTok 362/2200, Chú thích Reels 346/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.17 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 10 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 164 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi phóng lên xem (/tmp/bf/thumb_s.png): câu 'Vì sao gọi là / Thứ Sáu ĐEN?' hai dòng vàng trên tấm nền xanh đậm vẫn đọc được; tờ lịch đen nổi rõ giữa phố sáng màu, Khỉ thắc mắc nhận ra được. Video trả lời đúng câu hỏi trên ảnh bìa, không câu view. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao gọi là “Thứ Sáu ĐEN”? Sự thật về Black Friday ít ai biết' dài 63 ký tự (≤ 70). Mở đầu trùng câu hỏi ảnh bìa, có từ khoá người ta gõ ('Black Friday', 'Thứ Sáu Đen'); vế 'sự thật ít ai biết' được video giao đủ (nguồn gốc cảnh sát Philadelphia, chuyện sổ sách ra đời sau, 2 lời đồn bị bác) — thu hút theo lời dặn của chủ dự án mà không hứa điều video không có. Chú thích TikTok móc bằng nghịch lý 'ngày vui mà tên là Thứ Sáu ĐEN' và 'không phải vì tiền lãi' (trả lời ở 23–30 s và 103–109 s); Reels nhắc 'những người cảnh sát giao thông' (trả lời ở 50–77 s; Philadelphia Bulletin nhắc đội cảnh sát giao thông). Không ghi 'xem hết'. Hashtag YouTube 4, TikTok 4, Reels 3 (≤ 5), trúng chủ đề (#blackfriday, #lichsu) và kênh (#khikhampha); YouTube có #shorts. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem. Mô tả mở bằng đúng câu hỏi của video, rồi tóm tắt đúng thứ tự 5 ý: mực đỏ/đen và mốc 1981 → 'đen' = tai hoạ, 24/9/1869 → cảnh sát Philadelphia, ngày sau Lễ Tạ ơn → 'Big Friday' thất bại, lan khắp nước Mỹ rồi ra thế giới → lời đồn nô lệ sai. Kết bằng đúng lời kêu gọi trong video. Số liệu khớp lời đọc; không câu lặp, không sai chính tả. Đủ 10 nguồn kèm link (PKG-A06). Tên rút gọn ở TikTok/Reels không trùng nhau, có 'Britannica' và 'Britannica (video)' là hai trang khác nhau của cùng nhà xuất bản (chấp nhận được). Có ghi công font và 'tiếng động, hình minh hoạ tự tạo'. Không nêu tên cửa hàng, sàn hay chương trình giảm giá nào. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật 'AI use / Nội dung thay đổi hoặc tổng hợp' (YouTube), 'Nội dung do AI tạo' (TikTok), 'AI info' (Instagram), kèm căn cứ Luật 134/2025/QH15. Trên hình có thêm nhãn ở màn kết (FIN-C05). |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video giải thích lịch sử tên gọi, không giới thiệu sản phẩm, cửa hàng, sàn hay nhà tài trợ; cửa hàng, túi, biển giảm giá vẽ chung chung không tên; chữ đăng không kêu gọi mua sắm. metadata paid_promotion: false, UPLOAD.md ghi 'Quảng cáo trả phí: Không'. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung lịch sử – ngôn ngữ, có nhắc thị trường vàng và chế độ nô lệ (trung tính), phù hợp quyết định này. |
