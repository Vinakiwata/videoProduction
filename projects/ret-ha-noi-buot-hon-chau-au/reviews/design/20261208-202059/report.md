# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T20:20:59+07:00 · **Chốt:** 2026-12-08T20:21:01+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:cb38d1ee3eff` |
| `01_script/script.yaml` | `b66d601e90a8e4e1` |
| `00_brief/brief.yaml` | `da9425add207d555` |
| `@platforms` | `dir:8d37ce9cb705` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 49 đoạn kịch bản đều được phủ kín bởi 91 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 91 khung, 30 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 64 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 64 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube (video ngang) (trên 54 · dưới 120 · trái 96 · phải 96 px trên khung 1920×1080); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 33 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 91 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | 91 khung: mỗi khung chỉ có 1 cảnh phủ kín (e0, focal) + tối đa 1 nhãn góc trên trái 64 px; 3 khung phản ứng đổi focal sang Khỉ e7 (S01-04-c, S02-08-b, S07-03-c); màn kết focal nút ĐĂNG KÝ e1 có pulse. Xem storyboard.png: không khung nào có hai vật tranh nhau. Sửa 08/12: nhãn 84 px, Khỉ phản ứng 20% bề rộng (x 75, y 50) để đọc rõ trên điện thoại ngang. Khung 0 (S01-01-a, thumbnail) có chữ móc 130 px "12°C buốt hơn / 5°C?" hiện sẵn, kiêm ảnh bìa YouTube. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu lời: S02-04..06 hộp hơi nước lạnh ít bi (lời 'không khí càng lạnh càng chứa ít hơi nước'); S02-07 hai thanh dẫn nhiệt gần bằng nhau; S03-03/04 sợi len ẩm nước chiếm túi khí; S04-01/02 bản đồ áp cao Xi-bia → biển → Bắc Bộ; S05-05 chuyển nhà châu Âu → nhà Hà Nội đúng chỗ 'Ở Hà Nội'; S05-06 đồng hồ 24 giờ vs 30 phút. S02-03 dùng sơ đồ lớp khí quanh da (nhiệt rời da sang không khí) — khớp ý 'lấy nhiệt cơ thể nhanh hơn'. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | whoosh ở khung 0 khi cảnh Hà Nội vào; 'pop nhẹ' gắn đúng lúc nhãn từ khoá bật (at 0.05 đầu đoạn); pop khi Khỉ xuất hiện 3 lần; click khi nút ĐĂNG KÝ pop. DSN-A09 pass (≤ 5 SFX/10 s). |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | 24 asset kind scene mô tả phong cảnh thật màu tự nhiên trong scene_palette (cầu sắt mưa phùn, phố châu Âu nắng, nội thất hai nhà); sơ đồ (hộp hơi nước, thanh, 24 giờ, 3 lớp) trên nền xanh đậm #0B3D91 theo brand.style; chữ trên tấm nền text_plate; Khỉ PNG 3 phản ứng + kết. DSN-A05/A06 pass. Cảnh địa danh vẽ lại có biểu tượng nhận ra ngay: Hồ Gươm – Tháp Rùa, cầu Long Biên dầm thép, tháp Eiffel, nhà mái dốc có tuyết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Nhãn là từ khoá ≤ 7 từ, không chép câu: '12°C', 'ít hơi nước', 'nước chiếm chỗ túi khí', 'nhiệt độ cảm nhận', '12°C × 24 giờ vs 5°C × 30 phút', 'khô, ấm, chắn gió'. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Cảnh là SVG phẳng tĩnh + camera zoom/pan CSS, enter pop/fade/scale_in, loop bob/pulse — đều có trong schema và player hiện có; không cần quay thật hay 3D. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo nền tảng, không nhân vật có bản quyền; cầu sắt và phố châu Âu là cảnh chung chung tự vẽ; nút ĐĂNG KÝ tự thiết kế; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Sửa theo góp ý chủ dự án 08/12 (hình giật, rối mắt): camera chỉ zoom_in chậm ở khung đầu mỗi cảnh mới, các khung nối tiếp cùng cảnh để static (55/91 khung) nên không còn đổi hướng zoom/lia mỗi 3–4 s; thay đổi giữa khung đến từ nhãn từ khoá và cảnh mới; khung dài nhất 4,2 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng đối tượng dùng cùng asset: A-BANG cho mọi lần quay về bảng điều tra (S01-04, S02-08, S06-05, S07-01/02); A-HN-MUA cho Hà Nội (S01-01, S01-03, S02-01-b, S06-01-b); A-HOP-HOI liên tục S02-04..06; nhãn luôn góc trên trái, Khỉ luôn góc dưới phải. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-04-c:tham-hoi, S02-08-c:ngac-nhien, S07-03-c:ngau) và có mặt ở cảnh kết S08-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S08-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.3% chiều cao), hiện khoảng 7.3 giây (ước; timeline kiểm lại bằng mốc thật). |
