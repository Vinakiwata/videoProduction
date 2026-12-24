# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** anh-dem-gop
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-24T22:25:08+07:00 · **Chốt:** 2026-12-24T22:25:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:8705c6bb750c` |
| `02_design/storyboard.yaml` | `ac4b40fa920213a1` |
| `05_timeline/timeline.yaml` | `3ef77e71b1cd3e3a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 15 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 14 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 32 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 19 asset = assets.yaml 19 mục: 14 cảnh SVG (canh.py), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết đổi sang Khỉ Hỏi Vì Sao 24/12/2026). Ghép đủ 17 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 17 khung. Đã sửa trước khi duyệt: QC lần đầu đo đoạn gần tĩnh 5,9 s (nhiễu mờ) và 4,9 s (đồi sao) nên thêm ô tô chạy và sao băng; mặt trăng nằm sau tấm chữ ở mọi cảnh phố nên dời xuống (470, 300); ảnh 'tối' trong lưới 15 tấm bị phủ tối quá thành khung trống, giảm lớp phủ còn 55% để vẫn thấy phố mờ. Mọi cảnh tràn bốn mép: nhà và đèn đường ở hai mép, đường có xe hoặc bàn gỗ ở dải dưới. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: chồng ảnh khung đầu đung đưa 1,6 s; ba cột lưới ảnh nhấp nháy lệch nhịp 0,5/0,6/0,7 s, mũi tên nảy 0,6 s; tay rung 6–8 px mỗi 0,25 s; tia sáng chạy dọc đường vào ống kính 0,8 s, ô cảm biến sáng dần 1,2 s; ảnh nhoè trượt 10 px; hạt nhiễu nhấp nháy 0,25 s; ảnh trượt vào chồng 30 px 1,2 s; nhiễu mờ đi 1,2 s kèm ô tô chạy ngang 60 px 2,4 s; chấm chạy dọc đường rung 0,6 s; sao 0,9–1,4 s, sao băng lướt 90 px 1,8 s; vòng tiến trình 1,0 s; ba vòng sóng Wi-Fi lệch nhịp. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-02 lưới 15 tấm nhấp nháy như đang chụp; S01-03 tay rung; S02-01 tia sáng rơi xuống cảm biến; S02-02 lớp ảnh nhoè trượt; S02-03 hạt nhiễu lấm tấm; S03-02 ảnh trượt vào chồng và mảnh lệch bị gạch; S03-03 nhiễu nhạt dần; S04-01 đường rung chạy trên màn hình; S04-02 tay run trên, máy trên đá dưới; S04-03 vòng thời gian quanh máy. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; phố đêm dùng chung hàm pho_dem() (cả ảnh thu nhỏ trong khung ảnh), tay cầm máy tay_dt(), khung ảnh anh(), bàn gỗ ban_go(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185 cho ô 40%×8%; linh vật PNG 512 px hiện ở 216 px. |
