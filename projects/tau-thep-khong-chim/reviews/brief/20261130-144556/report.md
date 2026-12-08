# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-30T14:45:56+07:00 · **Chốt:** 2026-11-30T14:45:57+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `8eb8211dc2ae560c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu (sửa 30/11 theo góp ý chủ dự án) nêu kết quả ở người xem: sau khoảng 110 giây giải thích lại được tận gốc vì sao tàu thép nổi (nước càng sâu ép càng mạnh — đáy sâu 16 m bị ép lên chừng 16 tấn mỗi m², mạnh hơn phía trên — đó là lực đẩy, bằng sức nặng nước bị chiếm chỗ theo Ác-si-mét; cùng lượng thép đúc đặc thì chìm), hiểu vì sao có vạch tải trọng (sức nổi dự trữ, 'tàu quan tài') và vì sao thân tàu chia nhiều khoang kín nước (thủng một chỗ chỉ ngập một khoang; có từ gần nghìn năm trước; Titanic thủng 5 khoang, nước tràn qua đỉnh vách; công ước sau đó) — rồi thử thuyền giấy bạc, bình luận, bấm Theo dõi. Đo được: người xem nói lại được vì sao nước đẩy lên và vì sao tàu chia khoang. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: 'khối lượng riêng' nói bằng 'nặng bao nhiêu trên mỗi mét khối', 'lực đẩy' bằng hình mũi tên nước đẩy đáy tàu; ví dụ quen thuộc (cây đinh, bể bơi, giấy bạc nhà bếp, đồng xu). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). Giả định ghi rõ lý do nâng từ 90 lên 110 giây: chủ dự án góp ý bản 96 giây chưa sâu, chưa giải thích vì sao chia khoang. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ và logo; nhãn AI bottom_edge 30 px. CTA sửa thành 'Theo dõi kênh…' như hai video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề vật lý (lực đẩy Ác-si-mét); không nêu tên tàu, hãng tàu, sản phẩm hay nhà tài trợ; giấy bạc nhà bếp nói chung chung không thương hiệu (giả định ghi rõ). |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 7 ý trong khoảng 110 giây: móc (đinh chìm, tàu hơn 200 nghìn tấn nổi, bí mật nối với Titanic) → vì sao nước đẩy lên (áp suất theo độ sâu, 16 tấn mỗi m², Ác-si-mét, cân bằng) → phép tính (195 nghìn m³, 78 bể, khối thép 29 m, thân rỗng) → vạch tải trọng (tàu quan tài, luật 150 năm trước, sức nổi dự trữ) → vì sao chia khoang (khay đá, thủng một khoang vẫn nổi, thời Tống) → Titanic (thủng 5, tràn qua đỉnh vách, công ước) → thí nghiệm + bình luận. Khoảng 15–20 giây mỗi ý. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; độ dài 90 giây và đích ước tính 85 giây; con số 200.000 tấn hiểu là tàu cộng hàng khi chất đầy, không nêu tên tàu; phép so sánh nối video Máy bay 400 tấn và các số tự tính từ khối lượng riêng; lời kêu gọi Theo dõi; bài học chống tẻ nhạt (nghịch lý mở, bí mật cuối, thí nghiệm ở nhà); cách đọc Ác-si-mét. |
