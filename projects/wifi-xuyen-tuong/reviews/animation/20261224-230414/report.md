# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** wifi-xuyen-tuong
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-24T23:04:14+07:00 · **Chốt:** 2026-12-24T23:04:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:b0d219493066` |
| `02_design/storyboard.yaml` | `0e666d8970c2c387` |
| `05_timeline/timeline.yaml` | `cb5315c94110342c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 18 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 14 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 13 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 35 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 18 asset = assets.yaml 18 mục: 13 cảnh SVG (canh.py), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết là logo mới Khỉ Hỏi Vì Sao). Ghép đủ 17 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 17 khung. Đã sửa trước khi duyệt: đo mảng phẳng sát mép sau render lần đầu được 26% khung (cảnh bếp, bàn kính lúp) nên thêm vân gỗ tủ, đồ treo, sàn gạch cho bếp và trần, đèn, khung tranh cho tường bàn; khung đầu Khỉ che đèn bàn nên dời bộ phát lên kệ cao (y 354) và đèn lên tủ, chùm sáng dừng ở tường nằm phía trên Khỉ. Mọi cảnh tràn bốn mép: kệ sách hoặc tường gạch ở hai mép, sàn gỗ hoặc tủ bếp ở dải dưới. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: 5 vòng sóng Wi-Fi sáng lần lượt 0,9–1,5 s; chấm chạy dọc hai con sóng 0,9 s; tia sáng nhấp nháy 0,7 s, thước kẻ sáng 1 s; gợn sóng trong kính lúp nhấp nháy 0,5 s; chấm chạy dọc sóng bút chì 1 s; sóng dài đi qua tường và cửa 1,2 s, sóng ngắn nhấp nháy; sóng dội ở tấm kim loại 0,9 s; sóng nhỏ dần qua bê tông, tủ sắt, gương 1 s; sóng lò và bộ phát đập lệch nhịp; sóng dội trong lò 0,8 s, hơi canh bốc; Wi-Fi điện thoại chập chờn 0,6 s, vòng quay chờ quay 1 s; các khung video trượt 1,2 s. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-01 sóng Wi-Fi đi qua tường; S01-02 hai con sóng cùng chạy về đích; S02-01 gợn sóng ánh sáng li ti trong kính lúp; S02-02 chấm chạy dọc sóng dài bằng bút chì; S02-03 sóng dài đi qua tường gạch và cửa gỗ, nhỏ dần; S03-01 sóng dội ở kim loại; S03-02 sóng nhỏ dần qua ba vật; S04-02 sóng dội trong vỏ lò; S04-03 Wi-Fi chập chờn và vòng quay chờ. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; sóng Wi-Fi dùng chung hàm cung() màu cam, đường sin sin_d(), bộ phát bo_phat(), tường gạch tuong_gach(), bếp bep() và lò lo_vs() cho cả ba cảnh bếp. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185 cho ô 40%×8%; linh vật PNG 512 px hiện ở 216 px. |
