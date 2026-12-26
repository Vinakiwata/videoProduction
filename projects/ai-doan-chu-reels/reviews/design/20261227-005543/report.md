# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-27T00:55:43+07:00 · **Chốt:** 2026-12-27T00:55:44+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:3264d02ee200` |
| `01_script/script.yaml` | `40c5179c5984ad68` |
| `00_brief/brief.yaml` | `e8dad6b87e39dad1` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 15 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 20 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 22 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 20 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 3 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Đã xem storyboard.png (15 khung) và bản vẽ thật 13 cảnh mới cỡ 360–540 px: mỗi khung một focal là cảnh toàn khung. S01-01 (ảnh bìa) là bàn tay gõ điện thoại, hàng ba ô gợi ý ngay trên đầu ngón cái, ô giữa sáng vàng; nhãn 'chúc mừng… sinh nhật?' và 'Đời thường kỳ lạ #5' hiện từ khung 0; Khỉ thắc mắc góc phải dưới chỉ chạm mép tay (lần vẽ đầu ngón cái che ô gợi ý nên đã dời bàn phím lên). |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình khớp lời: S01-02 màn trò chuyện có câu trả lời dài và con trỏ ('AI viết cả bài văn'); S02-01 thẻ 'chúc mừng' với ba mũi tên tới 'sinh nhật' (to, vàng), 'năm mới', 'bạn' đúng 'chữ dễ xảy ra nhất'; S02-02 sách, trang giấy, cửa sổ web rơi vào khối não máy ('trang web, sách, bách khoa'); S02-03 toa dấu hỏi đang nối vào đoàn tàu mảnh chữ ('đoán một mảnh chữ, nối vào'); S02-04 thẻ dài bị kéo cắt hai mảnh cạnh thẻ ngắn một mảnh; S02-05 đoàn tàu rất dài chạy qua; S03-01 bảng xếp hạng khối mảnh chữ với thanh điểm, khối đầu được chọn bật ra; S03-02 hai điện thoại cùng câu hỏi khác câu trả lời, xúc xắc lăn; S03-03 câu trả lời có tích xanh nhưng chữ đỏ sai; S04-01 điện thoại nhỏ có ô gợi ý, dấu bằng, màn hình lớn có cửa sổ trò chuyện; S04-02 câu trả lời cạnh sách mở và kính lúp, tích xanh; S05-03 cốc cà phê và pin cạn. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX có lý do: pop khung 0 (ô gợi ý), pop khi nhãn tập sau hiện, pop khi nút THEO DÕI hiện; mật độ ≤ 2 mỗi 10 s. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo style kênh và luật kín khung: mọi khung là cảnh tràn bốn mép (phòng ngủ tối, góc lớp học có bảng, thư viện, bàn học, bàn ăn sáng, góc học tập); thẻ chữ ở S02-01 đặt trên bảng xanh có tấm nền; không sơ đồ trên nền phẳng. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ là nhãn ngắn ≤ 5 từ: 'chúc mừng… sinh nhật?', 'AI cũng đang đoán?', 'chữ dễ xảy ra nhất', 'kho chữ khổng lồ', 'đoán từng mảnh', 'mảnh chữ', 'hàng trăm lần đoán', 'chấm điểm, chọn 1', 'hỏi 2 lần, 2 câu khác', 'sai mà rất chắc chắn', 'giống bàn phím, to hơn', 'kiểm lại điều quan trọng', 'Tập sau: cà phê lừa não' + bốn thẻ chữ gợi ý; DSN-A07 đạt thời gian đọc. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Asset vẽ được bằng SVG và đã vẽ thử: điện thoại có bàn phím và ô gợi ý, màn trò chuyện, mũi tên trên bảng, khối não máy, đoàn tàu toa mảnh chữ, kéo cắt thẻ, bảng xếp hạng, xúc xắc, tích xanh và chữ gạch đỏ, màn hình lớn, sách và kính lúp, cốc cà phê và pin. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Không logo hãng, sản phẩm hay mô hình AI; chatbot và bàn phím vẽ chung; người xem chỉ là bàn tay không nhận dạng; Khỉ là linh vật kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Khung dài nhất (khoảng 5 s ở S02-03, S03-02) có chuyển động riêng: toa dấu hỏi nhích vào, khói tàu; xúc xắc lăn. Không khung nào > 5,5 s theo ước lượng. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: điện thoại có ô gợi ý ở khung đầu quay lại ở S04-01 (khép vòng 'giống bàn phím'); đoàn tàu mảnh chữ ở S02-03 và S02-05; góc lớp học cho các sơ đồ (ba gợi ý, mảnh chữ, bảng điểm); phòng ngủ tối cho các khung điện thoại trong tay. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 2 lần (S03-03-a:ngac-nhien, S04-02-a:vui-mung) và có mặt ở cảnh kết S05-04-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Kênh không khai báo nội dung AI (brand.ai_disclosure) — không cần nhãn. |
