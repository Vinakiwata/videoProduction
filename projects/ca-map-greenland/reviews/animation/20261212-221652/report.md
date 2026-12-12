# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ca-map-greenland
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-12T22:16:52+07:00 · **Chốt:** 2026-12-12T22:16:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:2edafec23426` |
| `02_design/storyboard.yaml` | `e7b5c0342753b979` |
| `05_timeline/timeline.yaml` | `c11e059e1afa6452` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 16 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 10 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 50 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 3 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 19 asset (17 khung). assets.yaml đủ 19 mục (animation sync): 16 SVG vẽ bằng _src/canh.py, camap.py và ve_hinh.py (10 cảnh, 5 sơ đồ, nút THEO DÕI) + 3 PNG linh vật chép nguyên từ bộ nhận diện. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 17 khung bằng hình thật theo box storyboard (/tmp/gl/c1–c2.png). Cá mập theo bản chủ dự án duyệt 12/12; đã sửa khi tự soát: 28 con chồng lên nhau (thu nhỏ, đẩy hàng lên để Khỉ không che), người lặn chìm màu nền (đổi xám, phóng 1,7 lần), A-VONG 5 màu (chấm đếm đổi nâu). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có chuyển động chính mềm: cá mập nhấp nhô 12–16 px chu kỳ 2,2–2,6 s, hạt nước nhấp nháy, cát đồng hồ chảy, giấy trôi, vạch thước nhích, chấm sáng mắt đập, hạt cacbon trôi về mắt, lõi mắt nhấp nháy và tia sáng chạy, đỉnh đồ thị nảy, 3 con cam nhấp nháy, cánh chim vỗ 0,6 s, đường bay chạy. Sơ đồ thử bom: đỉnh nảy 34 px, cả đường nhấp nhô 16 px, vạch 1955 nhấp nháy (sửa sau khi freezedetect bắt 4,9 s tĩnh ở bản render đầu). Mặt cắt mắt: các lớp và lõi nhấp nhô 22 px chu kỳ 1,2 s, nhãn cầu 10 px (sửa sau khi QC đo 5,5 s ít đổi ở 35,7 s). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn; không bộ lọc nhoè. Hình lặp lại dùng chung hàm: shark() cho mọi cá mập (kể cả bóng tối và 28 con), arctic()/specks() cho mọi cảnh biển băng, vertebra() cho đốt sống. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 16 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 3 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung. |
