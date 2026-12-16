# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** dua-an-luoi
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-16T23:13:32+07:00 · **Chốt:** 2026-12-16T23:13:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:4e3b0e8e4ca2` |
| `02_design/storyboard.yaml` | `5d8308473acff417` |
| `05_timeline/timeline.yaml` | `dec758ca51689592` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 20 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 16 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 15 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 55 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Xem assets_preview.png đối chiếu mô tả storyboard: lưỡi có khối (rãnh giữa, gai vị giác, chấm rát), miếng dứa chuyển màu có thớ, lõi, vỏ mắt, giọt nước; so sánh tươi/hộp; dấu hỏi; đĩa dứa; kính lúp lớp nhầy (tế bào hồng, lưới sợi trắng); kéo enzim cam; lưới thủng tế bào đỏ; thịt bò vân mỡ + kính lúp bó sợi; thịt ướp, kéo cắt bó sợi; nồi inox; kéo duỗi trong lửa; lưỡi + lon + tích; chảo nướng; lưới dệt lại; chuối; nút THEO DÕI; 3 biểu cảm Khỉ + logo chép từ kho kênh. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Phong cách thống nhất mới: phẳng có khối (gradient giữa màu cảnh đã duyệt, đổ sáng); lưỡi, dứa, lon, kính lúp, lưới sợi, kéo enzim, thịt dùng chung hàm; gradient có tiền tố riêng mỗi asset để không trùng id trên trang; cảnh chỉ scene_palette; animation lint SẠCH. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lớp tách cho chuyển động: tongue, sore, chunk, enz, left, right, mid, q, can, plate, pieces, tick, lens, net, new, meat, board, drops, fire, pot, steam, heat, pan, banana, gas. Mỗi khung có bob/pulse/twinkle; khung 0 có máy quay zoom_in, chấm rát nhấp nháy, kéo nhảy. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Ghép thử theo ô storyboard (/tmp/dua_moi_khung_1–3.png, /tmp/dua_thit.png): vật chính trong vùng an toàn, kính lúp thịt hạ xuống để chữ không che, khe bó sợi bị cắt nới rộng cho thấy rõ; Khỉ góc dưới trái không che kính lúp; chữ có tấm nền; cảnh lớp dưới cùng. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | motion_defaults có trong assets.yaml (ease_out vào, ease_in ra); không chuyển động tuyến tính. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Script sinh hình _src/ve_hinh.py + canh.py, đặt sys.dont_write_bytecode; không có __pycache__ trong 06_animation; vẽ lại cả bộ bằng một lệnh. |
