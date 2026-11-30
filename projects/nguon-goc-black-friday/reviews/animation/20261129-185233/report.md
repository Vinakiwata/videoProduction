# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-29T18:52:33+07:00 · **Chốt:** 2026-11-29T18:52:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:61a213c40cb9` |
| `02_design/storyboard.yaml` | `0c136699315b5d3f` |
| `05_timeline/timeline.yaml` | `5afd5933e16cebd3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 41 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 37 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 2 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 85 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 8 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 41 asset ở 65 chỗ (25 khung). assets.yaml đủ 41 mục, hiệu tập hợp mã bằng rỗng: 37 SVG vẽ bằng _src/ve_hinh.py và canh.py, 4 PNG linh vật chép từ kênh (thắc mắc, ngạc nhiên, thích lắm, logo). 13 asset có chuyển động theo lớp: A-SAN-GIAO-DICH (lá cờ trên đỉnh mái bay phấp phới, huy hiệu vàng nhấp nháy — thêm sau khi RND-A04 bắt khung toà nhà đứng yên 4,1 s); 2 cảnh (phố mua sắm: mây bob ngang, dây cờ lay; phố 1960: mây bob, đèn đỏ twinkle); A-MAY-DEN (mưa nhấp nháy), A-MAY-SET (tia sét twinkle), A-THANH-NAM (mũi tên đẩy ngang), A-VANG-CHONG, A-NO (sao lấp lánh), A-BAN-DO-MY (vòng sóng Philadelphia), A-QUA-DIA-CAU (chấm), A-BONG-BAU-DUC (vệt gió), A-DONG-HO-CA (kim quay rotate), A-TIN-DON (chấm '...'). Mọi cảnh có vòng trong storyboard đều khai motion. motion_defaults đã khai. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (41 hình, hai nền nâu và xanh) và ghép thử cả 25 khung bằng hình thật theo box storyboard (/tmp/bf/ghep.png, /tmp/bf/ghep2.png).<br>- Lịch đen/lịch cũ: khoen trắng, trang đen viền trắng, góc quăn; lịch cũ mép xé, màu ngà.<br>- Sổ sách: mực đỏ và mực đen chồng khít đúng trang trái/phải (cùng viewBox 800×520); ngòi bút đặt cuối dòng mực đen.<br>- Thanh năm: 11 ô đỏ + ô cuối trống; A-NGAY-DEN đè đúng ô cuối, mũi tên vàng mọc từ ô đó.<br>- Đường giá vàng: đỉnh (480, 80) của A-GIA-LEN trùng điểm đầu A-GIA-SUP; nhãn 163/133 đặt cạnh đỉnh và đáy.<br>- Bản đồ Mỹ vẽ từ 53 toạ độ thật, chấm Philadelphia ở bờ đông đúng vị trí; chấm lan rải trong lãnh thổ (kiểm điểm-trong-đa-giác).<br>- Lịch tháng 11 (tuần từ Chủ nhật): vòng vàng ở thứ Năm hàng 4, ô thứ Sáu kế bên tô đen.<br>- Phố 1960: hàng xe nằm trên làn y 58–66 %, đám đông trên vỉa hè y 66–79 %, không xuyên nhau.<br>- Không logo, không chữ (trừ nút ĐĂNG KÝ), người không mặt.<br>Lỗi phát hiện khi kiểm và đã sửa trước khi chấm: A-PHO-MUA-SAM 17 màu (> 16) → bớt một dải trời; A-ICON-DONG 5 màu → bóng đổ dùng nâu có sẵn; các khung sơ đồ còn trống ở bản phác đầu đã phóng to (thanh năm, mây sét, lịch tháng, biểu tượng, điện thoại); thay đám đông tí hon ở khung tóm lại bằng biểu tượng tròn A-ICON-DONG. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 33 lượt vào không ghi ease (chủ yếu fade của nhãn); motion_defaults phủ hết: fade ease_out, pop back_out, draw ease_in_out, slide ease_out; vòng bob/pulse/shimmer sine_in_out. Các lượt pop/drop/scale_in/grow/slide/draw chính đều ghi ease trong storyboard (back_out cho lịch, nhãn %, biểu tượng; ease_in cho giá sụp — rơi có gia tốc). Chuyển động lớp: mây trôi ngang 6 px chu kỳ 6–7 s, mũi tên thanh năm đẩy ngang 10 px chu kỳ 1,2 s, dây cờ 1,8 s, đèn đỏ 1 s, tia sét 0,7 s, kim đồng hồ quay 0,8 s (cố ý nhanh: 'ca dài'), sao lấp lánh 0,8–0,9 s. Chỉ rotate chạy đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: túi đồ trồi lên và nhãn % đung đưa (mùa giảm giá); mây đen kéo tới trên phố (xui xẻo); mực đỏ rồi mực đen viết dần (lỗ/lãi); ô tháng cuối hoá đen, mũi tên vọt lên (sang lãi); dòng thời gian vẽ từ trên xuống (mốc cũ → mốc mới); tia sét nhấp nháy (tai hoạ); lịch cũ rơi xuống; chồng vàng mọc, giá đi lên rồi đường đỏ rơi thẳng; chấm Philadelphia nhấp nháy; đoàn xe chạy vào phố; bóng bay ngang, đám đông trồi lên; kim đồng hồ quay nhanh; X đóng lên băng rôn và tin đồn; nơ thắt lên sổ; chấm lan khắp bản đồ. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (trời chuyển sắc bằng dải phẳng), nét tròn ở mũi tên, trục, đường giá, mực viết. Bóng đổ nhẹ cho lịch, túi, sổ, bản đồ, mũ, biểu tượng, nút. Hình lặp lại dùng chung hàm: calendar() cho lịch đen và lịch cũ; pct() cho mọi dấu %; blob_cloud() cho mây đen và mây sét; icon() + mini_car() cho ba biểu tượng; scribble() cho mực đỏ và đen. Đen #1B1B1F và đỏ mực #D32F2F chỉ ở lịch, mực, thanh năm, giá sụp, X, mây — đúng giả định brief. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 37 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất A-KHI-THICH/A-KHI-NGAC-NHIEN/A-KHI-THAC-MAC rộng 28% × 1080 = 302 px ≤ 512 px; logo 50% = 540 px ≤ 1024 px (ANI-A07 đạt). |
