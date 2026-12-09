# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-09T19:49:55+07:00 · **Chốt:** 2026-12-09T19:49:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:27580f2d74fc` |
| `02_design/storyboard.yaml` | `c424a0d68474fecf` |
| `05_timeline/timeline.yaml` | `4b1d442c9b621db8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 17 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 13 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 6 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 33 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 17 asset (13 khung). assets.yaml đủ 17 mục (animation sync): 13 SVG vẽ bằng _src/canh.py và ve_hinh.py (6 cảnh: lớp học áp phích lưỡi ×2, cận mặt bạn nhỏ với thìa đường ×2, phòng thí nghiệm 1901, bàn thử vị 1974; 5 sơ đồ: lưỡi đầy chấm, nụ vị năm múi, biểu đồ bốn đường, sách 1942, cáp đáy biển; bong bóng bình luận; nút THEO DÕI) + 4 PNG linh vật chép nguyên từ kho kênh (ANI-A07). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 13 khung bằng hình thật theo box storyboard (/tmp/vg/ghep.png). Sửa sau khi xem: bàn thử vị — bàn hạ lên che chân bạn nhỏ, cốc dời sang hai bên không đè người; sách 1942 bớt về 4 màu (ANI-A03); Khỉ vui dời xuống góc trái dưới để không che mặt bạn nhỏ; nhãn 'đắng', 'ngọt' đặt đúng vùng cuống và đầu lưỡi trên áp phích. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: bạn nhỏ thở (bob 4, 2,4 s); bạn nhỏ gãi đầu (bob 6 lệch ngang, 0,9 s); lấp lánh quanh mặt nhấp nháy khi nếm đường; giọt dung dịch nhún dưới ống nhỏ giọt (bob 22) và hai người thở nhẹ (bob 5, sau khi đo đoạn tĩnh 3,8 s ở cảnh 1901 lần render đầu); dấu tích trên cốc nhấp nháy; chấm nụ vị nhấp nháy; nụ vị nhún; bốn đường biểu đồ nhún; bản đồ trong sách nhún mạnh (bob 26) và trang sách sáng tối nhẹ (sau khi QC đo đoạn tĩnh 4,2 s ở cảnh sách 1942); xung trên cáp nhấp nháy. Không dùng rise/fall nên không có bản sao lớp rơi lên da. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không bộ lọc nhoè. Hình lặp lại dùng chung hàm: head()/figure() cho mọi người (kiểu chủ dự án đã duyệt), tongue_shape() cho mọi chiếc lưỡi (áp phích, sơ đồ, sách), spoon()/sugar() cho thìa đường, sparkle() cho lấp lánh. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 13 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung (≈ 238 px) nên không vỡ. |
