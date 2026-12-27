# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-27T22:21:55+07:00 · **Chốt:** 2026-12-27T22:21:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:5c5b6dd66b89` |
| `02_design/storyboard.yaml` | `421e3faecd324069` |
| `05_timeline/timeline.yaml` | `c2cf6ed214bf33e8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 15 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 14 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 32 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 19 asset = assets.yaml 19 mục: 14 cảnh SVG (canh.py + huou.py, 13 cảnh mới cho tập này + màn kết), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (bản Reels: logo màn kết là logo_khi_kham_pha.png, biểu cảm logo-kkp). Ghép đủ 15 khung bằng hình thật theo toạ độ storyboard (/tmp/ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 15 khung và từng cảnh hươu ở 540 px: hươu cao cổ vẽ lại theo số đo thật (huou.py): thân–cổ–đầu một đường viền cong, lưng dốc, lông lưới mảng nâu ngăn bằng đường kem, sừng nhung, chân mọc liền thân thon dần xuống gối (sửa sau hai lần chủ dự án chê 'quá xấu', 'lỗi ở chân'); 7 đốt cổ vàng dọc cổ; người đứng cạnh hươu với 7 đốt cổ; bảng phấn đầu người với 7 đốt nhỏ; đốt cổ hươu dài cạnh thước kẻ; hai hàng 7 hạt ngắn/dài; hàng chuột–người–hươu–cá voi cùng số 7, lười và lợn biển có dấu hỏi; xoắn gen nối 3 việc; khoá số 7; hươu mờ có đốt lưng T1 vàng; hươu vươn lá ngọn cây có cung tầm với; hươu dạng chân uống nước (nâng mặt đất từ y 860 lên 730 để cả con nằm trong vùng an toàn y 110–730 sau khi ghép thấy thân nằm dưới mép 75,9%); người cúi sờ gáy có cục xương sáng; mèo và bong bóng lời. Mọi cảnh kín khung có mây/chim sát mép trên, đá/cỏ sát mép dưới; màn kết thêm dây cờ sát mép trên, bút chì và tẩy sát mép dưới (render đo 4 khung màn kết có hai mép phẳng). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau và mang nghĩa: 7 đốt cổ sáng nhịp 0,9 s, đuôi hươu vẫy ±12° 1,3–1,5 s (xoay quanh gốc đuôi); đốt cổ người 0,8 s; thước kẻ trượt ngang 1,6 s, đốt xương nhún 1,2 s; hàng ngắn nhấp nháy 1,0 s, hàng dài trượt 1,2 s; thẻ thú nhún 1,4 s, ngoại lệ nhấp nháy 1,0 s; xoắn gen nhún 1,6 s, dây nét đứt chạy; khoá nhún 1,0 s; T1 sáng 0,8 s; cung tầm với 1,0 s, lá cây đung đưa 1,8 s; gợn nước 0,9 s, mây trôi ngang ±22 px 3,0–3,6 s ở cả 5 cảnh đồng cỏ (render đo đứng hình 4,0 s từ 45,6 s, QC đo tĩnh 4,3–4,4 s ở hai khung đầu vì 7 hạt nhấp nháy quá nhỏ so với khung); đầu người gật ±7° 1,6 s cùng cục xương sáng 0,8 s (thêm để khung sờ gáy 4,4 s không tĩnh); bong bóng mèo nhún 1,2 s; lá màn kết. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: 7 đốt sáng ('bảy đốt'); đốt cổ người sáng ('cổ bạn có bảy đốt'); thước kẻ trượt cạnh đốt ('gần bằng cây thước kẻ'); hàng dài trượt ('mỗi đốt dài ra'); ngoại lệ nhấp nháy ('con lười và lợn biển'); dây gen chạy tới 3 việc ('lo nhiều việc khác'); khoá nhún ('không bao giờ đổi'); T1 sáng ('đốt lưng đầu tiên… như đốt cổ thứ tám'); cung tầm với ('với xa thêm năm mươi phân'); gợn nước ('uống nước'); gật đầu + cục xương sáng ('sờ gáy'). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh dùng brand + scene_palette (≤ 16 màu, ANI-A03 đạt sau khi đổi điểm sáng trên đá sang trắng mờ); nút dùng màu nhận diện; dùng chung hàm: huou(), dong_co(), keo(), xuong_dot(), nguoi_nghieng(), lop(), phong_ngu(), vien_tren()/vien_duoi(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185; linh vật PNG 512 px hiện ở ≤ 216 px; số 7 trong cảnh dùng font Be Vietnam Pro. |
