# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-09T08:49:28+07:00 · **Chốt:** 2026-12-09T08:49:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:1e6f506fbf05` |
| `01_script/script.yaml` | `ba5191384034280c` |
| `00_brief/brief.yaml` | `b61098446bcb99b8` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 13 đoạn kịch bản đều được phủ kín bởi 13 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 13 khung, 17 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 17 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 17 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 5 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 13 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/vg/ghep.png) đủ 13 khung, mỗi khung một điểm nhìn chính: áp phích lưỡi bốn vùng (móc, chiếm gần nửa khung), cận mặt bạn nhỏ lè lưỡi chạm thìa đường, lưỡi đầy chấm nụ vị giác, nụ vị giác năm múi, phòng thí nghiệm 1901, biểu đồ bốn đường gần phẳng, sách 1942, bàn thử vị 1974, bong bóng 'ngọt!', cáp đáy biển, màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: bản đồ bốn vùng (SRC4); đường ở cuống lưỡi vẫn ngọt (SRC3); chấm nụ vị giác khắp lưỡi (SRC1, SRC3); năm loại tế bào trong nụ (SRC2); đo quanh mép lưỡi 1901 (SRC4); bốn đường gần phẳng = chênh lệch nhỏ (SRC1, SRC3); sách 1942 vẽ lại thành vùng (SRC4, SRC3); thử vị khắp lưỡi 1974 (SRC5). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02; pop Khỉ thắc mắc S02-04 (móc giữa bài); pop Khỉ vui S04-01; click nút THEO DÕI. Không quá 5 trong 10 giây, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; bạn nhỏ dùng chung head()/figure() kiểu chủ dự án đã duyệt (không vẽ bàn tay cận); cảnh dùng scene_colors; sơ đồ ≤ 4 màu nhận diện trên nền #0B3D91; không quá 2 sơ đồ liền nhau (S02-02, S02-03 rồi cảnh; S03-02, S03-03 rồi cảnh). |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, khung 0 theo luật mới: 'bản đồ vị giác sai!' 4 từ 80 px; các chữ khác ≤ 5 từ ở 72 px, nhãn vùng 'đắng', 'ngọt' 48 px trên áp phích; mọi chữ trên tấm nền xanh đậm, trong vùng an toàn (DSN-A05/A07/A08 đạt). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (6 cảnh _src/canh.py, 7 hình ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: bạn nhỏ thở (bob), lấp lánh nhấp nháy, giọt nước rơi, chấm nụ vị nhấp nháy, nụ vị nhún, đường biểu đồ nhún, xung trên cáp nhấp nháy; vào bằng scale_in/pop/fade có ease. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: lưỡi, áp phích, bạn nhỏ, nhà khoa học, thìa, cốc, nụ vị giác, sách, cáp, nút THEO DÕI tự vẽ; linh vật của kênh; không người thật, không thương hiệu. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 4,73 âm tiết/giây (tổng khoảng 39 s), 13 khung, không khung nào quá 5 s; 10 giây đầu ở cảnh có nhân vật với 4 lần đổi hình (2,0–3,0 s, ngắn nhất có thể vì luật thời gian đọc chữ); móc giữa bài 'từ đâu?' ở khoảng 13,4 s, trả lời ở S03-03 (khoảng 21–25,7 s, sau nhịp thở khoảng 25 s). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một lớp học và một áp phích lưỡi xuyên suốt (khung 0, S02-01, S02-04), một bạn nhỏ tóc búi với thìa đường (S01-02, S04-01); cắt cứng ở 10 giây đầu, crossfade khi đổi ý; thời gian đi một chiều 1901 → 1942 → 1974. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-a:ngac-nhien, S02-04-a:tham-hoi, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
