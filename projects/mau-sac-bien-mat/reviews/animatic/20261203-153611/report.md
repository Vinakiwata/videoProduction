# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T15:36:11+07:00 · **Chốt:** 2026-12-03T15:36:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:51ccfd2d27ce` |
| `02_design/storyboard.yaml` | `302bf0a5fe95dab9` |
| `01_script/script.yaml` | `176cde4f4152f0c0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 95.067s, tiếng 95.126s, lệch 0.059s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 95.067s, timing 95.126s, lệch 0.059s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic dựng trên giọng thật 95,1 s (nguồn lời: scratch = giọng VieNeu đã xử lý) qua tờ khung mỗi 4 s, đối chiếu timing.yaml. 29 khung. Hình khớp câu đang đọc: 1 s lời hứa có bản xám phủ dần; 5,6 s 'thử ngay!'; 7,4 s 'nhìn chấm đen' với lời dặn; 11,4 s 'Bắt đầu' — chữ '20 giây'; 16,4 s 'Còn mười lăm giây' — '15 giây'; 21,4 s 'Còn mười giây' — '10 giây'; 26,4 s 'Còn năm giây' — '5 giây'; 31,4 s 'chớp mắt!'; 33,2 s bản xám; 36,7 s 'màu mất trong đầu bạn' + Khỉ; 40 s 'cầm gần hơn'; 46 s sách 1804; 51 s tế bào; 54 s mẩu giấy; 58 s 'thôi báo'; 61 s mắt rung; 65 s cạnh sắc; 68 s sắc / mờ; 73 s não lấp; 78 s thấu kính; 83 s 'màu quay lại'; 87 s bãi biển + Khỉ; 89 s bình luận; màn kết đến 95,1 s. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'NHÌN 20 GIÂY, MÀU BIẾN MẤT?' → lời hứa → 'thử ngay!', 'nhìn chấm đen' → đếm 20 / 15 / 10 / 5 giây → 'chớp mắt!' → 'màu nhạt dần, còn màn xám', 'màu mất trong đầu bạn', 'chưa thấy? cầm gần hơn' → 'Troxler, 1804', 'thần kinh thích thay đổi', mẩu giấy, 'không đổi: thôi báo', 'mắt luôn rung nhẹ', 'xê dịch: đánh thức', 'mờ, ở rìa: gần như không đổi', 'não lấp bằng màu xung quanh', 'hình đứng yên trên mắt: biến mất' → 'chớp mắt: màu quay lại', 'mắt chuyển động mới thấy' → câu hỏi bình luận, màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Có giọng thật (manifest.voice_source = scratch, 24 đoạn từ bộ giọng chủ dự án gửi). Nghe theo số đo (xem cổng voice): đủ câu, tên 'trốc xơ lơ', lời đếm rõ từng câu. Phép thử: khoảng lặng đã chỉnh theo giọng thật (4,4 / 4,1 / 3,2 / 4,3 s) để lời đếm khớp đồng hồ — từ 'Bắt đầu' (11,4 s) tới 'Còn mười lăm' 5,0 s, 'Còn mười' 10,0 s, 'Còn năm' 15,0 s, 'Giờ chớp mắt' 20,0 s. Khoảng lặng dài nhất 4,4 s, kim đếm giây vẫn quay. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s trên giọng thật: 0 s ảnh bìa + whoosh; 1,0 s câu đầu 'Nhìn chằm chằm vào một chấm trong hai mươi giây, những mảng màu quanh nó sẽ nhạt dần rồi biến mất' (4,56 s) + whoosh, bản xám phủ dần; 5,6 s 'Đừng vội tin. Mình thử ngay nhé.' |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản; mọi asset đã vẽ thật và ghép đúng ô; với giọng thật nhanh hơn ước tính (4,51 âm tiết/giây), design lint vẫn SẠCH (DSN-A07 đủ thời gian đọc). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 95,1 s (đoạn giọng 78,1 s + 17 s lặng có chủ đích), trong ±15% của 100 s. Đã hiệu chỉnh tốc độ kênh 4,51 âm tiết/giây và chạy lại script estimate, design lint SẠCH. Sẵn sàng khoá timeline. |
