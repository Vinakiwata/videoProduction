# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T07:18:23+07:00 · **Chốt:** 2026-12-08T07:18:25+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:1f0fd4c5718e` |
| `02_design/storyboard.yaml` | `f93c93c88948485e` |
| `05_timeline/timeline.yaml` | `ba1e06f24944ae27` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 20 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 16 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 3 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 41 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 4 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 20 asset (13 khung). assets.yaml đủ 20 mục (animation sync): 16 SVG vẽ bằng _src/canh.py và ve_hinh.py (3 cảnh: biển nông, đáy biển đang bò, biển sâu lạnh; 13 sơ đồ/lớp phủ/icon/nút), 4 PNG linh vật chép từ kênh. Mọi asset trừ linh vật và nút THEO DÕI (pulse ở storyboard) đều có chuyển động lớp. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (20 hình, hai nền) và ghép thử cả 13 khung bằng hình thật theo box storyboard (/tmp/sx_ghep.png). Sửa sau khi xem: tay bạch tuộc đổi hướng cuộn ra ngoài và dài hơn (lần đầu cuộn vào trong thành một cụm); đáy biển sâu thành đá sẫm; sơ đồ tim lớn thêm mắt và tay cuộn đầu để đọc ra bạch tuộc (lần đầu giống sứa); bong bóng ống nghiệm cắt trong lòng ống (lần đầu tràn ra giá); nhiệt kế dời lên trên tay bạch tuộc; Khỉ vui dời khỏi mắt bạch tuộc ở khung lời mời. Sau bản render đầu (xem mobile.png của QC): cát ở cảnh đáy biển trôi theo lớp đá nên lộ cạnh vuông — chuyển cát sang lớp nền đứng yên, chỉ đá và rong trôi; đá/rong lặp đúng chu kỳ 630 px (3 vật cách 210 px, cỡ theo thứ tự k mod 3) nên không giật ở chỗ nối. Ba tim lớp phủ tính theo cùng toạ độ thân bạch tuộc trong cảnh (OX, OY). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, lớp phủ fade) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in/wipe/slide ease_out; tim lớn và giọt Cu ghi back_out; bong bóng, đá, tuyết biển trôi đều (rise/fall tuyến tính, đúng loại cho phép); chấm máu và chấm nhịp tim along tuyến tính; tia nước dashflow. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: bạch tuộc nhún 12 px, rong lắc, bong bóng nổi, ba tim đập (sống, ba tim); tim lớn mờ tỏ có dấu hỏi (ngừng?); chấm trắng vào mang, chấm xanh ra khỏi mang, hai tim mang đập (lấy ô xy); chấm xanh chạy ra tám tay, tim lớn đập mạnh (bơm khắp cơ thể); tim người và ba tim đập lệch nhịp (so sánh); bạch tuộc vọt lên 16 px, tia nước chạy, mũi tên ép đẩy qua lại (áp lực); chấm vàng chạy dọc nhịp tim qua đoạn phẳng, đá và rong trôi khi bạch tuộc bò; giọt máu nhún, bong bóng loé; hồng cầu nhún, hạt ô xy lắc; bong bóng ô xy nổi trong ống xanh; tuyết biển rơi, nhiệt kế nhún; tim cam nhấp nháy ở bong bóng bình luận. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường và mũi tên. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: octopus() và arm() cho bạch tuộc ở cả ba cảnh; heart() cho mọi trái tim (lớp phủ, hai tim mang, tim lớn, so sánh, nhịp tim); octo_icon() cho sơ đồ phun nước; arrow(), bubbles(), weed(), rock(), flow() dùng chung. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 16 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 24% × 1080 = 259 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
