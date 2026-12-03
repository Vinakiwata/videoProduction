# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** mat-troi-cua-qua-khu
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-01T10:03:16+07:00 · **Chốt:** 2026-12-01T10:03:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `0345d6d52eac3fc5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 110 giây giải thích lại được (1) Mặt Trời ta thấy là của khoảng 8 phút 20 giây trước (150 triệu km ÷ 300.000 km/giây), Mặt Trời biến mất thì Trái Đất vẫn thấy nắng và vẫn quay quanh nó hơn 8 phút vì lực hấp dẫn cũng lan đi bằng tốc độ ánh sáng; (2) năng lượng của tia nắng cũ hơn nhiều — hàng chục nghìn tới khoảng 170.000 năm để thoát từ lõi ra; (3) neutrino bay thẳng ra nên Borexino 2014 'nhìn' được lõi gần như hiện tại và thấy nó vẫn sáng như 100.000 năm trước; (4) lúc hoàng hôn Mặt Trời ta thấy chạm chân trời thực ra đã lặn — rồi bình luận Mặt Trăng ta thấy là của bao lâu trước, bấm Theo dõi. Đo được: người xem nói lại được 'ánh sáng đi 8 phút, năng lượng thì đi cả trăm nghìn năm'. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: 'neutrino' đọc 'nơ tri nô' và giải thích ngay là hạt 'ma' xuyên qua vật chất; không đọc tên tiếng Anh; ví dụ quen thuộc (đi xe máy, đám đông chen lấn, móng tay, hoàng hôn). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). Giả định ghi rõ lý do 110 giây (4 lớp nội dung) và đích ước tính khoảng 100 giây vì nhịp thở. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ và logo; nhãn AI bottom_edge 30 px. CTA 'Theo dõi kênh…' sửa về đúng câu các video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề thiên văn, vật lý; chỉ nêu tên thí nghiệm khoa học và tạp chí làm dẫn chứng (không phải quảng cáo), không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 4 lớp trong khoảng 110 giây: móc (bạn chưa từng thấy Mặt Trời của hiện tại) → ánh sáng 8 phút 20 giây (phép chia; Mặt Trời biến mất: vẫn nắng, vẫn quay 8 phút; lực hấp dẫn cùng tốc độ, LIGO 2017) → năng lượng cũ hàng chục nghìn năm (đi ngẫu nhiên trong lõi đặc, phép so sánh đám đông) → neutrino: nhìn lõi gần như hiện tại (Borexino 2014, vẫn sáng như 100.000 năm trước) → hoàng hôn là Mặt Trời đã lặn (khúc xạ) + nhắc an toàn + câu hỏi Mặt Trăng. Khoảng 20–25 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; độ dài 110 giây và đích ước tính 100 giây; cách nêu dẫn chứng (tên công trình, năm trên màn hình; lời đọc tránh tên tiếng Anh); 170.000 năm là ước tính và nói đúng là năng lượng đi ra; cách đọc 'nơ tri nô'; nhắc không nhìn thẳng Mặt Trời; lời kêu gọi Theo dõi và câu hỏi bình luận. |
