# Báo cáo kiểm duyệt — Animatic (bản nháp thô)

- **Dự án:** rau-mui-xa-phong
- **Công đoạn:** `animatic` · checklist "Kiểm duyệt animatic (bản nháp thô)" v3
- **Bắt đầu:** 2026-12-17T23:10:43+07:00 · **Chốt:** 2026-12-17T23:10:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

11 mục: 11 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `03_animatic` | `dir:2bb708d93a60` |
| `02_design/storyboard.yaml` | `69de7bffc5be05ba` |
| `01_script/script.yaml` | `cb7ff1a801e97660` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ATC-A01 | Cấu trúc | Có animatic và bảng thời gian | Chặn | auto | ✅ Đạt | Có đủ: 03_animatic/animatic.mp4, 03_animatic/timing.yaml, 03_animatic/manifest.json |
| ATC-A02 | Kỹ thuật | Animatic có cả hình và tiếng, thời lượng khớp nhau | Nghiêm trọng | auto | ✅ Đạt | Hình 63.467s, tiếng 63.518s, lệch 0.051s (tối đa 0.2s). |
| ATC-A03 | Kỹ thuật | Định dạng nháp = nửa khung storyboard + dải phụ đề riêng (ngang 960×636, dọc 540×1120) @ 15 fps | Nhẹ | auto | ✅ Đạt | Đúng định dạng: 540x1120 @ 15 fps, h264, yuv420p. |
| ATC-A04 | Đồng bộ | Animatic dựng từ đúng kịch bản, storyboard, giọng nháp hiện tại | Chặn | auto | ✅ Đạt | Animatic khớp đầu vào hiện tại (nguồn lời: scratch, 15 fps). |
| ATC-A05 | Đồng bộ | Thời lượng video khớp bảng thời gian (±1 khung) | Chặn | auto | ✅ Đạt | Video 63.467s, timing 63.518s, lệch 0.051s (tối đa 0.07s). |
| ATC-C01 | Nhịp | Nhịp tổng thể không chậm, không dồn | Chặn | Claude | ✅ Đạt | Animatic dựng lại bằng giọng thật: 63,5 s lời; câu trả lời đầu 'mũi mỗi người…' bắt đầu ở ~10 s (trước 20 s), câu móc giữa 'vì sao một cái lá…' ở ~30 s; không đoạn dồn. |
| ATC-C02 | Truyền đạt | Chỉ nhìn hình (bỏ phụ đề, tắt tiếng) vẫn hiểu được mạch chính | Nghiêm trọng | Claude | ✅ Đạt | Tắt tiếng chỉ xem chữ khung: rau mùi vị xà phòng? → chất thơm của xà phòng → sao thấy thơm? → mũi mỗi người mỗi khác → … → giã hoặc băm thật nhỏ → mùi xà phòng nhạt đi → nước cam hoá đắng?; đủ mạch ý. |
| ATC-C03 | Truyền đạt | Chỉ nghe (không nhìn) vẫn không bị hiểu sai | Nghiêm trọng | Claude | ✅ Đạt | Chỉ nghe: lời tự đủ nghĩa; đếm đỉnh âm tiết giọng thật 0,87–1,05 ở 17/19 đoạn; S02-03 1,14 và S03-02 1,18 là hai câu có 'anđehit', 'Salmonella' đọc theo phiên âm (phụ âm bật tạo đỉnh phụ), không thiếu chữ — chủ dự án nghe lại ở bản cuối. |
| ATC-C04 | Mở đầu | 5 giây đầu có thay đổi thị giác mạnh và câu móc | Nghiêm trọng | Claude | ✅ Đạt | Khung 0 có chữ 'rau mùi vị xà phòng?' + nhãn loạt #7 và câu móc từ giây 0. |
| ATC-C05 | Sửa sớm | Không còn thay đổi lớn nào cần làm trước khi dựng hoạt ảnh thật | Chặn | Claude | ✅ Đạt | Bố cục khớp storyboard đã duyệt; Khỉ ở S01-03, S03-01, S04-01 và logo kết. |
| ATC-C06 | Rủi ro | Nguồn thời lượng được biết rõ — giọng nháp thật, hoặc ghi nhận rủi ro của ước tính | Nhẹ | Claude | ✅ Đạt | Nguồn thời lượng: giọng thật vieneu-mac cho cả 19 đoạn, tốc độ trung vị 4,84 âm tiết/giây. |
