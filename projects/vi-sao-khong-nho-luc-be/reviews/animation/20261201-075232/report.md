# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** vi-sao-khong-nho-luc-be
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-01T07:52:32+07:00 · **Chốt:** 2026-12-01T07:52:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:9d5c45177405` |
| `02_design/storyboard.yaml` | `c2e08912a6e88a4f` |
| `05_timeline/timeline.yaml` | `a011c2ca356c1fcf` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 31 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 26 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 6 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 65 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 11 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 31 asset ở 39 chỗ (25 khung). assets.yaml đủ 31 mục (animation sync): 26 SVG vẽ bằng _src/ve_hinh.py và canh.py (6 cảnh có người: ảnh bìa, phòng em bé, phòng chụp não, phòng khách, góc chơi, thư viện; 20 sơ đồ/icon/nút), 5 PNG linh vật chép từ kênh (thắc mắc, ngạc nhiên, thích lắm, vui, logo). 20 asset có chuyển động theo lớp: chân bé đạp và đồ chơi treo lắc, cá trên màn hình máy chụp bơi, tay bé kể chuyện vung, đèn đồ chơi nhấp nháy, sách trượt đổi chỗ, trang lịch bay, khung ký ức trắng nhấp nháy, hồi hải mã và tế bào mới sáng, điểm ký ức mờ, dây mới lắc, tia sáng, kính lúp lướt, bong bóng dập dềnh, trái tim bình luận. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (31 hình, hai nền nâu và xanh) và ghép thử cả 25 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png).<br>- Người trong 5 cảnh vẽ lại theo yêu cầu chủ dự án (1/12/2026): mắt to có đốm sáng, lông mày, má hồng, tai, tóc có kiểu (bé trai mái lởm chởm, bé gái hai búi, mẹ tóc dài rẽ ngôi, em bé lọn tóc tơ), tay áo có viền tách khỏi thân, viền da mảnh để bàn tay không chìm vào tường. Xem từng cảnh ở cỡ 540×960 và phóng to mặt/tay.<br>- Phòng em bé: em bé nằm ngửa, mặt quay ra, một tay với đồ chơi; dây vàng nối đúng bàn chân đang đạp lên thanh đồ chơi treo; lịch nằm góc trái trên, không che nôi.<br>- Phòng chụp não: em bé thức, mở mắt (đúng nghiên cứu Science 2025: bé xem ảnh khi chụp), đeo chụp tai cam, nằm trên giường trượt vào lỗ máy, màn hình có con cá.<br>- Phòng khách: tường đổi sang xanh lá nhạt để người nổi; mẹ ngồi sofa tay đặt lên đùi, bé gái vẫy bàn tay xoè thấy rõ. Ảnh bìa: bé lớn hơn (×1,28), gấu bông quay mặt ra ngồi sát lòng bé, không bị Khỉ che.<br>- Não có hồi hải mã: nhãn 'hồi hải mã' cạnh hình cá ngựa; ảnh lạ + dấu tích bên dưới.<br>- Chuột con bên trái, mạch thần kinh bên phải, không chồng nhau; kệ sách có đúng một cuốn gáy trắng, kính lúp lướt qua.<br>- Các sơ đồ đã phóng to hết bề rộng vùng an toàn. Đã sửa hai hình vượt 4 màu (chuột trong khung ánh sáng đổi tai/đuôi sang vàng; mắt em bé trong ký ức ghép đổi sang xanh dương). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 36 lượt vào không ghi ease (chủ yếu fade của nhãn và nền); motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/slide/drop/grow/wipe ease_out; vòng bob/pulse/shimmer sine_in_out; không chuyển động tuyến tính cứng. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: lịch bóc lật trang (nghìn ngày trôi); khung ký ức trắng nhấp nháy (không có ký ức); ngăn não khoá le lói sáng (ký ức còn đó); chân bé đạp làm đồ chơi lắc (học và nhớ); cá trên màn hình bơi (bé xem ảnh khi chụp não); hồi hải mã sáng + dấu tích (ghi nhớ); tay bé vung khi kể; cột mọc, bong bóng trên cột thấp vỡ (quên dần); bong bóng ký ức mờ dần theo tuổi; tế bào mới nhấp nháy quanh hồi hải mã; dây mới đan chéo làm điểm ký ức mờ; sách trượt đổi chỗ (xếp lại thư viện); đèn đồ chơi nhấp nháy, bong bóng từ bật; kính lúp lướt qua cuốn gáy trắng; tia sáng chiếu và ký ức sáng lại; bong bóng em bé trên đầu 4/10 người; mảnh ghép ký ức dập dềnh. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient, nét tròn ở mũi tên, dây, nhánh tế bào. Bóng đổ nhẹ cho lịch, não, ảnh, chuột, bình luận. Hình lặp lại dùng chung hàm: brain() cho mọi bộ não (khoá, hồi hải mã, lớn), seahorse() cho hồi hải mã, mouse() cho hai con chuột, calendar() cho hai tờ lịch, bubble() cho mọi bong bóng lời, person() cho đám đông, figure()/baby_lying()/head()/face() cho mọi người trong cảnh (cùng kiểu mặt, mắt, má, viền da). Icon/sơ đồ ≤ 4 màu nhận diện (ANI-A03 đạt); cảnh 11–16 màu (≤ 16; phòng khách đúng 16). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 26 SVG vector thuần (ANI-A02 đạt), mỗi SVG cắt theo viewBox. Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
