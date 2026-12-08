# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** sang-cao-hon
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T12:25:50+07:00 · **Chốt:** 2026-12-08T12:25:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:5585033dea7b` |
| `02_design/storyboard.yaml` | `bbcfb92e0a6270eb` |
| `01_script/script.yaml` | `b8fc8e8c51496bf2` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 35.067s, tiếng 35.050s, lệch 0.017s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 35.067s, timing 35.100s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 35,1 s (nguồn lời: ước tính theo âm tiết, 4,71 âm tiết/giây) theo bảng khung (15 khung) và timing.yaml. Hình khớp câu đang đọc: 0 s móc 'sáng cao hơn tối' cạnh thước đo; 1,5 s buổi tối 'hụt gần 2 cm'; 4,3 s 'thủ phạm: đĩa đệm', 6,0 s cột sống hiện trên lưng; 7,7–9,4 s sức nặng ép nước ra; 11,1 s cộng lại cả cột sống; 15 s bạn nhỏ ngủ; 16,7 s đĩa phồng lại; 18,4 s giờ đầu; 22,3 s đo cùng giờ; 25,3 s phép thử + bình luận; 28,7 s tập sau; 31,9 s màn kết. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: sáng cao hơn tối → tối thấp hơn vạch → cột sống có đĩa đệm → bị ép mất nước → cả cột hạ xuống → ngủ thì phồng lại → giờ đầu hụt nhiều nhất → đo cùng giờ → tự đo thử → tập sau → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chưa có giọng thật: manifest.voice_source = estimate (bộ giọng 11 đoạn sẽ gửi chủ dự án — điểm dừng 1). Chỉ nghe nhịp sau khi có giọng. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: không ảnh bìa tĩnh — khung 0 là bạn nhỏ đứng sát thước đo, vạch vàng trên đầu, chữ móc + nhãn loạt hiện sẵn; lời 'Buổi sáng bạn cao hơn buổi tối.' vào từ 0 s cùng whoosh; đổi khung ở 1,5 s và 2,9 s; câu 2 leo thang bằng con số 'gần hai xăng ti mét'. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn: mạch 4 cảnh đúng kịch bản đã duyệt; asset vẽ thật và ghép đúng ô (design ĐẠT); Khỉ vui dời khỏi đầu bạn nhỏ. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: ước tính theo âm tiết (35,1 s; timeline thêm nhịp thở sẽ về khoảng 40 s, đúng mục tiêu 40 s). Timeline chưa khoá: dựng lại sau khi có giọng thật. |
