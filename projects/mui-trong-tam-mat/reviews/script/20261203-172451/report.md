# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T17:24:51+07:00 · **Chốt:** 2026-12-03T17:24:52+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `32cdf8fb95667cbb` |
| `00_brief/brief.yaml` | `cdfbbc1019bc835f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 28 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 20 đoạn giọng, tốc độ 4.29–4.51 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 79.5s so với mục tiêu 90s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: mũi chiếm 10–15% tầm nhìn mỗi mắt, lọc nhờ không tương ứng hai mắt, không đổi, không liên quan, dễ đoán nên bị 'giải thích đi', nhoè và ở rìa, trong suốt, chú ý là thấy (Quiroga Rodríguez 2026, Neuropsychologia — SRC1); nhắm một mắt thấy khối mờ, nhìn là dự đoán, lấp điểm mù, giấu mạch máu trước tế bào cảm quang (Live Science dẫn Webster — SRC2); trong tầm lấy nét tối thiểu, mắt kia nhìn thấy phía sau nên trong suốt, gọng kính (IFLScience — SRC3); mũi gần như trong suốt (Scientific American — SRC4). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 4 nguồn: một bài tổng quan bình duyệt mới nhất về đúng chủ đề (Neuropsychologia 2026), Live Science và IFLScience dẫn lời nhà khoa học thị giác Michael Webster và tác giả bài tổng quan, Scientific American. Mọi đoạn chứa khẳng định có source_ids; câu đùa và lời mời không có khẳng định. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'khoảng mười tới mười lăm phần trăm'; 'gần như' không nói tuyệt đối; 'không bị xóa hẳn'; lý do nhoè nói 'chẳng giống một vật thật' (nguồn ghi là giả thuyết của một số nhà nghiên cứu, lời đọc không khẳng định não 'biết'); không nêu số khoảng nhìn rõ. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: không nêu tên nhà khoa học trong lời đọc; nguồn ghi đúng tác giả, tạp chí, số DOI. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); kính chỉ là ví dụ chung, không nêu hãng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật: nhân vật là bạn nhỏ hoạt hình chung chung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính. Phép thử an toàn: nhắm từng mắt. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; nội dung giáo dục, phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (góc nhìn từ mắt, hai mắt và tầm nhìn hình quạt, mặt nghiêng, bộ não, kính, mặt cắt mắt); không dùng ảnh từ bài báo; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mũi bạn luôn trong tầm mắt, nhưng bạn không thấy nó' được trả đủ: người xem tự thấy mũi khi nhắm một mắt, rồi nghe ba lý do não giấu mũi khi mở hai mắt. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — phép thử nhắm từng mắt, mũi đổi bên, 10–15%; lý do hai mắt ghép hình, mũi trong suốt; quá gần nên nhoè; luôn y nguyên, não đoán trước, gọng kính, lấp như điểm mù; chú ý là thấy; câu hỏi bình luận; lời kêu gọi Theo dõi. Thêm hai ý có nguồn để đủ độ dài thay vì nói chậm: lợi ích (chú ý dành cho thế giới ngoài kia) và não giấu cả mạch máu trong mắt. Ước tính 79,5 s trong ±15% của 90 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'MŨI LUÔN TRONG TẦM MẮT?' + whoosh; câu đầu nói thẳng điều lạ ngay lúc người xem đang xem ('Ngay lúc này, mũi bạn đang nằm trong tầm mắt'), câu hai mời làm ngay ('Thử nhắm một mắt lại xem') kèm 1,5 s lặng để làm theo. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh: móc → phép thử → lý do 1 → lý do 2 → lý do 3 → kết. Cầu nối: 'Thấy chưa?', 'Giờ đổi mắt', 'Vậy sao bình thường nó biến mất?', 'Lý do thứ nhất / thứ hai / thứ ba', 'Nên', 'Nhờ vậy', 'Giống cách', 'Nhưng mũi không bị xóa hẳn'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'không tương ứng hai mắt' nói là 'mỗi mắt thấy mũi ở một chỗ khác nhau'; 'xử lý dự đoán' nói là 'não đoán trước thế giới'; 'tầm lấy nét tối thiểu' nói là 'gần hơn cả khoảng cách gần nhất mà mắt nhìn rõ được'; 'tế bào cảm quang' nói là 'lớp tế bào bắt sáng'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Người xem tự thấy mũi trước rồi mới nghe giải thích; ba lý do đánh số dễ nhớ; ví dụ đời thường (gọng kính); nối với điểm mù; cú lật cuối gắn với chính người xem ('Xin lỗi nhé, giờ bạn sẽ để ý tới mũi mình thêm một lúc'); câu hỏi bình luận mở. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; 1,5 s lặng sau lời mời nhắm mắt; câu ngắn tạo nhịp ('Thấy chưa?', 'Thử nhắm một mắt lại xem.'); câu hỏi tạo ngừng ('Vậy sao bình thường nó biến mất?'); câu đùa nhẹ ở cuối. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('tầm mắt', 'nhoè', 'trong suốt', 'gọng kính', 'mạch máu'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('nhắm một mắt', 'khối mờ', 'nhìn xuyên qua', 'gạt sang một bên'). Câu dài nhất khoảng 24 âm tiết có dấu phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('mười tới mười lăm phần trăm'). Không có tên nước ngoài trong lời đọc nên không cần cách đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; một câu đùa nhẹ ở cuối đúng hiện tượng. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 góc nhìn từ mắt có vòng sáng khoanh chỗ mũi mà trống (mũi ở đó mà không thấy); S02-01/02 khối mũi ở mép trái rồi nhảy sang mép phải (đổi mắt, đổi bên); S03-02 vùng bị che của mắt này nằm trong tầm nhìn mắt kia (vì sao trong suốt); S04-01 vạch khoảng nhìn rõ nằm xa hơn mũi (quá gần); S05-02 dấu chấm than khi vật lạ bay vào (não chú ý điều bất ngờ); S05-06 mạch máu trước lớp tế bào mờ dần. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: góc nhìn căn phòng có khối mũi nhoè (dải chuyển màu), sơ đồ hai mắt nhìn từ trên với tầm nhìn hình quạt, mặt nghiêng, bộ não, kính, mặt cắt mắt; Khỉ và logo của kênh. Không người thật, không logo hãng. |
