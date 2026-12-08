# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T20:51:48+07:00 · **Chốt:** 2026-12-03T20:51:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `d9ee2f401179c597` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 110 giây giải thích lại được vì sao cửa sổ máy bay có lỗ nhỏ — chênh áp làm mỗi ô bằng tờ A4 bị đẩy ra hơn 300 kg, lặp lại mỗi chuyến; sau tai nạn Comet 1954 cửa sổ bo tròn và thiết kế luôn có dự phòng; ba lớp kính; lỗ trên lớp giữa cân bằng áp suất nên lực dồn lên lớp ngoài, giữ lớp giữa làm dự phòng, và cho hơi ẩm thoát — rồi lần tới bay sẽ tìm lỗ, bình luận, bấm Theo dõi. Đo được: người xem kể lại được vai trò từng lớp và vì sao lớp giữa phải 'được nghỉ'. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: không dùng 'chênh áp', 'psi', 'fail-safe' mà nói 'không khí trong khoang đẩy ra mạnh hơn', 'lực bằng sức nặng hơn ba trăm ki lô gam', 'luôn phải có dự phòng'. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px; CTA đúng câu của kênh. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề kỹ thuật hàng không; máy bay vẽ chung chung, không logo hãng; Comet chỉ nhắc như sự kiện lịch sử; không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Năm lớp trong khoảng 110 giây: móc (lỗ thủng trên cửa sổ, lời hứa 'lý do khéo hơn bạn nghĩ') → lực ép lên cửa sổ, lặp lại mỗi chuyến, bài học Comet và nguyên tắc dự phòng → ba lớp kính, câu nhử 'sao lại khoan thủng lớp quan trọng?' → lỗ thủng cân bằng áp suất, lớp giữa dự phòng, lớp ngoài chịu trước, hơi ẩm → kết (khoan có chủ đích; lần tới bay hãy tìm nó). Khoảng 20 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 8 giả định ghi rõ: khán giả theo kênh; độ dài 110 giây và mạch giữ chân người xem; con số lực tự tính từ số nguồn và nói thận trọng 'hơn ba trăm ki lô gam'; áp suất khoang theo quy định FAA/EASA; Comet nhắc ngắn, không hình tai nạn; không nêu hãng; không nêu kích thước lỗ; lời kêu gọi và câu hỏi bình luận. |
