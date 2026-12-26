# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-26T23:53:53+07:00 · **Chốt:** 2026-12-26T23:53:54+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `8dab83af28c04e4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 60 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu (sửa 26/12/2026 sau khi chủ dự án báo video khó hiểu) nêu kết quả đo được ở người xem: giải thích lại vì sao lướt video ngắn khó dừng bằng MỘT hình so sánh (hai con chim bồ câu: hạt chắc chắn thì ăn rồi nghỉ, hạt lúc có lúc không thì mổ mãi; người lướt là chim thứ hai), não thích phần thưởng bất ngờ, bảng tin không có trang cuối; biết một cách tự tạo điểm dừng có bằng chứng; theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò; chính họ đang lướt video ngắn, nên chủ đề chạm thẳng người xem và câu mở bài là trải nghiệm của họ. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Kênh khi-kham-pha, 1080×1920 30 fps theo hồ sơ 3 nền tảng (BRF-A04 đạt); 60 s theo mặc định kênh. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Font Be Vietnam Pro, giọng VieNeu Xuân Vĩnh theo bộ nhận diện (BRF-A03 đạt); CTA bản Reels 'Theo dõi Khỉ Khám Phá…' (trang Facebook/Instagram mang tên Khỉ Khám Phá), thêm biểu cảm logo-kkp; tone 'không phán xét người xem' giữ nguyên. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising false; bản mới bỏ hẳn máy đánh bạc; không nêu tên nền tảng, ứng dụng hay hãng nào. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Bản cũ nhồi 5 ý trong 60 s (máy đánh bạc, chim, dopamine, chụp não, bảng tin) nên khó hiểu. Bản mới: một câu hỏi, một hình so sánh (hai con chim), hai lý do phụ ngắn (dopamine, không có trang cuối), một mẹo — vừa 60 s. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | Giả định truy về chủ dự án hoặc luật kênh, thêm giả định 26/12/2026 ghi rõ lý do viết lại (chủ dự án báo video khó hiểu) và các phần bỏ đi; thêm giả định bản Reels: câu cuối và logo màn kết mang tên Khỉ Khám Phá. |
