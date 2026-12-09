# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-09T08:42:40+07:00 · **Chốt:** 2026-12-09T08:42:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `b61098446bcb99b8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 40 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | goal nêu kết quả đo được: người xem giải thích lại được vì sao bản đồ vị giác sai (mọi vùng có nụ vị giác nếm được cả năm vị, chênh lệch độ nhạy rất nhỏ, biểu đồ 1901 bị vẽ lại năm 1942 gây hiểu lầm), rồi tự thử, bình luận, Theo dõi. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' — đủ để chọn từ vựng phổ thông (nụ vị giác, năm vị) và nhịp Shorts. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 30 fps, target_duration_s 40 (≤ 60 giây Shorts; TikTok/Reels cùng khung, BRF-A04 đạt). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh: 7 màu nhận diện + scene_colors, font Be Vietnam Pro (đủ dấu tiếng Việt, SIL OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng 2,5 nửa cung, linh vật Khỉ 8 biểu cảm. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false; phép thử dùng đường ăn thường, không thương hiệu hay nhà tài trợ (ghi trong assumptions). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 40 giây ≈ 190 âm tiết ở tốc độ kênh 4,73 âm tiết/giây; 2 ý chính (năm vị khắp lưỡi; nguồn gốc bản đồ) ≈ 15 giây mỗi ý + móc và kết — vừa sức. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; chủ đề duyệt 08/12 (loạt Não lừa #4, đã hứa ở tập cù lét); luật móc và khung 0 từ số liệu 08/12; móc giữa bài; phép thử an toàn không thương hiệu; tập sau là video kế tiếp trong danh sách; không nhãn AI theo quyết định 08/12. Không trường nào lệch hồ sơ kênh mà không ghi. |
