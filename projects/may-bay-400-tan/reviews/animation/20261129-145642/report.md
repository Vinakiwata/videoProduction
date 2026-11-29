# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-29T14:56:42+07:00 · **Chốt:** 2026-11-29T14:56:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:5edbee2c8feb` |
| `02_design/storyboard.yaml` | `74297b65405e8f36` |
| `05_timeline/timeline.yaml` | `b8f0f1b3b3126be5` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 45 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 41 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 4 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 112 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 10 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 45 asset ở 67 chỗ (27 khung). assets.yaml đủ 45 mục, hiệu tập hợp mã bằng rỗng (đã xoá 3 SVG thừa của bản 57 giây: A-NANG-1X, A-NANG-4X, A-MUI-TEN-EP): 41 SVG vẽ bằng _src/ve_hinh.py và canh.py, 4 PNG linh vật chép từ kênh. 13 asset có chuyển động theo lớp: 4 cảnh (đường băng: vạch dashflow + mây; bầu trời: mây bob; đường phố: vạch đường dashflow; sông: gợn nước dashflow); A-O-TO (bánh rotate, gió along); A-BAN-TAY (gió along); A-THUYEN (mái chèo bob, bọt twinkle); A-MAT-CAT-CANH (gió bob ngang); A-DONG-KHI (along); A-AP-SUAT (along trên nhanh/dưới chậm); A-DONG-CO (khí phụt along + vệt dashflow); mới: A-HIEU-LAM (hai nét đứt dashflow về mép sau, dấu hỏi twinkle), A-THUC-TE (hai chấm twinkle). Mọi cảnh có vòng trong storyboard đều khai motion. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (45 hình, hai nền) và ghép thử cả 27 khung bằng hình thật theo box storyboard (/tmp/mb3/ghep.png).<br>- Khối ô tô: đúng 15 hàng × 20 cột = 300 xe con nhìn ngang trên tấm nền xanh đậm bo góc (thêm sau khi soi bản render thấy mây của cảnh lộ qua khe giữa các xe), đặt trên máy bay đứng ở đường băng.<br>- Hiểu lầm: hai nét đứt cách mặt trên/dưới cánh 20 đơn vị, chụm đúng mép sau, dấu hỏi ngay sau mép sau; dựng trên cùng mảng toạ độ UPPER/LOWER/TE của mặt cắt nên chồng khít cánh. Thực tế: vệt vàng chạy hết mặt trên, chấm vàng ở mép sau; vệt trắng dừng ở nửa dây cung với chấm trắng. Dấu X cam viền trắng đè đúng mép sau.<br>- Mặt cắt cánh, đường dòng chúc xuống, mũi tên lực nâng chạm cánh, cánh tà vàng chúc xuống sau mép sau.<br>- Mũi tên 90 km/h dài 9 lần mũi 30 km/h; đồ thị parabol chấm 1-4-9.<br>- Thanh lực: lực đẩy 29% chưa tới vạch 1/3. S06-02: mũi đẩy ngang từ động cơ, mũi nâng đứng phía trên cánh.<br>- Máy bay, ô tô, thuyền không logo, không chữ hãng.<br>Lỗi phát hiện khi kiểm và đã sửa trước khi chấm: A-O-TO và A-CAN-BANG vượt 4 màu (ANI-A03) → thân xe dùng nâu mờ thay xanh đậm, bánh xe nâu; máy bay hình cân bằng đổi sang kiểu một màu. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | 30 lượt vào không ghi ease (chủ yếu fade của nhãn: S01-01-a e5, S04-02-a e4, S04-03-a e4/e5, S05-02-a e4/e5…). motion_defaults phủ hết: fade ease_out/ease_in, vòng bob/pulse/shimmer sine_in_out. Các lượt grow/slide/drop/pop/scale_in/draw đều ghi ease trong storyboard. Chuyển động lớp: gió tới mặt cắt cánh đẩy qua lại 12 đơn vị chu kỳ 1 s; chấm dòng khí 1,2 s; hạt áp suất trên 0,55 s, dưới 1,6 s; nét đứt hiểu lầm trôi 60 px/s; chấm thực tế nhấp nháy 0,9 s; bánh xe quay 0,5 s; mái chèo 1,4 s; khí phụt động cơ 0,5 s. Chỉ along/dashflow/rotate chạy đều, vì bản chất là dòng chảy hay quay đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa: khối ô tô mọc dần (quy mô 400 tấn); bánh xe quay và gió đập vào tay; dòng khí chảy và bẻ xuống; mái chèo gạt; hạt trên cánh chạy nhanh hơn hạt dưới (đúng điều lời nói); nét đứt hiểu lầm trôi về mép sau rồi bị gạch X, chấm thực tế nhấp nháy ở chỗ chúng thật sự tới; cột 90 km/h mọc; đồ thị vẽ dần; vạch đường băng trôi khi chạy đà; cánh tà thả xuống; khí động cơ phụt ra sau trong khi mũi đẩy hướng tới trước và mũi nâng mọc từ cánh. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient (trời chuyển sắc bằng dải phẳng), nét tròn trên mọi mũi tên, đường dòng, vạch. Bóng đổ nhẹ cho máy bay đứng đất, mặt cắt cánh, ô tô, thuyền, ô tạ, động cơ, nút. Hình lặp lại dùng chung hàm: plane_side() cho mọi máy bay, airfoil UPPER/LOWER cho cánh, đường dòng, áp suất, hiểu lầm, thực tế, cánh tà; arrow_v()/arrow_h() cho mũi tên; wheel(), hand(), mini_car() cho ví dụ ô tô. Mức chi tiết đồng đều giữa các khung. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 41 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất A-KHI-VUI rộng 38% × 1080 = 410 px ≤ 512 px; A-KHI-NGAC-NHIEN 34% = 367 px; A-KHI-THAC-MAC 28% = 302 px; logo 50% = 540 px ≤ 1024 px (ANI-A07 đạt). |
