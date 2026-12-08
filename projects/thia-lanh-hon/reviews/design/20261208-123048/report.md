# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T12:30:48+07:00 · **Chốt:** 2026-12-08T12:30:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:f95061ba778e` |
| `01_script/script.yaml` | `291312dc88ceed22` |
| `00_brief/brief.yaml` | `02ad116e595ffbfa` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 11 đoạn kịch bản đều được phủ kín bởi 13 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 13 khung, 15 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 18 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 18 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 13 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 11 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 13 khung, mỗi khung một điểm nhìn chính: bạn nhỏ bên bàn ăn có thìa và đũa (móc); hai bàn tay chạm thìa (vạch lạnh) và đũa; hai nhiệt kế vạch bằng nhau; cận bàn tay hơi ấm bốc lên; mũi tên hơi ấm từ tay sang đồ vật; cận ngón trên thìa (hơi ấm chạy đi); cận ngón trên đũa (quầng ấm ở yên); nắng gắt sóng nóng trên thìa; câu hỏi bình luận; lông vũ tập sau; logo kết. Khỉ không che thìa, đũa hay bàn tay. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: thìa và đũa ở cùng nhiệt độ phòng — hai nhiệt kế bằng nhau (SRC2, SRC4); da chỉ biết mình mất nhiệt — hơi ấm bốc khỏi đầu ngón (SRC3, SRC4); hơi ấm chảy từ tay sang (SRC2); sắt kéo hơi ấm nhanh, da lạnh (SRC1, SRC3); gỗ giữ hơi ấm ở yên (SRC1, SRC4); nắng gắt thìa nóng hơn (SRC1, SRC2). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn hành động: whoosh khung móc lúc lời vào; pop Khỉ ngạc nhiên S01-02-b; pop Khỉ vui S04-01-a; click nút THEO DÕI. Không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn, bóng nhẹ; bàn tay dùng chung hand() theo kiểu chủ dự án đã duyệt 08/12 (ngón thon có khớp, tay áo cam, không bàn tay rời); hơi ấm vẽ bằng quầng cam mờ và sợi hơi, không chấm trên da (tránh trông như vết); thay sơ đồ 'ngón tay hình ống' bằng cảnh cận bàn tay thật; sơ đồ tập sau 4 màu kênh trên nền xanh đậm; cảnh dùng scene_colors. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá: câu móc 'thìa và đũa lạnh như nhau' trùng tựa đề, 'thìa lạnh hơn?!', 'cùng nhiệt độ phòng', 'da chỉ biết: mất nhiệt nhanh hay chậm', 'hơi ấm: tay sang đồ vật', 'sắt: kéo hơi ấm thật nhanh', 'gỗ: hơi ấm ở yên', 'nắng gắt: thìa nóng hơn', 'tay bạn có bị lừa không?', 'bị lừa!', 'tập sau: tự cù lét?'; nhãn 'thìa sắt', 'đũa gỗ'; nhãn loạt 'Não bạn đang lừa bạn #2' ở khung 0; nhãn AI ở màn kết. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (11 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; chuyển động mềm: bạn nhỏ thở bob 3 s, vạch lạnh nhấp nháy, hai bàn tay trôi nhẹ, mũi tên hơi ấm nhún, chấm hơi ấm chạy dọc thìa, quầng ấm nhấp nháy, sóng nóng lượn; vào bằng ease_out/back_out, không tuyến tính. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ, bàn tay, thìa, đũa, nhiệt kế, lông vũ, nút THEO DÕI tự vẽ, không thương hiệu; linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 35,7 s (4,71 âm tiết/giây), 13 khung, không khung nào quá 5 s (dài nhất 4,1 s); 11,4 giây đầu đổi hình mỗi 1,2–2,6 s, luôn là cảnh thật có bạn nhỏ hoặc bàn tay; toàn video chỉ một sơ đồ (lông vũ tập sau) — các ý giải thích đều trên cảnh thật (bài học video mây). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một mặt bàn gỗ, cùng vị trí thìa (trái) và đũa (phải) qua các khung nhìn từ trên; cận thìa rồi cận đũa cùng bố cục để so sánh; crossfade khi đổi ý; hơi ấm đi từ tay sang đồ vật theo một hướng. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-02-b:ngac-nhien, S03-03-a:doc-sach, S04-01-a:vui-mung) và có mặt ở cảnh kết S04-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S04-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.2 giây (ước; timeline kiểm lại bằng mốc thật). |
