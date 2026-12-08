# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T18:05:09+07:00 · **Chốt:** 2026-12-03T18:05:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `829adf29dd670446` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 120 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem (sửa theo yêu cầu chủ dự án 3/12/2026: chi tiết hơn, gây tò mò): sau khoảng 120 giây đã tự làm ba phép thử (nhắm từng mắt; mở hai mắt thấy hai bóng mũi trong suốt; ngón tay sát mũi nhoè, tách đôi) và giải thích lại ba lý do não giấu mũi — mũi giữa hai mắt nên ghép hai hình thì trong suốt; quá gần nên nhoè; y nguyên, dễ đoán nên não gạt đi như gọng kính, lấp như điểm mù, giấu cả mạch máu — biết chú ý là thấy; xem tới cuối vì lời hứa đầu video; bình luận, bấm Theo dõi. Đo được: người xem làm được phép thử và kể lại ba lý do. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: không dùng 'xử lý dự đoán', 'cạnh tranh hai mắt' mà nói 'não đoán trước', 'não ghép hai hình'. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 120 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề khoa học thị giác; gọng kính chỉ là ví dụ chung, không nêu hãng; không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Sáu lớp trong khoảng 120 giây: móc có lời hứa (khoảng 10 giây) → ba phép thử, con số 10–15%, câu nhử 'ba lý do, cái cuối kỳ lạ nhất' → lý do 1 hai mắt ghép hình (nối với hai bóng vừa thấy), câu nhử sang lý do 2 → lý do 2 quá gần, phép thử ngón tay, câu nhử sang lý do 3 → lý do 3 não đoán trước, gọng kính, điểm mù, mạch máu và bóng của chúng khi khám mắt, nếu não không giấu → kết trả lời hứa, bình luận, theo dõi. Khoảng 15–25 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 8 giả định ghi rõ, gồm yêu cầu của chủ dự án (chi tiết hơn, gây tò mò: lời hứa đầu – trả cuối, ba phép thử, câu nhử, thêm chi tiết có nguồn, 120 giây); khán giả theo kênh; nguồn chính là bài tổng quan Neuropsychologia 2026 cùng Live Science, IFLScience, Scientific American; con số 10–15%, không nêu số khoảng nhìn rõ; phép thử chừa 1,5 s lặng, không cần hình đứng yên; một câu nối với điểm mù; câu đùa trả lời hứa ở cuối; lời kêu gọi và câu hỏi bình luận. |
