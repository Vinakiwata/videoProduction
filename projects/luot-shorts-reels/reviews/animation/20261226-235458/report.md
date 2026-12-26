# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-26T23:54:58+07:00 · **Chốt:** 2026-12-26T23:54:59+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:27cfa80cb541` |
| `02_design/storyboard.yaml` | `fe4e121368de57a6` |
| `05_timeline/timeline.yaml` | `a868f2c2322570f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 24 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 20 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 17 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 47 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 0 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard 20 asset = assets.yaml 20 mục: 15 cảnh SVG (canh.py, 9 cảnh mới vẽ cho bản viết lại), 2 thanh so sánh, nút THEO DÕI, 4 PNG linh vật chép từ kho kênh (logo màn kết bản Reels là logo Khỉ Khám Phá). Ghép đủ 18 khung bằng hình thật theo toạ độ storyboard (/tmp/sx_ghep.png). |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem tờ ghép 18 khung và từng cảnh mới ở 540 px: đồng hồ treo tường mặt trắng 12 vạch trên điện thoại đang lướt (khung 0); hai hộp mặt cắt A/B xếp trên–dưới, chữ A, B vàng trên ô xanh đậm đọc được ở cỡ điện thoại; hộp A có mười chấm vàng đủ và máng đầy, chim nằm nghỉ; hộp B có dấu hỏi, chim đứng mổ; máng trống có dấu gạch; khung tròn chim B mổ phía trên bàn tay vuốt; hộp A phủ mờ, hộp B viền vàng có chiếc điện thoại nhỏ; thẻ nhắc hồng tâm + đồng hồ cát, đầu ngón cái đặt đúng lên nút vàng (dời biểu tượng lên trên sau lần vẽ đầu ngón che đồng hồ cát); bảng tối khung gỗ cho hai thanh. Bỏ ô đếm trống ở khung 'mổ nút'; dời Khỉ ngạc nhiên lên vùng hộp A đã mờ để không che hộp B. Bàn tay dùng chung dien_thoai() (vẽ theo số đo thật 26/12/2026), chim bồ câu một khối liền. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động có chu kỳ khác nhau và mang nghĩa: kim phút quay 1,2 s/vòng, bảng tin trôi 1,6 s, ngón cái gập ±6° 0,8 s (khung 0); chim A gật chậm 1,1 s, chim B mổ nhanh 0,45 s (hai hộp); chim mổ 0,7 s, hạt rơi; chim A thở rõ 1,8 s (8 px dọc, 4 px ngang), hơi thở 1,2 s, mười chấm nhấp nháy 1,0 s (thêm sau khi QC đo đoạn tĩnh 4,0 s ở cảnh chim A); chim B mổ 0,38 s, nút loé, hạt hiện/mất 1,3 s; hết hạt: A thở, B mổ 0,4 s; chim B mổ và ngón cái gập cùng nhịp 0,7 s; ô chán mờ 2 s, sao 0,7 s; cột video 3 s; não im/sáng; bảng tin chạy xuống 2,4 s; viền vàng hộp B nhịp 0,9 s; thẻ nhắc nhún 1,6 s, nút sáng 0,8 s; sao trời 1,1 s, trăng nhún 2,4 s cùng hai thanh chạy ra; con trỏ, gợi ý chữ; lá màn kết. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung một chuyển động chính gắn với lời: kim phút quay ('ngẩng lên đã hết một tiếng'); hai chim A, B ('hai con chim bồ câu'); chim mổ, hạt rơi ('mổ nút để nhận hạt'); chim A nằm thở ('nó nghỉ một lát'); chim B mổ nhanh, hạt lúc có lúc mất ('lúc có lúc không… mổ liên tục'); máng trống, B vẫn mổ ('chim B vẫn mổ rất lâu'); ngón cái và chim B cùng nhịp ('mỗi lần vuốt là một lần mổ nút'); sao lấp lánh ('video hay'); não loé ('dopamine bùng lên'); bảng tin chạy mãi ('không có trang cuối'); viền vàng hộp B ('Tóm lại'); ngón cái trên nút ('tự tạo điểm dừng'); hai thanh chạy ra ('lướt ít hơn'). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cảnh có khối bằng gradient trong brand + scene_palette (≤ 16 màu, ANI-A03 đạt sau khi bỏ một màu lẻ ở cảnh vuốt = mổ); thanh và nút dùng màu nhận diện; dùng chung hàm: phong_ngu(), dien_thoai(), hop_mini() cho mọi hộp A/B, chim(), thumb(), dong_ho(), nao(). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là SVG vector, viewBox 540×960 cho cảnh toàn khung; thanh 675×100 cho ô 66%×5,5% và 368×100 cho ô 36%×5,5% (khớp tỉ lệ ô); nút 520×185; linh vật PNG 512 px hiện ở 216 px; chữ A, B, ? trong hình dùng font Be Vietnam Pro cỡ 60–86 px (nửa khung). |
