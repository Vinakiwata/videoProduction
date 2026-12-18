# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** kem-danh-rang-nuoc-cam
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-18T07:45:06+07:00 · **Chốt:** 2026-12-18T07:45:07+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:f4260f20b5ea` |
| `02_design/storyboard.yaml` | `b5c6dc6a4cde479b` |
| `05_timeline/timeline.yaml` | `704200922157e9f7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 25 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 21 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 20 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 10 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 51 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | assets_preview.png có đủ 25 hình đúng mã storyboard: 20 cảnh A-MO…A-BAC-HA, nút A-NUT-THEO-DOI, 3 biểu cảm Khỉ và logo; đối chiếu tờ ghép 21 khung từng ô. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đồ vật vẽ giống thật: cốc thuỷ tinh nước cam có lát cam múi rõ, bàn chải lông hai màu có bọt, tuýp kem trơn không nhãn hiệu, nửa quả bưởi hồng có múi; lưỡi có rãnh giữa và gai nhỏ; nụ vị giác như củ hành có tế bào dài nhiều màu; cân hai đĩa có đòn nghiêng đúng chiều nặng nhẹ. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động lớp: bob amp = px dọc, ax = px ngang; ax lớn chỉ ở vật đi tới có nghĩa, còn lại ≤ 16; 48 công thức motion. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi cảnh 1–4 lớp động có phân cấp: vật mang nghĩa (bọt bay, giọt cam rơi, lớp màng bị cuốn, kim đồng hồ quay, bông tuyết xoay) động mạnh hơn nền. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Đồng bộ phong cách các tập trước: phẳng có khối, gradient giữa các màu cảnh đã duyệt, gradient thừa bị bỏ, ANI-A03 ≤ 16 màu mỗi cảnh đạt; nét tròn; Khỉ là PNG gốc của kênh. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | SVG vector viewBox 540×960 cho cảnh; nút viewBox riêng; Khỉ PNG 512 px ≤ 44% chiều cao. |
