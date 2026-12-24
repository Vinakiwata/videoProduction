# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-24T22:56:57+07:00 · **Chốt:** 2026-12-24T22:56:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:1776872165b5` |
| `02_design/storyboard.yaml` | `0e666d8970c2c387` |
| `01_script/script.yaml` | `e6d43f71177cbaf7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 51.067s, tiếng 51.120s, lệch 0.053s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 51.067s, timing 51.120s, lệch 0.053s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dựng từ giọng thật (voice_full 51,1 s, trung vị 4,58 âm tiết/giây); thêm nhịp thở ở timeline sẽ khoảng 58 s, đúng mục tiêu 60 s; đoạn dài S02-03 (6,7 s) và S01-03 (5,1 s) đã chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: Wi-Fi là ánh sáng? → cùng một loại sóng → tường chặn ánh sáng? → độ dài sóng → nhỏ hơn 0,001 mm → dài cỡ bút chì → tuỳ độ dài → gạch, gỗ: Wi-Fi qua → kim loại! → bê tông, sắt, gương → cùng dải sóng → vỏ kim loại giữ sóng → Wi-Fi chập chờn → ánh sáng sóng dài → tập sau → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: chưa có giọng thật; kiểm ở cổng voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có nhà cắt đôi, ánh sáng dừng ở tường, sóng Wi-Fi xuyên qua, chữ 'Wi-Fi là ánh sáng?', nhãn loạt, Khỉ thắc mắc; đổi hình ở 2,9 s, 6,7 s; câu hỏi nghịch lý và lời hứa 'độ dài của mỗi con sóng' trước giây 12. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần làm vòng sóng Wi-Fi đủ dày và đi hẳn qua tường ở khung đầu để ảnh bìa nói được ý. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng giờ là giọng thật (to-animatic); tổng 51,1 s so với ước lượng 52,3 s. |
