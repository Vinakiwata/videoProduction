# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** sua-bat-tu
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-10T11:21:17+07:00 · **Chốt:** 2026-12-10T11:21:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:b47f2acf1be6` |
| `02_design/storyboard.yaml` | `3e4c7a4972d1dbce` |
| `05_timeline/timeline.yaml` | `6a28fd1fb92fe0e8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 29 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 25 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 15 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 12 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 65 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 29 asset (30 khung). assets.yaml đủ 29 mục (animation sync): 25 SVG vẽ bằng _src/canh.py và ve_hinh.py (15 cảnh, 8 sơ đồ, bong bóng bình luận, nút THEO DÕI) + 4 PNG linh vật chép nguyên từ kho kênh (ANI-A07). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 30 khung bằng hình thật theo box storyboard (/tmp/sb/ghep.png). Con sứa vẽ theo ảnh thật và gửi chủ dự án xem trước (chủ dự án bảo làm tiếp 10/12 10:33). Sửa sau khi xem: dạ dày sứa từ hình chữ thập đổi thành bốn thuỳ, ống toả đều từ đỉnh chuông; nền biển bỏ dải cạnh cứng; bỏ chữ '×2' vẽ trong SVG (chữ phải là phần tử chữ thật); bỏ chữ '≠' vì font không chắc có. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in 0,3 s) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: sứa trôi lững lờ (bob 22, 2,4 s), phù du nhấp nháy, polyp đung đưa, sứa con nảy lên, vòng lặp quay đều (rotate 6 s), tế bào nhấp nháy, chuỗi gen nhún, cá lao tới, tàu nhấp nhô, lấp lánh trên đảo. Không dùng rise/fall. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không bộ lọc nhoè. Hình lặp lại dùng chung hàm: jelly() cho mọi con sứa trong cảnh, sj()/sp()/sb() cho sứa, polyp, cục tròn ở sơ đồ, polyp()/blob()/jar() ở cảnh, stand_kid()/hand()/figure() cho người. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 25 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung nên không vỡ. |
