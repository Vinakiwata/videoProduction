# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** sang-cao-hon
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T12:25:44+07:00 · **Chốt:** 2026-12-08T12:25:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:13975fd0e27d` |
| `01_script/script.yaml` | `b8fc8e8c51496bf2` |
| `00_brief/brief.yaml` | `e572e2c612345a6a` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 11 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 16 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 23 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 23 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 12 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 15 khung, mỗi khung một điểm nhìn chính: bạn nhỏ đứng sát thước đo, vạch vàng trên đầu (móc); buổi tối đỉnh đầu dưới vạch; cột sống hiện mờ trên lưng; đĩa bị ép; hai cột sống sáng/tối; bạn nhỏ ngủ; đĩa phồng lại; cột giờ đầu; đo cùng giờ cạnh đồng hồ; câu hỏi bình luận; thìa và đũa; logo kết. Khỉ và bong bóng không che mặt bạn nhỏ. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: sáng/tối chênh trên thước đo (SRC1, SRC2); đĩa đệm giữa các đốt sống (SRC2, SRC3); sức nặng ép nước ra khỏi đĩa (SRC4, SRC5); cột sống tối thấp hơn sáng (SRC2, SRC1); ngủ thì đĩa hút nước phồng lại (SRC5, SRC1); cột giờ đầu cao hơn phần còn lại — 54% (SRC1); đo cùng giờ (SRC6). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02-b; pop Khỉ vui S04-01-a; click nút THEO DÕI. Không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; bạn nhỏ đứng vẽ mới theo kiểu chủ dự án duyệt 08/12 (tay áo, cẳng tay đầy đặn, bàn tay nhỏ không kẻ vạch), đầu dùng chung head() của kênh; cột sống sơ đồ đơn giản (đốt trắng, đĩa vàng) không giống X-quang thật; sơ đồ 4 màu kênh trên nền xanh đậm; cảnh dùng scene_colors. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá: câu móc 'sáng cao hơn tối' trùng tựa đề, 'tối: hụt gần 2 cm', 'thủ phạm: đĩa đệm', 'sức nặng ép nước ra', 'cộng lại: cả xăng ti mét', 'ngủ: đĩa đệm phồng lại', 'giờ đầu: hụt hơn một nửa', 'đo cùng một giờ', 'tối nay đo, sáng mai đo', '… mm?', 'tập sau: thìa lạnh hơn đũa?'; nhãn loạt 'Bí mật cơ thể #2' ở khung 0; nhãn AI ở màn kết. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (12 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: bạn nhỏ thở bob 3 s, chữ z nhấp nháy, mũi tên ép nhún, giọt nước lắc, cột nhún; vào bằng ease_out/back_out, không tuyến tính. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ hoạt hình của kênh, phòng ngủ, thước đo, sơ đồ cột sống, thìa và đũa, nút THEO DÕI tự thiết kế; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 35,1 s (4,71 âm tiết/giây), 15 khung, không khung nào quá 5 s (dài nhất 3,9 s); 9,4 giây đầu đổi hình mỗi 1,4–1,7 s và luôn ở cảnh phòng có bạn nhỏ; sau đó xen kẽ sơ đồ và cảnh thật (bài học video mây: không quá 2 sơ đồ liền nhau) — cảnh ngủ ở 15 s, cảnh đo ở 22,3 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một phòng, một thước đo, cùng chỗ đứng sáng ↔ tối (cắt cứng); cột sống hiện trên lưng cùng tư thế; crossfade khi sang sơ đồ; trên xuống dưới (sức nặng ép xuống, đỉnh cột hạ xuống). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:ngac-nhien, S03-03-a:doc-sach, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S04-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.2 giây (ước; timeline kiểm lại bằng mốc thật). |
