# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-08T07:06:56+07:00 · **Chốt:** 2026-12-08T07:06:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:0fc3bb980570` |
| `01_script/script.yaml` | `a8dc5574c4fab8c2` |
| `00_brief/brief.yaml` | `c0fe847b84e940ee` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 13 đoạn kịch bản đều được phủ kín bởi 13 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 13 khung, 20 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 23 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 23 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 6 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 13 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 16 SVG thật + 4 PNG linh vật (/tmp/sx_ghep.png) đủ 13 khung, mỗi khung một điểm nhìn chính: khung móc bạch tuộc cam đang bơi (nhún, rong lắc, bong bóng) + ba tim vàng đập + chữ 'bạch tuộc: 3 tim, máu xanh' 80 px (rút gọn để vừa hai dòng trong vùng an toàn); cùng cảnh, tim lớn hoá trắng mờ có dấu hỏi; thân có hai mang và hai tim mang; tim lớn và tám tay; tim người 4 ngăn / 3 tim; bạch tuộc phun nước có mũi tên ép; bạch tuộc bò dưới đường nhịp tim phẳng; giọt máu xanh 'Cu'; hồng cầu 'Fe'; hai ống nghiệm xanh / gần trong suốt; biển sâu lạnh có nhiệt kế; bong bóng '3? 8? 100?'; màn kết. Không khung rối, chữ không đè hình chính. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: hai tim mang đặt cạnh mang, chấm trắng (máu thiếu ô xy, gần như không màu) vào mang, chấm xanh ra khỏi mang (SRC1, SRC4); tim lớn ở giữa bơm ra tám tay (SRC1); tim người bốn ngăn (SRC1, SRC7); phun nước + mũi tên ép = áp lực tăng (SRC3); nhịp tim phẳng 'một lúc' rồi đập lại, không vẽ ngừng hẳn (SRC1, SRC2); Cu cho đồng, Fe cho sắt trong hồng cầu (SRC4, SRC5); ống có ô xy xanh, thiếu ô xy gần trong suốt (SRC4, SRC5); biển sâu lạnh (SRC6). Hồng cầu vẽ màu cam vì bảng màu kênh không có đỏ; chữ 'máu đỏ' nói rõ. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 6 SFX, mỗi cái gắn một hành động: whoosh khung móc (S01-01, cùng lúc lời vào); pop khi sơ đồ hai tim mang bật ra (S02-01, ~4,9 s); whoosh khi bạch tuộc phun nước (S03-01); pop Khỉ ngạc nhiên (S03-02); pop Khỉ vui ở lời mời bình luận (S05-01); click nút THEO DÕI (S05-02). Có tiếng động ở đoạn 5–30 s (bài học video trước). DSN-A09 ≤ 5 mỗi 10 giây đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; bạch tuộc dùng chung hàm octopus() cho cả ba cảnh (bơi, bò, biển sâu) và tim dùng chung hàm heart() ở mọi sơ đồ; cảnh màu tự nhiên trong scene_palette; sơ đồ ≤ 4 màu nhận diện trên nền xanh đậm; không bộ lọc nhoè; mọi chữ là phần tử chữ thật trên tấm nền; Khỉ PNG gốc. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, nhãn, ký hiệu: 'bạch tuộc: 3 tim, máu xanh', '1 tim ngừng khi bơi?', '2 tim mang: lấy ô xy' + 'mang'/'tim mang', 'tim lớn: bơm khắp cơ thể', 'chia việc cho 3 tim' + 'người: 4 ngăn'/'bạch tuộc: 3 tim', 'phun nước: áp lực tăng', 'tim ngừng, nên thích bò', 'đồng' + 'Cu', 'người: sắt, máu đỏ' + 'Fe', 'chất chứa đồng' + 'có ô xy'/'thiếu ô xy', 'hợp biển lạnh, ít ô xy', 'bạn muốn mấy trái tim?' + '3? 8? 100?', 'Cảm ơn bạn đã xem!'. Không chép cả câu lời đọc; không dùng ký tự ngoài font (không '→'). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (16 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; ba tim lớp phủ tính theo toạ độ thân bạch tuộc trong cảnh A-BIEN (OX, OY dùng chung); chuyển động: bob (bạch tuộc, tim, sơ đồ — 10–16 px), rise (bong bóng, đá và rong trôi khi bò, bong bóng ống nghiệm cắt trong lòng ống), fall (tuyết biển), along (chấm máu qua mang và ra tám tay, chấm chạy trên đường nhịp tim), dashflow (tia nước), twinkle (vòng sáng, dấu hỏi). Mỗi sơ đồ có lớp chuyển động lớn. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạch tuộc hoạt hình tự vẽ, không ảnh thật; không logo thuỷ cung hay nhãn hàng; nút THEO DÕI tự thiết kế; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 42,9 s (4,72 âm tiết/giây đo trên giọng thật), 13 khung, không khung nào quá 5 s: dài nhất S04-03-a 4,7 s (bong bóng nổi trong ống, nhãn bật ở 30% và 50%, Khỉ bật ở 20%); ngắn nhất S04-01-a 1,3 s ('Còn máu xanh là nhờ đồng.' — một ý, một hình). Khung móc: lời vào từ 0 s, khung 0 đã đầy chuyển động (bạch tuộc nhún, rong lắc, bong bóng nổi, tim đập) và có thay đổi lớn ở 2,2 s (tim lớn hoá dấu hỏi). |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một bạch tuộc xuyên suốt — bơi ở móc, bò ở 'thích bò' và lời mời bình luận, lơ lửng ở biển sâu; hai khung đầu cùng cảnh, chỉ đổi lớp tim (cắt cứng); hình trái tim giống nhau ở mọi sơ đồ; dòng chảy từ trên xuống (thân → tay, mang → tim); so sánh xếp trên–dưới (người / bạch tuộc), trái–phải (có / thiếu ô xy). Chuyển cảnh: cut trong cùng cảnh, crossfade khi đổi ý. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S03-02-a:ngac-nhien, S04-03-a:doc-sach, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-02-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-02-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.2 giây (ước; timeline kiểm lại bằng mốc thật). |
