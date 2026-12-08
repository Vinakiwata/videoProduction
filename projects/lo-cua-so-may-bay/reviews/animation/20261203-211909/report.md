# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-03T21:19:09+07:00 · **Chốt:** 2026-12-03T21:19:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:763d4da91138` |
| `02_design/storyboard.yaml` | `eab53c9a6374e831` |
| `05_timeline/timeline.yaml` | `f2368583fdb05a3b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 28 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 23 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 7 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 13 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 54 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 11 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 28 asset ở 51 chỗ (31 khung). assets.yaml đủ 28 mục (animation sync): 23 SVG vẽ bằng _src/ve_hinh.py và canh.py (7 cảnh: ảnh bìa, cửa sổ vừa, cửa sổ cận, cửa sổ mờ sương, bầu trời, núi, bạn nhỏ cạnh cửa sổ; 16 sơ đồ/lớp phủ/icon/nút), 5 PNG linh vật chép từ kênh. 21 asset có chuyển động lớp; ảnh bìa (tĩnh 1 s) và linh vật không cần, nút THEO DÕI pulse ở storyboard. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (28 hình, hai nền) và ghép thử cả 31 khung bằng hình thật theo box storyboard (/tmp/sx_ghep_big.png cắt từng hàng). Sửa sau khi xem ở cỡ lớn: sơ đồ chu kỳ bay — mặt cắt thân máy bay ban đầu đọc như mặt trời, rồi như mặt cười khi thêm ô cửa → đổi thành sàn khoang có hai ghế; khe khí tô vàng mờ trên nền xanh ra màu ô liu → đổi trắng mờ; bạn nhỏ chỉ tay không tới lỗ → dời cửa sổ lại gần để tay chỉ sát lỗ; toạ độ lỗ trong cảnh cận tính lại (y 624) và vòng khoanh trùng đúng lỗ ở cả 4 khung dùng nó; ảnh bìa dời cửa sổ sang trái để Khỉ và logo không đè khung cửa. Mọi lớp phủ ba lớp kính trùng đúng tấm kính vì dùng chung viewBox 600×700. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của chữ, pop của Khỉ và vòng khoanh) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, scale_in/wipe ease_out; khiên ghi back_out; vòng bob/pulse sine_in_out; chấm khí và chấm chu kỳ bay along tuyến tính liền mạch. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: mây trôi ngoài cửa sổ (đang bay); vòng khoanh lỗ nhấp nháy; máy bay nhún giữa trời; cờ bay trên đỉnh núi; mũi tên ra/vào thân máy bay nhấp nháy lệch nhịp (trong đẩy mạnh hơn); quả tạ nhún ép tờ A4; chấm chạy dọc đường bay lặp lại và thân máy bay phập phồng; vết nứt góc nhấp nháy; cột nứt mờ, cột dự phòng sáng; lần lượt viền sáng từng lớp kính; mũi tên ép lớp ngoài đẩy tới lui; dấu hỏi nhấp nháy; chấm khí chạy qua lỗ vào khe, mũi tên hai bên bằng nhau; khiên nhún và sao lấp lánh; vết nứt lớp ngoài và lực chuyển sang lớp giữa; sương phủ rồi tan; bạn nhỏ nhún, tay chỉ lắc nhẹ. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn ở mũi tên, vết nứt, đường bay. Không dùng bộ lọc nhoè (bài học video trước): sương là lớp trắng mờ nhấp nháy. Hình lặp lại dùng chung hàm: window()/cabin() cho mọi cửa sổ, cloud() cho mây, figure() cho bạn nhỏ, slab()/glow() cho ba lớp kính và viền sáng, arrow() cho mọi mũi tên, crack() cho vết nứt, star4() cho tia lấp lánh, flow() cho đường chấm chạy. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 23 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
