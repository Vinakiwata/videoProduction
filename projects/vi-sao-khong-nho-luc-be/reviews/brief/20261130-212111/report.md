# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-11-30T21:21:11+07:00 · **Chốt:** 2026-11-30T21:21:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `b58c62611a9ac54c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 100 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 100 giây giải thích lại được rằng em bé vẫn ghi nhớ (thí nghiệm đồ chơi treo nôi; chụp não em bé năm 2025), ký ức tuổi thơ phai dần quanh 7 tuổi, hai lý do (hồi hải mã mọc tế bào mới làm xáo mạch cũ; ký ức trước khi có lời thiếu chữ để tìm lại; ở chuột ký ức còn và gọi lại được), biết gần 40% 'ký ức' từ 2 tuổi trở xuống có thể được ghép từ ảnh và lời kể, và mẹo hỏi 'rồi sao nữa' — rồi bình luận ký ức sớm nhất, bấm Theo dõi. Đo được: người xem nói lại được 'em bé có nhớ, nhưng não lớn quá nhanh và chưa có chữ để tìm lại'. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính' — kèm cả phụ huynh trẻ (mẹo hỏi con). Đủ để chọn từ vựng: 'hồi hải mã' giải thích ngay là nơi cất ký ức; không đọc tên tiếng Anh hay 'fMRI'; ví dụ quen thuộc (đồ chơi treo nôi, sở thú, thư viện, ảnh cũ). |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 100 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). Giả định ghi rõ lý do 100 giây (4 lớp nội dung kỹ, không để dài 130 giây như bản trước) và đích ước tính khoảng 92 giây vì nhịp thở. |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, spectrum_colors 7 màu; font Be Vietnam Pro (OFL, đủ dấu tiếng Việt); giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung; linh vật Khỉ và logo; nhãn AI bottom_edge 30 px. CTA 'Theo dõi kênh…' như các video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề tâm lý học và khoa học thần kinh về trí nhớ; chỉ nêu tên trường đại học và tạp chí khoa học làm dẫn chứng (không phải quảng cáo), không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | 5 ý trong khoảng 100 giây: móc (hơn nghìn ngày đầu đời không nhớ gì; ký ức có thể vẫn còn) → em bé vẫn nhớ (đồ chơi treo nôi; chụp não 2025) → ký ức phai khi nào (trẻ 3 tuổi kể; 5–7 tuổi nhớ >60%, 8–9 tuổi <40%) → vì sao phai (tế bào mới; chưa có chữ; ở chuột gọi lại được) → ký ức đầu đời có thật không (gần 40% ghép từ ảnh, lời kể) + mẹo cho phụ huynh + câu hỏi bình luận. Khoảng 15–25 giây mỗi ý. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 7 giả định ghi rõ: khán giả theo kênh; độ dài 100 giây và đích ước tính 92 giây; cách nêu dẫn chứng (tên tạp chí, năm trên màn hình; lời đọc tránh tên tiếng Anh); thuật ngữ 'hồi hải mã'; kết quả trên chuột nói rõ là ở chuột; lời kêu gọi Theo dõi và câu hỏi bình luận; mẹo cho phụ huynh nói là gợi ý. |
