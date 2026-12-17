# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** sao-bien
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-17T21:04:27+07:00 · **Chốt:** 2026-12-17T21:04:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:9e47126e01ea` |
| `02_design/storyboard.yaml` | `57fdb81eead64e71` |
| `05_timeline/timeline.yaml` | `b07ee30840d565d7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 24 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 20 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 2 màu/hình (≤ 4); 19 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 16 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 64 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 1 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 4 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | assets_preview.png có đủ 24 hình đúng mã storyboard: 19 cảnh A-MO…A-HAI-SAM (hải sâm nâu sần phun chùm sợi trắng về phía con cua, thay cảnh ếch), nút THEO DÕI, 3 biểu cảm Khỉ và logo; animation lint SẠCH. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Xem từng ô ở hai nền: sao biển vẽ lại giống thật theo góp ý chủ dự án — năm cánh thon dần có mép đỏ sẫm, sống cánh cam, ba hàng gai sần có bóng, tấm lọc nước trên đĩa giữa; mặt dưới có miệng giữa và hai hàng chân ống mỗi rãnh. Khi ôm vẹm vẽ nhìn chếch (dẹt 50%) nên vẫn rõ hình ngôi sao. Vẹm xanh đen có vân, thịt cam, cơ khép vỏ đỏ nằm trong vỏ. Không vỡ nét hay méo. |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Chuyển động lớp: bob amp = px dọc, ax = px ngang; mọi lớp dùng ax 0 trừ dây kéo co (14), sao biển kéo co (10) và con cua lùi (10) để giật qua lại có chủ ý. Dạ dày khung 0 phập phồng amp 10; chân ống co 12–16 px; chuỗi chấm chảy amp 24–30. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi cảnh 2–3 lớp động có phân cấp: vật mang nghĩa (dạ dày, chân ống, cơ vẹm nhấp nháy, vạch sáng khe, chấm chảy) động mạnh hơn sao biển nền (amp 4–8). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Đồng bộ phong cách các tập trước: phẳng có khối, gradient giữa các màu cảnh đã duyệt (≤ 16 màu mỗi cảnh, đã bỏ gradient thừa), nét tròn; Khỉ là PNG gốc của kênh. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | SVG vector viewBox 540×960 cho cảnh; nút viewBox riêng; Khỉ PNG 512 px đặt ≤ 44% chiều cao. |
