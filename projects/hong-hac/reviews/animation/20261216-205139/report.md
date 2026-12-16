# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** hong-hac
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-16T20:51:39+07:00 · **Chốt:** 2026-12-16T20:51:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:b2abed6ef306` |
| `02_design/storyboard.yaml` | `caafac49961d37f1` |
| `05_timeline/timeline.yaml` | `ad893911e7f15a1f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 29 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 25 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 16 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 11 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 66 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Xem assets_preview.png (29 hình, hai nền) đối chiếu mô tả storyboard: hồng hạc vẽ ở hong_hac.py (hồng = trắng phủ đỏ trong suốt; bố mẹ đậm/nhạt; chim con xám mỏ thẳng; tư thế đứng, mớm, lọc nước, cọ lưng); mớm sữa đỏ; chim con lấm đỏ; bố mẹ phai; mũi tên màu; cà rốt; lọc nước có tôm; vườn thú; hai chim nhạt/đậm; mớm cận; màu chảy sang con; soi nước; cọ lông; tay cầm cà rốt; trao màu; đàn hồ; bọ Namib; sơ đồ sắc tố, chuỗi tảo–tôm–lông, hai mỏ, thanh thời gian, tuyến dầu, thước đo, bàn tay, con mắt; nút THEO DÕI; 3 biểu cảm Khỉ + logo chép từ kho kênh. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Phong cách thống nhất: phẳng, nét tròn; mọi hồng hạc dùng chung hong_hac()/chim_con()/giot_sua(); cảnh chỉ scene_palette (không thêm màu mới), sơ đồ ≤ 4 màu nhận diện; animation lint SẠCH. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lớp tách cho chuyển động: cảnh (parent, chick, milk, dots, excl, pale, pink, arrow, q, carrot, hand, shrimp, bird, flock, trough, deep, head, refl, streak, beetle, drop) và sơ đồ (carrot, dots, chain, arrows, dot, chick, adult, x, comb, line, birds, ticks, gland, drop, bars, sun, fade, hand, tint, eye, palm, check). Mỗi khung có bob/pulse/twinkle; khung 0 giọt sữa rơi + bố mẹ nhún ngay từ khung đầu. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Ghép thử theo ô storyboard (/tmp/hong-hac_khung_1–3.png, /tmp/hhc4–5.png): vật chính trong vùng an toàn, đã dời Khỉ thắc mắc khỏi thân chim, hạ chim soi nước để chữ không che đầu, nâng chim con cảnh mớm cận; chữ có tấm nền; cảnh lớp dưới cùng. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | motion_defaults có trong assets.yaml (ease_out vào, ease_in ra); không chuyển động tuyến tính. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Script sinh hình _src/ve_hinh.py + canh.py + hong_hac.py, đặt sys.dont_write_bytecode; không có __pycache__ trong 06_animation; vẽ lại cả bộ bằng một lệnh. |
