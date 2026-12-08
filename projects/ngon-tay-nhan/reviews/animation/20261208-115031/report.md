# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T11:50:31+07:00 · **Chốt:** 2026-12-08T11:50:32+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:b4c3aafe8db2` |
| `02_design/storyboard.yaml` | `370a7b752e0ae2b5` |
| `05_timeline/timeline.yaml` | `e6a24d3bb4129245` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 15 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 11 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 4 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 33 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 15 asset (15 khung). assets.yaml đủ 15 mục (animation sync): 11 SVG vẽ bằng _src/canh.py và ve_hinh.py (4 cảnh: bồn tắm, hai bàn tay, ngâm tay, nhặt bi; 7 icon/sơ đồ/nút), 4 PNG linh vật chép từ bộ nhận diện. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (15 hình, hai nền) và ghép thử cả 15 khung bằng hình thật theo box storyboard (/tmp/sx_ghep.png). Sửa sau góp ý chủ dự án 08/12 (5 vòng): bàn tay vẽ lại tự nhiên (ngón thon có khớp, dài ngắn khác nhau, gò ngón cái), cánh tay ngắn có tay áo, bỏ dấu X cổ tay; ngâm tay và nhặt bi thành cảnh thật; Khỉ và nhãn không che tay/chậu. Chủ dự án duyệt hình bàn tay ('rồi, tiếp tục'). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: tay bạn nhỏ vẫy nhẹ (bob 2,4 s, biên độ 3), bong bóng bay lên; hai bàn tay trôi nhẹ, giọt nước rơi; tay nhúng chậu nhịp 3 s, kính lúp lắc nhẹ; tay nhặt bi nhấc lên hạ xuống, giọt rơi; tín hiệu thần kinh chạy dọc dây (along); hai bảng nảy, dấu hỏi nhấp nháy; mây trôi, đàn voi nhún; tim nhấp nháy. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: hand() cho mọi bàn tay, figure()/head() cho bạn nhỏ, _taper() cho ngón, drop/elephant cho giọt và voi. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 11 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất rộng 24% × 1080 = 259 px ≤ 512 px. |
