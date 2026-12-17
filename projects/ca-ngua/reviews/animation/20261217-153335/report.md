# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ca-ngua
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-17T15:33:35+07:00 · **Chốt:** 2026-12-17T15:33:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:b89b949e4c3d` |
| `02_design/storyboard.yaml` | `6c0586e74d563207` |
| `05_timeline/timeline.yaml` | `28e7df24f5e68d9b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 24 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 20 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 19 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 53 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | assets_preview.png có đủ 24 hình đúng mã storyboard: 19 cảnh A-DE…A-SAO-BIEN, nút THEO DÕI, 3 biểu cảm Khỉ và logo; animation lint SẠCH. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Xem từng ô ở hai nền: không vỡ nét hay méo. Giải phẫu cá ngựa nhìn nghiêng đúng (một mắt, mõm chúi, mũ gai, đuôi cuộn); bố có túi, mẹ bụng thon; cá con tuôn từ miệng túi, toả ngang dưới đầu bố (đã sửa lần hai sau khi soát khung render cỡ thật ở 1 s: đàn con nhún ngược lên trùm qua mõm); dòng trứng chỉ nhấp nháy tại chỗ (bản trước nhún làm trôi ra mép trái ở 15,7 s); dòng trứng đi từ ống của mẹ vào túi bố. Các lỗi vị trí đã sửa ở bước thiết kế. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động lớp bob/pulse/twinkle là dao động sin chu kỳ 0,6–1,6 s, không tuyến tính; lượt vào/ra theo motion_defaults; camera zoom_in khung 0 và S01-04, zoom_through vào mặt cắt S03-01 và S04-01. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi cảnh 2–3 lớp động có phân cấp: đàn cá con, chấm ô xi, hạt dinh dưỡng, chấm hormone là chuyển động mang nghĩa (biên độ 40–50 px; đàn cá con chỉ nhún ngang); cá bố mẹ nhún nhẹ làm nền. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Đồng bộ phong cách các tập trước: phẳng có khối, gradient giữa các màu cảnh đã duyệt, nét tròn; Khỉ là PNG gốc của kênh. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | SVG vector viewBox 540×960 cho cảnh; nút có viewBox riêng; Khỉ PNG 512 px đặt ≤ 44% chiều cao. |
