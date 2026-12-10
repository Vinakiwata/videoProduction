# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ech-dong-bang
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-10T16:07:56+07:00 · **Chốt:** 2026-12-10T16:07:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:3d9dd893324c` |
| `02_design/storyboard.yaml` | `cb85e1f519ddca4c` |
| `05_timeline/timeline.yaml` | `a36b10d6006238ba` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 30 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 26 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 18 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 78 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 30 asset (31 khung). assets.yaml đủ 30 mục (animation sync): 26 SVG vẽ bằng _src/canh.py, ech.py và ve_hinh.py (18 cảnh, 6 sơ đồ, bong bóng bình luận, nút THEO DÕI) + 4 PNG linh vật chép nguyên từ bộ nhận diện; nguồn và giấy phép ghi đủ. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 31 khung bằng hình thật theo box storyboard (/tmp/cm/c1–c3.png, comp.png). Ếch gỗ vẽ theo bản thứ 3 gửi chủ dự án (chủ dự án bảo 'tiếp tục sản xuất' 10/12 15:32 sau hai lần sửa chân cho tự nhiên); đã sửa khi tự soát: bỏ dáng ếch nhảy duỗi (gượng) thay bằng ếch ngồi nhảy vồng bằng chuyển động, mặt cắt cơ thể dựa trên bóng ếch thật có chân, hà mã vẽ lại rõ đầu và mõm, Khỉ dời khỏi mặt ếch ở 3 khung, tinh thể băng chỉ ở khe giữa tế bào. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in 0,3 s) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: ếch nhảy vồng (bob 60/40, 0,9 s) ở khung 2 và lời mời, ếch đông cứng rung nhẹ, băng và đường nhấp nháy trong mặt cắt, chấm vàng chạy dọc đường nhịp tim, tim đập phồng–xẹp (bob 26 + nhấp nháy), đường nhịp tim nhấp nháy, lịch nhấp nhô, nhiệt kế nhấp nhô, hà mã nổi lặn, sóng nước trôi. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không bộ lọc nhoè. Hình lặp lại dùng chung hàm: frog() cho mọi con ếch (thường và đông cứng), pine()/snow_ground() cho rừng tuyết, leaves_bed() cho lá khô, thermo() cho nhiệt kế, stand_kid() cho bạn nhỏ. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 26 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung nên không vỡ. |
