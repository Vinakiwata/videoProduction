# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T14:44:11+07:00 · **Chốt:** 2026-12-03T14:44:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `f40e514f99ec6d8f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 100 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 100 giây đã tự làm phép thử Troxler 20 giây và giải thích lại được vì sao màu nhạt dần — tế bào thần kinh thích nghi với thứ không đổi (ví dụ mẩu giấy trên tay), mắt luôn rung nhẹ để làm mới hình, ở rìa tầm nhìn với hình mờ nhạt thì rung nhẹ gần như không đổi gì nên tín hiệu tắt và não lấp bằng màu xung quanh; chớp mắt hay liếc đi là màu quay lại — rồi bình luận số giây thấy màu mất, bấm Theo dõi. Đo được: người xem kể lại được ba điều kiện (nhìn yên, ở rìa, hình mờ) và vì sao chớp mắt làm màu trở lại. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: không dùng thuật ngữ 'vi chuyển động mắt' mà nói 'mắt luôn rung nhẹ'; ví dụ thích nghi là mẩu giấy trên cánh tay. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 100 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề khoa học thị giác (hiệu ứng Troxler, thích nghi thần kinh); không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Năm lớp trong khoảng 100 giây: móc (lời hứa màu sẽ biến mất) → phép thử 20 giây có đếm giờ → lộ kết quả (hình không đổi, màu mất trong đầu bạn; không phải ai cũng thấy hết) → giải thích (Troxler 1804, thích nghi, mắt rung nhẹ, rìa + hình mờ, não lấp, thí nghiệm giữ hình đứng yên trên võng mạc) → kết và lời mời. Phép thử chiếm khoảng 25 giây, phần giải thích khoảng 45 giây. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 8 giả định ghi rõ: khán giả theo kênh; độ dài 100 giây vì phép thử chiếm 25 giây; hình thử là phong cảnh hoàng hôn làm mờ, nhạt, màu cảnh; hình thử đứng yên có chủ đích, chuyển động lấy từ kim đếm giây và lời đếm; nói trung thực rằng không phải ai cũng thấy, màn hình nhỏ yếu hơn, không tiếng động cuối phép thử; không nêu số giây chính xác; cách đọc tên Troxler; lời kêu gọi và câu hỏi bình luận. |
