# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T23:01:20+07:00 · **Chốt:** 2026-12-08T23:01:32+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:abbff4bec3f1` |
| `02_design/storyboard.yaml` | `c4f7c1265cb21e88` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 288.133s, tiếng 288.128s, lệch 0.005s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 960x636 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 288.133s, timing 288.137s, lệch 0.004s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại theo giọng thật: 288,1 s, 91 khung mỗi khung 2,1–4,6 s theo span của đoạn; xem 2 khung S03-03-a (01:29) và S03-04-b (01:40): nhãn đổi đúng lúc lời đổi ý; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng vẫn theo được mạch nhờ nhãn từ khoá đổi theo ý: '5°C mà dễ chịu?' → 'độ ẩm trên 85%' → 'nước dẫn nhiệt tốt?' → 'chưa tới vài phần trăm' → 'nước chiếm chỗ túi khí' → 'nhiệt độ cảm nhận' → '12°C × 24 giờ vs 5°C × 30 phút' → 'khô, ấm, chắn gió' → 'tập sau: nồm'. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Lời tự đủ nghĩa: từng thủ phạm được gọi tên bằng lời; thí nghiệm găng ẩm được tả đủ để làm theo không cần nhìn. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–4,4 s: khung 0 có chữ móc lớn '12°C buốt hơn 5°C?' trên cảnh Hồ Gươm mưa phùn; 4,4 s đổi hẳn sang Paris nắng; câu móc vào từ 0 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Thay đổi lớn đã làm trước khi dựng lại: S02-03 đổi sang hộp hơi nước cho khớp lời; không còn khung nào cần đổi lớn khi xem dải khung. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn lời: scratch = 42 đoạn giọng thật Xuân Vĩnh (vieneu-mac), 288,1 s; không phụ thuộc ước tính. |
