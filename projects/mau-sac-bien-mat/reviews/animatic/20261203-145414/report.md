# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-03T14:54:14+07:00 · **Chốt:** 2026-12-03T14:54:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2981296995e7` |
| `02_design/storyboard.yaml` | `84fba0dc90dbca39` |
| `01_script/script.yaml` | `37ef5afbb68ce4e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 94.600s, tiếng 94.600s, lệch 0.000s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 94.600s, timing 94.600s, lệch 0.000s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 94,6 s (nguồn lời: ước tính theo âm tiết, 4,47 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/ms_atc.png, 1–93 s), đối chiếu timing.yaml. 29 khung. Hình khớp câu đang đọc ở mọi mốc: 1 s lời hứa 'nhìn 20 giây, màu biến mất'; 5 s 'thử ngay!'; 9 s 'nhìn chấm đen' khi lời dặn cầm máy yên; 13–25 s các khung phép thử với chữ 20/15/10/5 giây khớp lời đếm, khoảng lặng hiện '(im lặng)'; 29 s 'chớp mắt!'; 33 s bản xám 'màu nhạt dần'; 37–41 s 'chưa thấy? cầm gần hơn'; 45 s sách 'Troxler, 1804'; 49 s tế bào 'thích thay đổi'; 53 s mẩu giấy; 57 s 'không đổi: thôi báo'; 61 s 'mắt luôn rung nhẹ'; 65 s 'xê dịch: đánh thức'; 69 s so sánh sắc / mờ; 73 s 'não lấp bằng màu xung quanh'; 77 s thấu kính; 81 s 'chớp mắt: màu quay lại'; 85 s bãi biển; 89 s bình luận; 93 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: ảnh bìa 'NHÌN 20 GIÂY, MÀU BIẾN MẤT?' → lời hứa có minh hoạ phủ xám → 'thử ngay!', 'nhìn chấm đen' → đếm 20 / 15 / 10 / 5 giây → 'chớp mắt!' → 'màu nhạt dần, còn màn xám', 'màu mất trong đầu bạn', 'chưa thấy? cầm gần hơn' → 'Troxler, 1804', 'thần kinh thích thay đổi', mẩu giấy, 'không đổi: thôi báo', 'mắt luôn rung nhẹ', 'xê dịch: đánh thức', 'mờ, ở rìa: gần như không đổi', 'não lấp bằng màu xung quanh', 'hình đứng yên trên mắt: biến mất' → 'chớp mắt: màu quay lại', 'mắt chuyển động mới thấy' → câu hỏi bình luận, màn kết. Người xem tắt tiếng vẫn tự làm được phép thử nhờ chữ đếm. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 24 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch và tự làm được phép thử: lời dặn rõ, lời đếm 'còn … giây', lời báo kết thúc 'giờ chớp mắt'; số đọc thành chữ; tên Troxler có cách đọc. Sẽ duyệt lại cổng này trên giọng thật trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa (chữ vẽ sẵn trong vùng an toàn, nửa màu nửa xám, chấm giữa, Khỉ thắc mắc, logo) + whoosh; 1 s hình thử với lời hứa 'Nhìn chằm chằm vào một chấm trong hai mươi giây, những mảng màu quanh nó sẽ nhạt dần rồi biến mất' + whoosh, bản xám phủ dần; 5,7 s 'Đừng vội tin. Mình thử ngay nhé.' Móc là lời mời tự trải nghiệm. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 5 cảnh đúng kịch bản; mọi asset (cảnh, hình thử, bản xám, lớp phủ, sơ đồ) đã vẽ thật và ghép đúng ô; hình thử đã đổi sang dải chuyển màu sau khi ghép thử thấy bộ lọc nhoè bị lộ ô vuông. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 94,6 s trong ±15% của 100 s, 4,47 âm tiết/giây theo hồ sơ kênh). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá; khi đó kiểm phép thử dài khoảng 20 giây trên giọng thật. |
