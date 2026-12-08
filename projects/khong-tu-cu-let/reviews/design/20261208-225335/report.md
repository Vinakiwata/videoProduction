# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** khong-tu-cu-let
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T22:53:35+07:00 · **Chốt:** 2026-12-08T22:53:37+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:fadcdd7b75a0` |
| `01_script/script.yaml` | `6eb7e7e750453b28` |
| `00_brief/brief.yaml` | `71f17b0edbd28ef5` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 11 đoạn kịch bản đều được phủ kín bởi 13 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 13 khung, 14 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 16 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 16 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 13 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 10 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 13 khung, mỗi khung một điểm nhìn chính: cận bàn tay + lông vũ lớn (móc, vật gây tò mò chiếm khoảng 60% khung theo luật mới 08/12); bạn nhỏ tự cù mặt tỉnh bơ; não có tiểu não vàng; tín hiệu lớn thành nhỏ; bạn bè cù thì cười; rô bốt cù lòng bàn tay; đồng hồ 0,2 giây; câu hỏi bình luận; lưỡi bị gạch; logo kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: tự cù không nhột (SRC2, SRC3); tiểu não phía sau đoán trước (SRC1, SRC4); cảm giác bị làm nhẹ (SRC1, SRC2); người khác cù thì nhột thật (SRC1, SRC5); rô bốt cù và chậm 0,2 giây thì nhột lại — cột nhột tăng dần theo độ trễ (SRC3); não lọc bớt (SRC4, SRC5). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02-b; pop Khỉ vui S04-01-a; click nút THEO DÕI. Không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; bàn tay dùng chung hand() kiểu chủ dự án đã duyệt (ngón thon có khớp, tay áo cam); bạn nhỏ và bạn bè dùng figure() của kênh; rô bốt vẽ thân thiện; sơ đồ 4 màu kênh trên nền xanh đậm; cảnh dùng scene_colors. Không nhãn AI theo quyết định chủ dự án 08/12/2026. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, áp dụng luật khung 0 mới (≤ 5 từ, ≥ 72 px): 'không tự cù lét được!' 80 px; 'thử ngay: cù lòng bàn tay', 'tiểu não đoán trước', 'cú cù của bạn bị làm nhẹ', 'người khác cù: nhột thật!', móc giữa bài 'rô bốt cù thì sao?', 'chậm 0,2 giây: nhột trở lại!', 'não lọc bớt đụng chạm', 'bạn tự cù được không?', 'được!', 'tập sau: vị giác?'; nhãn loạt 'Não bạn đang lừa bạn #3' ở khung 0. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (10 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: lông vũ quét qua lại trên lòng bàn tay, bạn nhỏ thở, bạn nhỏ cười rung nhẹ, xốp rô bốt cù qua lại, sóng tín hiệu nhún, cột nhột nhún, bong bóng suy nghĩ nhún; vào bằng ease_out/back_out, không tuyến tính. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bàn tay, lông vũ, bạn nhỏ, sofa, rô bốt, não, lưỡi, nút THEO DÕI tự vẽ; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo giọng thật (4,73 âm tiết/giây, tổng 34,0 s), 13 khung, không khung nào quá 5 s; khoảng 8 giây đầu đổi hình mỗi 1,3–1,9 s ở cảnh bàn tay/bạn nhỏ; móc giữa bài ở khoảng 15 s ('rô bốt cù thì sao?'), trả lời khoảng 18 s; không quá 2 sơ đồ liền nhau. DSN-A07 SẠCH với tốc độ đọc thật. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một sofa, một bạn nhỏ, một bàn tay áo cam xuyên suốt; cận ↔ rộng cắt cứng ở 10 giây đầu; crossfade khi đổi ý; tín hiệu đi từ lớn xuống nhỏ. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:ngac-nhien, S03-03-a:doc-sach, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
