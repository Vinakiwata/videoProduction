# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** chim-bay-khong-nghi
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-15T09:08:03+07:00 · **Chốt:** 2026-12-15T09:08:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:188fab96da69` |
| `02_design/storyboard.yaml` | `693f3030694461dd` |
| `05_timeline/timeline.yaml` | `644f833d6c9b7e5f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 15 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 10 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 47 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 19 asset (17 khung). assets.yaml đủ 19 mục (animation sync): 15 SVG vẽ bằng _src/canh.py, chim.py và ve_hinh.py (10 cảnh, 4 sơ đồ, nút THEO DÕI) + 4 PNG linh vật chép nguyên từ bộ nhận diện. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png và ghép thử 17 khung bằng hình thật theo box storyboard (/tmp/cb/c1–c2.png). Chim theo bản chủ dự án duyệt 15/12. Sửa khi tự soát: nội tạng quá nhỏ (phóng gấp đôi), mũi tên chữ X (đổi mũi tên chỉ vào), vạch mỡ đặt giữa thân, bỏ chữ '?' vẽ trong SVG lạc đà, biểu cảm Khỉ 'vui' đổi sang 'vui-mung' có trong bộ nhận diện. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lượt vào không ghi ease được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Chuyển động chính mềm: chim vỗ cánh bằng hai lớp cánh đổi pha 0,5 s + nhấp nhô 12–30 px; đường bay và tuyến trên bản đồ chạy; mây trôi; sóng, gợn nước nhấp nháy; giun ngoe nguẩy; đàn chim bay ngang; kính lúp lướt; ngực đập 0,7 s; mỡ, nội tạng, đĩa cân nhấp nhô; mặt trời nhấp nháy. Cảnh biển trống: chim bay lượn 50 px dọc, 60 px ngang, sóng trôi 18–30 px (sửa sau khi QC đo 4,2 s ít đổi ở 10,1 s). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn; không bộ lọc nhoè. Hình lặp dùng chung hàm: godwit_stand()/godwit_fly() cho mọi con chim (kể cả bóng xám và đàn chim), sky_sea()/clouds()/waves() cho mọi cảnh trời biển, bun() cho bãi bùn. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 15 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung. |
