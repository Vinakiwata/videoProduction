# Báo cáo kiểm duyệt — Hoạt ảnh 2D

- **Dự án:** diem-mu
- **Công đoạn:** `animation` · checklist "Kiểm duyệt hoạt ảnh 2D" v4
- **Bắt đầu:** 2026-12-03T08:16:43+07:00 · **Chốt:** 2026-12-03T08:16:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

13 mục: 13 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `06_animation` | `dir:09dc6e13d552` |
| `02_design/storyboard.yaml` | `5abd22c1ed9ebacb` |
| `05_timeline/timeline.yaml` | `d13ca16e91ff8700` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| ANI-A01 | Cấu trúc | Đủ hình cho mọi asset của storyboard, mỗi hình có nguồn và giấy phép | Chặn | auto | ✅ Đạt | 35 hình đủ file, có nguồn và giấy phép, khớp thư viện storyboard. |
| ANI-A02 | Kỹ thuật | SVG hợp lệ — có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font | Chặn | auto | ✅ Đạt | 30 file SVG hợp lệ, có viewBox, không ảnh/script/nguồn ngoài, chữ đúng font. |
| ANI-A03 | Nhận diện | Icon/chữ/nút chỉ dùng màu nhận diện (≤ 4 màu); cảnh chỉ dùng bảng màu cảnh đã duyệt (≤ 16 màu) | Nghiêm trọng | auto | ✅ Đạt | Icon/chữ/nút chỉ dùng màu nhận diện, nhiều nhất 4 màu/hình (≤ 4); 7 cảnh dùng màu tự nhiên đã duyệt, nhiều nhất 14 màu/cảnh (≤ 16). |
| ANI-A04 | Kỹ thuật | Có đủ các lớp tách để làm chuyển động | Chặn | auto | ✅ Đạt | 68 lớp khai báo đều có trong file SVG. |
| ANI-A05 | An toàn thị giác | Không nhấp nháy nhanh — chu kỳ sáng/tối ≥ 0,4 giây (WCAG 2.3.1) | Chặn | auto | ✅ Đạt | 12 vòng lặp sáng/tối đều có chu kỳ ≥ 0.4s (≤ 2.5 lần/giây). |
| ANI-A06 | Cấu trúc | Tờ xem trước khớp các file SVG hiện tại | Nhẹ | auto | ✅ Đạt | Tờ xem trước khớp các file SVG hiện tại. |
| ANI-A07 | Thương hiệu | Linh vật PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file | Nghiêm trọng | auto | ✅ Đạt | 5 hình linh vật: PNG nền trong suốt, trùng bản gốc của kênh, không phóng to quá cỡ file. |
| ANI-C01 | Độ phủ | Mọi hoạt ảnh trong storyboard đã có, đúng mã cảnh | Chặn | Claude | ✅ Đạt | Storyboard dùng 35 asset ở 57 chỗ (26 khung). assets.yaml đủ 35 mục (animation sync): 30 SVG vẽ bằng _src/ve_hinh.py và canh.py (7 cảnh: ảnh bìa, phòng học, khung cảnh nhìn thấy, trời đêm, phòng xưa, đại sảnh, đáy biển; 23 sơ đồ/lớp phủ/icon/tấm thử/nút), 5 PNG linh vật chép từ kênh. 24 asset có chuyển động theo lớp: chấm sáng chạy dọc tia sáng, sợi dây thần kinh, dây điện máy ảnh; võng mạc, đĩa nhạt, chỗ mù, chín Mặt Trăng, chấm mù, tia phủ, đoạn nối vàng nhấp nháy; cây cọ quét; điện thoại gợi ý trượt qua lại; kim đồng hồ quay; mây, cây, rèm lay; bạch tuộc dập dềnh, rong lay, bong bóng nổi; nến lung linh, quầng sáng; đèn chùm. Ảnh bìa tĩnh (đúng luật khung 0); tấm thử, dấu cộng, chấm tròn cố ý đứng yên để phép thử chính xác. |
| ANI-C02 | Chất lượng hình | Không lỗi hình — không vỡ nét, chi tiết thừa, vật thể xuyên nhau, hình méo | Chặn | Claude | ✅ Đạt | Đã xem assets_preview.png (35 hình, hai nền) và ghép thử cả 26 khung bằng hình thật theo box storyboard, có tấm nền chữ và khung vùng an toàn (/tmp/sx_ghep.png, cắt cỡ lớn khung phép thử /tmp/crop_t.png). Kính lúp soi đúng mắt bạn nhỏ (EYE_R tính từ figure()); mảng tối và cây cọ đúng chỗ mù POV_SPOT trên kệ sách; hai mẩu giấy đúng khoảng tường trống (PAPER_L/PAPER_R, mẩu phải thấp hơn); vòng khoanh điểm mù trùng chỗ dây chui ra (cùng viewBox 600×700); tia phủ đi từ mắt này tới chấm mù của mắt kia; tấm thử viewBox 600×415 khớp tỉ lệ ô, dấu cộng và chấm nằm gọn trong tấm, cách nhau 63 % bề ngang; cọ nhỏ đúng chỗ chấm vừa biến mất. Dải chữ ảnh bìa nằm trong vùng an toàn (x 34–454, chữ 52/43 px) — bản đầu chữ MỘT LỖ THỦNG? chạm mép phải, lấn vùng nút nền tảng, phát hiện khi thu ảnh bìa về 108×192. Đường chấm sáng ghi data-flow rỗng nên cỡ lấy từ motion (r 8–12). |
| ANI-C03 | Chất lượng chuyển động | Chuyển động tự nhiên (easing, có đà, có quán tính), không tuyến tính cứng | Nghiêm trọng | Claude | ✅ Đạt | Các lượt vào không ghi ease (chủ yếu fade của nhãn) được motion_defaults (chép từ hồ sơ đã duyệt của kênh) phủ hết: fade ease_out, pop back_out, draw ease_in_out, scale_in/wipe ease_out; lượt ra (mảng tối, chấm tròn, mẩu giấy) ghi ease_in; vòng bob/pulse sine_in_out; không chuyển động tuyến tính cứng ngoài kim đồng hồ quay, bong bóng nổi và chấm sáng chạy dọc đường — vốn là chuyển động đều. |
| ANI-C04 | Truyền đạt | Hoạt ảnh dễ hiểu, không gây hiểu sai hay rối mắt | Chặn | Claude | ✅ Đạt | Mỗi khung có một chuyển động chính có nghĩa (render đầu đo được 3 đoạn tĩnh ≥ 4 s: đã thêm quầng và vòng nét đứt xanh đậm quay, nhấp nháy quanh dấu cộng — xa chấm tròn, nhắc nhìn dấu cộng; tia phủ to và đậm hơn, chấm mù và dấu tích nhảy rõ hơn; quầng nến to hơn, nhấp nháy về 0): kính lúp hiện đĩa nhạt nhấp nháy (chỗ mù trong mắt); mây, cây, rèm, kim đồng hồ (thế giới bình thường); mảng tối mờ đi khi cây cọ quét (não tô); chấm sáng đi qua giác mạc tới võng mạc; chấm sáng xuyên lớp dây rồi mới tới tế bào (dây nằm trước); chấm trắng chạy dọc sợi dây về bó (một triệu sợi chui ra); vòng khoanh chỗ không có tế bào nhấp nháy (điểm mù); chấm chạy dọc dây điện qua lỗ cảm biến (máy ảnh); chín Mặt Trăng nhấp nháy (to cỡ nào); chấm mù và tia phủ (hai mắt che nhau); đoạn nối vàng sáng lên (đường thẳng vẫn liền); điện thoại gợi ý trượt về phía mặt (cách thử); chấm tròn mờ đi (biến mất); cọ nhỏ quét (tô màu nền); nến lung linh (phòng xưa); mẩu giấy phải mờ đi (thí nghiệm Mariotte); bạch tuộc dập dềnh, dấu tích nhảy (không có điểm mù); khung tranh và cọ (bức tranh não vẽ). |
| ANI-C05 | Nhận diện | Đúng phong cách nét trong bộ nhận diện (màu đã đo tự động) | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, không gradient, nét tròn ở tia, dây, đường. Hình lặp lại dùng chung hàm: figure()/head()/face() cho mọi bạn nhỏ; khung_nhin() một bố cục cho 4 khung; tree(), cloud(), books(), plant() cho cảnh; brush() cho ba cây cọ; star4() cho mọi tia lấp lánh; pol()/fan() cho sơ đồ mắt; flow() cho mọi đường chấm sáng (DOT dùng chung tham số); bubble() cho bình luận. Icon/sơ đồ ≤ 4 màu nhận diện (ANI-A03 đạt); cảnh trong scene_colors. |
| ANI-C06 | Kỹ thuật | Vector hoặc độ phân giải đủ cho 1080p, nền trong suốt khi cần chồng lớp | Nghiêm trọng | Claude | ✅ Đạt | 30 SVG vector thuần (ANI-A02 đạt). Cảnh vẽ trên 540×960 rồi phóng lên 1080×1920, không vỡ. 5 PNG linh vật RGBA 512 px (logo 1024 px). Ô linh vật lớn nhất rộng 26% × 1080 = 281 px ≤ 512 px; logo màn kết 540 px ≤ 1024 px (ANI-A07 đạt). |
