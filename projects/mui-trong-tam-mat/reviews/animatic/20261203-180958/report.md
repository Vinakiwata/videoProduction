# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T18:09:58+07:00 · **Chốt:** 2026-12-03T18:10:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:33805096e171` |
| `02_design/storyboard.yaml` | `bf6324d1d09f1e4e` |
| `01_script/script.yaml` | `40bd7dff43b199a5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 116.267s, tiếng 116.266s, lệch 0.001s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 116.267s, timing 116.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 116,3 s (nguồn lời: ước tính theo âm tiết, 4,51 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/mt_atc.png, 1–113 s), đối chiếu timing.yaml. 33 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'chắn giữa tầm mắt suốt đời'; 5 s 'nó ở đây ngay lúc này' với lời hứa; 9 s 'nhắm một mắt'; 13 s 'khối mờ đó là mũi'; 17–21 s '10 đến 15%'; 25 s 'để ý hai góc dưới'; 29 s 'hai bóng mũi trong suốt'; 33 s '3 lý do: cái cuối lạ nhất'; 37 s '1. mũi đứng giữa hai mắt'; 41 s 'mắt phải thấy'/'mắt trái thấy'; 45 s vùng che; 49 s ghép; 53 s 'một mắt: vẫn mờ nhạt?'; 57 s '2. quá gần'; 61 s ngón tay; 65 s 'nhoè ở rìa'; 69 s 'não đoán trước'; 73 s quả bóng; 77 s 'mũi: dễ đoán nhất'; 81 s kính; 85 s 'lấp bằng cảnh phía sau'; 89 s mạch máu; 93 s bóng mạch máu; 97 s 'vết mờ suốt đời'; 101 s 'chú ý là thấy'; 105 s 'Khỉ đã hứa rồi!'; 109 s bình luận; 113 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được và có câu nhử bằng chữ: 'chắn giữa tầm mắt suốt đời' → 'nhắm một mắt' → 'khối mờ đó là mũi', 'mũi đổi bên!', '10 đến 15%' → 'để ý hai góc dưới', 'hai bóng mũi trong suốt' → '3 lý do: cái cuối lạ nhất' → '1. mũi đứng giữa hai mắt', 'hai bóng, hai mắt', 'mắt này bị che, mắt kia thấy', 'ghép lại', 'một mắt: vẫn mờ nhạt?' → '2. quá gần', 'ngón tay sát mũi', 'nhoè ở rìa' → 'lý do 3: lạ nhất' → 'não đoán trước', 'chỉ điều bất ngờ', 'dễ đoán nhất', 'gọng kính', 'lấp bằng cảnh phía sau', 'mạch máu', 'bóng mạch máu hiện ra', 'vết mờ suốt đời' → 'chú ý là thấy', 'Khỉ đã hứa rồi!', câu hỏi bình luận, màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng mới 30 đoạn sẽ gửi chủ dự án — điểm dừng 1, thay bộ 20 đoạn gửi trước). Chỉ nghe kịch bản vẫn hiểu mạch và làm được ba phép thử: lời mời rõ, mỗi phép thử có 1,5 s lặng; số đọc thành chữ; không có tên nước ngoài. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn trong vùng an toàn, hai bóng mũi mờ, vòng khoanh, Khỉ thắc mắc, logo) + whoosh; 1 s góc nhìn căn phòng với câu bí ẩn 'Có một thứ chắn ngay giữa tầm mắt bạn suốt cả đời, mà bạn gần như chưa từng nhìn thấy' + whoosh, vòng dấu hỏi bật ở chỗ mũi; khoảng 5 s lời hứa 'đến cuối video, bạn sẽ khó quên được nó' với hai bóng mũi thoáng hiện. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản làm lại (chi tiết hơn, gây tò mò theo yêu cầu chủ dự án); mọi asset đã vẽ thật và ghép đúng ô; cảnh có người và ngón tay xem riêng ở cỡ lớn. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 116,3 s trong ±15% của 120 s; timeline sẽ thêm nhịp thở). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
