# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-15T22:39:03+07:00 · **Chốt:** 2026-12-15T22:39:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `fbcc98886eb393c3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 60 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu dạng kết quả: sau ~60 s người xem giải thích lại được vì sao tỏi nguyên không mùi mà đập ra nồng (hai ngăn, vỡ vách mới gặp nhau), vì sao cây tỏi làm vậy (tự vệ), vì sao hơi thở mùi tỏi cả ngày (vào máu, ra phổi), biết đập rồi chờ và ăn táo sống, và theo dõi kênh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | Khán giả: học sinh trung học và người lớn tò mò, xem trên điện thoại (hồ sơ kênh). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | Khung 1080×1920 30 fps cho YouTube Shorts/TikTok/Reels; ~60 s (BRF-A04 pass); giọng nhịp chậm, chủ dự án dặn 15/12 'nhịp nhàng, ngắt quãng' → câu ngắn, nghỉ câu 0,4 s, nghỉ hỏi 0,5 s; ngắt 1 s trước câu nối. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | Bộ nhận diện kênh đủ: 7 màu, Be Vietnam Pro, giọng Xuân Vĩnh +2,5 nửa cung, scene_colors (gồm đỏ ớt đã duyệt), linh vật Khỉ, logo. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false — không nhắc sản phẩm hay thương hiệu. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Một câu hỏi chính (mùi tỏi từ đâu ra) đi 4 tầng nối nhân quả: mìn hai ngăn → tự vệ → vào máu ra phổi (giải chuyện ống thông 1936) → mẹo; ≈ 60 s. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | assumptions: khán giả theo kênh; ~60 s; tập #2 loạt Vị giác kỳ lạ (loat_san_xuat.yaml), nối từ tập #1 ớt, dẫn sang tập #3 hành; nhãn loạt khung 0; giọng câu ngắn, ngắt rõ; hình tỏi và dàn ý chủ dự án duyệt 15/12/2026. |
