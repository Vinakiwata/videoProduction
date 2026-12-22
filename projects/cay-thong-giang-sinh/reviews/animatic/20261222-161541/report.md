# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-22T16:15:41+07:00 · **Chốt:** 2026-12-22T16:15:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:8143962e6a87` |
| `02_design/storyboard.yaml` | `2d46c68aa4deb1b4` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 63.067s, tiếng 63.061s, lệch 0.006s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 63.067s, timing 63.094s, lệch 0.027s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dài 63,1 giây, timing.yaml khớp (nguồn scratch, tức nhịp giọng thật sau khi thay lượt S05-01), trong khoảng 55–65 giây. Tốc độ trung vị 4,55 âm tiết mỗi giây; đoạn dài nhất S03-02 8,3 giây được chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Đã xem tờ ảnh lấy mỗi 2,5 giây: câu hỏi và cây thông, biểu tượng sự sống, kịch và hội nghề, Strasbourg, Freiburg, truyền thuyết, Windsor, bản đồ Anh-Mỹ-Canada, báo London, màn kết. Chỉ nhìn hình vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: chưa nghe được bằng tai trong animatic; đã đo bản giọng thật: -16,1 LUFS tích hợp, LRA 1,9 LU, cao độ trung vị 127 Hz, độ lệch cao độ 0,83 nửa cung. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Năm giây đầu: S01-01 (0 đến 3,7 giây) có cây thông đèn nến lớn, chữ 'vì sao cây thông?' ở trên cùng và Khỉ thắc mắc hiện sẵn từ khung 0 (không hiệu ứng vào, để làm ảnh bìa); câu hỏi có trong 4 giây đầu. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn cần làm trước khi dựng hoạt ảnh thật; khung và chữ khớp storyboard đã duyệt với nhịp giọng thật. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật đã nhập. Tổng 63,1 giây (S05-01 đổi sang lượt 1 sạch hơn, bỏ 0,44 giây nhiễu đầu câu). |
