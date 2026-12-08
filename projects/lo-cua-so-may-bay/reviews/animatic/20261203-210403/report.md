# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T21:04:03+07:00 · **Chốt:** 2026-12-03T21:04:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:d9fd960d0c61` |
| `02_design/storyboard.yaml` | `eab53c9a6374e831` |
| `01_script/script.yaml` | `3f9317c541de0afc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 111.267s, tiếng 111.300s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 111.267s, timing 111.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 111,3 s (nguồn lời: ước tính theo âm tiết, 4,47 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/lc_atc.png, 1–109 s), đối chiếu timing.yaml. 31 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s và 5 s 'nhìn sát mép dưới: một lỗ thủng nhỏ'; 9 s 'cao 10 km mà cửa sổ thủng?'/'nhưng nó giữ bạn an toàn'; 13–17 s 'không khí loãng'; 21 s núi + nhãn 2.400 m; 25 s mặt cắt thân máy bay; 29 s tờ A4 'hơn 300 kg'; 33 s 'lặp lại mỗi chuyến bay'; 37–41 s Comet, nứt từ góc; 45 s 'một phần hỏng: vẫn còn dự phòng'; 49 s '3 lớp nhựa trong'; 53–61 s lần lượt lớp trong, lớp ngoài, lớp giữa; 65–73 s khe khí, hai bên bằng nhau, lực dồn lớp ngoài; 77 s khiên + Khỉ; 81 s 'lớp ngoài nứt'; 85 s 'nếu hỏng: lớp ngoài trước'; 89 s hơi ẩm; 93–97 s 'không phải lỗi!' rồi khiên 'khoan có chủ đích'; 101 s 'lần tới bay: tìm nó!'; 105 s bình luận; 109 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được và có câu nhử bằng chữ: 'một lỗ thủng nhỏ' → 'cao 10 km mà cửa sổ thủng?' → 'nhưng nó giữ bạn an toàn' (lời hứa) → không khí loãng, núi 2.400 m, 'hơn 300 kg', lặp lại, Comet nứt góc → 'chìa khoá!' → 3 lớp → 'sao lại khoan thủng?' (câu nhử thứ hai) → khe khí, bằng nhau, lực dồn lớp ngoài → khiên dự phòng → 'lớp ngoài nứt: lớp giữa gánh thay' → 'nếu hỏng: lớp ngoài trước' → hơi ẩm → 'không phải lỗi!' → 'lần tới bay: tìm nó!' → bình luận → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 24 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: câu móc mở bằng hành động cụ thể (nhìn mép dưới tấm kính), số đọc thành chữ ('hơn ba trăm ki lô gam', 'hai nghìn bốn trăm mét', 'năm một nghìn chín trăm năm mươi tư'), 'A bốn' và 'Comet' có cách đọc trong meta.pronunciation. Sẽ duyệt lại cổng này trên giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ 'CỬA SỔ MÁY BAY / BỊ THỦNG?' vẽ sẵn trong vùng an toàn, kính lúp soi lỗ, Khỉ thắc mắc, logo) + whoosh; 1 s cửa sổ cận với lời mời 'Lần tới ngồi cạnh cửa sổ máy bay, hãy nhìn sát mép dưới tấm kính' + whoosh, vòng vàng bật khoanh lỗ ở khoảng 4,6 s đúng lúc lời 'một lỗ thủng nhỏ xíu'; 6,2 s lời nghịch lý 'một lỗ thủng trên cửa sổ nghe thật đáng sợ' rồi lời hứa 'chính nó đang giữ bạn an toàn'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản đã duyệt (móc → cửa sổ chịu gì → ba lớp → lỗ làm gì → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); cảnh bạn nhỏ và sơ đồ chu kỳ bay đã xem riêng ở cỡ lớn và sửa (tay chỉ gần lỗ; mặt cắt thân có ghế để không giống mặt trời). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 111,3 s trong ±15% của 110 s; timeline sẽ thêm nhịp thở). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
