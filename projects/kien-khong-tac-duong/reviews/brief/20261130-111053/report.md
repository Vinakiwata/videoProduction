# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-30T11:10:53+07:00 · **Chốt:** 2026-11-30T11:10:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `17142a6d93bd53b1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 100 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem (làm sâu theo yêu cầu của chủ dự án 30/11/2026): sau khoảng 100 giây giải thích lại được cơ chế tắc đường ma (phản ứng chậm một nhịp làm cú phanh khuếch đại thành sóng chạy ngược khoảng 15 km/h, không ai có lỗi — thí nghiệm 22 xe) và 4 luật giúp kiến gần như không tắc ở mật độ gấp đôi (không ích kỷ; tự chia làn bằng một quy tắc rẽ, không cần chỉ huy; đông quá thì chờ — đèn điều tiết cao tốc; lấp ổ gà bằng thân mình), rút ra ý 'nhường một chút, cả đoàn nhanh hơn' và mẹo lái xe — rồi bình luận và bấm Theo dõi. Đo được: người xem nói lại được vì sao cú phanh nhỏ thành tắc và ít nhất 2 luật. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' (theo hồ sơ kênh). Đủ để chọn từ vựng: 'mật độ' nói bằng 'chật kín bao nhiêu phần đường', 'sóng tắc' bằng hình hàng xe; ví dụ quen thuộc với người xem Việt Nam (giờ tan tầm, Hà Nội, TP.HCM, xe máy). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 100 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). Độ dài có giả định rõ (thêm chiều sâu theo yêu cầu, vẫn ngắn hơn bản SpaceX 113 giây). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ 6 biểu cảm và logo; nhãn AI bottom_edge 30 px. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề khoa học hành vi động vật và giao thông; không nhắc sản phẩm, hãng xe, ứng dụng bản đồ hay nhà tài trợ; xe vẽ chung chung không logo (giả định ghi rõ). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 5 ý trong khoảng 100 giây: móc (kẹt xe không lý do vs kiến; bí mật ở luật chơi) → cơ chế tắc đường ma (22 xe, phản ứng chậm một nhịp, sóng ngược 15 km/h, không ai có lỗi) → 3 luật đầu (không ích kỷ, quy tắc rẽ tạo 3 làn, đông quá thì chờ = đèn điều tiết) → luật 4 lấp ổ gà → bài học (nhường một chút, mẹo lái, một xe chạy đều làm tan sóng) + câu hỏi bình luận. Khoảng 20 giây mỗi ý. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; độ dài 100 giây sau khi làm sâu (cơ chế phản ứng, sóng ngược, không ai có lỗi, quy tắc rẽ, đèn điều tiết, bài học nhường); bỏ câu 1,2 tỷ USD của Hà Nội (ước tính không công bố cách tính, chủ dự án hỏi kiểm chứng); nói 'gần như không bao giờ tắc'; lời kêu gọi 'Theo dõi'; áp bài học chống tẻ nhạt; không nêu tên nhà khoa học, không ảnh người thật, không logo hãng xe. |
