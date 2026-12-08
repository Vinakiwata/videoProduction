# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** guong-va-anh
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-03T23:41:16+07:00 · **Chốt:** 2026-12-03T23:41:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:8d3edc0da1ac` |
| `02_design/storyboard.yaml` | `b4cf25d4c9673f39` |
| `05_timeline/timeline.yaml` | `8be338fa87c0b1b6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 38 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 33 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 7 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 12 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 60 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 14 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 38 asset ở 54 chỗ (35 khung). assets.yaml đủ 38 mục (animation sync): 33 SVG vẽ bằng _src/ve_hinh.py và canh.py (7 cảnh: ảnh bìa, gương, tấm ảnh, gương + ảnh, mặt cận trong gương, mặt cận chiều thật, ba bạn; 26 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh. Mọi asset trừ ảnh bìa (tĩnh 1 s) và linh vật đều có chuyển động lớp — kể cả sơ đồ nền dùng kèm lớp phủ (A-HAI-ANH, A-SO-SANH, A-XEM-TRUOC nhún nhẹ) sau lần render đầu. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (38 hình, hai nền) và ghép thử cả 35 khung bằng hình thật theo box storyboard (/tmp/sx_ghep_big.png cắt từng hàng). Sửa sau khi xem ở cỡ lớn: trục đối xứng ban đầu là hai hình chữ nhật trùm cả khung → đổi thành hai nửa bầu dục ôm mặt; bàn tay cầm điện thoại ban đầu là một que nâu → vẽ lại lòng bàn tay, bốn ngón ôm cạnh máy, ngón cái; bỏ cánh tay que trong sơ đồ 'để xa rồi phóng to' (bài học cánh tay phi thực tế) thay bằng mũi tên khoảng cách; hai khuôn mặt so mũi chạm nhau → thu nhỏ, mũi vẽ rõ hai cánh mũi để thấy chân mũi rộng 1,3 lần; sau render lần đầu RND-A04 đo được khung so mũi đứng hình 4,23 s (67,6–71,9 s: chỉ thước đo mảnh nhấp nháy) và nhiều đoạn 2–3,6 s (lịch, hai tấm ảnh, điện thoại, xem trước, dãy mặt) → thêm chuyển động lớn mang nghĩa: hai khuôn mặt nhún lệch nhịp, hai tấm ảnh nhún lệch nhịp, điện thoại và tay nhún, lịch nhún, dãy mặt nhún, thước đo đậm hơn (11) và tắt hẳn khi nhấp nháy; thân các bạn trong cảnh ba bạn kéo dài xuống hết khung (không lơ lửng); vòng khoanh tính từ đúng tâm và tỉ lệ mặt nên trùng kẹp tóc, lông mày, nốt ruồi, khoé miệng ở cả bản gương lẫn bản lật. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của chữ, pop của Khỉ và vòng khoanh) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in/wipe ease_out; ba ô 1-2-3, điện thoại, bộ não ghi back_out; vòng bob/pulse sine_in_out; chấm dò dãy mặt along tuyến tính liền mạch. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: vệt sáng gương lấp lánh; tấm ảnh nhún trong tay; mũi tên lật nhích qua lại; hai bàn tay giơ nhún; hai nửa mặt nhấp nháy lệch nhịp (hai nửa khác nhau); vòng khoanh chi tiết lệch nhấp nháy; đầu bạn nhỏ nhún; trái tim nảy; dấu tích trên lịch nhấp nháy; dấu chọn và đường nối gương/mắt nhấp nháy; điện thoại và bàn tay nhún, camera trước loé; hai tấm ảnh nhún lệch nhịp; hai khuôn mặt so mũi nhún lệch nhịp; lịch nhún; mũi tên khoảng cách nhích; tia từ mũi và tai về ống kính nhấp nháy, vòng khoanh mũi; thước đo chân mũi nhấp nháy; kính lúp phóng to nhấp nháy; mũi tên và ảnh lưu bị lật; bong bóng ý nghĩ nhún; chấm dò chạy dọc dãy mặt, sao lấp lánh ở bản đẹp hơn; vòng chọn bản đẹp; hai bạn nhún quanh bạn nhỏ; mũi tên lật ảnh. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mũi tên, vòng khoanh, đường nối. Không dùng bộ lọc nhoè. Hình lặp lại dùng chung hàm: kid() cho mọi bạn nhỏ trong cảnh (gương, ảnh, mặt cận, ba bạn), face_icon() cho mọi khuôn mặt trong sơ đồ — cùng bộ chi tiết lệch; mirror() và polaroid() cho gương và tấm ảnh; phone() cho điện thoại; arrow(), star4(), bubble(), flow() dùng chung. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 33 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
