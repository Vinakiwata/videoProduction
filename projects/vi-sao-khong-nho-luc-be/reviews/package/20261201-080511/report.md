# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-12-01T08:05:11+07:00 · **Chốt:** 2026-12-01T08:05:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:c7a1f2f9f0b8` |
| `10_final/video.mp4` | `50b91dd277bee71b` |
| `01_script/script.yaml` | `ec4526961112f2f1` |
| `00_brief/brief.yaml` | `b58c62611a9ac54c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 51/70, Mô tả YouTube 4676/5000, Chú thích TikTok 1155/2200, Chú thích Reels 1199/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.19 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 16 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 187 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/v_th.png): 'VÌ SAO BẠN' trắng, 'KHÔNG NHỚ' vàng, 'LÚC LÀ EM BÉ?' trắng trên dải xanh đậm viền vàng vẫn đọc rõ; bé gái hoạt hình hai búi tóc (vẽ lại 1/12/2026, lớn hơn, mặt rõ cả ở cỡ thu nhỏ) ngồi cạnh gấu bông quay mặt ra, khung ảnh ký ức mờ dần, dấu hỏi vàng, Khỉ thắc mắc và logo — hiểu ngay chủ đề. Không ảnh trẻ em thật. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao bạn không nhớ gì về lúc mình còn là em bé? 👶' dài 51 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng câu hỏi trên ảnh bìa; có từ khoá người ta gõ ('không nhớ', 'em bé'). Video trả lời đủ (em bé có nhớ; phai quanh 7 tuổi; não lớn nhanh, chưa có lời) — không giật tít. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem. Mô tả mở bằng đúng câu móc của video ('Hơn một nghìn ngày đầu đời…', 'Sai rồi'), rồi tóm tắt đúng thứ tự: em bé vẫn nhớ (đồ chơi treo nôi; Science 2025, 26 em bé, hồi hải mã, từ 1 tuổi) → phai khi nào (Memory 2014, >60% / <40%, quanh 7 tuổi) → lý do 1 tế bào mới (Science 2014, ở chuột con; phép so sánh thư viện) → lý do 2 chưa có lời (Psychological Science 2002; sách không tên) → ở chuột ký ức quay lại (Science Advances 2023) → 40% ký ức đầu đời có thể là ghép (Psychological Science 2018) → mẹo 'rồi sao nữa?' → câu chốt và câu hỏi bình luận → lời 'Theo dõi kênh…' giống CTA. Mọi con số và tên tạp chí trùng lời đọc và màn hình; kết quả trên chuột ghi rõ 'ở chuột'. 16 nguồn có link, tool tự nối; không câu lặp, không lỗi chính tả. tiktok.txt và reels.txt ngắn, móc bằng câu hỏi về chính người xem; hashtag ≤ 5 mỗi nền tảng, YouTube có #shorts. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels. Hình là minh hoạ 2D tự vẽ, không giả người thật, không giả ảnh não thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video khoa học về trí nhớ; chỉ nêu tên tạp chí khoa học làm dẫn chứng, không sản phẩm, thương hiệu hay nhà tài trợ. metadata paid_promotion: false. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học, người lớn tò mò và phụ huynh, không nhắm trẻ dưới 13 tuổi (dù chủ đề nói về em bé). UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, an toàn; thí nghiệm trên chuột nói ngắn gọn, không cảnh gây khó chịu. |
