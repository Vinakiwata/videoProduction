# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T22:36:08+07:00 · **Chốt:** 2026-12-08T22:36:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:179a1befc56f` |
| `02_design/storyboard.yaml` | `e3c8e3881fd5c9a7` |
| `05_timeline/timeline.yaml` | `73bda0c56c430886` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 30 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 25 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 24 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 57 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | assets.yaml có đủ 30 asset của storyboard: 24 cảnh SVG vẽ bằng _src/ve_hinh.py, 5 PNG Khỉ chép từ kho kênh (ANI-A07), nút A-NUT-DANG-KY; mã file trùng mã storyboard; tờ assets_preview.png hiện đủ 30 ô. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Xem tờ xem trước và từng hình ở 480 px (rsvg-convert): đã sửa bàn tay thí nghiệm từ khối chữ nhật thành bàn tay có ngón cái tách, 4 ngón dài ngắn khác nhau và găng len có đường dệt; sơ đồ 3 lớp vẽ thành 3 áo lồng nhau có tay áo; mưa trong A-NHA-HN đã cắt gọn trong khung cửa (trước đó mưa rơi cả trong nhà). Mọi SVG bọc clipPath 960×540, không tràn. Cảnh A-NOM thêm lớp kính mờ nhấp nháy và vệt nước chảy trên tường (bob 24 px) vì render đo đứng hình 8,4 s ở 283,5 s. Vẽ lại theo góp ý chủ dự án: A-HN-MUA = Hồ Gươm, Tháp Rùa, liễu, xe máy áo mưa; A-XE-MAY = cầu Long Biên dầm thép hình thoi; A-CHAU-AU = tháp Eiffel + quán cà phê ô cam; A-AO-XU-LANH = nhà mái dốc nhiều màu phủ tuyết; A-NHA-AU = lò sưởi trắng dưới cửa sổ tuyết; A-NHA-HN = cửa xếp sắt, gạch hoa, dây điện. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động làm chậm và êm theo góp ý (giật, rối mắt): mọi vòng lặp ≥ 1,6–1,8 s, biên độ bob giảm một nửa, mưa rơi chậm 2 s/vòng, bỏ hết kiểu rise lặp nhảy chỗ (mũi tên gió, sóng nhiệt) thay bằng bob nhẹ tại chỗ. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Vẽ lại lần 2 theo ảnh lỗi chủ dự án gửi 08/12 21h: A-NAO = cùng nhiệt kế, bên trời xám mặt run, bên nắng mặt cười, bộ não có nếp nhăn ở giữa; A-24H = hai thanh một ngày 24 giờ (Hà Nội kín xanh lạnh, châu Âu cam ấm chỉ một khúc xanh ngoài trời) nằm dưới vùng chữ; A-QUAT = quạt có lồng, bàn tay 4 ngón + ngón cái, găng len có cổ tay đan và giọt nước; A-SOI-LEN/AM = mặt cắt lớp áo trên da, túi khí trắng giữ nhiệt (mũi tên quay lại) vs giọt nước xanh để nhiệt thoát ra; A-THANH = cân thăng bằng khí khô và khí ẩm; A-BANG = biểu tượng thủ phạm rõ (giọt nước đeo kính râm, áo len ướt, gió, nhà có bông tuyết, người + mặt trời); A-HN-MUA = xe tay ga thấy rõ bánh, người mặc áo mưa, mũ bảo hiểm, khẩu trang. Thêm: A-BAN-DO có Việt Nam hình chữ S, khối khí lạnh phía bắc theo mũi tên qua biển vào Hà Nội; A-LOP-KHI = cánh tay có quầng khí ấm bị gió thổi đi. Lần 3 (góp ý 22h30): bỏ hẳn bản đồ (tránh tranh cãi chủ quyền), thay bằng cảnh núi tuyết phương bắc → gió qua biển cuốn hơi nước → Hà Nội mưa phùn; luồng gió vẽ bằng đường cong xoắn + lá bay thay mũi tên; người có cổ, hai tay có bàn tay, quần, giày; xe tay ga có lốp đen chạm đất; sợi vải thể hiện bằng người mặc áo len + kính lúp soi vào áo (khô: túi khí trắng giữ nhiệt; ẩm: nước xanh, nhiệt thoát, người run). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn (stroke-linecap/linejoin round), bóng đổ #0A2A66 25%; cảnh dùng màu scene_colors (ANI-A03 sạch); nút vàng #FFC907 chữ nâu #5E270E font Be Vietnam Pro; Khỉ là PNG gốc. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 24 cảnh + nút là SVG vector (viewBox 960×540 phóng 2× ra 1920×1080 không vỡ); PNG Khỉ 512 px hiển thị ở 14% bề rộng = 269 px, nhỏ hơn gốc; PNG nền trong suốt để chồng lên cảnh. |
