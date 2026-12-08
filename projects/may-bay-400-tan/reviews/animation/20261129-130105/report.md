# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-29T13:01:05+07:00 · **Chốt:** 2026-11-29T13:01:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:4fd52356d25c` |
| `02_design/storyboard.yaml` | `a61b838fc534d609` |
| `05_timeline/timeline.yaml` | `0084f75bee98455a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 23 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 19 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 2 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 11 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 50 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 6 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 23 asset ở 41 chỗ. assets.yaml đủ 23 mục, hiệu tập hợp mã bằng rỗng: 19 SVG vẽ bằng _src/ve_hinh.py và canh.py, 4 PNG linh vật chép từ kênh. Lớp cho chuyển động: A-MAT-CAT-CANH lớp wind (bob ngang); - A-DONG-KHI lớp crest (along: chấm chạy dọc đường dòng); - A-AP-SUAT lớp top/bottom (along nhanh/chậm); - A-DONG-CO lớp exhaust/trails (khí phụt ra sau); - A-DUONG-BANG lớp dashes (dashflow: vạch đường băng trôi sang trái) và clouds; - A-BAU-TROI lớp clouds/clouds_far (bob). Hai cảnh có vòng shimmer trong storyboard đều khai motion theo lớp. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png và ghép thử 15 khung bằng hình thật theo box storyboard (/tmp/mb/ghep_real.png). - Mặt cắt cánh NACA 4412 (dày 15%, cong 5%) góc tấn 6°, mép trước tròn bên trái, mép sau nhọn bên phải. - Đường dòng ôm mặt trên/dưới rồi chúc xuống sau mép sau (dốc 0,30), chồng khít cánh nhờ chung hàm airfoil(). - Mũi tên lực nâng chạm mặt trên cánh. Mũi tên khí xuống nằm ngay dưới mép sau. Hàng 7 mũi tên ép sát mặt dưới. - Cột 4X dài gấp 4 cột 1X (120 → 480 đơn vị, 3 vạch chia). - Máy bay không logo, không chữ hãng; bánh chạm mặt đường băng ở 66% khung. - Bốn lực: nâng dài 240, trọng lượng 200, đẩy 124 (sang phải), cản 126 mảnh (sang trái). Đủ chi tiết như mô tả, không vật xuyên nhau. Lỗi phát hiện ở bản nháp và đã sửa trước khi chấm: mũi tên lực nâng lơ lửng 10% trên cánh (đã đổi ô ở storyboard, duyệt lại design 12:25); cánh vàng bị đục do trong suốt trên nền xanh (đã đổi thành vàng đặc); máy bay ở sơ đồ bốn lực vượt 4 màu (đổi máy bay một màu). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Storyboard có 15 lượt vào không ghi ease (fade: S01-01-b e3, S02-01-a e1, S03-01-a e3/e4/e5, S04-01-a e1/e4/e5…). motion_defaults phủ hết: fade ease_out/ease_in, vòng bob/pulse/shimmer sine_in_out. Các lượt grow/slide/drop/pop/scale_in đều ghi ease trong storyboard (back_out, ease_out, ease_in). Chuyển động lớp: mũi tên gió tới của mặt cắt cánh đẩy qua lại 12 đơn vị, chu kỳ 1 s (thêm sau khi render báo đứng hình 8,4–12,4 s ở S02-01); - chấm dòng khí chu kỳ 1,2 s; - hạt áp suất trên nhanh 0,55 s, dưới chậm 1,6 s (cùng khoảng cách hạt nên thấy ngay khí trên nhanh hơn); - khí phụt động cơ 0,5 s; - vạch đường băng 240 px/s; - mây trôi chậm 5–7 s. Chỉ along/dashflow chạy đều, vì bản chất là dòng chảy đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính: - máy bay lăn vào / bay lên; - dòng khí đang chảy; - mũi tên lực nâng mọc lên; - hạt áp suất nhanh/chậm; - cột 4X mọc; - vạch đường băng trôi; - ô tạ rơi; - khí phụt. Chuyển động có nghĩa: hạt trên cánh chạy nhanh hơn hạt dưới cánh là chính điều lời đang nói; vạch đường băng trôi cho thấy đang chạy đà; khí động cơ phụt ra sau trong khi mũi tên đẩy hướng tới trước. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (trời chuyển sắc bằng dải phẳng), nét tròn (linecap/linejoin round) trên mọi mũi tên, đường dòng, vạch. Bóng đổ #5E270E 25% cho máy bay đứng đất, mặt cắt cánh, máy bay nhìn trên, ô tạ, động cơ, nút. Máy bay dùng một hàm plane_side() chung cho 5 hình (ngang, ngóc mũi, cột 1X/4X, bốn lực); mũi tên dùng arrow_v()/arrow_h() chung. Mức chi tiết đồng đều với 2 video trước. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 19 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất A-KHI-VUI rộng 38% × 1080 = 410 px ≤ 512 px; A-KHI-NGAC-NHIEN 36% = 389 px; logo 50% = 540 px ≤ 1024 px (ANI-A07 đạt). |
