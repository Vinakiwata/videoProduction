# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-29T15:57:41+07:00 · **Chốt:** 2026-12-29T15:57:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:ea5e73320e97` |
| `02_design/storyboard.yaml` | `9d98a76590d91144` |
| `05_timeline/timeline.yaml` | `5af10769f80ee6e5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 24 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 20 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 19 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 54 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 24 asset = assets.yaml 24 mục: 19 cảnh SVG (canh.py, mèo vẽ bằng hàm chung meo.py), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (màn kết dùng logo Khỉ Khám Phá cho bản Reels) (ANI-A07 đạt). Ghép đủ 20 khung bằng hình thật theo toạ độ storyboard (/tmp/meo_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 20 khung: hai mèo mướp cam và xám đối mặt trên bờ tường gạch dưới dây cờ (khung 0, chữ '0 tiếng meo'); mèo hoang xám ngồi bờ kè đêm trăng, đèn đường; mèo cam há miệng kêu cạnh chân người với ba bóng 'meo!'; mèo cam ngồi to, dấu hỏi vàng, Khỉ thắc mắc góc trái; ba mèo con trong ổ mây kêu 'mi!'; mèo mẹ xám nằm, mèo con kêu; hai mèo lớn chạm mũi, nét đứt mùi; mèo vào cửa nhà có người ngồi ghế; bóng mèo mẹ mờ sau chân người; mèo kêu → mũi tên tới bát ăn; hai khung so sánh mẹ/người; tiếng gừ có gai tiếng khóc đỏ; 4 người đeo tai nghe với đồng hồ đo lệch đỏ; kéo cắt gai, kim lùi về xanh; hai nhà hai kiểu meo; mặt người nheo mắt; mèo chớp lại với tim; đàn voi trên đất có vòng sóng; màn kết logo, nút. Vật chính trong vùng an toàn; mép trên có dây cờ/kệ sách/tủ, mép dưới có gạch/sàn/thảm/thước, không mép phẳng đối diện (lần render đầu đo 4/74 khung phẳng ở phòng ngủ tiếng gừ: đã thêm rèm sát mép trên và chăn kẻ ô sát mép dưới). Ma mèo mẹ dùng nhóm opacity 0,3, không trùng thuộc tính. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động chu kỳ khác nhau, mang nghĩa: đuôi hai mèo vẫy 1,1/1,4 s và đầu nghiêng 1,8/2,1 s ở khung 0 (khung 0 chuyển động ngay); đuôi mèo hoang 1,6 s, đèn đường nhấp nháy 1,2 s; ba bóng 'meo!' hiện so le 0,9/1,1/1,3 s; dấu hỏi nảy 1,2 s, đầu mèo nghiêng 1,6 s; 'mi!' so le 0,7/0,9/1,1 s; nét mùi trôi (dashflow) khi chạm mũi, đuôi 1,2/1,5 s; cửa khép mở 2,0 s; bóng mèo mẹ mờ đậm 1,6 s; vòng đường tới bát (dashflow); tiếng gừ trôi, gai khóc nhấp nháy; kim đồng hồ dao động; mắt chớp chậm; tim bay lên; vòng sóng dưới chân voi lan ra, tai voi lớn quạt ±14° 1,3 s, hai voi nhỏ đung đưa 1,7/2,1 s (lần render đầu khung voi đứng 4,1 s, QC sau đó đo 4,5 s). |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn lời: đuôi vẫy im lặng ('gần như không bao giờ kêu meo'); bóng meo hiện ('kêu meo với bạn cả ngày'); dấu hỏi nảy ('học kêu meo từ đâu?'); 'mi!' ('kêu suốt ngày'); nét mùi ('bằng mùi… cú chạm mũi'); cửa mở ('sống với người'); bóng mèo mẹ hiện ('bạn giống như mèo mẹ'); đường tới bát ('kêu là được đáp'); gai khóc trong sóng gừ ('giấu một tiếng khóc'); kim lệch đỏ ('gấp gáp'); kéo cắt, kim về xanh ('bớt gấp hẳn'); mắt chớp ('chớp thật chậm'); vòng sóng mặt đất ('truyền qua mặt đất'). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh dùng brand + scene_palette, ≤ 16 màu (ANI-A03 đạt; ve_hinh.py tự gộp màu ít dùng nhất vào màu gần nhất khi một cảnh vượt 16, áp cho 5 cảnh 17–18 màu); hồng = đỏ có fill-opacity; nút dùng màu nhận diện; dùng chung hàm meo(), meo_nam(), head(), voi(), mep_tren()/mep_duoi(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185; linh vật PNG 512 px hiện ≤ 216 px; chữ 'meo!', 'mi!', '?' trong cảnh dùng font Be Vietnam Pro. |
