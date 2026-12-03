# Báo cáo kiểm duyệt — Brief & bộ nhận diện

- **Dự án:** diem-mu
- **Công đoạn:** `brief` · checklist "Kiểm duyệt brief" v4
- **Bắt đầu:** 2026-12-03T07:31:52+07:00 · **Chốt:** 2026-12-03T07:31:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

12 mục: 12 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `00_brief/brief.yaml` | `3cc80b977295c98e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| BRF-A01 | Cấu trúc | Brief đúng định dạng chuẩn | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml khớp schema 'brief'. |
| BRF-A02 | Cấu trúc | Không còn trường bỏ trống (TODO) | Chặn | auto | ✅ Đạt | 00_brief/brief.yaml: không còn chỗ trống hay đánh dấu tạm. |
| BRF-A03 | Bộ nhận diện | Giọng đọc trong brand.voice là giọng có thật của VieNeu-TTS v3 Turbo | Chặn | auto | ✅ Đạt | Giọng 'Xuân Vĩnh' có trong danh sách giọng dựng sẵn (vieneu_v3_turbo_voices.txt). |
| BRF-A04 | Nền tảng | Nền tảng có hồ sơ, cùng khung, brief.format trùng khung đó, thời lượng ≤ giới hạn của từng nền tảng | Chặn | auto | ✅ Đạt | YouTube Shorts, TikTok, Instagram/Facebook Reels: cùng khung 1080×1920@30, 110 giây trong giới hạn; lề an toàn trên 220 · dưới 461 · trái 65 · phải 173 px. |
| BRF-A05 | Nền tảng | Số đo vùng an toàn của các nền tảng đối chiếu trong vòng 180 ngày (cảnh báo) | Nhẹ | auto | ✅ Đạt | Số đo vùng an toàn còn mới: YouTube Shorts 2026-11-28, TikTok 2026-11-28, Instagram/Facebook Reels 2026-11-28 |
| BRF-C01 | Mục tiêu | Mục tiêu đo được — sau khi xem, người xem biết/làm được gì | Chặn | Claude | ✅ Đạt | Mục tiêu nêu kết quả ở người xem: sau khoảng 110 giây giải thích lại được vì sao mỗi mắt có điểm mù — dây thần kinh nằm phía trước lớp tế bào bắt sáng, khoảng một triệu sợi chui ra sau mắt qua đĩa thị chừng 1,5 mm không có tế bào bắt sáng; biết nó to gần chín Mặt Trăng tròn; biết vì sao không nhận ra (hai mắt che cho nhau, não tô vào); tự tìm thấy điểm mù bằng phép thử trên màn hình; biết Mariotte và bạch tuộc — rồi bình luận, bấm Theo dõi. Đo được: người xem làm phép thử thấy chấm biến mất và nói lại được 'chỗ dây thần kinh chui ra không có tế bào bắt sáng, não tô vào'. |
| BRF-C02 | Khán giả | Khán giả cụ thể (độ tuổi/trình độ/bối cảnh xem) | Nghiêm trọng | Claude | ✅ Đạt | audience theo hồ sơ kênh: 'Học sinh trung học và người lớn tò mò, xem trên điện thoại và máy tính'. Đủ để chọn từ vựng: võng mạc giải thích ngay ('lớp màng bắt sáng ở đáy mắt'), đĩa thị giải thích bằng hình; phép thử ai cũng làm được với điện thoại đang cầm. |
| BRF-C03 | Định dạng | Định dạng khớp kênh (YouTube 16:9 → 1920×1080; Shorts → 1080×1920, ≤ 60 giây) | Chặn | Claude | ✅ Đạt | channel youtube_shorts, format 1080×1920 @30 fps, platforms youtube_shorts + tiktok + reels (cùng khung dọc), target_duration_s 110 ≤ giới hạn 180 giây của Shorts/Reels và 600 giây của TikTok (BRF-A04). |
| BRF-C04 | Bộ nhận diện | Bộ nhận diện đủ để giữ đồng bộ (màu, font có hỗ trợ tiếng Việt, giọng) | Nghiêm trọng | Claude | ✅ Đạt | brand chép từ hồ sơ kênh khi-kham-pha: 7 màu nhận diện, scene_colors 20 màu, font Be Vietnam Pro (OFL), giọng 'VieNeu-TTS v3 Turbo: Xuân Vĩnh' nâng +2,5 nửa cung, linh vật Khỉ và logo, nhãn AI bottom_edge 30 px. CTA sửa về đúng câu các video trước. |
| BRF-C05 | Pháp lý | Đã khai báo có quảng cáo/tài trợ hay không | Nghiêm trọng | Claude | ✅ Đạt | is_advertising: false. Chủ đề giải phẫu mắt và tri giác; không sản phẩm, thương hiệu hay nhà tài trợ. |
| BRF-C06 | Khả thi | Thời lượng phù hợp khối lượng nội dung | Nhẹ | Claude | ✅ Đạt | Năm lớp trong khoảng 110 giây: móc (mỗi mắt có một lỗ không nhìn thấy gì, não giấu đi) → vì sao có lỗ (dây thần kinh phía trước, chui ra qua đĩa thị; như máy ảnh đi dây phía trước cảm biến) → to cỡ nào và vì sao không thấy (gần chín Mặt Trăng; hai mắt che cho nhau; não tô màu, nối đường) → phép thử ngay trên màn hình → lịch sử và so sánh (Mariotte những năm 1660; bạch tuộc không có điểm mù) → kết + câu hỏi. Khoảng 15–25 giây mỗi lớp. |
| BRF-C07 | Minh bạch | Mọi giả định tự đưa ra đều được ghi rõ và hợp lý | Nghiêm trọng | Claude | ✅ Đạt | 9 giả định ghi rõ: khán giả theo kênh; độ dài 110 giây và mạch năm lớp; nghĩa của 'lỗ thủng' (không phải vết thương); phép thử đặt trong video có khoảng lặng; chọn con số 9 Mặt Trăng của Scientific American; bỏ chuyện đồng xu chưa có nguồn; tránh thuật ngữ và cách đọc tên Mariotte; cảnh có người vẽ dễ thương, không vẽ người thật; lời kêu gọi và câu hỏi bình luận. |
