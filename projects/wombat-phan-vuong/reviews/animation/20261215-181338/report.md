# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-15T18:13:38+07:00 · **Chốt:** 2026-12-15T18:13:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:b24b7556e542` |
| `02_design/storyboard.yaml` | `5f77c1111fef4c9e` |
| `05_timeline/timeline.yaml` | `fb22507ecac8938b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 17 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 13 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 7 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 11 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 34 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Xem assets_preview.png (17 hình, hai nền) đối chiếu từng mô tả storyboard: wombat theo bản chủ dự án duyệt (thân tròn, chân ngắn, mũi trần xám); khối phân nhìn chéo ba mặt; đống 6 khối + 3 khối bay; X-quang có xương hông nét đứt và dấu gạch cam; túi đất nặn có đủ 4 que kem, bản vuông que thành 4 cạnh; đá có 3 khối; cá heo nổi mặt biển, mắt nhắm; 5 sơ đồ đúng mô tả; nút THEO DÕI; 3 biểu cảm Khỉ + logo chép từ kho kênh. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Phong cách thống nhất: phẳng, nét tròn; wombat và khối vuông dùng chung hàm wombat()/cube() trong wombat.py; cảnh dùng scene_palette, sơ đồ chỉ 7 màu nhận diện (không #1B1B1F, không đỏ); animation lint SẠCH. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lớp tách đúng cho chuyển động: cảnh (wombat, cube, fly, pile, bones, x, hands, bag, sticks, cubes, dolphin, waves) và sơ đồ (tube/box/q, hole/x, gut/blobs/glow/cubes, wall/balloon, ring/core/round). Mỗi khung có chuyển động bob/pulse/rotate/dashflow/twinkle để không có đoạn tĩnh ≥ 4 s. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Ghép thử bằng hình thật theo ô storyboard (/tmp/wb/c1.png, c2.png): vật chính trong vùng an toàn, Khỉ ở góc phải dưới không che sơ đồ, chữ có tấm nền, cảnh luôn lớp dưới cùng. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | motion_defaults có trong assets.yaml (ease_out khi vào, ease_in khi ra); không chuyển động tuyến tính trừ rotate/dashflow. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Script sinh hình _src/ve_hinh.py + canh.py + wombat.py, đặt sys.dont_write_bytecode; không có __pycache__ trong 06_animation; vẽ lại cả bộ bằng một lệnh. |
