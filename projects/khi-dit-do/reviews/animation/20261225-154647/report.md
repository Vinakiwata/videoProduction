# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** khi-dit-do
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-25T15:46:47+07:00 · **Chốt:** 2026-12-25T15:47:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:47e0f8947f91` |
| `02_design/storyboard.yaml` | `9cf0e6588de3b407` |
| `05_timeline/timeline.yaml` | `3cbea5cb85a69082` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 19 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 15 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 14 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 39 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 19 asset = assets.yaml 19 mục: 14 cảnh SVG (canh.py), nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết là logo Khỉ Hỏi Vì Sao). Ghép đủ 19 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 19 khung. Đã sửa trước khi duyệt: cảnh vách đá S02-01 lần đầu có biển là một khối vòm xanh lạ ở đáy nên vẽ lại thành dải biển tràn hai mép dưới chân vách; 4 cảnh vượt 16 màu (KHI-CANH 17, BAY-KHI 20, AO-DO và GIAT-CHUOI 22) nên gom bóng đổ, quần, đá về màu chung. Khung đầu: khỉ ngồi trên cành nhìn từ sau, mảng đỏ ở mông rõ, đầu ngoái phải thấy mặt đỏ; Khỉ thắc mắc góc phải dưới không che con khỉ; chữ và nhãn loạt nằm trên nền trời. Khỉ vẽ tế nhị, không chi tiết nhạy cảm. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau: đuôi khỉ lắc 1,6 s, lá rung 2,4 s, mảng đỏ đập nhẹ 1,8 s (KHI-CANH); mặt và mông đỏ dần từ nhạt 2,4 s, trang lịch lật 1,2 s (MUA-DO); đốm đỏ trong mắt nhấp nháy 0,9 s; vòng sáng bầy khỉ 1,2 s, sóng biển trôi ngang 2 s; chấm máu chạy dọc hai mạch 1,4/1,6 s rồi nhanh hơn 0,8/0,9/0,7 s ở MACH-PHONG với mũi tên đập 0,9 s; khỉ cái lắc đầu 1,6 s, cát đồng hồ 1 s, ánh nhìn 1,2 s; ba khỉ cái tiến ngang 1,4 s; má ửng 2 s, tim nhấp nhô 1,6 s; khỉ trên cành 1 s; chấm chạy dọc đường vòng 1,2 s; con trỏ chạy dọc dải màu da 2,6 s; 7 đốt cổ hươu sáng lệch pha 1,4–2,0 s; lá màn kết 2,2 s. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: S01-01 khỉ ngoái đầu, đuôi lắc; S01-02 mặt và mông đỏ dần đúng 'đỏ đậm hơn'; S01-03 đốm đỏ trong mắt; S02-01 vòng sáng khoanh mặt và mông bầy khỉ; S02-02/S02-03-a máu chạy trong mạch; S02-03-b máu dồn lên với mũi tên; S03-01/S03-02-a khỉ cái quay nhìn ảnh đỏ; S03-02-b ba khỉ cái tiến lại con đỏ; S03-03 má ửng đỏ; S04-01 khỉ trên cành nhìn người áo đỏ; S04-02 đường vòng tránh người áo đỏ tới khay áo xanh; S04-03 con trỏ chạy trên dải màu da; S05-01 khép vòng về khỉ trên cành; S05-03 đốt cổ hươu sáng lần lượt. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt); nút dùng màu nhận diện; mọi con khỉ dùng chung hàm khi() (3 tư thế front/back/side) để đồng bộ, rừng núi đá vôi dùng chung rung()/nui_da(), người dùng chung nguoi(), khay trái cây khay(), lá viền vien_la(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; nút 520×185 cho ô 40%×8%; linh vật PNG 512 px hiện ở 216 px. |
