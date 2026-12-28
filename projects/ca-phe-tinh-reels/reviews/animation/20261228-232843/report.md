# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-28T23:28:43+07:00 · **Chốt:** 2026-12-28T23:28:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:616df17fb55a` |
| `02_design/storyboard.yaml` | `16153f847cd7851d` |
| `05_timeline/timeline.yaml` | `351525819817b949` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 23 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 19 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 18 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 15 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 45 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 24 asset = assets.yaml 24 mục: 18 cảnh SVG (canh.py, 17 cảnh mới cho tập này + màn kết), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (bản Reels: logo màn kết là logo_khi_kham_pha.png, biểu cảm logo-kkp). Ghép đủ 20 khung bằng hình thật theo toạ độ storyboard (ca_phe_khung.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 20 khung ở 540 px: ly thuỷ tinh cà phê đen có phin nhôm, giọt rơi trong lòng ly và khói trên nắp; cân đĩa nghiêng về chuối; hai bạn tỉnh/ngáp; đầu nghiêng có pin đầy; não với đồng hồ và chìa vàng; hàng 4 ổ khoá trên màng tế bào (nâng lên khỏi mép dưới vùng an toàn sau lần ghép đầu); chìa cắm vẽ trước ổ nên răng khuất trong ổ, trông như đang cắm; chìa vàng/nâu gần giống; chổi quét; hàng chìa chờ; đồng hồ và ly vơi một nửa; ngày–đêm với mũi tên tới giường; trà sữa và củ. Mọi cảnh kín khung (render đo 42% khung có mép trên và dưới phẳng nên đã thêm dây cờ sát mép trên, thước kẻ có vạch sát mép dưới ở các cảnh bàn, rèm sát mép trên và chăn kẻ ô tới mép dưới ở phòng tối; kệ sách hoặc sợi thần kinh sát mép trên, bàn gỗ có sổ, bút, tẩy hoặc tế bào sát mép dưới). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau và mang nghĩa: giọt cà phê rơi 0,45 s, khói bốc 1,6 s, vòng gợn mặt nước 0,45 s; đòn cân lắc ±3° 1,6 s; tia tỉnh nhấp nháy 0,8 s, đầu bạn ngáp lắc ±7° 2,0 s; dấu hỏi nảy 1,2 s; phong bì bay 1,6 s; kim đồng hồ quay 2,4 s, ba nhóm chìa hiện dần 1,4/1,8/2,2 s; chìa lao vào ổ 1,2 s, ổ sáng 0,9 s; chữ z nhún 1,6 s (lần dựng trang đầu thấy z trôi lên bị vùng cắt cắt ngang thành vạch, đã đổi sang nhún); hai chìa nhún so le 1,4 s; chìa nâu lao vào 0,9 s, chìa vàng lơ lửng 1,5 s; biển cấm rung 1,3 s; kim quay 1,6 s và z nhún 1,8 s khi ngủ; chổi quét ±16° 0,9 s, chìa nâu rơi 1,1 s; chìa nâu rơi ra 1,0 s, hàng chờ nhún 1,2 s; kim quay 3,0 s, vạch nửa ly nhấp nháy; mũi tên nét đứt chạy; hạt trân châu nảy. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: giọt cà phê ('ly cà phê đen này'); đòn cân ('hơn một trăm calo'); đầu ngáp ('ăn chuối thì không thấy vậy'); phong bì bay ('một lời nhắn'); chìa hiện dần theo kim đồng hồ ('cả ngày bạn thức'); chìa cắm làm ổ sáng ('cắm vào ổ khoá'); chìa nâu lao vào ổ tối ('chen vào cắm trước, nhưng không xoay được'); biển cấm ('chặn lời nhắn mệt'); kim 15 phút ('chợp mắt'); chổi quét ('dọn bớt chìa cũ'); chìa nâu rơi ra ('chờ caffeine hết'); kim và vạch nửa ly ('năm tiếng còn một nửa'); mũi tên ly → giường ('trước giờ ngủ sáu tiếng'). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh dùng brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; dùng chung hàm: phin_ly(), chia(), o_khoa(), khoa_hang(), te_bao(), nguoi(), quan(), dong_ho(), ban_go(), vien_tren()/vien_duoi(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185; linh vật PNG 512 px hiện ở ≤ 216 px; dấu '?' và chữ 'z' trong cảnh dùng font Be Vietnam Pro. |
