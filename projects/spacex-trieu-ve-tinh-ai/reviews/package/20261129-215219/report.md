# Báo cáo kiểm duyệt — Đóng gói xuất bản

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `package` · checklist "Kiểm duyệt đóng gói xuất bản" v2
- **Bắt đầu:** 2026-11-29T21:52:19+07:00 · **Chốt:** 2026-11-29T21:52:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `11_package` | `dir:835224ce8565` |
| `10_final/video.mp4` | `a6f1a9e980906464` |
| `01_script/script.yaml` | `50fbde90c412c7a9` |
| `00_brief/brief.yaml` | `ce04b11e88643a5a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| PKG-A01 | Cấu trúc | Gói đủ file (metadata, video, phụ đề, ảnh bìa, chữ đăng 3 nền tảng, UPLOAD.md) | Chặn | auto | ✅ Đạt | Gói đủ 8 file: metadata.yaml, video.mp4, subtitles.vi.srt, thumbnail.jpg, youtube.txt, tiktok.txt, reels.txt, UPLOAD.md. |
| PKG-A02 | Cấu trúc | metadata.yaml đúng khung, không còn TODO | Chặn | auto | ✅ Đạt | metadata.yaml đủ khoá: dành cho trẻ em = False, khai báo AI = True, quảng cáo = False; không còn TODO; hashtag Reels ≤ 5. |
| PKG-A03 | Chữ đăng | Giới hạn chữ (tiêu đề YouTube ≤ 70, mô tả ≤ 5000, chú thích TikTok/Reels ≤ 2200) | Nghiêm trọng | auto | ✅ Đạt | Tiêu đề YouTube 66/70, Mô tả YouTube 4174/5000, Chú thích TikTok 385/2200, Chú thích Reels 349/2200 ký tự. |
| PKG-A04 | Pháp lý | Mọi file chữ đăng có dòng nhãn AI; metadata bật khai báo AI | Chặn | auto | ✅ Đạt | Cả 3 file chữ đăng có dòng "Giọng đọc tạo bằng AI"; metadata ai_disclosure: true (bật nhãn AI khi tải lên). |
| PKG-A05 | Ảnh bìa | Ảnh bìa JPEG dọc đúng khung brief, < 2 MB, giống khung 0 của master | Nghiêm trọng | auto | ✅ Đạt | Ảnh bìa JPEG 1080×1920, 0.35 MB < 2 MB, giống khung 0 của master. |
| PKG-A06 | Mô tả | Mô tả YouTube có đủ nguồn tham khảo của kịch bản (kèm link) | Nghiêm trọng | auto | ✅ Đạt | youtube.txt có đủ 12 nguồn tham khảo của kịch bản (kèm link). |
| PKG-A07 | Toàn vẹn | Gói dựng từ đúng master và phụ đề hiện tại (video, phụ đề trùng byte 10_final) | Chặn | auto | ✅ Đạt | Gói dựng từ đúng master và phụ đề hiện tại; mọi file trùng lúc dựng. |
| PKG-C01 | Ảnh bìa | Ảnh bìa đọc được ở cỡ nhỏ, khớp nội dung | Nghiêm trọng | Claude | ✅ Đạt | thumbnail.jpg 1080×1920, 342 KB, giống khung 0 của master (PKG-A05) — ảnh bìa giữ bản chủ dự án đã góp ý (không chữ TIN NÓNG). Thu về 108×192 (/tmp/sx_th_small.png): '1 TRIỆU' vàng rất to đọc rõ, 'VỆ TINH AI?!' trắng đọc được; Trái Đất, dòng vệ tinh vàng, vệ tinh lớn nổi trên nền sao; Khỉ ngạc nhiên nhận ra ở góc. Không logo hãng. |
| PKG-C02 | Tiêu đề | Tiêu đề và chú thích trung thực, có từ khoá, móc tò mò | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề YouTube 'SpaceX được phép phóng 1 TRIỆU vệ tinh làm trung tâm dữ liệu AI 🛰️' dài 66 ký tự (≤ 70), giữ đúng câu chủ dự án đặt; trùng '1 TRIỆU VỆ TINH AI?!' của ảnh bìa; có từ khoá người ta gõ ('SpaceX', 'vệ tinh', 'trung tâm dữ liệu AI'). 'được phép' khớp đúng nội dung (giấy phép có điều kiện), không hứa điều video không có. |
| PKG-C03 | Mô tả | Mô tả có tóm tắt đúng nội dung, nguồn tham khảo, ghi công tài nguyên | Nghiêm trọng | Claude | ✅ Đạt | Đọc youtube.txt như người xem. Mô tả mở bằng đúng câu móc của video (đưa trung tâm dữ liệu lên vũ trụ) và tin (FCC, 25/11/2026), rồi tóm tắt đúng thứ tự 7 ý của bản 2: Starlink ×100 → 175 kW, gấp đôi điện cả Việt Nam (87.600 MW) → vì sao lên trời (100.000 hộ, nước, nắng liên tục) → lời chào 'Xin chào, người Trái Đất!' → bài toán làm mát (chân không, phích, 1.600 m² ≈ 4 sân) → rủi ro (×10.000, ba bên phản đối, Amazon chê) → mốc 2033/2040, rác chưa duyệt; rồi câu hỏi chọn phe + lời 'Theo dõi kênh…' giống CTA trong video. Mọi con số trùng kịch bản. 12 nguồn có link, không trùng tên rút gọn (ba bài Scientific American ghi rõ nội dung khác nhau). Chú thích TikTok/Reels ngắn, emoji vừa phải, có 'Theo dõi Khỉ', Reels có câu chọn phe; không hứa 'xem hết'. Hashtag 3–4 mỗi nền tảng (#vutru, #khoahoc, #khikhampha), YouTube có #shorts. Không lỗi chính tả, không câu lặp. |
| PKG-C04 | Pháp lý | Gắn nhãn nội dung AI theo Luật Trí tuệ nhân tạo và khai báo khi tải lên | Chặn | Claude | ✅ Đạt | Cả 3 file chữ có dòng 'Giọng đọc tạo bằng AI (VieNeu-TTS).' (PKG-A04), đúng sự thật: voice_manifest engine vieneu-mac. metadata ai_disclosure: true. UPLOAD.md hướng dẫn bật 'AI use / Nội dung thay đổi hoặc tổng hợp' (YouTube), 'Nội dung do AI tạo' (TikTok), 'AI info' (Reels), dẫn Luật Trí tuệ nhân tạo 134/2025/QH15. Hình là minh hoạ 2D tự vẽ, không giả người thật hay ảnh thật. |
| PKG-C05 | Pháp lý | Nếu có quảng cáo/tài trợ — đánh dấu "Có quảng cáo trả phí" và ghi rõ trong video/mô tả | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false: video đưa tin khoa học – công nghệ; SpaceX, Starlink, Amazon, Viasat chỉ là chủ thể tin, câu 'SpaceX hay Amazon?' là câu hỏi ý kiến về tin, không giới thiệu sản phẩm, không kêu gọi mua, không nhà tài trợ, không logo hãng. metadata paid_promotion: false, UPLOAD.md 'Quảng cáo trả phí: Không'. |
| PKG-C07 | Đối tượng | Đã quyết định "dành cho trẻ em" hay không đúng quy định | Nghiêm trọng | Claude | ✅ Đạt | metadata made_for_kids: false, lý do theo brief: khán giả là học sinh trung học và người lớn tò mò, không nhắm trẻ dưới 13 tuổi. UPLOAD.md hướng dẫn chọn 'Không, nội dung này không dành cho trẻ em'. Nội dung tin công nghệ vũ trụ, không có gì không phù hợp. |
