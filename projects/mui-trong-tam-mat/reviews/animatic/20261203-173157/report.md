# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T17:31:57+07:00 · **Chốt:** 2026-12-03T17:32:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:ffabe1ca7d65` |
| `02_design/storyboard.yaml` | `4badd001d52ae8f4` |
| `01_script/script.yaml` | `32cdf8fb95667cbb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 79.467s, tiếng 79.466s, lệch 0.001s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 79.467s, timing 79.500s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 79,5 s (nguồn lời: ước tính theo âm tiết, 4,51 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/mt_atc.png, 1–77 s), đối chiếu timing.yaml. 22 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'mũi đang trong tầm mắt'; 5 s bạn nhỏ 'nhắm một mắt'; 9 s 'khối mờ đó là mũi' + Khỉ; 13 s 'đổi mắt'; 17 s 'mũi che 10 đến 15%'; 21–25 s hai mắt rồi vùng che; 29 s 'ghép lại: mũi trong suốt'; 33 s mặt nghiêng 'quá gần'; 37 s 'nhoè ở rìa'; 41 s 'luôn y nguyên'; 45 s 'não đoán trước'; 49 s kính; 53 s 'chú ý cho thế giới ngoài kia'; 57 s 'lấp bằng cảnh xung quanh'; 61 s 'giấu cả mạch máu'; 65 s 'chú ý là thấy'; 69 s 'xin lỗi nhé!'; 73 s bình luận; 77 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'MŨI LUÔN TRONG TẦM MẮT?' → 'mũi đang trong tầm mắt' → 'nhắm một mắt' → 'khối mờ đó là mũi', 'đổi mắt: mũi đổi bên', '10 đến 15%' → '1. mỗi mắt một chỗ', 'mắt này bị che, mắt kia thấy', 'ghép lại: mũi trong suốt' → '2. quá gần để nhìn rõ', 'nhoè ở rìa' → '3. luôn y nguyên', 'não đoán trước', 'dễ đoán: bị gạt đi', 'chú ý cho thế giới ngoài kia', 'lấp bằng cảnh xung quanh', 'giấu cả mạch máu' → 'chú ý là thấy', 'xin lỗi nhé!', câu hỏi bình luận, màn kết. Ba lý do đánh số giúp người tắt tiếng theo kịp. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 20 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: lời mời nhắm mắt rõ, có 1,5 s lặng để làm theo; số đọc thành chữ; không có tên nước ngoài. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn trong vùng an toàn, hai bóng mũi mờ, vòng khoanh, Khỉ thắc mắc, logo) + whoosh; 1 s góc nhìn căn phòng với 'Ngay lúc này, mũi bạn đang nằm trong tầm mắt, nhưng bạn không hề thấy nó' + whoosh, vòng dấu hỏi bật ở chỗ mũi; 4,6 s 'Thử nhắm một mắt lại xem.' |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset đã vẽ thật và ghép đúng ô (đã sửa hướng khối mũi cho đúng thực tế và vùng che của sơ đồ hai mắt); xem từng cảnh có người ở cỡ lớn bằng rsvg-convert (bài học cánh tay). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 79,5 s trong ±15% của 90 s; timeline sẽ thêm nhịp thở). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại. |
