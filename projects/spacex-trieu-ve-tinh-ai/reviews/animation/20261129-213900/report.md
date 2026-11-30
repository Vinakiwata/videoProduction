# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-29T21:39:00+07:00 · **Chốt:** 2026-11-29T21:39:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:57f366a691ab` |
| `02_design/storyboard.yaml` | `47491c15086441f2` |
| `05_timeline/timeline.yaml` | `d922a544206e17bb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 33 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 29 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 2 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 11 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 85 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 14 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard bản 2 dùng 33 asset ở 58 chỗ (25 khung). assets.yaml đủ 33 mục (animation sync bỏ 9 hình bản cũ, thêm 9 hình mới), hiệu tập hợp mã bằng rỗng: 29 SVG vẽ bằng _src/ve_hinh.py và canh.py (script chỉ ghi hình có trong storyboard, xoá SVG cũ), 4 PNG linh vật chép từ kênh (ngạc nhiên, thắc mắc, vui, logo). 17 asset có chuyển động theo lớp: A-VU-TRU (sao, Ngân Hà), A-VE-TINH-DAY (lấp lánh), A-TEN-LUA (lửa), A-VE-TINH (đèn lõi), A-NHA-KHO-MAY-CHU (đèn + quạt), A-O-KHOA (lắc), A-LUOI-100 (lấp lánh), A-NHA-MAY-DIEN (hơi bốc + tia sét), A-DONG-HO-DIEN (kim quay), A-DAY-NHA (cửa sổ sáng tắt), A-GIOT-NUOC (giọt rơi), A-NGAY-DEM (vệ tinh chạy dọc ranh giới), A-TOA-NHIET (quạt + sóng nhiệt), A-PHICH-NUOC (hơi bốc + mũi tên nhiệt), A-VA-CHAM (vệ tinh quay + cảnh báo), A-KE-HOACH (đồng hồ cát), A-CHAM-SANG (quầng đập). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (33 hình, hai nền nâu và xanh) và ghép thử cả 25 khung bằng hình thật trong dự án theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png).<br>- Ảnh bìa giữ nguyên bản đã duyệt (không chữ TIN NÓNG).<br>- Nhà kho máy chủ giữa trời sao, Khỉ ngạc nhiên góc phải dưới không che.<br>- Giấy phép + dấu khít góc; Trái Đất + vành dày + tên lửa bên phải.<br>- Ổ khoá vàng dấu hỏi xanh đậm đọc rõ trên nền sao.<br>- Khối Starlink trắng lớn; lưới 10 × 10 khối vàng đủ 100, lấp lánh rải đều; '× 100' dưới lưới.<br>- Nhà máy điện: tháp trắng, nhà xanh viền trắng nổi trên nền xanh đậm (đã sửa bản đầu bị chìm), một cụm trên, hai cụm dưới thẳng hàng.<br>- Đồng hồ điện kim vàng không bị tia sét che (tia sét dời ra góc); hai hàng 12 nhà mái cam, dây nối lên.<br>- Hai ô toả nhiệt xếp trên–dưới: quạt + dòng nước mang nhiệt ra, chip cam nóng với vòng nhiệt và mũi tên dội vào trong.<br>- Phích có quai, hơi bốc ở miệng, lớp chân không chấm mờ, mũi tên nhiệt dội ngược.<br>- Tản nhiệt + 4 sân khít bề rộng; quỹ đạo va chạm; ba biển phản đối (ô đúng tỉ lệ 800×300); kế hoạch + đồng hồ cát; dòng thời gian 3 vòng trùng 3 chấm sáng và 3 nhãn năm.<br>- Kết: Trái Đất + vành, 'SpaceX' / 'Amazon' hai bên, bình luận, Khỉ vui không chồng nhãn; màn kết logo, cảm ơn, THEO DÕI, nhãn AI.<br>Mọi chữ, Khỉ và nút nằm trong khung vùng an toàn. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 30 lượt vào không ghi ease (chủ yếu fade của nhãn); motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/slide ease_out, grow ease_out; vòng bob/pulse/shimmer sine_in_out, rotate/flow tuyến tính liền mạch (đúng bản chất quay đều). Các lượt pop/scale_in/slide/drop/grow chính đều ghi ease trong storyboard. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: nhà kho bay vút lên rồi trôi (máy tính lên vũ trụ); con dấu đóng (bật đèn xanh); tên lửa bay, vành vệ tinh bung (một triệu); ổ khoá lắc (bí mật để dành); khối Starlink bật rồi lưới 100 nở và lấp lánh (×100); hai cụm nhà máy điện bật lần lượt, hơi bốc (gấp đôi); kim đồng hồ điện quay tít (đói điện); hàng nhà trồi lên, cửa sổ sáng (100.000 hộ); vệ tinh chạy dọc ranh giới ngày đêm; vệ tinh nhỏ bay vào, lời chào bật; quạt quay và sóng nhiệt dội quanh chip (nhiệt bị kẹt); hơi phích bốc, mũi tên nhiệt nhấp nháy; sân bóng rổ mọc dưới tấm tản nhiệt; vệ tinh quay trên quỹ đạo đan nhau + cảnh báo; chấm sáng nảy ở từng mốc năm; đồng hồ cát; Khỉ phản ứng 3 lần. Không còn khung dài chỉ có chấm nhỏ (bài học từ bản 1). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient, nét tròn ở quỹ đạo, dòng thời gian, dây điện, mũi tên nhiệt. Bóng đổ nhẹ cho ổ khoá, nhà máy điện, phích, giấy phép, kế hoạch, nút. Hình lặp lại dùng chung hàm: cube() cho khối Starlink và lưới 100; tower() cho tháp làm mát; house() cho 12 ngôi nhà; chip() / hot_chip() cho chip; icon() cho đồng hồ điện; wing() cho cánh pin mọi vệ tinh; sign() cho ba biển phản đối; court() cho bốn sân; qmark() cho dấu hỏi ở ổ khoá và nhiệt kế; một file A-NHA-MAY-DIEN dùng ba lần, A-CHAM-SANG ba lần, A-NHA-KHO-MAY-CHU ở S01-01 và S03-01/02. Chữ trong ảnh bìa đúng font Be Vietnam Pro 800 (ANI-A02 kiểm). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 29 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất 28% × 1080 = 302 px ≤ 512 px; Khỉ vui ở kết 22% = 238 px; logo màn kết 50% = 540 px ≤ 1024 px (ANI-A07 đạt). |
