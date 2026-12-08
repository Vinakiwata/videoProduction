# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-04T16:00:27+07:00 · **Chốt:** 2026-12-04T16:00:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:5113db2ca1ee` |
| `02_design/storyboard.yaml` | `513e2ba92a4a0710` |
| `05_timeline/timeline.yaml` | `65238bdc972377cf` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 15 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 2 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 36 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 4 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 19 asset ở 22 chỗ (15 khung). assets.yaml đủ 19 mục (animation sync): 15 SVG vẽ bằng _src/canh.py và ve_hinh.py (2 cảnh: đạp xe trong công viên, bạn nhỏ ngồi học; 13 sơ đồ/lớp phủ/icon/nút), 4 PNG linh vật chép từ kênh. Mọi asset trừ linh vật và nút THEO DÕI (pulse ở storyboard) đều có chuyển động lớp. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (19 hình, hai nền) và ghép thử cả 15 khung bằng hình thật theo box storyboard (/tmp/sx_ghep_big.png). Sửa sau khi xem ở cỡ lớn: đầu người đạp xe to lên (r 62) và mũ bảo hiểm tính theo đầu; bong bóng não dời hai lần để không đè chữ móc và mũ; đèn bàn dời sang trái để chao đèn không che mặt; hai đồng hồ trong sơ đồ dòng thời gian và công thức đổi kim sang xanh đậm để ≤ 4 màu; mạch máu đổi trắng mờ (cam mờ trên nền xanh ra màu nâu); cảnh đạp xe gộp 3 sắc xám còn 2 để ≤ 16 màu cảnh (ANI-A03). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, nhánh nối pop) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in/wipe ease_out; não bật công tắc, công thức ghi back_out; bánh xe, đùi đĩa, kim đồng hồ quay đều (rotate tuyến tính đúng loại cho phép); cây, vạch đường, giọt BDNF trôi đều (rise/fall); chấm máu, chấm học từ along tuyến tính. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: bánh xe và đùi đĩa quay, cây và vạch đường trôi sang trái, người nhún theo nhịp đạp (đang đạp xe); não nhấp nháy trong bong bóng; núm công tắc nhích (bật); tim đập và chấm máu chạy lên não; giọt BDNF rơi; nhánh nối nhấp nháy, sao loé; kim đồng hồ quay; cột vàng nhún, mũi tên lên; hai chấm chạy đua, chấm dưới nhanh hơn (học nhanh hơn 20%); dấu tích nhún, dòng 'đạp ngay' mờ dần; xe đạp nhích, mũi tên chỉ xuống sách; hai mặt trời nhún lệch nhịp; bạn nhỏ nhún, đèn bàn sáng nhấp nháy. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường và mũi tên. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: kid() của kênh cho bạn nhỏ ở cả hai cảnh; wheel() cho hai bánh; brain(), bike_icon(), book_icon(), clock_icon(), neuron() dùng chung ở mọi sơ đồ; arrow(), star4(), bubble(), flow() dùng chung. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 15 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
