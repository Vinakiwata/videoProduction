# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-15T23:41:45+07:00 · **Chốt:** 2026-12-15T23:41:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `e7750165805757c7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 60 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu dạng kết quả: sau ~60 s người xem giải thích lại được vì sao cắt hành chảy nước mắt (vỡ ngăn, enzyme thứ ba tạo khí cay mắt, dao nén lớp làm sương phụt), vì sao cây hành làm vậy (đuổi kẻ đào bới), vì sao mắt chảy nước (tự vệ rửa trôi), biết dao sắc cắt chậm và để hành lạnh, và theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò, xem trên điện thoại (hồ sơ kênh). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Khung 1080×1920 30 fps cho YouTube Shorts/TikTok/Reels; ~60 s (BRF-A04 pass); giọng câu ngắn, ngắt quãng (nghỉ câu 0,4 s, nghỉ hỏi 0,5 s) như tập #2 chủ dự án yêu cầu; ngắt 1 s trước câu nối. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Bộ nhận diện kênh đủ: 7 màu, Be Vietnam Pro, giọng Xuân Vĩnh +2,5 nửa cung, scene_colors (gồm đỏ đã duyệt, dùng cho hành tím), linh vật Khỉ, logo. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false — không nhắc sản phẩm hay thương hiệu (hành không cay mắt nói chung, không tên giống thương mại). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một câu hỏi chính (màn sương là gì) đi 4 tầng nối nhân quả: enzyme thứ ba + túi nén → lựu đạn khí cay → mắt tự vệ → mẹo; ≈ 60 s; nối từ tập #2 tỏi (họ hàng). |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | assumptions: khán giả theo kênh; ~60 s; tập #3 loạt Vị giác kỳ lạ (loat_san_xuat.yaml), dẫn sang tập #4 dứa; nhãn loạt khung 0; chủ dự án dặn 'sản xuất luôn' 15/12 23:39 — hình hành và dàn ý gửi kèm bộ giọng thay vì dừng chờ duyệt riêng; câu hỏi chính kéo về trước giây 8 theo bài học tập #2. |
