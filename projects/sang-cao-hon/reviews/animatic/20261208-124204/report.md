# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sang-cao-hon
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T12:42:04+07:00 · **Chốt:** 2026-12-08T12:42:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:f6811b455d2f` |
| `02_design/storyboard.yaml` | `bbcfb92e0a6270eb` |
| `01_script/script.yaml` | `ffcb3d5f41f0f97d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 36.067s, tiếng 36.053s, lệch 0.014s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 36.067s, timing 36.097s, lệch 0.030s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 36,1 s dựng với giọng thật (scratch = 11 đoạn vieneu-mac), 15 khung. Hình khớp câu đang đọc: móc cạnh thước đo; buổi tối 'hụt gần 2 cm' cùng câu 2; 'thủ phạm: đĩa đệm' và cột sống hiện trên lưng; sức nặng ép nước ra; cộng lại cả cột sống; bạn nhỏ ngủ rồi đĩa phồng lại; giờ đầu; đo cùng giờ; phép thử + bình luận; tập sau; màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: sáng cao hơn tối → tối thấp hơn vạch → cột sống có đĩa đệm → bị ép mất nước → cả cột hạ xuống → ngủ thì phồng lại → giờ đầu hụt nhiều nhất → đo cùng giờ → tự đo thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (11 đoạn vieneu-mac, 3 lượt mỗi câu). Câu móc 1,58 s; ngừng sau dấu câu 0,02–0,54 s; tỉ lệ âm tiết 0,92–1,07 (câu móc 7 âm tiết ngắn, đếm đỉnh 5 nhưng tốc độ 4,43 âm tiết/giây đúng nhịp đọc đủ). |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ đứng sát thước đo, vạch vàng trên đầu, chữ móc + nhãn loạt hiện sẵn; lời 'Buổi sáng bạn cao hơn buổi tối.' vào từ 0 s cùng whoosh; câu móc dài 1,58 s; đổi khung khoảng mỗi 1,3–1,8 s; câu 2 leo thang bằng con số 'gần hai xăng ti mét'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); Khỉ vui dời khỏi đầu bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật 36,1 s; timeline thêm nhịp thở và đuôi 1 s sẽ về khoảng 41–42 s, trong khung 35–45 s. design lint SẠCH với tốc độ đọc thật. |
