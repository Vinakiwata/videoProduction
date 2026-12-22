# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-22T16:05:49+07:00 · **Chốt:** 2026-12-22T16:05:51+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:ff62441ee2e1` |
| `02_design/storyboard.yaml` | `2d46c68aa4deb1b4` |
| `05_timeline/timeline.yaml` | `100a42355a66b2d7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 18 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 14 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 6 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 44 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Đối chiếu storyboard.yaml (18 asset) với assets.yaml (18 mục): đủ 12 SVG (A-CAY-DEN, A-RUNG-DONG, A-BIEU-TUONG, A-KICH-SAN, A-HOI-NGHE, A-BAN-DO, A-STRASBOURG, A-FREIBURG, A-BIEN-CAM, A-DEM-TUYET, A-SU-SACH, A-WINDSOR, A-BAO, A-NUT-THEO-DOI) và 4 PNG linh vật (tham-hoi, ngac-nhien, ngau, logo) chép từ kho kênh. Không thiếu asset nào; 17 khung đều ghép được bằng hình thật. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png và tờ ghép 17 khung. Sửa trước khi duyệt: bản đồ A-BAN-DO lần đầu chỉ là khối tròn, đã vẽ lại theo toạ độ bờ biển thật (Bắc Mỹ, vịnh Hudson, Anh, Ireland); tuyết trên đỉnh từng tầng cây thông tạo chuỗi dấu ^ trắng, đã bỏ, chỉ giữ tuyết mép tầng và đỉnh; thân cây trắng ở A-BIEU-TUONG đổi sang xanh. Hiện không thấy vỡ nét, vật xuyên nhau hay méo (ảnh cảnh dùng preserveAspectRatio none trên khung đúng tỉ lệ 540×960). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Lượt vào dùng ease theo storyboard (fade ease_out, pop back_out). Chuyển động lặp đều có chu kỳ và biên độ khác nhau: cây mở đầu A-CAY-DEN đung đưa 3–5 px trong 2,6 s, hai lớp đèn nhấp nháy lệch nhịp 0,9 s và 1,3 s (độ mờ 0,1–1), sao sáng tắt 0,3–1 trong 1 s; tuyết rơi 9–11 s mỗi vòng, cây đung đưa 2–5 px trong 3 s, cờ bob 1,2–1,4 s, nến twinkle 0,5 s, khói bốc bob 2,4 s, vòng biểu tượng quay 24 s, dấu hỏi nhún 14 px trong 1,2 s. Không có lớp nào trôi tuyến tính cả khối. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính: S02-01 tuyết rơi quanh cây thông xanh cạnh cây trơ cành; S04-02 biển cấm bật lên trên rừng có gốc cây bị chặt; S05-01 nến chớp trên cây trong rừng đêm; S06-01-b mũi tên nét đứt chạy từ Anh sang Bắc Mỹ. Chuyển động nền (mây, cây đung đưa) biên độ nhỏ, không tranh với điểm nhìn. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phong cách phẳng, nét tròn (stroke-linecap/linejoin round), bóng đổ nhẹ nâu 25% dưới cây, sách, báo. Cây thông dùng chung hàm pine()/tree_tiers() cho mọi cảnh nên đồng bộ. Màu đã đo tự động (ANI-A03 đạt: icon ≤ 4 màu, cảnh ≤ 16 màu). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình minh hoạ và cảnh là SVG vector; viewBox theo đúng tỉ lệ ô storyboard (vd. A-CAY-DEN 548×750 cho ô 0,731; A-BAO 522×750 cho ô 0,696). Linh vật là PNG gốc 512 px hiển thị ở 216 px (ô 20% × 1080), đạt ≥ 2 lần; nền trong suốt. |
