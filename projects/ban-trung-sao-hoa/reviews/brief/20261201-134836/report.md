# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-01T13:48:36+07:00 · **Chốt:** 2026-12-01T13:48:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `21a9c1bea669e9bb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 110 giây giải thích lại được ba bí mật giúp tàu tới đúng Sao Hỏa dù nó chạy 24 km/giây — (1) cùng chạy: tên lửa trên bệ phóng vốn chạy gần 30 km/giây cùng Trái Đất, chỉ cần đẩy thêm để đổi quỹ đạo (ví dụ ném bóng trên xe khách); (2) ngắm trước: ngắm chỗ Sao Hỏa sẽ tới sau khoảng 7 tháng, bay nửa vòng elip tốn ít nhiên liệu nhất, 26 tháng mới có cửa sổ phóng; (3) nắn đường: ăng ten theo dõi, vài lần đốt động cơ nhỏ (Perseverance 472 triệu km, vùng hạ cánh chừng 8 km) — rồi bình luận và bấm Theo dõi. Đo được: người xem kể lại được 'cùng chạy, ngắm trước, nắn đường'. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: không dùng 'quỹ đạo chuyển Hohmann', 'delta-v'; ví dụ quen thuộc (xe khách, chuyền bóng); tên tàu 'Perseverance' có cách đọc. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px. CTA sửa về đúng câu các video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề du hành vũ trụ; chỉ nêu tên tàu Perseverance và NASA làm dẫn chứng khoa học, không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Ba bí mật trong khoảng 110 giây: móc (Sao Hỏa nhanh tới mức băng qua bề rộng Trái Đất chưa đầy 9 phút, vậy mà vẫn hạ cánh trúng) → cùng chạy (Trái Đất 30 km/giây, ném bóng trên xe khách) → ngắm trước (chuyền bóng cho bạn đang chạy, nửa vòng elip, 26 tháng một lần, 472 triệu km) → nắn đường (ăng ten, 3 lần đốt động cơ, vùng hạ cánh 7,7 × 6,6 km) → chốt + câu hỏi. Khoảng 25–30 giây mỗi bí mật. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; hành tinh là Sao Hỏa và 'tên lửa' theo tiêu đề; độ dài 110 giây với cấu trúc ba bí mật; gỡ hiểu lầm bay thẳng; không đọc tên tiếng Anh khó, cách đọc Perseverance; hai cảnh có người vẽ dễ thương; lời kêu gọi Theo dõi và câu hỏi bình luận. |
