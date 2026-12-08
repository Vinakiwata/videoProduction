# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** guong-va-anh
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T23:07:57+07:00 · **Chốt:** 2026-12-03T23:07:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `606db56dca7a7e1a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 110 giây giải thích lại được vì sao mặt trong gương và trong ảnh khác nhau — gương lật trái phải mà mặt không đối xứng; ta quen và thích bản trong gương (thí nghiệm 1977: tự mình chọn ảnh lật, bạn bè chọn ảnh thật); ảnh tự chụp ở 30 cm làm chân mũi trông rộng hơn khoảng 30% so với 1,5 m; camera trước hiện như gương nhưng ảnh lưu có thể không lật; não hay nhớ mặt mình đẹp hơn thật — rồi tự lật ảnh thử, bình luận, bấm Theo dõi. Đo được: người xem kể lại được ít nhất hai lý do và làm được phép thử lật ảnh. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: không dùng 'mere-exposure', 'biến dạng phối cảnh', 'tiêu cự' mà nói 'càng nhìn quen càng thấy thích', 'điện thoại càng gần mặt, phần gần ống kính càng phình to', 'ảnh lật như trong gương'. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề tâm lý học nhận thức và quang học; điện thoại vẽ chung chung không logo; không nêu tên hãng điện thoại hay ứng dụng; không sản phẩm, thương hiệu hay nhà tài trợ; không khuyên dùng dịch vụ thẩm mỹ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Năm lớp trong khoảng 110 giây: móc (ảnh mình trông lạ, lời hứa: lý do thứ ba bất ngờ nhất) → gương lật trái phải, mặt không đối xứng, phép thử chạm má → vì sao ta thích bản trong gương (thí nghiệm 1977, bạn bè thì ngược lại) → ảnh tự chụp gần làm mũi to hơn khoảng 30%, camera trước lật/không lật → chi tiết bất ngờ: não nhớ mặt mình đẹp hơn thật, và kết an ủi + phép thử lật ảnh. Khoảng 20 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 9 giả định ghi rõ: khán giả theo kênh; độ dài 110 giây và mạch giữ chân người xem; nhân vật hoạt hình có chi tiết lệch một bên, không ảnh người thật; con số méo ảnh đúng nghiên cứu JAMA 2018; thí nghiệm 1977 không đọc tên tác giả; camera trước nói chung, không nêu hãng; thí nghiệm 2008 không nêu phần trăm; giọng văn tích cực về ngoại hình, không khuyên thẩm mỹ; lời kêu gọi và câu hỏi bình luận. |
