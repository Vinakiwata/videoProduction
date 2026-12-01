# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ban-trung-sao-hoa
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-01T15:11:25+07:00 · **Chốt:** 2026-12-01T15:11:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:d5ebd5521ded` |
| `02_design/storyboard.yaml` | `ba2f0389008c653d` |
| `05_timeline/timeline.yaml` | `dcc0a103bdd939e0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 32 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 27 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 8 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 79 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 22 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 32 asset ở 54 chỗ (26 khung). assets.yaml đủ 32 mục (animation sync): 27 SVG vẽ bằng _src/ve_hinh.py và canh.py (8 cảnh: ảnh bìa, hệ Mặt Trời quay, sơ đồ quỹ đạo cố định, bệ phóng, xe khách, sân bóng, ăng ten, bề mặt Sao Hỏa; 19 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh. 20 asset có chuyển động theo lớp: Trái Đất và Sao Hỏa xoay quanh tâm Mặt Trời (Trái Đất nhanh hơn), sao và quầng nắng nhấp nháy, khói bệ phóng và mây dập dềnh, cây ngoài cửa xe trôi ngang lặp, bóng nảy, bóng chuyền chạy dọc đường cong, sóng ăng ten, bụi Sao Hỏa, Sao Hỏa lướt qua Trái Đất, chấm tàu chạy dọc elip, Sao Hỏa chạy tới chỗ hẹn, chớp lửa nắn đường, Sao Hỏa đuổi kịp, tín hiệu gợn sóng. Ảnh bìa tĩnh (đúng luật khung 0). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (32 hình, hai nền) và ghép thử cả 26 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png). Lớp phủ dùng chung toạ độ sơ đồ quỹ đạo 540×960 của canh.py nên nửa elip bắt đầu đúng ở Trái Đất (130, 470), chạm quỹ đạo Sao Hỏa ở chỗ hẹn (485, 470), Mặt Trời ở tiêu điểm; dấu X đè đúng Sao Hỏa lúc phóng (đi trước 44°); tia góc qua tâm Mặt Trời; mũi tên lực hút chỉ vào Mặt Trời; vùng hạ cánh nằm trong lòng hố; tàu tự hành đặt bên trái để Khỉ không che; Sao Hỏa ở khung 9 phút lướt ngang trước mặt Trái Đất. Bốn bạn nhỏ dùng chung figure() đẹp (mắt đốm sáng, má hồng, tóc có kiểu, viền da). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của nhãn) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/wipe ease_out; vòng bob/pulse sine_in_out; không chuyển động tuyến tính cứng ngoài xoay hành tinh, trôi ngang và chấm chạy dọc đường — vốn là chuyển động đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: hai hành tinh quay, Trái Đất nhanh hơn (cùng chạy); Sao Hỏa lướt qua Trái Đất (nhanh khủng khiếp); cây ngoài cửa xe lùi nhanh mà bóng vẫn nảy qua lại (cùng chuyển động thì dễ); chấm tàu chạy dọc nửa elip (thả trôi); đoạn cam +3 nhấp nháy, tàu nhích (chỉ thêm chút); Sao Hỏa chạy từ chỗ cũ tới chỗ hẹn (ngắm trước); bóng bay vào khoảng trống trước bạn đang chạy; mũi tên lực hút nhấp nháy; góc 45° vẽ dần; sóng ăng ten đi lên; tín hiệu gợn sóng về Trái Đất; đường lệch được nắn ở ba chớp lửa; dấu X trên đường thẳng nhấp nháy, chấm tàu to hơn, tàu trên thanh tốc độ nhích mạnh, sóng ăng ten to và dày hơn — thêm sau khi QC đo ba đoạn ít chuyển động 4,0–5,3 s; chấm đích vùng hạ cánh nhấp nháy; Sao Hỏa nhích tới tàu có chấm vàng dẫn đường (đuổi kịp). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (quầng sáng là các vòng tròn đục dần), nét tròn ở đường bay, mũi tên, tia. Hình lặp lại dùng chung hàm: sun_disc()/glow(), earth_disc(), mars_disc()/mars_o(), orbits(), pol() và elip_pt() cho mọi toạ độ quỹ đạo, craft(), rocket(), figure()/head()/face() cho bạn nhỏ, cloud(), stars(), badge() cho huy hiệu 1–2–3, bubble(). Icon/sơ đồ ≤ 4 màu nhận diện (ANI-A03 đạt); cảnh 7–16 màu trong scene_colors. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 27 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
