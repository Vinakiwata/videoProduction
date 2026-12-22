# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-22T21:01:08+07:00 · **Chốt:** 2026-12-22T21:01:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 10 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:cdd07981f477` |
| `02_design/storyboard.yaml` | `3eb5a733f0d71c37` |
| `01_script/script.yaml` | `c597754945d4855b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 59.733s, tiếng 59.768s, lệch 0.035s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 59.733s, timing 59.768s, lệch 0.035s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | animatic.mp4 theo nhịp giọng thật (nguồn scratch), lời 59,8 s (S03-03 đổi lượt) ở tốc độ 1,04 đồng đều mọi đoạn (không còn kéo giọng); tốc độ trung vị 4,5 âm tiết/giây; đoạn dài nhất S05-01 8,2 s chia hai khung. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Đã xem tờ ảnh mỗi 2,5 s: con dấu CHUYỆN BỊA và 'Luther phát minh?' (0 s), biển cấm chặt thông (3,3 s), sân khấu (6,8 s), cây treo táo, mùa đông, hội thợ, Strasbourg 1539, Freiburg 1554, truyền thuyết, sách sử, báo Luân Đôn 1848, Windsor, bản đồ, chốt, màn kết. Chỉ nhìn hình vẫn theo được mạch. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ➖ Không áp dụng | Mục cho phép na: đã đo giọng thật -16,2 LUFS, LRA 1,9 LU, lệch cao độ 1,67 nửa cung (các tập trước 1,4–2,6), tốc độ 1,04 đồng đều; nghe bằng tai do chủ dự án ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 5 giây đầu có hai hình: 0–3,3 s rừng đêm, cây nến, con dấu CHUYỆN BỊA, chữ 'Luther phát minh?', Khỉ thắc mắc, hiện sẵn từ khung 0; 3,3 s đổi sang rừng có biển cấm bật lên. Câu móc phá niềm tin ngay câu đầu, lời hứa 'trên một sân khấu kịch' trước giây 11. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Không còn thay đổi lớn trước khi dựng hình: chỉ cần vẽ thêm con dấu A-DAU-BIA; các hình khác đã có. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng là giọng thật thu lại cho kịch bản mới (80 file, 4 lượt mỗi câu); tổng lời 59,8 s; S03-03 đổi sang lượt vào lời sau 0,11 s (lượt cũ có 0,4 s tiếng hít thở trước lời). |
