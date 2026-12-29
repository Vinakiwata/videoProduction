# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-29T15:56:41+07:00 · **Chốt:** 2026-12-29T15:56:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `634b17f578e5ede7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 60 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả đo được ở người xem: giải thích lại được vì sao mèo lớn hiếm kêu meo với mèo khác mà kêu với người (tiếng mèo con giữ lại để gọi người chăm, học rằng kêu thì được đáp); biết tiếng khóc giấu trong tiếng gừ gừ khi đói; thử chớp mắt chậm; theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò; mèo là vật nuôi phổ biến ở Việt Nam, ai nuôi mèo cũng từng bị mèo kêu đòi ăn, nên vấn đề chạm thẳng người xem. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Kênh khi-kham-pha, 1080×1920 30 fps theo hồ sơ 3 nền tảng (BRF-A04 đạt); 60 s theo mặc định kênh, độ dài do nội dung quyết định theo chủ dự án 28/12/2026. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Font Be Vietnam Pro, giọng VieNeu Xuân Vĩnh theo bộ nhận diện (BRF-A03 đạt); CTA 'Theo dõi Khỉ Khám Phá…'; tone thân thiện, không phán xét người nuôi mèo. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising false; giả định ghi rõ không nêu tên hãng thức ăn mèo; mèo vẽ chung, không nhân vật có bản quyền. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một vấn đề (mèo lớn không meo với nhau mà meo với bạn) với một phép so sánh xuyên suốt (tiếng meo là tiếng mèo con gọi mẹ, bạn đóng vai mèo mẹ), một điều lạ hơn (tiếng khóc giấu trong tiếng gừ gừ khi đói), một việc làm được (chớp mắt chậm) trong 60 s, vừa khối lượng. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Sáu giả định truy về chủ dự án hoặc luật kênh: danh sách loạt #24 và lời hứa của tập trước, luật mở bằng vấn đề 28/12/2026, độ dài do nội dung, cách nói chỗ khoa học còn bàn, tập sau dự kiến, không nêu hãng. |
