# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-22T21:06:47+07:00 · **Chốt:** 2026-12-22T21:06:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:a4249bc3288c` |
| `02_design/storyboard.yaml` | `3eb5a733f0d71c37` |
| `05_timeline/timeline.yaml` | `2c3bfeea3b3de7b9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 18 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 14 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 6 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 42 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 18 asset = assets.yaml 18 mục: 14 SVG (thêm A-DAU-BIA, bỏ A-BIEU-TUONG không còn dùng) và 4 PNG linh vật chép từ kho kênh. Ghép đủ 17 khung bằng hình thật, không thiếu hình. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png và tờ ghép 17 khung. Con dấu A-DAU-BIA: chữ 'CHUYỆN BỊA' ép vừa khung bằng textLength 430 nên không tràn ở mọi font (đã thử bằng font dự phòng, lần đầu bị tràn và đã sửa); đặt đè lên ngọn cây nến ở S01-01 và lên sách ở S04-03 đúng ý. Các hình khác đã duyệt trước, không thấy méo hay vỡ nét. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động lặp có chu kỳ khác nhau: sân khấu A-KICH-SAN: màn đung đưa 12 px ngang trong 2,2 s, cây 4 px, táo nhấp nháy 0,2–1 trong 0,8 s, đèn sân khấu 0,15–1 trong 1,4 s (tăng sau khi QC thấy đoạn 7,5–17,3 s chuyển động quá nhẹ); con dấu nhún 3 px trong 1,6 s; tuyết rơi 9–11 s; nến nhấp nháy 0,5 s; cờ 1,2–1,4 s; cây đung đưa 2–5 px; đèn cây cuối hai lớp lệch nhịp 0,9 và 1,3 s. Lượt vào theo storyboard (fade ease_out, pop back_out). |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính: S01-01 nến nhấp nháy và tuyết rơi quanh con dấu; S01-02, S03-03 biển cấm bật lên; S04-03 con dấu bật lên sách; S05-02 mũi tên nét đứt chạy từ Anh sang Bắc Mỹ. Chuyển động nền nhỏ, không tranh focal. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn; con dấu dùng 2 màu nhận diện (cam, trắng); cây thông mọi cảnh dùng chung hàm pine()/tree_tiers(); ANI-A03 đo màu đạt. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox theo tỉ lệ ô (A-DAU-BIA 650×400 cho ô 58%×20% = 1,63); linh vật PNG 512 px hiện ở 216 px. |
