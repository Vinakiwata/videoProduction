# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-27T00:56:49+07:00 · **Chốt:** 2026-12-27T00:56:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:2cfc028e4c6e` |
| `02_design/storyboard.yaml` | `9b8e80f627bc100a` |
| `05_timeline/timeline.yaml` | `52b77a63f6736ab5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 15 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 14 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 34 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 19 asset = assets.yaml 19 mục: 14 cảnh SVG (canh.py, 13 cảnh mới cho tập này + màn kết), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết bản Reels là logo Khỉ Khám Phá). Ghép đủ 15 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 15 khung và từng cảnh ở 360–540 px: bàn tay gõ điện thoại, hàng ô gợi ý ngay trên đầu ngón cái và ô giữa vàng (dời bàn phím lên sau lần vẽ đầu ngón cái che ô gợi ý); màn trò chuyện có câu hỏi xanh, câu trả lời trắng, con trỏ; bảng xanh có ba mũi tên khớp vị trí bốn thẻ chữ của storyboard; sách, trang giấy, cửa sổ web rơi trong cột giữa vào khối não máy có lõi sáng; đoàn tàu đầu máy đỏ, toa mảnh chữ nhiều màu, toa dấu hỏi; thẻ dài bị kéo cắt hai mảnh cạnh thẻ ngắn; bảng xếp hạng bảy dòng, ba dòng đầu sáng; hai điện thoại khác câu trả lời, xúc xắc; tích xanh và chữ gạch đỏ; điện thoại nhỏ, dấu bằng, màn hình lớn; sách mở, kính lúp, tích xanh; cốc cà phê và pin cạn. Khỉ vui dời lên vùng tường để không che kính lúp. Thêm kệ sách sát mép trên và đồ vật trên bàn sát mép dưới ở 8 cảnh tường trống sau khi đo 60% khung có hai mép phẳng (luật kín khung). Bàn tay dùng chung dien_thoai() vẽ theo số đo thật. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau và mang nghĩa: ô gợi ý sáng nhịp 0,8 s, con trỏ 0,7 s, ngón cái gập ±3° 1,1 s; các dòng câu trả lời trôi lên liên tục 0,6 s mỗi dòng như AI đang viết tiếp (thay cho hai dòng mờ dần sau khi QC đo đoạn tĩnh 4,2 s ở 3,3–7,5 s); mũi tên to nhất nhịp 0,9 s; đồ rơi vào khối não 1,8 s, lõi sáng 0,9 s; toa dấu hỏi nhích vào 0,9 s, khói 1,4 s; mảnh cắt tách ra 1,2 s, kéo nhún 0,6 s; đoàn tàu dài chạy ngang liên tục 0,5 s mỗi hai toa (sửa dy=0 bị hiểu thành trôi dọc mặc định); khung chọn nhịp 0,8 s, khối bật ra nhún 1,0 s; xúc xắc lăn 1,4 s/vòng; chữ sai nhấp nháy 0,7 s, tích xanh nhún 1,2 s; ô gợi ý, con trỏ, bốn dòng chữ màn hình lớn hiện dần lệch pha 0,8–1,6 s và dấu bằng nhún ngang 1,0 s ở cảnh so sánh (thêm sau khi render đo đứng hình 4,9 s); kính lúp di 1,6 s, tích 0,9 s; hơi cà phê bay lên 1,6 s, pin cạn nháy 0,9 s; lá màn kết. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: ô gợi ý sáng ('liền gợi ý: sinh nhật'); dòng chữ trôi lên liên tục ('viết cả bài văn'); mũi tên to nhất ('chữ dễ xảy ra nhất'); đồ rơi vào não máy ('học từ một kho chữ khổng lồ'); toa dấu hỏi nối vào ('đoán một mảnh chữ, nối vào'); mảnh tách ra ('một phần của chữ'); tàu chạy dài ('hàng trăm lần đoán'); khối được chọn bật ra ('chọn một mảnh điểm cao'); xúc xắc ('chút may rủi'); chữ sai nháy ('viết ra điều sai'); ô gợi ý và con trỏ cùng nhịp hai bên ('giống bàn phím'); kính lúp soi sách ('kiểm lại'). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; dùng chung hàm: phong_ngu(), lop(), ban_go(), ke_sach(), dien_thoai(), chips_kb(), dong_chu(), toa(), may_nao(), thumb(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185; linh vật PNG 512 px hiện ở 216 px; dấu hỏi trên toa dùng font Be Vietnam Pro cỡ 38 px (nửa khung). |
