# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** guong-va-anh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T23:20:07+07:00 · **Chốt:** 2026-12-03T23:20:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:eccad3b9f29c` |
| `02_design/storyboard.yaml` | `b4cf25d4c9673f39` |
| `01_script/script.yaml` | `24645030d747db4a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 110.800s, tiếng 110.800s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 110.800s, timing 110.800s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 110,8 s (nguồn lời: ước tính theo âm tiết, 4,47 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/gv_atc.png, 1–109 s), đối chiếu timing.yaml. 35 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'gương: khá ổn'; 5 s 'nhìn ảnh: hơi lạ, hơi lệch?'; 9 s '3 lý do!'; 13 s 'giơ tay phải lên'; 17 s 'không ai đối xứng hoàn toàn'; 21 s '4 chi tiết lệch'; 25 s 'người khác thấy chiều không lật'; 29 s 'lật thôi, sao lạ?'; 33 s 'soi gương mỗi ngày'; 37–41 s thí nghiệm 1977, 'ảnh thật hay ảnh lật?'; 45 s 'mình: ảnh lật / bạn bè: ảnh thật' + Khỉ; 49 s 'chiếc điện thoại'; 53–57 s 30 cm, 'gần ống kính thì to ra'; 61 s 'mũi rộng hơn khoảng 30%'; 65 s 'để xa rồi phóng to'; 69–73 s xem trước/ảnh lưu; 77 s 'bạn nhớ sai mặt mình'; 81–85 s thí nghiệm 2008, dãy mặt; 89 s 'phần đông chọn bản đẹp hơn'; 93–97 s 'không phải bạn xấu đi', ba bạn; 101 s 'thử lật ngang'; 105 s 'gương hay ảnh?'; 109 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được và có câu nhử bằng chữ: 'gương: khá ổn' → 'nhìn ảnh: hơi lạ?' → 'đâu là mặt thật?' + '3 lý do!' → gương lật, giơ tay, không ai đối xứng, chi tiết lệch đổi bên → 'lật thôi, sao lạ?' (câu nhử) → não thích cái quen, thí nghiệm 1977 → '2. chiếc điện thoại', 30 cm, mũi rộng hơn khoảng 30%, để xa rồi phóng to, ảnh lưu bị lật → '3. bạn nhớ sai mặt mình' → thí nghiệm 2008 → 'không phải bạn xấu đi' → thử lật ảnh → 'gương hay ảnh?' → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 24 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: câu mở gọi đúng trải nghiệm quen; số đọc thành chữ ('ba mươi xăng ti mét', 'ba mươi phần trăm', 'một mét rưỡi', năm 1977/2018/2008 viết bằng chữ); không có tên nước ngoài. Sẽ duyệt lại cổng này trên giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ 'GƯƠNG HAY ẢNH: / ĐÂU LÀ MẶT THẬT?' vẽ sẵn trong vùng an toàn, gương có bạn nhỏ lật và tấm ảnh chiều thật, mũi tên nối, Khỉ thắc mắc, logo) + whoosh; 1 s cảnh gương 'Soi gương, bạn thấy mình khá ổn' + whoosh; khoảng 3,1 s cắt sang tấm ảnh đúng lúc 'Nhưng nhìn tấm ảnh bạn bè chụp'; 6,2 s câu hỏi 'Vậy đâu mới là gương mặt thật?' và lời hứa 'lý do thứ ba khá bất ngờ'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản đã duyệt (móc → gương lật → vì sao thích bản gương → điện thoại → lý do bất ngờ → kết); mọi asset đã vẽ thật và ghép đúng ô (design ĐẠT); cảnh mặt lớn với trục và vòng khoanh, tay cầm điện thoại đã xem riêng ở cỡ lớn và sửa (trục thành hai nửa bầu dục ôm mặt; bàn tay có ngón ôm cạnh máy). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 110,8 s trong ±15% của 110 s; timeline sẽ thêm nhịp thở). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
