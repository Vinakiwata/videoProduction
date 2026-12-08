# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-08T22:00:00+07:00 · **Chốt:** 2026-12-08T22:00:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:b042ba472f0e` |
| `02_design/storyboard.yaml` | `e3c8e3881fd5c9a7` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 288.133s, tiếng 288.128s, lệch 0.005s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 960x636 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 288.133s, timing 288.137s, lệch 0.004s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Dựng lại theo giọng thật: tổng 288,1 s (ước tính 266,4 s); tốc độ trung vị 4,38 âm tiết/giây; mỗi khung chiếm tỉ lệ span của đoạn nên dài 2,3–4,6 s, không đoạn dồn; đoạn dài nhất S08-01 10,35 s chia 3 khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng vẫn theo được mạch nhờ nhãn: '5°C mà dễ chịu?' → 'độ ẩm trên 85%' → 'chưa tới vài phần trăm' → 'nước chiếm chỗ túi khí' → 'nhiệt độ cảm nhận' → 'trong nhà 20°C' → 'quen nóng 38°C' → 'khô, ấm, chắn gió' → 'tập sau: nồm'; cảnh ghi rõ đối tượng (sợi len, bản đồ gió, hai nhà). |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Lời tự đủ nghĩa: mỗi thủ phạm được gọi tên bằng lời ('Thủ phạm cuối cùng là chính cơ thể chúng ta', 'Nhưng điều quan trọng hơn là gió'); thí nghiệm S03-06 mô tả bằng lời đủ để làm theo không cần nhìn. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–4,4 s: cảnh cầu mưa phùn Hà Nội + nhãn '12°C' hiện sẵn ở khung 0, camera zoom_in; S01-02 (4,4 s) đổi hẳn sang phố châu Âu nắng — thay đổi màu sắc mạnh; câu móc 'Hà Nội. Mười hai độ… vẫn run như cầy sấy' vào từ 0 s. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Đã sửa nhãn S07-03 xuống dòng xấu ('khô – ấm / – chắn gió' → 'khô, ấm, chắn gió') và duyệt lại design trước khi dựng lại animatic; xem lại tờ khung không còn chữ tràn hay khung trùng lặp cần đổi lớn. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn lời: scratch = 42 đoạn giọng thật VieNeu Xuân Vĩnh (vieneu-mac, chọn lượt tốt nhất trong 3), tổng 288,1 s; không còn phụ thuộc ước tính. |
