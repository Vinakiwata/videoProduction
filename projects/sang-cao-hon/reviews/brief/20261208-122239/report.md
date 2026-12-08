# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** sang-cao-hon
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-08T12:22:39+07:00 · **Chốt:** 2026-12-08T12:22:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `e572e2c612345a6a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 40 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 40 giây giải thích lại được vì sao sáng cao hơn tối (đĩa đệm bị ép mất nước, đêm hút nước phồng lại; khoảng 1–2 cm; hơn nửa phần hụt trong giờ đầu), biết đo chiều cao cùng một giờ, rồi thử đo tối nay/sáng mai, bình luận và bấm Theo dõi. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò'. Trải nghiệm ai cũng có (đo chiều cao); từ vựng đời thường: 'đĩa đệm' giải thích ngay là 'miếng đệm mềm giữa các đốt sống'; không đọc 'áp suất thẩm thấu'. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels, target_duration_s 40 ≤ giới hạn 180 giây Shorts/Reels và 600 giây TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: màu nhận diện, scene_colors, font Be Vietnam Pro, giọng VieNeu Xuân Vĩnh +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề sinh lý học; không sản phẩm, thương hiệu, thực phẩm hay dụng cụ tăng chiều cao; không lời khuyên y tế. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Mục tiêu 40 s cho một mạch: móc + con số (khoảng 5 s) → thủ phạm đĩa đệm bị ép (khoảng 11 s) → hồi phục ban đêm, giờ đầu hụt nhiều nhất, đo cùng giờ (khoảng 11 s) → phép thử tự làm + hứa tập sau + theo dõi (khoảng 10 s). Một ý chính, vừa thời lượng. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 5 giả định ghi rõ: audience theo kênh; chủ đề do chủ dự án duyệt, tập 2 loạt 'Bí mật cơ thể', video mây đã hứa tập này; luật móc 2 giây + 10 giây đầu; bài học không để quá 2 sơ đồ liền nhau; kiểu nhân vật/bàn tay đã duyệt. |
