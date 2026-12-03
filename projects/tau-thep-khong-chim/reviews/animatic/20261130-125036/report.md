# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-11-30T12:50:36+07:00 · **Chốt:** 2026-11-30T12:50:38+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2d80377d0335` |
| `02_design/storyboard.yaml` | `9ff94f527202e719` |
| `01_script/script.yaml` | `97b5b8aaa0609009` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 84.667s, tiếng 84.650s, lệch 0.017s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 84.667s, timing 84.700s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 84,7 s (dựng lại sau khi sửa câu mở ‘chở đầy hàng, nặng hơn hai trăm nghìn tấn’) (nguồn lời: ước tính theo âm tiết, 4,33 âm tiết/giây) qua tờ khung mỗi 4 s (/tmp/t_am.png, 1–81 s), đối chiếu timing.yaml. 24 khung, 1,0–5,8 s mỗi khung. Hình khớp câu đang đọc ở mọi mốc: 1 s 'đinh thép: chìm'; 5 s lưới 500 máy bay đúng 'năm trăm chiếc máy bay'; 9 s thân tàu bí ẩn; 13 s 'cuối video: khi nào chìm?'; 17 s tàu chiếm chỗ của nước; 21 s 'Ác-si-mét tìm ra'; 25 s tàu hạ dần; 29 s hai mũi tên 'bằng nhau: tàu nổi'; 33 s khối nước 195.000 m³; 37 s lưới bể bơi; 41 s khối thép; 45 s khoang không khí; 49 s câu chốt; 53 s vạch tải trọng; 57 s cửa sông; 61 s khoang ngập; 65–69 s tàu 16 khoang chuyển sang chúi; 73 s thuyền giấy bạc; 77 s bình luận; 81 s màn kết. Sẽ dựng lại trên giọng thật khi có file giọng. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình (che phụ đề), mạch đọc được: 'TÀU 200.000 TẤN SAO KHÔNG CHÌM?!' → 'đinh thép: chìm' → '200.000 tấn' → '= 500 máy bay 400 tấn' → 'bí mật trong thân tàu' → 'cuối video: khi nào chìm?' → 'tàu chiếm chỗ của nước' → 'nước đẩy ngược lên' → cân 'Ác-si-mét tìm ra' → 'sâu hơn: đẩy mạnh hơn' → 'bằng nhau: tàu nổi' → '195.000 m³', '78 bể bơi Olympic' → 'thép đặc: cạnh 29 m' → 'phần lớn là không khí' → 'nổi nhờ chiếm đủ nhiều nước' → 'vạch tải trọng', 'tới vạch: dừng' → 'nước ngọt: chìm sâu hơn' → 'khi nào chìm?', 'nước chiếm chỗ không khí' → '16 khoang… thủng 5 khoang: chìm' → 'vo chặt: chìm', 'gấp thuyền: nổi' → 'chở được bao nhiêu xu?' → màn kết. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng đã gửi chủ dự án — điểm dừng 1). Chỉ nghe kịch bản vẫn hiểu mạch: mỗi câu có chủ thể (đinh, con tàu, nước, Ác-si-mét, thân tàu, Titanic, bạn), số đọc thành chữ, tên ngoại khai cách đọc (Ác si mét, ô lim pích, ti ta ních) kèm câu thử phát âm. Sẽ duyệt lại cổng này trên giọng thật (voice to-animatic) trước timeline. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s (theo ước tính): 0 s ảnh bìa ('TÀU 200.000 TẤN SAO KHÔNG CHÌM?!', tàu nổi, đinh chìm, Khỉ thắc mắc, logo, whoosh); 1 s cốc nước và câu đầu 'Thả một cây đinh thép xuống nước' bắt đầu ngay, đinh rơi chạm đáy + bubble khoảng 1,7 s; 3,4 s tàu hàng trượt vào biển, 'hơn 200.000 tấn' bật khoảng 4,0 s. Móc là nghịch lý ai cũng thấy, rồi 9–14 s câu giữ hai bí mật tới sau. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 6 cảnh đúng kịch bản; mọi asset đã vẽ thử và ghép đúng ô bằng hình thật trước khi duyệt thiết kế; đã chuyển các mặt cắt dọc lên cảnh biển và phóng to cốc, cân, lưới bể để khung sơ đồ không trống nửa dưới. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (tổng 84,7 s, 4,33 âm tiết/giây theo hồ sơ kênh, hiệu chỉnh từ giọng thật của video kiến). Điểm vào theo âm tiết đã khớp lời (xem C01); design lint SẠCH. Timeline chưa khoá: sẽ dựng lại animatic trên giọng thật rồi duyệt lại trước khi khoá. |
