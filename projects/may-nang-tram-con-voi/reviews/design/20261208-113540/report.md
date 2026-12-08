# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T11:35:40+07:00 · **Chốt:** 2026-12-08T11:35:41+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:a34455591490` |
| `01_script/script.yaml` | `023c3c100940e8f0` |
| `00_brief/brief.yaml` | `ca7311ab2cc657c0` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 11 đoạn kịch bản đều được phủ kín bởi 14 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 14 khung, 15 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 24 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 24 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 14 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 14 khung, mỗi khung một điểm nhìn chính: bạn nhỏ chỉ lên mây (móc), mây khổng lồ có bóng voi trên đầu, khối 1 km quanh mây, 100 con voi trên đồng cỏ, kính lúp giọt mây/sợi tóc, giọt rơi cạnh thước, khí ấm đẩy lên, triệu giọt thành hạt mưa, câu hỏi bình luận, thước đo tập sau, logo kết. Bong bóng bình luận và số '500 tấn' không che mặt bạn nhỏ. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: khối 1 km chứa 500 tấn nước (SRC1, SRC2); 500 : 5 = 100 voi (SRC3); giọt mây nhỏ hơn sợi tóc (SRC5, SRC7); rơi khoảng 1 cm/giây cạnh thước, như bụi trong nắng (SRC4, SRC7); khí ấm đi lên giữ giọt (SRC4, SRC6); vòng giọt nhỏ chụm thành một hạt mưa (SRC6). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02-b; pop Khỉ vui S04-01-a; click nút THEO DÕI. Không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; bạn nhỏ dùng chung hàm figure()/head() của kênh, tay ngắn có tay áo theo kiểu chủ dự án duyệt 08/12; voi hoạt hình xám thân thiện; sơ đồ 4 màu kênh trên nền xanh đậm; cảnh dùng scene_colors. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá: câu móc trùng tựa đề, 'vẫn lơ lửng trên đầu bạn', 'mây 1 km: 500 tấn nước', '500 : 5 = 100 voi', 'nhỏ hơn sợi tóc', 'rơi 1 cm mỗi giây', 'khí ấm đẩy lên', '1 triệu giọt = 1 hạt mưa', 'mây bạn thấy nặng mấy con voi?', 'sáng cao hơn tối 2 cm'; nhãn loạt 'Khổng lồ mà vẫn… #3' ở khung 0; nhãn AI ở màn kết. Không dùng ký tự ngoài font (bỏ ³, ≈). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (11 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: mây trôi bob 4 s, bạn nhỏ thở 3,2 s, giọt rơi rất chậm (fall 12 s), khí ấm rise, hạt mưa fall, giọt nhỏ bob; vào bằng ease_out/back_out, không tuyến tính. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ hoạt hình của kênh, voi, mây, thước, kính lúp, nút THEO DÕI tự thiết kế; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 36,8 s (4,58 âm tiết/giây), 14 khung, không khung nào quá 5 s (dài nhất S03-02-a và S03-03-a 4,0 s); 11,6 giây đầu đổi hình mỗi 1,4–2,0 s và luôn có nhân vật (bạn nhỏ hoặc đàn voi) trong cảnh thật trước khi sang sơ đồ đầu tiên ở 11,6 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một sân cỏ, một đám mây xuyên suốt 4 cảnh thật (rộng ↔ cận cắt cứng); cùng mây khi thêm khối 1 km và đàn voi; crossfade khi sang sơ đồ; trên xuống dưới (mây trên, mặt đất dưới; khí đi lên, mưa rơi xuống). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:ngac-nhien, S03-01-a:doc-sach, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S04-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.3 giây (ước; timeline kiểm lại bằng mốc thật). |
