# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-15T08:58:21+07:00 · **Chốt:** 2026-12-15T08:58:23+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:4b80a48edadf` |
| `02_design/storyboard.yaml` | `693f3030694461dd` |
| `01_script/script.yaml` | `6523d4f6326f1044` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 66.733s, tiếng 66.779s, lệch 0.046s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 66.733s, timing 66.779s, lệch 0.046s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Xem animatic 66,8 s dựng với giọng thật (scratch = 17 đoạn vieneu-mac), 17 khung; đối chiếu ảnh ghép hình thật (/tmp/cb/c1–c2.png) với lời từng câu: chim bay + đường bay cùng '13.560 km'; chim non cùng '5 tháng tuổi'; lịch cùng '11 ngày… lấy sức từ đâu'; biển không đảo cùng 'ăn dọc đường'; chân không màng cùng 'đậu trên mặt nước'; chim ăn giun cùng 'ăn liền hai tháng'; trạm ra đa cùng '1998'; kính lúp cùng 'xem bên trong'; mỡ, nội tạng, ngực sáng, bản đồ, cân đúng từng bước lời giải. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nhìn hình, mạch đọc được: chim bay xa → chim non → lịch 11 ngày, Khỉ thắc mắc → biển trống, chân không màng → ăn nhiều → trạm ra đa → soi bên trong, Khỉ ngạc nhiên → mỡ nửa thân → nội tạng co → giữ ngực → đốt mỡ theo đường bay → cân nhẹ đi → ăn lại → bay tiếp, Khỉ vui → lạc đà → theo dõi. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Đã có giọng thật: voice_source = scratch (17 đoạn, 23 câu vieneu-mac, 3 lượt mỗi câu). Tỉ lệ âm tiết đếm/kịch bản 0,88–1,04 ở 15 đoạn; S04-03 1,13 và S05-04 0,82 do cách đếm đỉnh (độ dài 3,24 s và 2,19 s đúng tốc độ 4,5–4,6 âm tiết/giây; S05-04 dài ngang câu kêu gọi giống hệt của tập trước 2,13 s). Design lint SẠCH với giọng thật. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: khung 0 là chim bay to và đường bay chạy ngay, chữ '13.560 km không đáp!' + nhãn loạt '#8'; lời vào từ 0 s cùng whoosh; câu 2 ở ~3,5 s đổi hình (chim non) với điều lạ thứ hai. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Nhịp: đổi hình mỗi 2–5 s, mỗi khung có chuyển động; câu hỏi chính ~7,5 s; câu hỏi mới mỗi 4–6 s ở nửa đầu; cơ chế từ ~32,6 s (50%). |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Kết: câu chốt dùng lại cảnh khung 0 với Khỉ vui, teaser bướu lạc đà, màn kết logo + 'Cảm ơn bạn đã xem!' + nút THEO DÕI. |
