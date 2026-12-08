# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** sang-cao-hon
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T12:42:49+07:00 · **Chốt:** 2026-12-08T12:42:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:0f301a0c0e75` |
| `02_design/storyboard.yaml` | `bbcfb92e0a6270eb` |
| `05_timeline/timeline.yaml` | `85a15c7d53608141` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 16 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 12 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 5 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 12 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 36 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 16 asset (15 khung). assets.yaml đủ 16 mục (animation sync): 12 SVG vẽ bằng _src/canh.py và ve_hinh.py (5 cảnh: phòng sáng, phòng tối, cột sống hiện trên lưng, phòng có đồng hồ, bạn nhỏ ngủ; 7 sơ đồ/icon/nút), 4 PNG linh vật chép từ bộ nhận diện. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem từng cảnh cỡ 540×960 (/tmp/xc.png) và ghép thử cả 15 khung bằng hình thật theo box storyboard (/tmp/sx_ghep.png). Sửa sau khi xem: bạn nhỏ đứng sát thước đo (trước đó đứng xa); áo hẹp lại, cẳng tay đầy đặn hơn, bàn tay nhỏ không kẻ vạch; lớp tối ban đêm chỉ phủ phòng, không làm tối mặt bạn nhỏ; vệt nắng đổi sang trắng mờ; Khỉ vui dời khỏi đầu bạn nhỏ. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: bạn nhỏ thở nhẹ (bob 3 s); chữ z nhấp nháy khi ngủ; mũi tên sức nặng nhún, giọt nước lắc ra hai bên; vạch so sáng/tối nhấp nháy; giọt nước đi vào đĩa; cột giờ đầu nhún, mặt trời nhấp nháy; thìa và đũa nhún. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: stand_kid() cho bạn nhỏ đứng, head() của kênh, stack() cho mọi cột sống, drop() cho mọi giọt nước, room() cho phòng sáng/tối. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 12 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất rộng 24% × 1080 = 259 px ≤ 512 px. |
