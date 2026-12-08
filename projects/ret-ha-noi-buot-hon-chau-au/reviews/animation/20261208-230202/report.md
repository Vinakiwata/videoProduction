# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T23:02:02+07:00 · **Chốt:** 2026-12-08T23:02:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:179a1befc56f` |
| `02_design/storyboard.yaml` | `c4f7c1265cb21e88` |
| `05_timeline/timeline.yaml` | `73bda0c56c430886` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 30 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 25 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 24 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 57 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | assets_preview.png mới có đủ 30 ô: 24 cảnh SVG, 5 PNG Khỉ, nút ĐĂNG KÝ; mã khớp storyboard (S02-03 nay dùng A-HOP-HOI đã có). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Xem tờ xem trước: xe tay ga có lốp đen chạm đất (A-HN-MUA, A-XE-MAY, A-XE-CHE); người có cổ, hai tay có bàn tay, quần, giày (A-NHA-AU, A-NHA-HN, A-HE, A-LOP-KHI); không còn bản đồ (A-BAN-DO = núi tuyết → biển → Hà Nội); không hình tràn khung. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động chậm: vòng lặp ≥ 1,6 s, bob biên độ nhỏ, mưa rơi 2 s/vòng, không còn lớp lặp nhảy chỗ; ease back_out/ease_out ở enter. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi cảnh một ý nhìn là hiểu: người áo len + kính lúp (túi khí trắng giữ nhiệt / nước xanh nhiệt thoát, người run); hai người, gió xoắn cuốn quầng ấm; cân thăng bằng khí khô–khí ẩm; hai thanh 24 giờ có Tháp Rùa và Eiffel; mặt run/mặt cười cùng nhiệt kế; luồng gió vẽ bằng đường cong xoắn + lá bay thay mũi tên. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn, bóng #0A2A66; ANI-A03 sạch (chỉ màu scene_colors/brand); nút vàng chữ nâu; Khỉ PNG gốc. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | SVG vector 960×540 phóng 2× không vỡ; PNG Khỉ 512 px hiển thị ≤ 20% bề rộng; nền trong suốt. |
