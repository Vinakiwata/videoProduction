# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** xoa-mot-ngay
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T12:25:23+07:00 · **Chốt:** 2026-12-03T12:25:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `6238fa1774baa9c1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 120 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem (sửa theo chủ dự án 3/12/2026: trọng tâm là múi giờ quốc tế): sau khoảng 120 giây giải thích lại được 360° : 24 giờ = 15°/giờ nên có 24 múi giờ; mốc 0 Greenwich (1884), đông cộng tây trừ, Việt Nam +7; múi giờ là quy ước (Trung Quốc một giờ, Ấn Độ +5:30, Nepal +5:45); vì sao cần đường đổi ngày gần 180° (chuyện 1522) — rồi tự giải được chuyện Samoa bỏ thứ Sáu 30/12/2011, bình luận, bấm Theo dõi. Đo được: người xem tính được giờ Việt Nam từ giờ quốc tế và nói được vì sao Samoa nhảy một ngày. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: múi giờ giải thích từ vòng quay Trái Đất và phép chia 360 : 24; ví dụ gần gũi là giờ Việt Nam. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 120 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px. CTA sửa về đúng câu các video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề địa lý (múi giờ, đường đổi ngày) và lịch sử; không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Sáu lớp trong khoảng 120 giây: móc Samoa (khoảng 8 giây) → vì sao có múi giờ (vòng quay, 15°, 24 múi) → mốc 0 và cộng trừ (Greenwich, Việt Nam +7, múi giờ lạ) → đường đổi ngày (+12/−12 gặp nhau, chuyện 1522, gần 180°, uốn khúc) → giải chuyện Samoa (phía Mỹ 1892, lệch với Úc và New Zealand, −11 → +13, 4/7 hai lần) → kết. Khoảng 15–25 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 9 giả định ghi rõ, gồm yêu cầu của chủ dự án (Samoa chỉ là móc, trọng tâm múi giờ); khán giả theo kênh; độ dài 120 giây và mạch sáu lớp; ví dụ Việt Nam theo giờ quốc tế (không theo giờ London có đổi mùa); tiêu đề có emoji, ảnh bìa bỏ emoji; bỏ con số 775 người và chuyện Philippines; cách đọc tên riêng; cảnh có người vẽ dễ thương, không vẽ người thật; lời kêu gọi và câu hỏi bình luận. |
