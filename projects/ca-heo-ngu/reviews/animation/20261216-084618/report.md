# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-16T08:46:18+07:00 · **Chốt:** 2026-12-16T08:46:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:18a751536c91` |
| `02_design/storyboard.yaml` | `742b9b3b0728ae13` |
| `05_timeline/timeline.yaml` | `c1af574006e1dbcb` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 18 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 14 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 10 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 9 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 36 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Xem assets_preview.png (18 hình, hai nền) đối chiếu mô tả storyboard: cá heo theo bản duyệt 16/12 (mắt mở/nhắm); bong bóng; sóng âm; đồng hồ tám tiếng + sóng não; bãi cát gạch chéo; cận mặt một mắt nhắm một mắt mở; não chia đôi và đổi ca; cá mập mờ; xe khách hai tài xế; nước phun; mẹ con; trăng sao; hồng hạc xám; nút THEO DÕI; 3 biểu cảm Khỉ + logo chép từ kho kênh. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Phong cách thống nhất: phẳng, nét tròn; cá heo dùng chung ca_heo(), não chia đôi dùng chung nao(); cảnh chỉ scene_palette, sơ đồ ≤ 4 màu nhận diện; animation lint SẠCH. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lớp tách cho chuyển động: cảnh (dolphin, bubbles, sonar, x, head, closed, open, shark, bus, drivers, spout, flow, mom, calf, moon, stars, bird, q) và sơ đồ (clock, arc, wave; left, right, slow, fast; waves, swap). Mỗi khung có bob/pulse/twinkle. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Ghép thử theo ô storyboard (/tmp/ch/c1.png, c2.png): vật chính trong vùng an toàn, Khỉ không che vật chính, chữ có tấm nền, cảnh lớp dưới cùng. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | motion_defaults có trong assets.yaml (ease_out vào, ease_in ra); không chuyển động tuyến tính. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Script sinh hình _src/ve_hinh.py + canh.py + ca_heo.py, đặt sys.dont_write_bytecode; không có __pycache__ trong 06_animation; vẽ lại cả bộ bằng một lệnh. |
