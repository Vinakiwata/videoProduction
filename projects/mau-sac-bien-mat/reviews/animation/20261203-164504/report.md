# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-03T16:45:04+07:00 · **Chốt:** 2026-12-03T16:45:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:4587db41d736` |
| `02_design/storyboard.yaml` | `234ab610faabe964` |
| `05_timeline/timeline.yaml` | `d2b3cfb479b810f3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 23 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 18 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 6 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 40 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 5 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 23 asset ở 48 chỗ (29 khung). assets.yaml đủ 23 mục (animation sync): 18 SVG vẽ bằng _src/ve_hinh.py và canh.py (6 cảnh: ảnh bìa, hình thử, bản xám, cầm điện thoại, cánh tay có mẩu giấy, bãi biển; 12 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh. 14 asset có chuyển động lớp khai trong motion; hình thử và bản xám cố ý không có chuyển động (điều kiện của phép thử, storyboard không đặt loop). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (23 hình, hai nền) và ghép thử cả 29 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep_big.png, cắt từng hàng). Kim đếm giây và mũi tên dùng chung chấm nhìn canh.FIX = (243, 420) nên quay và chỉ đúng chấm; bản xám phủ khít hình thử; ảnh bìa chia đôi đúng tại chấm. Lần ghép đầu thấy bộ lọc nhoè SVG bị Chrome vẽ thành ô vuông lộ rõ → đã đổi hình thử, bản xám, ảnh bìa và mảng cam A-TAN-NEN sang dải chuyển màu (không còn feGaussianBlur nào), ghép lại sạch. Cũng sửa: tế bào trong A-TIN-HIEU bị cắt mép dưới (dời lên), đường đi điểm nhìn A-MAT-RUNG quá nhỏ (phóng 3 lần), bạn nhỏ bãi biển đè Khỉ (dời trái, thu nhỏ). Sau khi giao, chủ dự án báo cánh tay ở A-CANH-TAY phi thực tế (cẳng tay thẳng đều, bàn tay tròn có bốn ngón giống nhau): đã vẽ lại cẳng tay thon dần về cổ tay, mu bàn tay, ngón cái chếch lên, bốn ngón dài ngắn khác nhau có móng và nếp đốt, viền liền một khối, mép dưới đậm theo đường viền và bóng đổ theo hình tay; xem lại ở cỡ lớn (rsvg-convert). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của chữ, pop của Khỉ) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in/wipe ease_out; bản xám phủ dần ghi ease_in_out; lượt ra của mũi tên ghi ease_in; vòng bob/pulse sine_in_out; kim đếm giây rotate tuyến tính liền mạch (đúng bản chất kim đồng hồ). |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: kim đếm giây trắng viền xanh đậm có quạt mờ quét quanh chấm, 2,5 giây một vòng (đếm giờ, không che chấm, không chạm vào hình thử; đủ lớn và đủ tương phản — bán kính 92 trên 540 — để ffmpeg không coi khung phép thử là đứng hình, đã đo bằng render thử); mũi tên nhấp nhô chỉ chấm; tay đưa điện thoại lại gần mặt (cầm gần hơn); tròng mắt trong sách đảo; tia chớp nháy và chấm trắng chạy dọc sợi trục (tế bào báo khi có thay đổi); vòng cảm giác quanh mẩu giấy mờ dần và mẩu giấy nhấp nhẹ (thích nghi); chấm vàng thưa thớt lên não, não mờ đi (thôi báo); tròng mắt rung + chấm chạy theo đường ngoằn ngoèo (mắt rung nhẹ); cạnh trượt qua lại, tế bào bừng sáng (đánh thức); ô dưới cạnh mờ trượt cùng mức nhưng tế bào chỉ loé yếu (twinkle hi 0,18); mảng cam mờ dần, mũi tên nhấp nháy (tan vào nền); mắt và máy chiếu rung cùng nhau, hình đáy mắt mờ dần; sóng gợn, bạn nhỏ vẫy tay. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở tia, dây, đường. Ngoại lệ có chủ đích: hình thử, bản xám và mảng cam A-TAN-NEN dùng dải chuyển màu vì đó là chính điều kiện của hiệu ứng (hình phải nhoè, không đường nét sắc); A-SAC-MO dùng một dải chuyển màu để so sánh cạnh sắc với cạnh mờ. Hình lặp lại dùng chung hàm: figure() cho mọi bạn nhỏ; beach() một bố cục cho hình thử, bản xám, ảnh bìa và bãi biển sắc nét; fix_dot() cho chấm nhìn; neuron() cho hai tế bào; eye() cho con mắt trong sách và mắt rung; edge_panel() cho cạnh sắc / mờ; star4() cho tia lấp lánh; flow() cho mọi đường chấm chạy. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 18 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ; dải chuyển màu không có bậc thấy được ở tờ ghép. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
