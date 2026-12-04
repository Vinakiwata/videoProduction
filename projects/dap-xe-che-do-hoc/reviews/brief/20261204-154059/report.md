# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-04T15:40:59+07:00 · **Chốt:** 2026-12-04T15:41:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `9027007687afcab9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 55 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 55 giây giải thích lại được vì sao vận động khoảng 20 phút có thể giúp học tốt hơn (máu lên não, BDNF như phân bón cho kết nối thần kinh), dẫn được 3 thí nghiệm (20 phút đi bộ nhanh → trẻ tập trung, đọc hiểu tốt hơn; từ vựng nhanh hơn 20% sau chạy nước rút; vận động 4 tiếng sau khi học → nhớ lâu hơn), áp dụng công thức đạp xe vừa sức 20 phút rồi học, bình luận '20 phút' và bấm Theo dõi. Đo được: người xem nhắc lại được công thức và một thí nghiệm. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò'. Đúng nhóm đang học thi — chủ đề học tập có ích ngay. Từ vựng: không dùng 'neurotrophin', 'catecholamine', 'củng cố trí nhớ' mà nói 'phân bón cho tế bào não', 'não cất bài kỹ hơn'. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề sức khoẻ và học tập; xe đạp vẽ chung chung không logo; không nêu hãng xe, ứng dụng hay phòng tập; không sản phẩm hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Mục tiêu 55 giây cho một mạch: móc (lời hứa cụ thể) → cơ chế (khoảng 12 s) → 3 thí nghiệm (khoảng 18 s) → công thức áp dụng (khoảng 12 s) → kêu gọi bình luận '20 phút' + theo dõi (khoảng 6 s). Vừa với 1 ý chính và 3 bằng chứng. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: mục tiêu tăng xem và tương tác + luật móc 2 giây; độ dài 55 s một mạch; 'chế độ học' là ví von, nói 'có thể'; nghiên cứu 20 phút là đi bộ nhanh, nêu đúng loại vận động từng thí nghiệm; cách đọc BDNF; cường độ vừa sức, không hãng; nhân vật và Khỉ. |
