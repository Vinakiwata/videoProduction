# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-12-04T15:59:43+07:00 · **Chốt:** 2026-12-04T15:59:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:6049760a3f50` |
| `01_script/script.yaml` | `2db70f5d247c67e5` |
| `00_brief/brief.yaml` | `9027007687afcab9` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 13 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 19 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 23 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 23 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 4 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng 15 SVG thật + 4 PNG linh vật (/tmp/sx_ghep_big.png) đủ 15 khung, mỗi khung một điểm nhìn chính: khung móc bạn nhỏ đạp xe (bánh quay, cây trôi) + bong bóng bộ não sáng + chữ 'đạp xe 20 phút: não bật chế độ học'; não có công tắc BẬT; tim bơm máu lên não; hai tế bào thần kinh và giọt BDNF; nhánh nối mới; đồng hồ 20 phút; hai cột nghỉ/đi bộ; hai thanh học từ (thanh dưới về đích sớm); hai dòng thời gian 4 tiếng + Khỉ ngạc nhiên; công thức icon; bạn nhỏ học bài + Khỉ ngầu; sáng học/chiều đạp; đạp xe 'mỗi người một khác'; bong bóng '20 phút' + Khỉ vui; màn kết. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và nguồn: chấm máu chạy từ tim lên não (SRC5, SRC6); giọt BDNF rơi xuống tế bào, nhánh nối mới mọc (SRC4–SRC6: phân bón, kết nối); đồng hồ quạt một phần ba = 20 phút và cột 'đi bộ' cao hơn 'nghỉ' — ghi đúng đi bộ nhanh (SRC1), không vẽ con số tự đặt; thanh 'chạy nước rút' về đích ở 80% chiều dài = nhanh hơn 20% (SRC2); dòng thời gian sách → 4 tiếng → xe đạp → não có dấu tích, dòng đạp ngay mờ đi (SRC3); bạn nhỏ đội mũ bảo hiểm (an toàn). |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 4 SFX, mỗi cái gắn một hành động: whoosh khung móc (S01-01, cùng lúc lời vào); pop Khỉ ngạc nhiên (S03-03); pop Khỉ vui ở lời mời bình luận (S05-01); click nút THEO DÕI (S05-02). DSN-A09 ≤ 5 mỗi 10 giây đạt. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Đúng brand.style (cảnh đạp xe gộp 3 sắc xám còn 2 để ≤ 16 màu cảnh, ANI-A03): phẳng, nét tròn; bạn nhỏ dùng chung hàm kid() của kênh; xe đạp, bánh xe, công viên, bàn học vẽ cảnh màu tự nhiên; sơ đồ ≤ 4 màu nhận diện trên nền xanh đậm, dùng chung hàm brain(), bike_icon(), book_icon(), clock_icon(); không bộ lọc nhoè; mọi chữ là phần tử chữ thật trên tấm nền; Khỉ PNG gốc phản ứng 3 lần (ngạc nhiên S03-03, ngầu S04-01-b, vui S05-01) và logo ở màn kết. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, nhãn, số: 'đạp xe 20 phút: não bật chế độ học', 'khoa học đo được', 'máu và ô xy lên não', 'BDNF: phân bón cho não', 'kết nối mới để ghi nhớ', '20 phút đi bộ nhanh', 'tập trung hơn, đọc hiểu tốt hơn' + 'nghỉ'/'đi bộ', 'học từ mới nhanh hơn 20%' + 'nghỉ'/'chạy nước rút', 'đạp sau 4 tiếng: nhớ lâu hơn', 'đạp 20 phút rồi học', 'vẫn nói được', 'sáng học, chiều đạp' + 'sáng'/'chiều', 'mỗi người một khác', 'mai thử không?', '20 phút' (từ khoá người xem gõ vào bình luận). Không chép nguyên câu lời đọc; không ký hiệu ngoài font. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ (15 SVG bằng _src/canh.py và ve_hinh.py + 4 PNG) và ghép đúng ô; bong bóng não tính theo toạ độ đầu bạn nhỏ trong cảnh đạp xe; chuyển động là rotate (bánh xe, đùi đĩa, kim đồng hồ), rise (cây, vạch đường trôi liền mạch: cây cách 90 px, vạch cách 120 px chia hết chu kỳ), fall (giọt BDNF), along (chấm máu, chấm học từ), bob/twinkle — đều có sẵn trong bộ dựng; mọi sơ đồ có một lớp chuyển động lớn. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: bạn nhỏ hoạt hình của kênh, xe đạp chung chung không logo hãng; không dùng ảnh từ bài báo; nút THEO DÕI tự thiết kế; Khỉ là linh vật của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Theo ước tính 50,1 s (4,55 âm tiết/giây, đã hiệu chỉnh bằng giọng thật), 15 khung, không khung nào quá 5 s: dài nhất S03-02-a và S03-03-a 4,7 s (hai chấm chạy đua trên hai thanh; dấu tích nhún, Khỉ bật ở 45 %); ngắn nhất S04-01-b 2,2 s. Khung móc: lời vào từ 0 s, khung 0 đã đầy chuyển động (bánh quay, cây trôi, vạch đường chạy, não nhấp nháy); cắt sang não bật công tắc ở giây 2,7. Các đoạn dài đã tách: S03-01, S04-01. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: một bạn nhỏ xuyên suốt — đạp xe mở bài, ngồi học ở phần công thức, đạp xe lại ở 'mỗi người một khác', ngồi học ở lời mời bình luận; bộ não cùng một hình ở móc, công tắc, tim, dòng thời gian; hai tế bào giữ nguyên vị trí qua 2 khung (S02-02 → S02-03, cắt chỉ thêm nhánh nối); dòng chảy trái → phải cho thời gian (sách → 4 tiếng → xe → não), trên → dưới cho công thức (đạp → học). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S03-03-a:ngac-nhien, S04-01-b:ngau, S05-01-a:vui-mung) và có mặt ở cảnh kết S05-02-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-02-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.3 giây (ước; timeline kiểm lại bằng mốc thật). |
