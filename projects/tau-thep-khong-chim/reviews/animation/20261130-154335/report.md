# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** tau-thep-khong-chim
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-30T15:43:35+07:00 · **Chốt:** 2026-11-30T15:43:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:2145800fb918` |
| `02_design/storyboard.yaml` | `bba8703bb131a5cc` |
| `05_timeline/timeline.yaml` | `5f056df38802dca7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 45 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 40 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 4 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 89 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 20 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard bản làm sâu dùng 45 asset ở 82 chỗ (30 khung). assets.yaml đủ 45 mục, hiệu tập hợp mã bằng rỗng (animation sync): 40 SVG vẽ bằng _src/ve_hinh.py và canh.py (12 hình mới: áp suất theo độ sâu, thước 16 m, mũi tên trên/dưới, tàu quan tài, sức nổi dự trữ, tàu một khoang, khay đá, khay nghiêng, thuyền mành, tàu nước tràn vách, công ước, góc bếp), 5 PNG linh vật chép từ kênh (thắc mắc, ngạc nhiên, thích lắm, vui, logo). 28 asset có chuyển động theo lớp: biển (mây, sóng, vệt nắng), mặt cắt dưới nước (bọt, tia sáng, gợn mặt nước), tàu/thuyền dập dềnh, lực đẩy và sức nổi dự trữ nhấp nháy, nước ngập/tràn nhấp nháy, mũi tên áp suất lắc ngang, dấu hỏi và ổ khoá lắc, con dấu công ước nhấp nháy. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (45 hình, hai nền nâu và xanh) và ghép thử cả 30 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png).<br>- Mặt cắt dọc tàu và tàu 16 khoang có đường nước nét đứt trùng mặt nước 34 % của cảnh; tàu một khoang ngập, tàu chỉ ngập khoang mũi hơi chúi, tàu 16 khoang chúi 4° rồi 12° với nước tràn qua đỉnh vách — đúng thứ tự lời.<br>- Thước 16 m nằm sát mạn trái từ mặt nước tới đáy; mũi tên trên boong nhỏ, dưới đáy to.<br>- Thuyền quan tài và thuyền mành có đường nước trùng mặt biển 56 %; hàng chất cao sát boong, sóng trùm.<br>- Góc bếp: chậu nằm đúng mặt bàn 54 %, thuyền giấy bạc nổi đúng mặt nước chậu, ba đồng xu nằm trong lòng thuyền, viên giấy bạc rơi chạm đáy chậu.<br>- Đã sửa tàu nhỏ trên cuộn công ước bị chìm vào nền xanh đậm (đổi thân trắng, vách xanh đậm). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 50 lượt vào không ghi ease (chủ yếu fade của nhãn và nền); motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/slide/drop/grow/wipe ease_out; vòng bob/pulse/shimmer sine_in_out; không chuyển động tuyến tính cứng. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: đinh rơi chìm; tàu trượt vào rồi dập dềnh; mũi tên áp suất hiện dần từ trên xuống, to dần (càng sâu ép càng mạnh); lực đẩy mọc dưới đáy; tàu hạ dần tới khi hai lực bằng nhau; khối thép bật ở mặt nước rồi rơi xuống đáy; khoang không khí lấp lánh; thuyền quan tài chồng chềnh với sóng trùm; nước dâng tới vạch; sức nổi dự trữ nhấp nháy; nước dâng khắp thân một khoang; vách ngăn hiện dần (wipe) + khay đá bật; chỉ khoang mũi ngập; tàu 16 khoang chuyển sang chúi; nước tràn qua đỉnh vách + khay nghiêng; con dấu công ước; giấy bạc chìm → thuyền nổi + đồng xu rơi. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (vệt nắng, tia sáng, sức nổi dự trữ bằng mảng phẳng có opacity), nét tròn ở mũi tên, thước, vách. Bóng đổ nhẹ cho cốc, tàu, cân, khối nước, chậu, công ước, bình luận. Hình lặp lại dùng chung hàm: section()/SEC cho mọi mặt cắt dọc (bí ẩn, khoang, dự trữ, một khoang, ngập), liner() cho mọi tàu 16 khoang (ngang, chúi, tràn), tray() cho hai khay đá, arrow_v()/arrow_h() cho mọi mũi tên, ship_side() cho tàu hàng ở ảnh bìa và trong bài. Icon/sơ đồ ≤ 4 màu nhận diện; cảnh ≤ 13 màu (≤ 16). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 40 SVG vector thuần (ANI-A02 đạt), mỗi SVG cắt theo viewBox. Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). Ảnh bìa 12 màu, góc bếp 9 màu, mặt cắt dưới nước 13 màu. |
