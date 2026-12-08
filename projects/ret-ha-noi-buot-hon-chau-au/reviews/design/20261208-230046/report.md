# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T23:00:46+07:00 · **Chốt:** 2026-12-08T23:01:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:160c21f02f54` |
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
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Tờ mobile.png (64 khung) của bản vừa render: mỗi khung một cảnh phủ kín + một nhãn 84 px góc trên trái; Khỉ chỉ hiện ở 3 khung phản ứng và màn kết; khung 0 có chữ móc 130 px. Không khung nào có hai vật tranh nhau. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Đối chiếu lời từng cảnh trên tờ mobile.png: S02-03 'nước dẫn nhiệt tốt hơn không khí… nhiều hơi nước' nay dùng hộp hơi nước A-HOP-HOI (trước là cảnh gió thổi người — lệch nghĩa, đã sửa); S03 người áo len + kính lúp khớp 'túi khí'/'nước chiếm chỗ'; S04-01/02 núi tuyết → gió qua biển → Hà Nội khớp 'gió mùa Đông Bắc… nhặt hơi ẩm'; S04-03 hai người, gió thổi quầng ấm khớp 'nhiệt độ cảm nhận'; S05-06 hai thanh 24 giờ khớp '12 độ suốt 24 giờ'. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | SFX chỉ gắn sự kiện enter: whoosh khung 0, pop nhẹ khi nhãn bật, pop khi Khỉ hiện, click ở nút ĐĂNG KÝ; DSN-A09 pass. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Cảnh vẽ màu scene_colors, có biểu tượng nhận ra ngay (Tháp Rùa, cầu Long Biên, Eiffel, nhà tuyết); sơ đồ trên nền xanh đậm; chữ trên tấm nền; không dùng bản đồ (theo yêu cầu chủ dự án 08/12). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Nhãn là từ khoá ngắn: 'độ ẩm trên 85%', 'nước chiếm chỗ túi khí', 'nhiệt độ cảm nhận', '12°C × 24 giờ vs 5°C × 30 phút', 'khô, ấm, chắn gió'. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Cảnh SVG phẳng + zoom_in CSS + bob/twinkle/fall/rotate có sẵn trong player; vừa render được toàn bộ (video_silent 305 s). |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo nền tảng, không nhân vật có bản quyền, không bản đồ; địa danh vẽ tự do; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Camera zoom_in chậm ở khung đầu mỗi đoạn lời, khung nối tiếp static (39/91) — không đổi hướng; khung dài nhất 4,2 s; QC trước đo đoạn tĩnh dài nhất 7,0 s (màn kết). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Cùng đối tượng dùng cùng asset (A-BANG cho bảng thủ phạm, A-HN-MUA cho Hà Nội, A-HOP-HOI liền S02-03..06); nhãn luôn góc trên trái, Khỉ góc dưới phải; cùng một kiểu người vẽ cho mọi cảnh. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-04-c:tham-hoi, S02-08-c:ngac-nhien, S07-03-c:ngau) và có mặt ở cảnh kết S08-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S08-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.3% chiều cao), hiện khoảng 7.3 giây (ước; timeline kiểm lại bằng mốc thật). |
