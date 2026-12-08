# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-08T08:09:29+07:00 · **Chốt:** 2026-12-08T08:09:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:cb0d980ecb7e` |
| `02_design/storyboard.yaml` | `974eda37b75f0c9f` |
| `05_timeline/timeline.yaml` | `288b5a7f084baf5b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 15 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 11 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 3 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 26 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 2 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 15 asset (17 khung). assets.yaml đủ 15 mục (animation sync): 11 SVG vẽ bằng _src/canh.py và ve_hinh.py (3 cảnh: phòng ngủ rộng, cảnh gần tai nghe, bịt tai; 8 icon/sơ đồ/nút), 4 PNG linh vật chép từ kênh. Mọi asset trừ linh vật và nút THEO DÕI (pulse ở storyboard) đều có chuyển động lớp. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (15 hình, hai nền) và ghép thử cả 17 khung bằng hình thật theo box storyboard (/tmp/sx_ghep.png). Sửa sau khi xem: bạn nhỏ to lên (tỉ lệ 2,0) cho rõ tai nghe; cảnh gần cắt ngang ngực và đổi sang hai tay giữ tai nghe (lần đầu thấy cả người đứng); dấu hỏi dời khỏi mặt bạn nhỏ; thẻ câu thử nghiệm to lên 80 px hai dòng. Hai dải sóng dùng cùng hạt ngẫu nhiên nên giống hệt nhau, đúng ý 'âm thanh y nguyên'. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, thẻ câu pop) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out; gợn sóng âm và chấm đầu phát along tuyến tính đúng loại cho phép. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: gợn sóng âm chạy từ điện thoại lên tai, bạn nhỏ nhún (đang nghe); nốt nhạc nhún 16 px, bạn nhỏ nhún 10 px (chăm chú nghe); vòng loa nhấp nháy, loa rung (bật tiếng); ba nhóm cột sóng nhảy 22–30 px lệch nhịp trong lượt nghe; chấm đầu phát chạy dọc hai dải sóng (cùng một âm); vòng sáng quanh đầu nhấp nháy (não tự thêm); dấu tích nhún; mũi tên xuống nhún, hai dải sóng nhún (xoá chi tiết); ô chữ bay lên lấp ô trống 40 px (não lấp chỗ trống); tim bong bóng nhấp nháy. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường và mũi tên. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: figure()/head()/face() của kênh cho bạn nhỏ, headphones() cho cả ba cảnh; env() (đường bao 5 âm tiết) cho mọi dải sóng; wave_noise() cho hai dải y nguyên và dải nhiễu; brain() của kênh; arrow() dùng chung. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 11 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 24% × 1080 = 259 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
