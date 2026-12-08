# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-11-29T13:40:12+07:00 · **Chốt:** 2026-11-29T13:40:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:5a48ac669aff` |
| `01_script/script.yaml` | `5954125d55ebb15c` |
| `00_brief/brief.yaml` | `8158e0f50e604c24` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 24 đoạn kịch bản đều được phủ kín bởi 26 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 26 khung, 44 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 32 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 32 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 9 tiếng động, dày nhất 3 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 26 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png và ảnh ghép bằng hình SVG thật (/tmp/mb2/ghep.png) từng khung, mỗi khung một điểm nhìn chính: - S01-01-a: hòn đá rơi; S01-01-b: số '400 tấn' → máy bay bay lên; - S01-02-a: mũi tên dấu hỏi; - S02-01-a: ô tô có bàn tay; S02-02-a: mũi tên đẩy tay; S02-03-a: mặt cắt cánh; - S03-01-a: dòng khí; S03-02-a: thuyền; S03-03-a: lực nâng; - S04-01-a: hạt áp suất; S04-02-a: cột 7%; S04-03-a: ô tạ; S04-04-a: hình cân bằng; S04-05/06-a: mũi tên hợp nhất; - S05-01-a: ô tô; S05-02-a: cột 90 km/h; S05-03-a: đồ thị; S05-03-b: máy bay chạy đà; S05-04-a: cánh tà; - S06-01-a: thanh lực; S06-02-a: động cơ; S06-03-a: mũi tên nâng lớn; - S07-01-a: bốn lực; S07-02-a: nút ĐĂNG KÝ. Phần tử phụ (nhãn, Khỉ) vào sau và nhỏ hơn. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và đúng khoa học. - Hòn đá rơi thẳng xuống đất. - Mũi tên nâng (dấu hỏi) và sức nặng dài bằng nhau: 'mạnh bằng sức nặng'. - Bàn tay nghiêng lên ~15°, gió đập vào lòng bàn tay rồi lệch xuống, mũi tên đẩy tay lên (NASA Angle of Attack). - Mái chèo đẩy nước ra sau (mũi tên trái), thuyền tiến (mũi tên phải): định luật 3. - Đường dòng chúc xuống sau cánh, lực nâng mọc từ cánh. - Cột áp suất có lát vàng đúng 7% chiều cao. - Phép tính '7% × 525 m² = gần 4 triệu N' rồi hình cân bằng. - Hai ô cách nhìn chụm thành một mũi tên. - Mũi tên 90 km/h dài đúng 9 lần mũi 30 km/h (9 phần × 55 đơn vị); đồ thị parabol với chấm 1-4-9. - Cánh tà chúc xuống sau mép sau. - Thanh lực đẩy 29% chưa tới vạch 1/3. - Mũi tên nâng dài 3,4 lần mũi đẩy (3 vạch bằng mũi đẩy). Điểm vào theo vị trí âm tiết: đá 0,2; '400 tấn' 0,45 khung b; máy bay ngóc mũi 0,65; mũi tên nâng 0,33; ô tô 0; mũi đẩy tay 0,75 ('đẩy bật lên'); thuyền-nước 0,4, thuyền-tới 0,78; lực nâng 0,5; cột 90 km/h 0,5 ('Chạy chín mươi'); cánh tà 0,38 ('thả cánh tà'); thanh lực 0,28 ('Cộng lại'); mũi đẩy 0,62 ('chỉ đẩy'); mũi nâng lớn 0,4 ('thành lực nâng'); Khỉ vui 0,78. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 8 SFX, mỗi cái gắn một hành động và một ý: - whoosh nhẹ khung 0 (ảnh bìa); - pop nhẹ khi hòn đá chạm đất; - pop khi '400 tấn' bật; - whoosh nhẹ khi ô tô chạy vào; - whoosh nhẹ khi dòng khí vẽ qua cánh; - pop khi lực nâng mọc; - whoosh nhẹ khi máy bay lao trên đường băng; - pop khi Khỉ reo; click khi nút ĐĂNG KÝ hiện. DSN-A09 đạt (≤ 5/10 s). Mức SFX dưới giọng, không đè từ khoá. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Phẳng, nét tròn, bóng đổ nhẹ. 4 cảnh thật màu tự nhiên luôn là lớp dưới cùng: sân bay có nhà ga và tháp, bầu trời, đường phố có nhà và cây, hồ nước có bờ cây và lau sậy. Sơ đồ chỉ dùng màu nhận diện. Bàn tay vẽ kiểu găng trắng viền nâu, tay áo vàng (không người thật). Khung giải thích nền #0B3D91, chữ trên tấm nền. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá, nhãn hoặc phép tính, ≤ 5 từ: - '400 tấn', 'Vì sao?', 'cần 4 triệu N'; - 'tay nghiêng, bị đẩy lên', 'cánh cong, chếch lên', 'đẩy ra sau, tiến tới', 'lực nâng'; - 'trên thấp, dưới cao', 'chỉ chênh 7%', 'cánh hơn 500 m²', '1 m² × 700 kg', '7% × 525 m²', '= gần 4 triệu N'; - 'hai cách nhìn, một lực', 'Còn tốc độ?', 'nhanh x3, nâng x9', 'lực nâng theo tốc độ²', 'gần 300 km/h', 'cánh tà: rộng + cong hơn'; - 'lực đẩy chưa tới 1/3', 'động cơ chỉ đẩy tới', 'nâng hơn 3 lần đẩy', 'Tốc độ + cánh = bay!'. Không chép nguyên câu lời đọc. Không dùng ký tự ngoài font ('→', '≈' đã thay bằng chữ). |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset đã vẽ thử được bằng SVG phẳng (script _src/ve_hinh.py + canh.py, 40 hình). Chuyển động: - bánh xe quay (rotate theo lớp); gió chạy dọc đường (along); mái chèo gạt (bob); bọt nước (twinkle); - vạch đường, gợn nước trôi (dashflow); - đồ thị và mũi tên hợp nhất vẽ dần (draw); mũi tên mọc (grow). Không 3D, không ảnh chụp. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Hình gốc: máy bay, ô tô, thuyền chung chung, không logo hay dáng nhận ra hãng. Bàn tay kiểu găng hoạt hình tự vẽ. Nút ĐĂNG KÝ tự thiết kế. Linh vật Khỉ của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Không khung nào dài quá 5 s mà không đổi. Dài nhất: - S05-02-a 5,8 s: cột 30 ở 0,03, cột 90 ở 0,5, nhãn 0,55; - S05-03 chia 2 khung (2,5 + 3,1 s); - S05-04-a 5,6 s: cánh 0, tà 0,38, nhãn 0,45, lực nâng 0,82; - S07-01-a 5,4 s: 0,03 / 0,3 / 0,78; - S02-03-a 5,4 s: cánh 0, nhãn 0,55, camera tiến, gió đẩy qua lại. Các khung khác 0,6–4,7 s. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: - Máy bay và ô tô luôn quay mũi sang phải. - Mặt cắt cánh, dòng khí, hạt áp suất, cánh tà chung hình học (ô x6 y36 w78 h22); mũi tên lực nâng cùng ô ở S03-03 và S05-04. - Ví dụ bàn tay mở ở S02 và quay lại ở S05-01 bằng đúng asset A-O-TO. - Bài toán 4 triệu N mở ở S01-02 (mũi tên nâng = sức nặng) được giải ở S04-04 (hình cân bằng cùng kiểu mũi tên). - Cut chỉ giữa các khung cùng cánh (S02-03 → S03-01) hoặc cùng cảnh (S01-01-a → b), luôn có phần tử mới. - Gió đi trái → phải; động cơ phụt ra sau, lực đẩy về trước. |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-01-b:tham-hoi, S06-02-a:ngac-nhien, S07-01-a:vui-mung) và có mặt ở cảnh kết S07-02-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S07-02-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.4 giây (ước; timeline kiểm lại bằng mốc thật). |
