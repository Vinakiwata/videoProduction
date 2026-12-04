# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-30T12:01:25+07:00 · **Chốt:** 2026-11-30T12:01:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:7f1cc7bf8e89` |
| `10_final/video.mp4` | `6d29c18498444f80` |
| `01_script/script.yaml` | `f05b4501cc4158ab` |
| `00_brief/brief.yaml` | `17142a6d93bd53b1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 61/70, Mô tả YouTube 3951/5000, Chú thích TikTok 566/2200, Chú thích Reels 567/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.29 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 15 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 291 KB, giống khung 0 của master (PKG-A05). Thu về 108×192 rồi xem (/tmp/k_th.png): 'KIẾN KHÔNG' và 'KẸT XE?!' vàng trên dải xanh đậm viền vàng vẫn đọc rõ, 'VÌ SAO' trắng đọc được; nửa trên đường kiến nâu trên đất vàng, nửa dưới hàng xe kẹt — đối lập nhận ra ngay; Khỉ thắc mắc và logo ở góc. Không logo hãng xe. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'Vì sao kiến không bao giờ tắc đường, nhưng chúng ta thì có? 🐜' dài 61 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng câu hỏi 'VÌ SAO KIẾN KHÔNG KẸT XE?!' của ảnh bìa; có từ khoá người ta gõ ('kiến', 'tắc đường'). Video trả lời đúng câu hỏi, và nói rõ 'gần như không bao giờ' trong lời và mô tả. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem. Mô tả mở bằng đúng câu móc của video, rồi tóm tắt đúng thứ tự: vì sao ta tắc (22 xe, 30 km/h, chậm một nhịp, sóng ngược 15 km/h, tắc đường ma, không ai có lỗi) → kiến chạy ở 80% → luật 1–4 (không ích kỷ, 3 làn nhờ quy tắc rẽ, đông thì chờ = đèn điều tiết, lấp ổ gà, mồi giảm tới 30%) → bài học + xe tự lái → câu hỏi chọn luật → lời 'Theo dõi kênh…' giống CTA. Mọi con số trùng kịch bản. 15 nguồn có link, tên rút gọn không trùng. Chú thích TikTok và Reels ngắn, emoji vừa phải, có câu hỏi bình luận và 'Theo dõi Khỉ'; gợi 'luật cuối khó tin' đúng nội dung cuối video. Hashtag 3–5 mỗi nền tảng, trúng chủ đề (#khoahoc, #kien, #giaothong) và kênh (#khikhampha), YouTube có #shorts. Không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật khai báo nội dung AI trên YouTube, TikTok, Reels, dẫn Luật Trí tuệ nhân tạo 134/2025/QH15. Hình là minh hoạ 2D tự vẽ, không giả người thật hay ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video khoa học về hành vi kiến và giao thông; không nhắc sản phẩm, hãng xe, ứng dụng hay nhà tài trợ; xe vẽ chung chung không logo. metadata paid_promotion: false, UPLOAD.md 'Quảng cáo trả phí: Không'. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung khoa học, không có gì không phù hợp (bóng ma vẽ dễ thương, chỉ minh hoạ tên gọi). |
