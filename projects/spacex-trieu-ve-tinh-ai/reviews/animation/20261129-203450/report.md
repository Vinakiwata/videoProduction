# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-29T20:34:50+07:00 · **Chốt:** 2026-11-29T20:34:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:1602cc06a69d` |
| `02_design/storyboard.yaml` | `5e71494f470bd1f0` |
| `05_timeline/timeline.yaml` | `c5ba6d233f51d337` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 35 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 31 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 2 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 11 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 82 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 10 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 35 asset ở 53 chỗ (21 khung). assets.yaml đủ 35 mục, hiệu tập hợp mã bằng rỗng: 31 SVG vẽ bằng _src/ve_hinh.py và canh.py, 4 PNG linh vật chép từ kênh (ngạc nhiên, thắc mắc, vui, logo). 13 asset có chuyển động theo lớp: A-VU-TRU (sao nhấp nháy, dải Ngân Hà trôi nhẹ), A-VE-TINH-DAY (chấm vệ tinh lấp lánh), A-TEN-LUA (lửa phụt), A-VE-TINH (đèn lõi chip), A-QUY-DAO (vệ tinh chạy vòng), A-NHA-KHO-MAY-CHU (đèn máy chủ + quạt quay), A-COT-DIEN (tia sét), A-GIOT-NUOC (giọt rơi), A-NGAY-DEM (vệ tinh dập dềnh trên ranh giới), A-LASER-NOI (tia laser chạy), A-TOA-NHIET (quạt quay + sóng nhiệt), A-VA-CHAM (vòng cảnh báo + vệ tinh quay), A-KE-HOACH (đồng hồ cát). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (35 hình, hai nền nâu và xanh) và ghép thử cả 21 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png).<br>- Ảnh bìa: '1 TRIỆU' vàng to + 'VỆ TINH AI?!' trắng ở trên, Trái Đất nhìn từ quỹ đạo, các dòng chấm vệ tinh vàng uốn theo chân trời, vệ tinh lớn nghiêng, Mặt Trời loé mép trái, Khỉ ngạc nhiên và logo góc dưới — không còn chữ TIN NÓNG.<br>- Giấy phép + con dấu tích khít góc phải dưới tờ giấy; tên lửa bay sát mép Trái Đất, vành vệ tinh dày ôm đúng quả cầu.<br>- Vệ tinh Starmind: khối máy chủ giữa, hai cánh pin; wifi gạch cam và chip AI xếp dưới.<br>- 17.000 so với 1 triệu: 1 khối nhỏ cạnh lưới 60 khối, nhãn đúng chỗ; Khỉ ngạc nhiên góc dưới phải không che lưới.<br>- Quỹ đạo: dải vệ tinh nằm trên khí quyển, thước độ cao bên trái.<br>- Nhà kho máy chủ 3 dãy tủ; cột điện + giọt nước dưới nhà kho.<br>- Ngày đêm: Trái Đất nửa sáng nửa tối, Mặt Trời bên trái, vệ tinh trên ranh giới. Laser nối ba vệ tinh dưới vệ tinh lớn.<br>- Nhiệt kế + dấu hỏi, Khỉ thắc mắc góc phải. Hai ô so sánh toả nhiệt (quạt/nước so với tấm bức xạ). Tấm tản nhiệt lưới trắng ngay trên 2×2 sân bóng rổ cam, khít bề rộng.<br>- Va chạm: quỹ đạo elip đan nhau, vòng cảnh báo cam. Ba biển phản đối + kế hoạch có đồng hồ cát. Dòng thời gian 5 mốc thẳng hàng. Ba thẻ câu hỏi (tên lửa, chip, tản nhiệt).<br>- Kết: Trái Đất + vành vệ tinh, bong bóng bình luận, Khỉ vui; màn cuối logo, 'Cảm ơn bạn đã xem!', nút THEO DÕI, nhãn AI sát mép dưới.<br>Mọi chữ, Khỉ và nút nằm trong khung vùng an toàn. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 28 lượt vào không ghi ease (chủ yếu fade của nhãn); motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/slide ease_out; vòng bob/pulse/shimmer sine_in_out, rotate/flow tuyến tính liền mạch (đúng bản chất quay đều). Các lượt pop/scale_in/slide/draw chính đều ghi ease trong storyboard. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: con dấu đóng xuống giấy phép (được phép); tên lửa bay lên, vành vệ tinh bung quanh Trái Đất (một triệu); wifi bị gạch, chip hiện ra (không phải internet mà là AI); chấm thưa rồi lưới 60 khối hiện dần (quy mô); vệ tinh chạy vòng trên quỹ đạo; quạt máy chủ quay, tia sét và giọt nước (ngốn điện, nước); vệ tinh dập dềnh trên ranh giới ngày đêm (luôn có nắng); tia laser chạy giữa vệ tinh (nói chuyện bằng la de); quạt và sóng nhiệt so với tấm bức xạ (không khí mang nhiệt đi / chỉ bức xạ); sân bóng rổ hiện dưới tấm tản nhiệt (quy mô); vệ tinh quay trên quỹ đạo đan nhau + vòng cảnh báo (va chạm); đồng hồ cát chảy (chưa duyệt); mốc thời gian lần lượt hiện; Khỉ phản ứng 3 lần ở điểm nhấn. Trời sao nhấp nháy giữ các khung giữ lâu luôn sống. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (Trái Đất và trời chuyển sắc bằng dải phẳng/opacity), nét tròn ở quỹ đạo, laser, dòng thời gian, dấu tích. Bóng đổ nhẹ cho giấy phép, thẻ câu hỏi, biển phản đối, nút. Hình lặp lại dùng chung hàm: một file A-TRAI-DAT dùng lại ở S01-01-b, S02-01, S06-01; wing() cho cánh pin mọi vệ tinh; minisat() cho vệ tinh nhỏ trên laser, quỹ đạo, va chạm; chip() cho lõi chip; ring_dots()/ring_glow() cho vành thưa và dày; cube() cho khối nhỏ và lưới 60; tile() cho ba thẻ câu hỏi; sign() cho ba biển phản đối; court() cho bốn sân; stars()/swarm()/big_sat() dùng chung giữa nền vũ trụ và ảnh bìa. Chữ trong ảnh bìa đúng font Be Vietnam Pro 800 (ANI-A02 kiểm). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 31 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất (ảnh bìa A-KHI-NGAC-NHIEN) rộng 28% × 1080 = 302 px ≤ 512 px; logo màn kết ≤ 1024 px (ANI-A07 đạt). |
