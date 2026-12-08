# Báo cáo kiểm duyệt — Thiết kế nội dung & storyboard

- **Dự án:** may-bay-400-tan
- **Công đoạn:** `design` · checklist "Kiểm duyệt thiết kế nội dung & storyboard" v7
- **Bắt đầu:** 2026-11-29T12:54:32+07:00 · **Chốt:** 2026-11-29T12:54:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

21 mục: 21 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `02_design` | `dir:4155abead282` |
| `01_script/script.yaml` | `1bc75f074e2148a0` |
| `00_brief/brief.yaml` | `c83cdc1920bbd95e` |
| `@platforms` | `dir:35e5916a2501` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| DSN-A01 | Cấu trúc | Storyboard đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml khớp schema 'storyboard'. |
| DSN-A02 | Cấu trúc | Không còn chỗ trống (TODO) | Chặn | auto | ✅ Đạt | 02_design/storyboard.yaml: không còn chỗ trống hay đánh dấu tạm. |
| DSN-A03 | Độ phủ | Mọi đoạn kịch bản được phủ kín bởi khung hình, không hở, không chồng | Chặn | auto | ✅ Đạt | 14 đoạn kịch bản đều được phủ kín bởi 15 khung hình. |
| DSN-A04 | Cấu trúc | Tham chiếu asset / điểm nhìn / tiếng động hợp lệ | Chặn | auto | ✅ Đạt | 15 khung, 23 asset, mọi tham chiếu hợp lệ. |
| DSN-A05 | Khả năng đọc | Tương phản chữ/nền ≥ 4,5:1 (chữ trên cảnh tính với màu sáng nhất của cảnh, qua tấm nền text_plate) | Chặn | auto | ✅ Đạt | 25 phần tử chữ, tương phản thấp nhất 5.04:1 (≥ 4.5:1) (chữ trên cảnh tính qua tấm nền, với màu sáng nhất của cảnh). |
| DSN-A06 | Nhận diện | Mọi màu thuộc bảng màu của brief (màu cảnh chỉ cho asset kind=scene) | Nghiêm trọng | auto | ✅ Đạt | Mọi màu thuộc bảng màu nhận diện (7 màu, cảnh dùng thêm 20 màu tự nhiên). |
| DSN-A07 | Khả năng đọc | Chữ đủ lớn, ≤ 7 từ/dòng, hiển thị đủ lâu để đọc | Nghiêm trọng | auto | ✅ Đạt | 25 phần tử chữ: đủ cỡ, ≤ 7 từ/dòng, đủ thời gian đọc. |
| DSN-A08 | Bố cục | Chữ, linh vật, nút trong vùng an toàn của các nền tảng đã chọn; hình không tràn quá 10% | Nghiêm trọng | auto | ✅ Đạt | Chữ, mascot, ui trong vùng an toàn của YouTube Shorts, TikTok, Instagram/Facebook Reels (trên 220 · dưới 461 · trái 65 · phải 173 px trên khung 1080×1920); hình không tràn quá 10%. |
| DSN-A09 | Âm thanh | Tiếng động không dày quá 5 cái mỗi 10 giây | Nhẹ | auto | ✅ Đạt | 7 tiếng động, dày nhất 2 trong 10 giây (tối đa 5). |
| DSN-A10 | Cấu trúc | Ảnh phác thảo khớp storyboard hiện tại | Nhẹ | auto | ✅ Đạt | 15 ảnh phác thảo khớp storyboard hiện tại. |
| DSN-C02 | Truyền đạt | Mỗi khung có một điểm nhìn chính rõ ràng | Nghiêm trọng | Claude | ✅ Đạt | Xem storyboard.png từng khung, mỗi khung có một điểm nhìn chính. - S01-00-a: câu hỏi ba dòng 84 px. - S01-01-a: máy bay lăn vào, rồi số '400 tấn' 120 px. - S01-01-b: máy bay ngóc mũi bay lên. - S02-01/02-a: mặt cắt cánh lớn giữa khung, rồi dòng khí đang vẽ. - S02-03-a: mũi tên lực nâng vàng mọc lên. - S03-01-a: hạt áp suất chuyển động. - S03-02/03-a: mũi tên lực nâng. - S04-01-a: cột 4X mọc sau cột 1X. - S04-02-a: máy bay lao vào. - S04-03-a: ô tạ rơi. - S05-01-a: động cơ. - S05-02-a: máy bay với bốn mũi tên lực. - S05-03-a: nút ĐĂNG KÝ. Phần tử phụ vào sau, nhỏ hơn hoặc ở góc (Khỉ, nhãn), nên không có khung nào ba thứ tranh nhau. |
| DSN-C03 | Truyền đạt | Hình minh hoạ đúng nghĩa lời đọc, không gây hiểu sai | Chặn | Claude | ✅ Đạt | Hình đúng lời và đúng khoa học (NASA Glenn). - Cánh cong, chếch lên ~6°, gió tới từ trái (S02-01). - Dòng khí ôm cả mặt trên lẫn mặt dưới rồi chúc xuống sau mép sau (S02-02): đúng ý 'cả hai mặt cánh cùng bẻ dòng'. - Mũi tên khí xuống sau cánh và mũi tên nâng lên giữa cánh, cặp lực ngược chiều (S02-03). - Vệt trên dài/nhanh, chấm dưới ngắn/chậm; nhãn thấp trên, cao dưới (S03-01). - Mũi tên lực nâng xuất hiện lại đúng chỗ cũ để nói 'cùng một lực' (S03-02). - Mũi tên 4X dài gấp 4 mũi 1X, đúng L ∝ V² (S04-01). - Động cơ: lực đẩy nằm ngang về phía trước, không hướng lên (S05-01). - Bốn lực: nâng dài hơn trọng lượng khi đang lên cao (S05-02). Thời điểm vào theo vị trí âm tiết: '400 tấn' 0,68 của khung a (≈ 'bốn trăm tấn'); Khỉ thắc mắc 0,68 khung b (≈ 'Vì sao vậy'); mũi tên nâng 0,5 (≈ 'đẩy ngược cánh lên'); 'áp suất thấp' 0,58, 'áp suất cao' 0,8; cột 4X 0,45 (≈ 'Nhanh gấp đôi'); 'gần 300 km/h' 0,52 (≈ 'ba trăm'); ô tạ 0,38 (≈ 'mỗi mét vuông'); Khỉ ngạc nhiên 0,27 (≈ 'không nâng'); Khỉ vui 0,72 (≈ 'nhấc bổng'). Ô mũi tên đã chỉnh theo hình học cánh (viewBox 800×400, mép trước khung x 18,7 % y 47,5 %, mép sau x 73 % y 49,7 %): mũi tên lực nâng ô y 16–44 % chạm mặt trên cánh; mũi tên khí xuống ô x 62–76 %, y 51–66 % ngay dưới mép sau; hàng mũi tên ép ô x 18–72 %, y 51–58 % sát mặt dưới cánh. Đã ghép thử bằng hình SVG nháp (mặt cắt NACA 4412 góc tấn 6°) để xác nhận. |
| DSN-C04 | Nhịp | Điểm rơi và tiếng động đặt đúng khoảnh khắc có nghĩa | Nghiêm trọng | Claude | ✅ Đạt | 7 SFX, mỗi cái gắn một hành động và một ý. - whoosh nhẹ ở khung 0 (ảnh bìa, móc người lướt). - pop khi số '400 tấn' bật lên (S01-01-a). - whoosh nhẹ khi dòng khí vẽ qua cánh (S02-02). - pop khi mũi tên lực nâng mọc lên (S02-03). - whoosh nhẹ khi máy bay lao trên đường băng (S04-02). - pop khi Khỉ reo (S05-02). - click khi nút ĐĂNG KÝ hiện (S05-03). DSN-A09 đạt (≤ 5 cái/10 s). SFX ở mức giọng − 8 LU nên không đè từ khoá; pop của lực nâng rơi ở 'đẩy ngược', trước từ 'lực nâng'. |
| DSN-C05 | Nhận diện | Phong cách hình đúng brand.style | Nghiêm trọng | Claude | ✅ Đạt | Theo brand.style: phẳng, nét tròn, bóng đổ nhẹ. 2 cảnh thật (sân bay nhìn ngang, bầu trời cao) màu tự nhiên, luôn là lớp dưới cùng. Sơ đồ và icon chỉ dùng màu nhận diện (≤ 4 màu mỗi asset theo danh sách colors). Khung giải thích nền #0B3D91, chữ trên tấm nền xanh đậm. Máy bay vẽ chung chung, không logo hay chữ hãng. |
| DSN-C06 | Khả năng đọc | Chữ trên màn hình bổ trợ lời, không chép nguyên lời | Nghiêm trọng | Claude | ✅ Đạt | Chữ chỉ là từ khoá hoặc nhãn, ≤ 5 từ: '400 tấn', 'Vì sao vậy?', 'cánh cong, chếch lên', 'lực nâng', 'áp suất thấp/cao', 'cùng một lực nâng', 'nhanh x2, nâng x4', 'tốc độ x1/x2', 'gần 300 km/h', 'cánh hơn 500 m²', '1 m² gánh 700 kg', 'động cơ chỉ đẩy tới', 'Cánh + tốc độ = bay!'. Không câu nào chép nguyên lời đọc. |
| DSN-C07 | Khả thi | Mọi asset và chuyển động làm được bằng SVG/CSS/Canvas/Lottie | Nghiêm trọng | Claude | ✅ Đạt | Mọi asset vẽ được bằng SVG phẳng: máy bay nhìn ngang/ngóc mũi/nhìn từ trên, mặt cắt cánh, đường dòng (có lớp 'along' chấm sáng chạy dọc như sóng video trước), mũi tên lực (enter grow), đồng hồ tốc độ, ô tạ, động cơ có vệt phụt, 2 cảnh. Hiệu ứng: draw cho dòng khí (đường nét), grow cho mũi tên, slide_right/slide_up cho máy bay, drop cho ô tạ; vạch đường băng chạy bằng chuyển động lớp của cảnh. Không 3D, không ảnh chụp. |
| DSN-C08 | Bản quyền | Không phỏng theo nhân vật, logo, tác phẩm có bản quyền | Chặn | Claude | ✅ Đạt | Mọi hình là thiết kế gốc: máy bay chung chung không logo hãng, không hình dáng đặc trưng nhận ra hãng (không bướu thân trên). Nút ĐĂNG KÝ tự thiết kế, không logo YouTube. Linh vật Khỉ là bộ nhận diện của kênh. |
| DSN-C09 | Nhịp | Nhịp thị giác — có thay đổi có nghĩa mỗi khoảng 2–4 giây, không khung tĩnh > 5 giây | Nghiêm trọng | Claude | ✅ Đạt | Không khung nào dài quá 5 giây không đổi. Dài nhất S05-02-a 4,6 s: máy bay vào 0,05, chữ 0,3, Khỉ 0,72 (có bob). S01-01-a 3,0 s: máy bay lăn vào, rồi số 400 tấn. S04-02-a 4,4 s: máy bay, đồng hồ 0,3, số 0,52, vạch đường băng chạy liên tục. Các khung khác 0,6–4,1 s, mỗi khung có ít nhất một phần tử mới trong 2–3 giây. |
| DSN-C10 | Liên tục | Liên tục giữa các khung — cùng đối tượng dùng cùng asset, cùng vị trí logic, hướng chuyển động nhất quán | Nghiêm trọng | Claude | ✅ Đạt | Liên tục: - Máy bay luôn quay mũi sang phải; cùng asset A-MAY-BAY ở S01-01-a và S04-02-a (cùng ô); A-MAY-BAY-NGOC cùng ô ở S01-00-a và S01-01-b. - Mặt cắt cánh, dòng khí, hạt áp suất dùng chung ô x6 y36 w78 h22 suốt S02-01 → S03-03 (cắt cut vì cùng cánh, chỉ thêm lớp). - Mũi tên lực nâng cùng ô (x26 y16 w16 h28) ở S02-03 và S03-02/03; hàng mũi tên ép cùng ô ở S03-02/03. - Nhãn '400 tấn', 'áp suất cao' giữ nguyên qua khung nối tiếp. Các cut giữa khung giống nhau đều có phần tử mới. Gió và dòng khí đi trái → phải, động cơ phụt ra sau (trái), lực đẩy về trước (phải). |
| DSN-A11 | Thương hiệu | Linh vật phản ứng 2–3 lần ở điểm nhấn và có mặt ở cảnh kết; biểu cảm có trong bộ nhận diện | Nghiêm trọng | auto | ✅ Đạt | Khỉ phản ứng 3 lần (S01-01-b:tham-hoi, S05-01-a:ngac-nhien, S05-02-a:vui-mung) và có mặt ở cảnh kết S05-03-a. |
| DSN-A12 | Pháp lý | Màn kết có nhãn nội dung AI của kênh (đúng chữ, ≥ cỡ quy định, đúng vị trí kênh chọn, hiện ≥ 2 giây) | Chặn | auto | ✅ Đạt | Khung cuối S05-03-a/e5 có nhãn AI "Giọng đọc tạo bằng AI" 30 px, sát mép dưới (đáy 98.6% chiều cao), hiện khoảng 3.3 giây (ước; timeline kiểm lại bằng mốc thật). |
