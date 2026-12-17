# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-17T10:41:11+07:00 · **Chốt:** 2026-12-17T10:41:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:22318c1cc0d2` |
| `02_design/storyboard.yaml` | `8084e9afc2c71589` |
| `05_timeline/timeline.yaml` | `1b5555e4848fd52a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 26 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 22 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 21 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 61 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | assets_preview.png có đủ 26 hình đúng mã storyboard: 21 cảnh A-PHUT…A-CA-NGUA, nút THEO DÕI, 3 biểu cảm Khỉ và logo; animation lint SẠCH. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Xem từng ô ở hai nền: không vỡ nét. Bạch tuộc đủ hai mắt khi nhìn chính diện (lơ lửng, bò), khi bơi nhìn nghiêng thì mắt xa mờ sau đầu (sửa theo góp ý chủ dự án). Tia nước luôn phụt phía sau tay, kính lúp đặt trên thân, vòi nước tắt khi bị đạp. Các lỗi đè chữ đã sửa ở bước thiết kế. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động lớp bob/pulse/twinkle là dao động sin chu kỳ 0,45–2 s, không tuyến tính; lượt vào/ra theo motion_defaults ease_out/back_out; camera zoom_in ở khung 0, zoom_through vào kính lúp ở S02-01, S04-01, S05-02. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi cảnh 2–4 lớp động có phân cấp: bong bóng nhấp nháy làm nền; vật chính (bạch tuộc lao, tia nước, máy đo, mức ô xi, mực) chuyển động mang nghĩa. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Đồng bộ với tập bọ Namib và dứa: phẳng có khối, gradient giữa các màu cảnh đã duyệt, nét tròn; Khỉ là PNG gốc của kênh. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | SVG vector viewBox 540×960 cho cảnh; nút có viewBox riêng (svg cục bộ của ve_hinh.py); Khỉ PNG 512 px đặt ≤ 44% chiều cao. |
