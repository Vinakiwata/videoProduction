# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** tom-tit-cu-dam
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-10T09:45:28+07:00 · **Chốt:** 2026-12-10T09:45:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:8d05f73c72d8` |
| `02_design/storyboard.yaml` | `c192eab7776f269d` |
| `05_timeline/timeline.yaml` | `1bab85b0c484fdb6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 17 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 13 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 6 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 39 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 17 asset (12 khung). assets.yaml đủ 17 mục (animation sync): 13 SVG vẽ bằng _src/canh.py và ve_hinh.py (6 cảnh: bể đấm nứt kính, bàn tay cạnh tôm tít, rạn đá với ốc, vỏ ốc vỡ, bể vỡ trong phòng, bể còn nguyên; 5 sơ đồ: tốc độ, lò xo, bong bóng, bong bóng vỡ, sứa; bong bóng bình luận; nút THEO DÕI) + 4 PNG linh vật chép nguyên từ kho kênh (ANI-A07). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 12 khung bằng hình thật theo box storyboard (/tmp/tt/ghep.png). Sửa sau khi xem: tôm tít khung 0 thu nhỏ để thấy trọn đuôi; bàn tay có tay áo nối từ dưới lên (không lơ lửng), tôm tít dài bằng bàn tay, bỏ thước đo gây hiểu nhầm; tôm tít trên rạn đá thu nhỏ để không tràn mép; Khỉ dời khỏi càng tôm và vào vùng an toàn; màu nước, thân tôm, chân, san hô đổi về bảng màu cảnh; mặt sứa đổi thành cười. Theo góp ý của chủ dự án (10/12: 'con tôm rất xấu, không giống thực tế'), vẽ lại tôm tít nhìn từ trên xuống theo hình thật: vảy râu cam như mái chèo, mắt to trên cuống có dải giữa, giáp đầu có đốm, hai càng đấm gập kiểu bọ ngựa, chân hai bên, 6 đốt bụng viền vàng, đuôi quạt; thử ba phương án màu, chủ dự án chọn A (thân xanh lá, mắt xanh dương, càng cam đầu vàng, đuôi xanh lam viền cam). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in 0,3 s) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: tôm tít nhún như đang đấm, vết nứt nhấp nháy; bọt nổi; tay đấm vung theo vòng cung; lò xo nén bật sáng tối; bong bóng nhấp nháy; loé sáng và sóng; mảnh vỏ ốc lấp lánh; nước phụt nhấp nháy; bạn nhỏ vẫy; sứa trôi. Không dùng rise/fall. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không bộ lọc nhoè. Hình lặp lại dùng chung hàm: mantis() (bản vẽ lại nhìn từ trên, màu phương án A chủ dự án chọn) cho mọi con tôm tít, tank_inside() cho lòng bể, club() cho tay đấm ở sơ đồ, hand()/head()/stand_kid() cho bạn nhỏ. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 13 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung nên không vỡ. |
