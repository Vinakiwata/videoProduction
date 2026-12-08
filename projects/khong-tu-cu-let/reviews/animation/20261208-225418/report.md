# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T22:54:18+07:00 · **Chốt:** 2026-12-08T22:54:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:214c2474353e` |
| `02_design/storyboard.yaml` | `324087c1607d831d` |
| `05_timeline/timeline.yaml` | `4d571b405c54032a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 14 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 10 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 4 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 30 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 14 asset (13 khung). assets.yaml đủ 14 mục (animation sync): 10 SVG vẽ bằng _src/canh.py và ve_hinh.py (4 cảnh: cận bàn tay + lông vũ, sofa tự cù, sofa bạn bè cù, phòng thí nghiệm rô bốt; 6 sơ đồ/icon/nút), 4 PNG linh vật chép từ bộ nhận diện. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem từng cảnh cỡ 540×960 và ghép thử cả 13 khung bằng hình thật theo box storyboard (/tmp/sx_ghep.png). Sửa sau khi xem: sofa phía trước vẽ dưới bạn nhỏ (trước đó che mất chân, bạn nhỏ như lơ lửng); rô bốt đổi từ sơ đồ trừu tượng sang cảnh phòng thí nghiệm có bàn tay thật, cánh tay rô bốt vẽ phía sau bàn tay và miếng xốp chạm lòng bàn tay. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: lông vũ quét qua lại trên lòng bàn tay (bob ngang 30, 1,2 s); bạn nhỏ thở nhẹ; bạn nhỏ cười rung nhanh, nét cười nhấp nháy; xốp rô bốt cù qua lại (0,6 s); bong bóng suy nghĩ nhún, não nhấp nháy nhẹ; sóng tín hiệu nhún; cột nhột nhún; lưỡi nhún, gạch chéo nhấp nháy. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: hand() cho mọi bàn tay (kiểu chủ dự án đã duyệt), feather() cho mọi lông vũ, figure() cho bạn nhỏ và bạn bè, living() cho phòng khách. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 10 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất rộng 24% × 1080 = 259 px ≤ 512 px. |
