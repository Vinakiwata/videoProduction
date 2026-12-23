# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** anh-dem-gop
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-23T12:55:04+07:00 · **Chốt:** 2026-12-23T12:55:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:8fdf7c41c631` |
| `02_design/storyboard.yaml` | `36ccc142545670e7` |
| `01_script/script.yaml` | `f6cf955cfd0bf958` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 52.467s, tiếng 52.500s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 52.467s, timing 52.500s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 52,5 s theo ước lượng 4,58 âm tiết/giây; thêm nhịp thở ở timeline sẽ khoảng 58–60 s, đúng mục tiêu 60 s; đoạn dài S04-03 chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Theo thứ tự khung: không phải 1 tấm → tới 15 tấm → tay đang run → hứng sáng lâu → lâu = nhoè → nhanh = tối → nhiều tấm nhanh → xếp khớp, cộng sáng → nhiễu mờ đi → máy đo tay run → vững = lâu → sao trời → 4 phút / 1 ảnh → vài giây gộp lại → tập sau Wi-Fi → kết; chỉ nhìn nhãn vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: chưa có giọng thật; kiểm ở cổng voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có điện thoại hiện ảnh sáng và chồng ảnh tối phía sau, chữ 'không phải 1 tấm?', nhãn loạt, Khỉ thắc mắc; đổi hình ở 2,5 s, 7,4 s, 11,4 s; câu hỏi nghịch lý và lời hứa 'bàn tay đang run' trước giây 11. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không cần đổi lớn; khi vẽ cần làm chồng ảnh tối ở khung đầu nổi rõ sau điện thoại để ảnh bìa nói được ý 'nhiều tấm'. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là ước lượng; giọng thật ở tốc độ 1,04 thường nhanh hơn ước lượng một chút, sẽ dựng lại khi có giọng. |
