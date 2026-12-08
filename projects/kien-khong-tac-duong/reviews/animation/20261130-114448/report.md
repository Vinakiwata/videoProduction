# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-30T11:44:48+07:00 · **Chốt:** 2026-11-30T11:44:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:6c6d68c94d37` |
| `02_design/storyboard.yaml` | `01b3f3c4d0021ebc` |
| `05_timeline/timeline.yaml` | `7db26e2620a2fa7a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 38 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 34 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 3 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 86 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 13 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 38 asset ở 76 chỗ (25 khung). assets.yaml đủ 38 mục, hiệu tập hợp mã bằng rỗng: 34 SVG vẽ bằng _src/ve_hinh.py và canh.py, 4 PNG linh vật chép từ kênh (thắc mắc, ngạc nhiên, vui, logo). 21 asset có chuyển động theo lớp: phố kẹt (đèn phanh nhấp nháy), mặt đất (nắng loang, lá rung), dấu hỏi lắc, đường kiến (hai dòng trôi ngược chiều), thẻ bí mật (sao lấp lánh), ba đường đua (xe quay; đèn phanh cụm tắc; sóng mờ dần), đèn phanh (quầng), sóng tắc (trôi xuống), đồng hồ bấm giờ (kim quay), kính lúp (quét qua lại), đèn điều tiết (xe cao tốc trôi, đèn xanh nhấp nháy), cầu kiến (hai dòng), kiến nối đuôi, ba làn (lên/xuống), kiến chờ (dòng chậm, bong bóng), kiến lấp ổ gà và ba ổ gà (dòng chạy qua trên lưng), hai xe máy (thước nhấp nháy), bình luận (tim). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (38 hình, hai nền nâu và xanh) và ghép thử cả 25 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png).<br>- Ảnh bìa: trên là đường kiến chéo với hai dòng kiến rõ từng con (có con tha mồi), giữa là dải xanh đậm viền vàng chữ 'VÌ SAO' / 'KIẾN KHÔNG' / 'KẸT XE?!', dưới là phố kẹt với đèn phanh; Khỉ thắc mắc và logo không che chữ.<br>- Phố kẹt: hai dãy nhà, cây, lòng đường kín ô tô và xe máy nhìn từ sau, đèn phanh cam, xa cuối đường trống.<br>- Mặt đất: đất cát, lá xanh và lá khô, sỏi, rễ cây.<br>- Đường đua tròn 22 xe xanh/vàng; bản tắc dồn 12 xe một đoạn có đèn phanh; bản êm có xe xanh lá và vệt sóng cam.<br>- Cột 5 xe nhìn từ trên với đèn phanh đặt đúng đuôi xe, to dần; sóng cam chồng khít; bóng ma dễ thương; đồng hồ bấm giờ; kính lúp có dấu hỏi.<br>- Cầu kiến: tổ trên, mồi vàng dưới, dòng kiến hai chiều trên cầu, camera góc phải. Cột 40% cam (biểu tượng xe, dấu dừng) và 80% xanh (biểu tượng kiến, mũi tên lên).<br>- Kiến nối đuôi + mũi tên vượt bị gạch; ba làn có mũi tên hướng; kiến chờ với bong bóng ba chấm; lối vào cao tốc có hàng xe chờ và đèn điều tiết.<br>- Ổ gà màu đất nhạt, kiến nằm vừa khít; ba ổ gà to–vừa–nhỏ khớp ba cỡ kiến; biểu đồ 30%; hai xe máy với thước khoảng cách và biển cấm phanh gấp.<br>- Thẻ úp xanh, thẻ bí mật vàng, thẻ 1–4 có số và biểu tượng; bình luận; nút THEO DÕI.<br>Mọi chữ, Khỉ và nút nằm trong khung vùng an toàn. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 36 lượt vào không ghi ease (chủ yếu fade của nhãn và nền); motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/slide/drop/grow ease_out; vòng bob/pulse/shimmer sine_in_out, rotate/rise/fall tuyến tính liền mạch (đúng bản chất xe quay đều, dòng kiến chạy đều). Các lượt pop/scale_in/slide/drop/grow chính đều ghi ease trong storyboard. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: đèn phanh nhấp nháy trên phố kẹt (tắc); hai dòng kiến chạy đều không dừng (không tắc); bốn thẻ bật, thẻ 4 lấp lánh (bí mật); xe quay vòng rồi dồn cục (tắc dù đi đều); kim đồng hồ quay + đèn phanh bật to dần (chậm một nhịp → khuếch đại); sóng cam trôi ngược + bóng ma (tắc đường ma); kính lúp quét không thấy thủ phạm (không ai có lỗi); kiến chạy hai chiều trên cầu; cột 80% bật; hàng kiến nối đuôi (không vượt); ba làn lên/xuống (tự chia làn); kiến chờ bên lề + xe nhập làn từng chiếc dưới đèn (đông quá thì chờ); kiến rơi vào ổ gà và dòng kiến chạy qua trên lưng (lấp ổ gà); cột biểu đồ mọc; thước khoảng cách nhấp nháy; xe xanh chạy đều, sóng mờ dần. Khỉ phản ứng 3 lần ở điểm nhấn. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (dải sóng và quầng sáng bằng mảng phẳng có opacity), nét tròn ở chân kiến, mũi tên, thước. Bóng đổ nhẹ cho thẻ, dấu hỏi, bóng ma, đồng hồ bấm giờ, kính lúp. Hình lặp lại dùng chung hàm: ant() cho mọi con kiến (dòng kiến, cầu, ba làn, nối đuôi, chờ, lấp ổ gà, thẻ 1 và 4, ảnh bìa); lane()/vlane() cho mọi dòng kiến; card() cho 6 thẻ; car_top() cho xe đường đua, hàng xe cao tốc và hàng chờ; ring_cars() cho ba đường đua; street() và ground() dùng chung giữa cảnh và ảnh bìa; moto() cho hai xe máy. Chữ trong ảnh bìa, số thẻ, biển 30 và nút đúng font Be Vietnam Pro 800 (ANI-A02 kiểm). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 34 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất (ảnh bìa A-KHI-THAC-MAC, S06-01 A-KHI-VUI) rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). Ảnh bìa đã gộp màu cho ≤ 16 màu (ANI-A03). |
