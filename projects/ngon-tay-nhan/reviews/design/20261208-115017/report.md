# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T11:50:17+07:00 · **Chốt:** 2026-12-08T11:50:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:2165f288407b` |
| `01_script/script.yaml` | `23a0e93ad3698934` |
| `00_brief/brief.yaml` | `ac802a6bdd202382` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 11 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 15 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 26 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 26 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 15 khung, mỗi khung một điểm nhìn chính: bàn tay nhăn vẫy của bạn nhỏ, hai bàn tay so sánh, mặt cắt đầu ngón, bàn tay nhúng chậu nước + kính lúp, bàn tay nhặt bi khỏi chậu + bánh xe gai, hai bảng kết quả, mây + voi, logo kết. Khỉ và nhãn không che tay/chậu. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: tay đứt thần kinh vẫn phẳng (SRC1, SRC4); đầu ngón phồng bị gạch (bác bỏ thẩm thấu); mặt cắt mạch máu co, thịt xẹp, da nhăn (SRC4/SRC5); phép thử ngâm tay của bác sĩ — bàn tay nhúng chậu thật (SRC5); nhặt bi ướt khỏi chậu, bánh xe gai (SRC2, Kareklas 2013); hai bảng 2013 tích / 2014 bằng nhau (SRC3 Haseleu). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02-b; pop Khỉ vui S04-01-a; click nút THEO DÕI. Không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ. Theo góp ý chủ dự án 08/12 (hình tay 'cứng như robot', 'chưa thực, gây ghê sợ'): vẽ lại bàn tay kiểu hoạt hình tròn trịa — ngón mập đầu tròn, không viền tối, không chỉ tay; nếp nhăn chỉ 3 vạch màu da nhạt #E3BC78; bỏ dấu X cắt ở cổ tay (không gợi vết thương), dây thần kinh đứt thể hiện bằng chấm vàng → chấm xám; tay luôn nối với cánh tay/áo, không có bàn tay rời. Sơ đồ mặt cắt dùng 4 màu kênh; cảnh dùng scene_colors. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá: câu móc trùng tựa đề, 'đứt dây thần kinh: vẫn phẳng lì', 'da ngấm nước phồng lên?', 'thần kinh ra lệnh: mạch máu co lại', 'thịt xẹp, da nhăn', 'phép thử của bác sĩ', 'nhặt đồ ướt nhanh hơn?', 'còn đang tranh luận', 'ngâm mấy phút thì nhăn?', 'mây nặng 100 con voi'; nhãn loạt 'Bí mật cơ thể #1' ở khung 0; nhãn AI ở màn kết. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (11 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: tay vẫy bob 2,4 s biên độ 7, bạn nhỏ thở bob 3,2 s, bong bóng rise, giọt nước fall, tín hiệu thần kinh along; vào bằng ease_out/back_out, không tuyến tính. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ hoạt hình của kênh, bàn tay, sơ đồ, lốp xe không hãng, nút THEO DÕI tự thiết kế; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 34,8 s (4,58 âm tiết/giây), 15 khung, không khung nào quá 5 s (dài nhất S03-02-a 4,4 s); 10 giây đầu đổi hình mỗi 1,1–2,2 s và ở trong cảnh có nhân vật tới 10,2 s (sơ đồ đầu tiên S02-02-b). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một bạn nhỏ, một phòng tắm; cảnh rộng bồn tắm ↔ cận hai bàn tay cắt cứng trong 10 giây đầu; cùng mặt cắt trước/sau ngâm; crossfade khi đổi ý; trên xuống dưới. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:ngac-nhien, S03-01-a:doc-sach, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S04-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.2 giây (ước; timeline kiểm lại bằng mốc thật). |
