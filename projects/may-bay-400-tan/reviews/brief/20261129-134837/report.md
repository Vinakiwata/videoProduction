# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-29T13:48:37+07:00 · **Chốt:** 2026-11-29T13:48:38+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `5da9e63a441015ce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả cụ thể ở người xem: sau khoảng 110 giây giải thích lại được vì sao máy bay nặng ~400 tấn bay được, bằng một mạch khoa học có số liệu: cần lực nâng bằng sức nặng (~4 triệu N) → cánh nghiêng bẻ dòng khí xuống (ví dụ bàn tay ngoài cửa xe, mái chèo) → chênh áp suất (gỡ hiểu lầm hai luồng khí gặp nhau ở mép sau) ~7% nhân hơn 500 m² → lực nâng theo bình phương tốc độ, chạy đà gần 300 km/h, cánh tà → động cơ chỉ đẩy tới (< 1/3 sức nặng). Hành động CTA: bấm Đăng ký kênh. Đã sửa theo góp ý chủ dự án 13:26 (nội dung chi tiết, liên kết khoa học, ví dụ rõ). |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng (vật lý THPT: lực, áp suất, tốc độ, không dùng công thức) và nhịp Shorts trên điện thoại. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 (chủ dự án chọn 90–120 giây) ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04 đối chiếu hồ sơ nền tảng). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt, đã dùng 2 video); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' (preset có sẵn) nâng +2,5 nửa cung; linh vật Khỉ; nhãn AI bottom_edge 30 px. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Có số liệu lấy từ tài liệu kỹ thuật của một hãng, nhưng assumptions ghi rõ lời đọc và hình không nêu tên hãng, không logo, máy bay vẽ chung chung. Không nhà tài trợ, không sản phẩm nào được giới thiệu. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 6 bước giải thích trong 110 giây (≈ 15–20 giây mỗi bước, mỗi bước có một ví dụ hoặc phép tính) với khoảng 430 âm tiết lời đọc ≈ 4,3 âm tiết/giây (tốc độ thật của giọng kênh). Ước tính kịch bản 98,5 s lời + nhịp thở ≈ 112 s. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 5 giả định ghi rõ: khán giả theo hồ sơ kênh; mặc định kênh (Shorts ~55 giây, 3 nền tảng, không quảng cáo) vì chủ dự án chỉ đưa chủ đề và dặn chỉ hỏi ở 2 lúc (10:19 và 09:42); '400 tấn' kiểm theo 747-400 (MTOW 396,9 tấn) nhưng không nêu tên hãng; 3 ý chính; giải thích theo NASA Glenn, tránh thuyết sai 'thời gian đi bằng nhau'. Không trường nào lệch hồ sơ kênh mà không có giả định. Thêm giả định 13:26: chủ dự án góp ý bản 57 giây, chọn độ dài 90–120 giây; video mẫu (kênh Oh Ra Thế) chưa xem được nội dung. Thêm giả định 13:46: chủ dự án gửi dàn ý video mẫu (400 tấn ≈ 300 ô tô; chênh áp + định luật III; hiểu lầm mép sau; tốc độ; cánh tà) — kịch bản bổ sung theo; vẫn không nêu tên hãng. |
