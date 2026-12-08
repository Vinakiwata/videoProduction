# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-03T19:34:23+07:00 · **Chốt:** 2026-12-03T19:34:25+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:c97fbc29072d` |
| `02_design/storyboard.yaml` | `abaaa2130ed21c81` |
| `05_timeline/timeline.yaml` | `2ea1961f8cc49893` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 30 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 25 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 12 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 50 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 22 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 30 asset ở 45 chỗ (33 khung). assets.yaml đủ 30 mục (animation sync): 25 SVG vẽ bằng _src/ve_hinh.py và canh.py (12 cảnh: ảnh bìa, 8 góc nhìn căn phòng, ngón tay, bạn nhỏ nhắm mắt, bạn nhỏ đeo kính; 13 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh. 23 asset có chuyển động lớp; ảnh bìa (tĩnh 1 s), nút THEO DÕI (pulse ở storyboard) và linh vật không cần. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (30 hình, hai nền) và ghép thử cả 33 khung bằng hình thật theo box storyboard (/tmp/sx_ghep_big.png; hàng cuối công cụ ghép chụp thiếu nên xem riêng A-POV-CHAN và A-NGON-TAY bằng rsvg-convert). Mọi cảnh có người, mũi, ngón tay đều xem ở cỡ lớn (bài học cánh tay): đã sửa khối mũi từ cột thẳng đứng thành hình nêm ở góc dưới phía trong, mép chạy chéo xuống vào giữa — đúng như khi nhìn bằng một mắt; vùng che mắt phải ban đầu tràn đè lên mắt trái (đổi tia qua sườn mũi); quạt tầm nhìn tràn mép (thu bán kính, dời lên). Vòng dấu hỏi và hai vòng góc dưới trùng đúng chỗ mũi trong góc nhìn; nhãn 'mắt trái'/'mắt phải' tính từ toạ độ mắt. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của chữ, pop của Khỉ và vòng khoanh) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in/wipe ease_out; ba ô 1-2-3 ghi back_out; vòng bob/pulse sine_in_out; chấm ánh sáng along tuyến tính liền mạch. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: căn phòng nhún nhẹ (người xem đang nhìn), khối mũi phập phồng mờ, cảnh trượt qua lại mà mũi đứng yên (mũi luôn y nguyên), mũi mờ hẳn rồi hiện lại (não lấp chỗ đó), quả bóng bay vòng có vòng sáng (điều bất ngờ), vết mờ đặc phập phồng; hai ngón tay nhoè lắc ngang; bạn nhỏ nhún, gọng kính mờ dần (bị gạt đi); vòng dấu hỏi và hai vòng góc dưới nhấp nháy; lát cam nhấp nháy (phần bị che); hai quạt tầm nhìn, hai vùng che nhấp nháy lệch nhịp; hai khung nhìn nhích lại và bóng mũi ghép mờ; vòng nhoè và vạch nhìn rõ nhấp nháy; quả bóng và dấu chấm than loé; dấu hỏi và sao ở ô 3; mạch máu mờ dần, chấm ánh sáng chạy; mạng mạch máu hiện rồi mờ dưới đèn khám nhấp nhô. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở tia, dây, đường. Ngoại lệ có chủ đích: khối mũi và ngón tay dùng dải chuyển màu vì đó là chính điều cần thấy (nhoè, gần hơn khoảng nhìn rõ) — không dùng bộ lọc nhoè (bài học video trước). Hình lặp lại dùng chung hàm: room() cho mọi góc nhìn, nose_blob() cho mọi khối mũi, pov() cho 8 biến thể, figure() cho bạn nhỏ (thêm nét mặt 'wink'), eye_top() và sector() cho sơ đồ mắt, frame() cho các khung nhìn ghép, vessel() đệ quy cho mạng mạch máu, star4() cho tia lấp lánh, flow() cho đường chấm chạy. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 25 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ; dải chuyển màu của mũi không thấy bậc ở tờ ghép. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
