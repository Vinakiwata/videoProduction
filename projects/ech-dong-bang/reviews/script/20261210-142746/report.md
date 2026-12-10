# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ech-dong-bang
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T14:27:46+07:00 · **Chốt:** 2026-12-10T14:27:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `356917df571e1506` |
| `00_brief/brief.yaml` | `fc4fc6ba731fe77e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 37 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 28 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 31 đoạn giọng, tốc độ 4.38–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 98.9s so với mục tiêu 105s (lệch 6%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: đóng băng qua đông, tan mùa xuân (SRC1, SRC4); rừng lạnh Bắc Mỹ tới Alaska, −45 °C (SRC1); ếch thường dưới đáy nước, ếch gỗ dưới lá (SRC1, SRC4); băng từ da theo mạch máu (SRC4); băng quanh cơ quan, mắt trắng (SRC1); tim đập chậm nhiều giờ rồi ngừng (SRC5); không thở (SRC1, SRC3); gan tiết đường, băng chỉ ngoài tế bào, đường máu 100 lần, người 2–10 lần (SRC1); 7 tháng, −34 °C, tan–đông tích đường, tim não im lặng (SRC2, SRC3); 60% thành băng (SRC3); tan từ trong ra, chưa biết vì sao tim đập lại, đẻ trứng sớm (SRC1). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 5 nguồn: Cục Công viên Quốc gia Hoa Kỳ (NPS, Gates of the Arctic), nghiên cứu Đại học Alaska Fairbanks 2014 qua AccuWeather, Audubon (phỏng vấn giám đốc Viện Sinh học Bắc Cực), National Geographic, PBS NOVA (phỏng vấn nhà nghiên cứu Đại học Miami, Ohio). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'tới khoảng bảy tháng', 'tới sáu mươi phần trăm', 'gấp khoảng một trăm lần'; nhiệt độ đổi từ độ F và làm tròn; nói rõ khoa học chưa biết điều gì làm tim đập lại. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng ảnh thật; ếch, rừng tuyết, tế bào vẽ hoạt hình; không cảnh ghê. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Câu về đường máu người chỉ so sánh để thấy mức kỳ lạ, không lời khuyên y tế. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'đóng băng cả mùa đông rồi sống lại' đúng với nguồn (NPS, Đại học Alaska); 'sống lại' theo nghĩa tim và não hoạt động trở lại sau khi tan băng. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: ếch gỗ Bắc Mỹ, đóng băng, tim ngừng, đường chống đông, băng ngoài tế bào, 7 tháng ở Alaska, tan từ trong ra, bình luận, tập sau, Theo dõi. Ước tính 98,9 s ở 4,58 âm tiết/giây cho mục tiêu 105 s (−6%); thêm nhịp thở ở timeline khoảng 107–112 s, trong khung 90–120 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc: lời vào từ 0 s, câu đầu khẳng định lạ trùng tiêu đề; câu 2 leo thang 'Tim ngừng đập, không thở suốt nhiều tháng, vậy mà mùa xuân nó lại nhảy đi!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh, 4 câu hỏi móc cách 18–20 s (bài học tập gấu túi: không để quãng > 30 s không có móc): 'sao không chết cóng?' ~18,9 s → trả lời 20,5 s; 'điều gì giữ cho nó không chết?' ~37,6 s → 39,5 s; 'nằm đông cứng bao lâu?' ~55,8 s → 57,6 s; 'mùa xuân sống lại thế nào?' ~75,3 s → 77,1 s; rồi kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Thuỷ tinh thể' đi kèm 'trong mắt' và hình mắt trắng; 'chất chống đông' giải thích bằng 'giữ cho bên trong tế bào không bị đóng băng'; 'tế bào' quen với học sinh; nhiệt độ nói bằng độ C. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: hiện tượng có thật đầy kịch tính (tim ngừng nhiều tháng), giải thích đủ sâu (băng ngoài tế bào, đường trong tế bào), chi tiết đời thường so sánh với người, một bí ẩn khoa học còn mở; lời mời bình luận vui và cá nhân. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 8–26 âm tiết, xen câu ngắn ('Vậy làm sao nó không chết cóng?', 'Vậy điều gì giữ cho nó không chết?'); kết ba câu với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('thuỷ tinh thể', 'chống đông', 'đông cứng'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; câu dài nhất (S03-04, S05-02) có phẩy và hai chấm ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số đọc bằng chữ ('âm bốn mươi lăm độ C', 'một trăm lần', 'bảy tháng', 'âm ba mươi tư độ C', 'sáu mươi phần trăm'); 'Alaska' khai cách đọc 'A lát ca'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 ếch phủ băng mắt trắng; S03-03 mắt chuyển trắng đục; S03-09 băng chỉ ở khe giữa tế bào; S05-02 ba bước tim → não → chân. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: ếch gỗ, rừng tuyết, mặt cắt hồ và đất, mặt cắt cơ thể, tế bào, nhiệt kế, lịch, cột so sánh, vũng nước và trứng, vỏ ốc; Khỉ và logo. |
