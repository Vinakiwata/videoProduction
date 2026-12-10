# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-10T15:04:51+07:00 · **Chốt:** 2026-12-10T15:04:53+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:d456c44c1439` |
| `02_design/storyboard.yaml` | `e27b7937ffd829cd` |
| `05_timeline/timeline.yaml` | `dad46faa295de591` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 31 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 27 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 3 màu/hình (≤ 4); 20 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 80 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 31 asset (29 khung). assets.yaml đủ 31 mục (animation sync): 27 SVG vẽ bằng _src/canh.py và ve_hinh.py (20 cảnh, 5 sơ đồ, bong bóng bình luận, nút THEO DÕI) + 4 PNG linh vật chép nguyên từ bộ nhận diện; nguồn và giấy phép ghi đủ. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 29 khung bằng hình thật theo box storyboard (/tmp/gt/c1–c3.png, comp.png). Gấu túi và bàn tay vẽ theo bản chủ dự án duyệt (gau_tui_hinh_duyet_2, 10/12 13:17 'làm tiếp, chú ý hình ảnh chất lượng'); đã sửa sau khi tự soát: chuột túi vẽ lại, bàn tay nắm cành tách ngón rõ, tay tinh tinh vẽ lại có lông và ngón có đốt, mặt cắt ma sát gờ tròn, kính lúp bỏ bàn tay thô, Khỉ không che mặt gấu túi hay bạn nhỏ. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in 0,3 s) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: gấu túi đung đưa (bob 10–14 px), bàn tay và đệm ngón nhấp nhô, màn hình kính hiển vi nhấp nháy, quả địa cầu xoay (rotate 12 s), ếch đông cứng nhấp nhô (bob 10), tuyết nhấp nháy, ngón tay lướt trên vải (bob 30/40), tay tinh tinh ấn xuống thẻ, kính lúp di chuyển, sơ đồ nảy và nhấp nháy (mũi tên, điểm chạm). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không bộ lọc nhoè. Hình lặp lại dùng chung hàm: koala()/koala_head()/fur() cho mọi con gấu túi, fprint() cho mọi dấu vân (vân móc, vân xoáy như vân người), leaf()/gum_trunk() cho cây bạch đàn, stand_kid()/adult()/hand() cho người. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 27 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ; đường vân nét 1,3–3,2 px vẫn rõ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung nên không vỡ. |
