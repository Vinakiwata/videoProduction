# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-11-29T10:00:45+07:00 · **Chốt:** 2026-11-29T10:01:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:034134eaad23` |
| `02_design/storyboard.yaml` | `63f545964761851b` |
| `05_timeline/timeline.yaml` | `d0121c120ac4b981` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 26 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 22 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 10 hình quang phổ dùng thêm màu cầu vồng đã duyệt; 2 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 12 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 48 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 5 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 26 asset ở 40 chỗ. assets.yaml có đủ 26 mục, hiệu tập hợp mã bằng rỗng: 22 SVG vẽ bằng _src/ve_hinh.py và canh.py, 4 PNG linh vật chép từ kênh. Mã cảnh khớp. Mọi lớp mà chuyển động cần đều có: A-SONG-DO/A-SONG-XANH lớp crest (along), A-TAN-XA lớp arrows (twinkle), A-TROI-DONG-CO lớp clouds (bob), A-HOANG-HON lớp glint (twinkle). Hai cảnh có vòng shimmer đã khai motion theo lớp, đúng luật cảnh không trôi cả khối. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png trên hai nền và ghép thử 18 khung bằng hình thật theo box storyboard (ảnh ghép /tmp/ghep/ghep.png, đã gửi chủ dự án). Có 4 lỗi phát hiện và đã sửa trước khi chấm: dải màu lăng kính bị dồn góc nên xoè lại tới mép phải và đáy; Trái Đất A-KHI-QUYEN bị viewBox cắt thành cạnh thẳng ở 86% khung nên vẽ lại thành quả cầu trọn trong ô (R 210, người quan sát ở (300,120) = 50%/41,3% khung, đúng điểm cuối A-TIA-TRUA và A-TIA-CHIEU); Mặt Trời hoàng hôn quá nhỏ nên tăng r 84, nửa chìm đúng chân trời; chấm A-XANH-RUNG chìm trên nền xanh đậm nên thêm viền trắng. Sau khi sửa, ghép lại không còn vật xuyên nhau. Các chấm A-XANH-RUNG nằm dọc đúng đường tia chiều; tia đỏ A-TIA-DO và tia xanh A-XANH-TOE vào cùng một điểm trên trái. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Storyboard có 20 lượt vào/ra không ghi ease (vd. S01-01-a e4 fade, S02-02-a e3 fade, S03-01-a e2 fade). motion_defaults trong assets.yaml phủ hết: fade ease_out/ease_in, draw ease_in_out, pop back_out, scale_in ease_out, scale_out back_in; vòng bob/wiggle/pulse/shimmer sine_in_out. Chuyển động theo lớp: mây bob 2 px, chu kỳ 6 s; vệt nắng twinkle 0,6–1 trong 1,6 s; chấm sáng chạy dọc sóng mỗi 2,4 s / 1,4 s (sóng đỏ chậm hơn sóng xanh, đúng ý bước sóng). Chỉ along/rotate chạy tuyến tính liền mạch, vì bản chất là chuyển động đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính. Thay vòng 'flow' của storyboard (trôi xuống cả khối, sai với sóng ngang) bằng chấm sáng chạy dọc sóng. Thay 'pulse' làm mờ cả hình tán xạ bằng mũi tên sáng nhịp, phân tử đứng yên. Hình tán xạ đúng khoa học: 12 mũi đều quanh 360°, 8 xanh dài đậm và 4 đỏ/vàng ngắn mảnh, cho thấy mọi màu đều tán xạ nhưng xanh mạnh hơn. Không mũi xanh toé nào bắn ngược vào tia tới. Tia hoàng hôn đổi màu trắng → vàng → cam → đỏ đúng chiều đi, dẫn mắt tới người quan sát. |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Cả bộ phẳng, không gradient (trời chuyển sắc bằng dải phẳng), nét tròn (stroke-linecap/linejoin round trên mọi tia, sóng, mũi tên). Bóng đổ #5E270E 25% cho vật đứng riêng: lăng kính, phân tử lớn, cột, icon, nút. Mặt Trời dùng một hàm sun() chung cho A-MAT-TROI, A-TIA-TRUA, A-TIA-CHIEU, A-ICON-NGAY; mũi tên dùng hàm arrow() chung. Mức chi tiết đồng đều với video trước (cây tán tròn hai sắc, mây ba khối). |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 22 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 4 PNG linh vật RGBA nền trong suốt, 512 px (logo 1024 px). Ô linh vật lớn nhất là A-KHI-THAC-MAC/A-KHI-VUI, rộng 40% × 1080 = 432 px ≤ 512 px. Logo màn kết rộng 50% = 540 px ≤ 1024 px. Không phóng to quá cỡ file (ANI-A07 đạt). |
