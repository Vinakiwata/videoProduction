# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** internet-duoi-day-bien
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-09T20:39:44+07:00 · **Chốt:** 2026-12-09T20:39:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:d7494670f986` |
| `02_design/storyboard.yaml` | `cd853ff77caf1c58` |
| `05_timeline/timeline.yaml` | `3f826e97b62938e0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 17 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 13 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 7 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 36 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 17 asset (12 khung). assets.yaml đủ 17 mục (animation sync): 13 SVG vẽ bằng _src/canh.py và ve_hinh.py (7 cảnh: mặt cắt biển với cáp, cận mặt gửi ảnh, lời mời, mạng chậm, vườn ống nước, cáp đứt, tàu sửa; 4 sơ đồ: hai bờ nối cáp, mặt cắt cáp, năm tuyến cáp, gấu nước; bong bóng bình luận; nút THEO DÕI) + 4 PNG linh vật chép nguyên từ kho kênh (ANI-A07). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png ở hai nền và ghép thử cả 12 khung bằng hình thật theo box storyboard (/tmp/ib/ghep.png). Sửa sau khi xem: sợi cáp ban đầu có vạch vàng đứt giữa trông như con đường → đổi thành cáp bọc giáp có vòng thép và xung sáng tròn; nền biển bỏ dải sáng cạnh cứng, thay bằng tia sáng mờ; chữ móc dời xuống vùng nước để không che bạn nhỏ; khúc cáp trong vườn dời vào vùng an toàn cạnh ống nước; sơ đồ hai bờ bớt về 4 màu (ANI-A03). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chữ fade, Khỉ pop, hình scale_in) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in ease_out. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa và mềm: bong bóng tin nhắn và cá trôi, cáp sáng tối nhẹ (khung móc); bong bóng ảnh bay nhún; vòng tải nhấp nháy; giọt nước nhún; tia lửa chỗ cáp đứt nhấp nháy và cáp nhún; tàu nhấp nhô; xung trên cáp nhấp nháy; sợi quang nhấp nháy; dấu chéo nhấp nháy; gấu nước trôi. Không dùng rise/fall. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mọi đường. Không bộ lọc nhoè. Hình lặp lại dùng chung hàm: head()/stand_kid() cho bạn nhỏ, gui_anh() cho ba cận mặt, cable()/ocean() cho mọi cảnh biển, phone()/msg_bubble()/fish() dùng chung. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 13 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px); ô linh vật lớn nhất 22% bề rộng khung nên không vỡ. |
