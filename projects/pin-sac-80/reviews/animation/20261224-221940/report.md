# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** pin-sac-80
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-24T22:19:40+07:00 · **Chốt:** 2026-12-24T22:19:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:98f1a4573197` |
| `02_design/storyboard.yaml` | `b82544c82bce9ecf` |
| `05_timeline/timeline.yaml` | `219a57f4c5d580f5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 22 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 18 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 3 màu/hình (≤ 4); 14 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 34 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 22 asset = assets.yaml 22 mục: 14 cảnh SVG (canh.py), 3 vạch pin (80%, đoạn 80–100%, 100%), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết đổi sang Khỉ Hỏi Vì Sao 24/12/2026). Ghép đủ 18 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ hình và tờ ghép 18 khung. Đã sửa trước khi duyệt: vạch pin khung đầu nhỏ trên điện thoại (34% bề ngang) nên phóng lên 46% và nới điện thoại 300 px, chữ '80%' trong vạch cao khoảng 75 px ở khung 1080; Khỉ chuyển sang góc trái dưới để không che điện thoại. Mọi cảnh tràn bốn mép: kệ chai lọ/sách ở hai mép, bàn gỗ hoặc đường phố ở dải dưới, không có mảng một màu quanh nội dung. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: tia chớp nhấp nháy 0,8 s, màn hình sáng thở 1,4 s; thỏ nảy 18 px mỗi 0,45 s, ốc bò 6 px trong 2,4 s; hạt lithium chạy dọc đường cong từ cực dương sang than chì 0,9 s; xe buýt rung 4 px 0,5 s; chấm trắng chạy dọc đường % ở chặng 1, dọc đường dòng điện ở chặng 2; quầng nóng đập 0,9 s, mũi tên ép 12 px; sao nhấp nháy 1,6 s; mặt trời nhô 8 px; dãy pin 100% mờ dần 1,6 s; chồng ảnh rung 10 px. Không có chuyển động tuyến tính cứng ngoài along/twinkle. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-01 đoạn cam 80–100% hiện dần 2,6 s đúng 'cố tình sạc chậm'; S01-02 thỏ nảy cạnh phần 0–80%, ốc bò cạnh phần cuối; S02-01 hạt chạy vào các lớp than chì; S02-02 hạt ùa qua khe dưới kính lúp; S03-01 chấm chạy dọc đường % đi lên nhanh; S03-02 chấm chạy dọc đường dòng điện cong xuống và nước rót chậm; S03-03 dấu tích ở 100% sáng; S04-01 mũi tên ép và quầng nóng; S04-03 dãy pin luôn đầy mờ đi. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); vạch pin và nút dùng màu nhận diện (trắng, xanh lá, vàng, cam); hạt lithium dùng chung hàm hat(), bàn gỗ ban_go(), phòng thí nghiệm phong_lab(), điện thoại dien_thoai() ở mọi cảnh. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox theo tỉ lệ ô (cảnh 540×960; vạch pin 598×250 cho ô 46%×10,8% → 2,39; đoạn cuối 102×250 cho ô 7,85%×10,8%); linh vật PNG 512 px hiện ở 216 px. |
