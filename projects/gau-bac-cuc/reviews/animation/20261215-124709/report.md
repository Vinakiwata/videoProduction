# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** gau-bac-cuc
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-15T12:47:09+07:00 · **Chốt:** 2026-12-15T12:47:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:33abe606e19c` |
| `02_design/storyboard.yaml` | `b215bf1801cb9f38` |
| `05_timeline/timeline.yaml` | `de7a0b805ae88260` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 18 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 14 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 8 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 11 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 38 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 18 asset (16 khung). assets.yaml đủ 18 mục (animation sync): 14 SVG vẽ bằng _src/canh.py, gau.py và ve_hinh.py (8 cảnh, 5 sơ đồ, nút THEO DÕI) + 4 PNG linh vật chép nguyên từ bộ nhận diện. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png và ghép thử 16 khung bằng hình thật theo box storyboard (/tmp/gb/c1–c2.png). Gấu theo bản duyệt 15/12. Sửa khi tự soát: đỉnh băng che đầu gấu, màu đen ngoài bảng cảnh, màu tảo trong sơ đồ. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lượt vào không ghi ease được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Chuyển động chính mềm: gấu nhấp nhô/bước 8–30 px; tuyết rơi lặp; sợi lông nảy; lông vén đập; dấu hỏi nhảy; cây rung; tia sáng chạy; mảnh đá văng; bọt nảy; chấm tảo nhấp nhô; wombat lắc. Sơ đồ tảo: sợi lông nảy 30 px, chấm tảo trôi 60 px và nhấp nháy; sơ đồ ống hút: sợi lông, mặt trời nảy 20 px (sửa sau khi QC đo 5,6 s ít đổi ở 41,2 s). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn; không bộ lọc nhoè. Hình lặp dùng chung hàm: bear() cho mọi gấu (kể cả gấu xanh), hair() cho mọi sợi lông, arctic()/snow() cho mọi cảnh băng. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 14 SVG vector thuần (ANI-A02 đạt). Cảnh 540×960 phóng lên 1080×1920 không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). |
