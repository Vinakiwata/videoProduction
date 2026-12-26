# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-27T00:55:36+07:00 · **Chốt:** 2026-12-27T00:55:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `e8dad6b87e39dad1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 60 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả đo được ở người xem: giải thích lại được AI trò chuyện viết bằng cách đoán từng mảnh chữ tiếp theo, giống gợi ý chữ trên bàn phím; hiểu vì sao hỏi hai lần ra hai câu khác nhau và vì sao đôi khi viết sai mà chắc chắn; biết kiểm lại điều quan trọng ở nguồn đáng tin; theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò; họ dùng bàn phím điện thoại hằng ngày và nhiều người đã hỏi chatbot làm bài, nên chủ đề chạm thẳng người xem. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Kênh khi-kham-pha, 1080×1920 30 fps theo hồ sơ 3 nền tảng (BRF-A04 đạt); 60 s theo mặc định kênh. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Font Be Vietnam Pro, giọng VieNeu Xuân Vĩnh theo bộ nhận diện (BRF-A03 đạt); CTA bản Reels 'Theo dõi Khỉ Khám Phá…' (trang Facebook/Instagram mang tên Khỉ Khám Phá), thêm biểu cảm logo-kkp; tone 'không phán xét người xem'. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising false; giả định ghi rõ không nêu tên hãng, sản phẩm hay mô hình AI; bàn phím và chatbot vẽ chung, không logo. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một ý chính (viết bằng cách đoán từng mảnh chữ) với một phép so sánh (bàn phím ↔ chatbot), hai hệ quả ngắn (câu trả lời khác nhau, đôi khi sai mà chắc chắn) và một việc làm được trong 60 s, vừa khối lượng. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Sáu giả định truy về chủ dự án hoặc luật kênh: yêu cầu 27/12/2026 và danh sách loạt (tập #5), bài học 26/12/2026 về một câu hỏi một phép so sánh, không nêu tên hãng, không khẳng định chuyện 'hiểu' đang tranh luận, luật giữ chân và kín khung, hai bản theo nền tảng; bản Reels: câu cuối và logo màn kết mang tên Khỉ Khám Phá. |
