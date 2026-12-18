# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-18T12:56:54+07:00 · **Chốt:** 2026-12-18T12:57:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:5c8d83a6add6` |
| `02_design/storyboard.yaml` | `0f6c8bfc84780ede` |
| `01_script/script.yaml` | `306e8bf0eac05f48` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 61.267s, tiếng 61.300s, lệch 0.033s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: estimate, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 61.267s, timing 61.300s, lệch 0.033s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 dài 61,3 giây (manifest và timing.yaml khớp), trong khoảng 55–65 giây mà chủ dự án chọn cho Short. Nhịp đọc ước lượng 4,58 âm tiết mỗi giây, không dồn; đoạn dài nhất S03-02 7,3 giây được chia hai khung. Không thấy đoạn nào quá chậm. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Đã xem tờ ảnh 27 khung lấy mỗi 3 giây: câu hỏi và cây thông (0 giây), biểu tượng sự sống với ba nền văn hoá (7,5 giây), kịch và hội nghề, Strasbourg 1539, Freiburg 1554, truyền thuyết, Windsor 1848, bản đồ Anh-Mỹ-Canada, báo London, màn kết. Chỉ nhìn hình vẫn theo được mạch chính. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: animatic không có giọng thật, nên chưa nghe được; lời đọc đã đối chiếu từng đoạn trong timing.yaml. Giọng thật sẽ được kiểm ở công đoạn voice. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Năm giây đầu: S01-01 (0 đến 4,2 giây) có cây thông đèn nến lớn, chữ 'vì sao cây thông?' ở vị trí trên cùng và Khỉ thắc mắc hiện lúc 0,2 của khung. Lời mở 'Vì sao cây thông lại là cây của Giáng Sinh?' có câu hỏi trong vòng 4 giây đầu. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn cần làm trước khi dựng hoạt ảnh: cảnh, nhãn và thứ tự đã đúng với storyboard đã duyệt. Điểm cần chú ý khi dựng hình thật: mặt cắt bản đồ và biển cấm phải rõ ở cỡ điện thoại; khoảng lặng S05-03 và S07-02 giữ hình cũ, đã có lý do. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là ước lượng (source: estimate), chưa có giọng thật. Rủi ro ghi nhận: sau khi có giọng thật có thể lệch vài phần mười giây; sẽ chạy voice to-animatic và dựng lại animatic trước khi duyệt cổng voice. |
