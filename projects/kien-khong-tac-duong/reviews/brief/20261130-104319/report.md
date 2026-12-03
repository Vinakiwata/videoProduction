# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-30T10:43:19+07:00 · **Chốt:** 2026-11-30T10:43:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `eb1874904c97e23a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 90 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 90 giây giải thích lại được vì sao đường đông lại tắc dù không có tai nạn (một cú phanh nhỏ lan thành sóng tắc — thí nghiệm 22 xe), 3 bí quyết giúp kiến gần như không tắc ở mật độ gấp đôi (chung mục tiêu, tự chia làn, tự điều chỉnh tốc độ và chờ khi quá đông, lấp ổ gà bằng thân mình), rút ra mẹo lái xe (giữ khoảng cách đều, tránh phanh gấp) — rồi bình luận và bấm Theo dõi. Đo được: người xem kể lại được nguyên nhân sóng tắc và ít nhất 2 bí quyết. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' (theo hồ sơ kênh). Đủ để chọn từ vựng: 'mật độ' nói bằng 'chật kín bao nhiêu phần đường', 'sóng tắc' bằng hình hàng xe; ví dụ quen thuộc với người xem Việt Nam (giờ tan tầm, Hà Nội, TP.HCM, xe máy). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 90 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). Độ dài có giả định rõ (đủ 4 ý, ngắn hơn bản SpaceX 113 giây). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ 6 biểu cảm và logo; nhãn AI bottom_edge 30 px. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề khoa học hành vi động vật và giao thông; không nhắc sản phẩm, hãng xe, ứng dụng bản đồ hay nhà tài trợ; xe vẽ chung chung không logo (giả định ghi rõ). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 4 ý trong khoảng 90 giây: móc (kẹt xe không có tai nạn vs kiến chen chúc vẫn chạy đều) → vì sao ta tắc (thí nghiệm 22 xe, sóng tắc chạy ngược) → 3 bí quyết của kiến (chung mục tiêu, chia làn, tự điều tốc và chờ; bí mật cuối: lấp ổ gà bằng thân mình) → bài học cho người lái + câu hỏi bình luận. Khoảng 20 giây mỗi ý, vừa với nhịp Shorts. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 6 giả định ghi rõ: khán giả theo kênh; độ dài 90 giây; nói 'gần như không bao giờ tắc' cho đúng nghiên cứu, tiêu đề giữ câu hỏi của chủ dự án; lời kêu gọi 'Theo dõi' + nút THEO DÕI; áp bài học chống tẻ nhạt (nghịch lý mở đầu, bí mật để dành, so sánh gần gũi, liên hệ Việt Nam, mẹo dùng ngay); không nêu tên nhà khoa học, không ảnh người thật, không logo hãng xe. |
