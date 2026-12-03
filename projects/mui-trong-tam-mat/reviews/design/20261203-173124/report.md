# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-03T17:31:24+07:00 · **Chốt:** 2026-12-03T17:31:27+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:6f8a3e5acc04` |
| `01_script/script.yaml` | `32cdf8fb95667cbb` |
| `00_brief/brief.yaml` | `cdfbbc1019bc835f` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 22 đoạn kịch bản đều được phủ kín bởi 22 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 22 khung, 25 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 28 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 28 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 6 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 22 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 20 SVG thật + 5 PNG linh vật (/tmp/sx_ghep_big.png, cắt từng hàng) đủ 22 khung, mỗi khung một điểm nhìn chính: ảnh bìa góc nhìn có hai bóng mũi mờ và vòng khoanh; góc nhìn căn phòng có vòng dấu hỏi chỗ mũi; bạn nhỏ nhắm một mắt (2 khung, khung sau chừa thời gian làm theo); góc nhìn mắt phải có khối mũi nhoè góc dưới trái + Khỉ ngạc nhiên; mũi chuyển sang góc dưới phải; tầm nhìn hình quạt có lát cam bị che; hai mắt nhìn từ trên với hai quạt; vùng bị che của từng mắt tô cam/trắng; hai khung nhìn chập thành một, mũi trong suốt; mặt nghiêng với vạch nhìn rõ; mũi nhoè ở rìa; cảnh trượt mà mũi đứng yên; bộ não đoán trước và quả bóng có dấu chấm than; bạn nhỏ đeo kính gọng mờ dần; quả bóng bay qua phòng; mũi mờ dần để lộ căn phòng; mặt cắt mắt có mạch máu; hai bóng mũi mờ khi chú ý; Khỉ thích lắm; bình luận + Khỉ vui; màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: khối mũi xuất hiện đúng phía khi nhắm từng mắt (mắt phải mở thấy mũi bên trái) và có hình nêm nhoè ở góc dưới phía trong như Live Science mô tả (SRC2); lát cam khoảng 22/170 độ ≈ 13% tầm nhìn một mắt, khớp 10–15% của bài tổng quan (SRC1); vùng bị che của mắt này nằm trong tầm nhìn mắt kia, ghép lại thì mũi trong suốt (SRC1, SRC3); mũi nằm gần hơn khoảng nhìn rõ (SRC3); não đoán trước, chú ý điều bất ngờ (SRC2); gọng kính (SRC3); lấp như điểm mù và mạch máu trước lớp tế bào bắt sáng (SRC2). Sơ đồ hai mắt dùng hình học thật: vùng che là giữa hai tia từ mắt qua chóp và sườn mũi. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 7 SFX, mỗi cái gắn một hành động: whoosh ảnh bìa (S01-00); whoosh vào góc nhìn (S01-01); pop Khỉ ngạc nhiên khi thấy mũi (S02-01); pop Khỉ thích lắm (S06-02); pop Khỉ vui (S06-03); click nút THEO DÕI (S06-04); không có tiếng trong 1,5 s chừa cho người xem nhắm mắt. DSN-A09 ≤ 5 mỗi 10 giây đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style: phẳng, nét tròn; góc nhìn căn phòng và bạn nhỏ bằng màu cảnh; khối mũi dựng bằng dải chuyển màu (bài học video trước: không dùng bộ lọc nhoè); bạn nhỏ vẽ bằng figure() với nét mặt 'wink' mới (nhắm mắt trái) và gọng kính đặt đúng toạ độ mắt; sơ đồ dùng màu nhận diện ≤ 4 màu mỗi hình trên nền xanh đậm; mọi chữ là phần tử chữ thật trên tấm nền; Khỉ PNG gốc phản ứng 3 lần (ngạc nhiên S02-01, thích lắm S06-02, vui S06-03) + ảnh bìa + logo cảnh kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, nhãn, số: 'mũi đang trong tầm mắt', 'nhắm một mắt', 'khối mờ đó là mũi', 'đổi mắt: mũi đổi bên', 'mũi che 10 đến 15% tầm nhìn mỗi mắt', '1. mỗi mắt một chỗ', 'mắt trái'/'mắt phải', 'mắt này bị che, mắt kia thấy', 'ghép lại: mũi trong suốt', '2. quá gần để nhìn rõ', 'nhìn rõ từ đây', 'nhoè ở rìa: không giống vật', '3. luôn y nguyên', 'não đoán trước, chú ý điều lạ', 'dễ đoán: bị gạt đi', 'chú ý cho thế giới ngoài kia', 'lấp bằng cảnh xung quanh', 'giấu cả mạch máu trong mắt', 'mạch máu', 'chú ý là thấy', 'xin lỗi nhé!', 'não còn giấu gì nữa?', 'Cảm ơn bạn đã xem!'. Không dấu '~', không ký tự '→'; ≤ 7 từ mỗi dòng; chữ hai dòng ngắt cố định; DSN-A07 đạt với ước tính. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (20 SVG + 5 PNG) và ghép đúng ô: các góc nhìn dùng chung một hàm room() nên căn phòng giữ nguyên qua mọi khung, chỉ đổi khối mũi; vòng dấu hỏi trùng chỗ mũi; lớp phủ vùng che trùng ô và toạ độ sơ đồ hai mắt (sửa sau ghép thử: vùng che mắt phải ban đầu tràn đè lên mắt trái, đã đổi tia qua sườn mũi); nhãn 'mắt trái'/'mắt phải' tính từ toạ độ mắt (mp()). Chuyển động theo công thức bộ dựng: căn phòng nhún nhẹ, mũi phập phồng mờ, cảnh trượt qua lại khi mũi đứng yên, mũi mờ hẳn rồi hiện lại, quả bóng bay, gọng kính mờ dần, vùng che nhấp nháy lệch nhịp, hai khung nhìn nhích lại, bóng mũi ghép mờ, mạch máu mờ dần, chấm ánh sáng chạy, dấu chấm than loé, Khỉ và bong bóng. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: căn phòng, bạn nhỏ, kính, sơ đồ mắt và não vẽ chung chung không chữ, không logo; không dùng ảnh từ các bài báo; nút THEO DÕI tự thiết kế; Khỉ và logo của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 79,5 s (4,51 âm tiết/giây), 22 khung, không khung nào quá 6 s: dài nhất S03-02 5,1 s (vùng che nhấp nháy lệch nhịp, chữ vào giữa câu), S05-02 4,9 s (quả bóng bay, dấu chấm than loé), S02-03 4,7 s (lát cam nhấp nháy). Cứ 2–4 giây có thay đổi có nghĩa; khoảng lặng 1,5 s cho người xem nhắm mắt vẫn có bạn nhỏ nhún. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một căn phòng duy nhất cho mọi góc nhìn (S01-01, S02-01/02, S04-02, S05-01, S05-04, S05-05, S06-01→S06-03) — người xem luôn 'đứng' ở cùng chỗ, chỉ khối mũi đổi; sơ đồ hai mắt S03-01 → S03-02 cắt liền thêm vùng che; bạn nhỏ nhắm mắt S01-02 → S01-03 cắt liền. Chuyển cảnh: cut trong cùng cảnh, crossfade khi đổi ý. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S02-01-a:ngac-nhien, S06-02-a:thich-lam, S06-03-a:vui-mung) và có mặt ở cảnh kết S06-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S06-04-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.1 giây (ước; timeline kiểm lại bằng mốc thật). |
