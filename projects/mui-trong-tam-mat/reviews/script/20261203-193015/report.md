# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** mui-trong-tam-mat
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T19:30:15+07:00 · **Chốt:** 2026-12-03T19:30:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `385b3db9d294de42` |
| `00_brief/brief.yaml` | `829adf29dd670446` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 39 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 26 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 30 đoạn giọng, tốc độ 4.29–4.47 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 117.2s so với mục tiêu 120s (lệch 2%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: mũi chiếm 10–15% tầm nhìn mỗi mắt, lọc nhờ không tương ứng hai mắt, không đổi, không liên quan, dễ đoán nên bị 'giải thích đi', nhoè và ở rìa, trong suốt, chú ý là thấy (Quiroga Rodríguez 2026, Neuropsychologia — SRC1); nhắm một mắt thấy khối mờ, nhìn là dự đoán, lấp điểm mù, giấu mạch máu trước tế bào cảm quang (Live Science dẫn Webster — SRC2); trong tầm lấy nét tối thiểu, mắt kia nhìn thấy phía sau nên trong suốt, gọng kính (IFLScience — SRC3); mũi gần như trong suốt (Scientific American — SRC4). Phần mới: hai bóng mũi trong suốt khi để ý bằng hai mắt (SRC1, SRC3, SRC4); ngón tay sát mũi nhoè và tách đôi (tầm lấy nét tối thiểu SRC3, không tương ứng hai mắt SRC1); bóng mạch máu hiện thành đường ngoằn ngoèo tối khi khám mắt (SRC2); nếu không giấu là bất lợi (SRC2, SRC3). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 4 nguồn: một bài tổng quan bình duyệt mới nhất về đúng chủ đề (Neuropsychologia 2026), Live Science và IFLScience dẫn lời nhà khoa học thị giác Michael Webster và tác giả bài tổng quan, Scientific American. Mọi đoạn chứa khẳng định có source_ids; câu đùa và lời mời không có khẳng định. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'khoảng mười tới mười lăm phần trăm'; 'có thể bạn sẽ thấy hai cái bóng' (không phải ai cũng nhận ra ngay); 'gần như trong suốt'; 'chưa bao giờ bị xóa hẳn'; lý do nhoè nói 'chẳng giống một vật thật' (nguồn ghi là giả thuyết của một số nhà nghiên cứu); câu nhử 'lý do thứ ba mới làm các nhà khoa học tò mò nhất' khớp việc bài tổng quan 2026 dành phần chính cho cơ chế dự đoán; không nêu số khoảng nhìn rõ. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: không nêu tên nhà khoa học trong lời đọc; nguồn ghi đúng tác giả, tạp chí, số DOI. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); kính chỉ là ví dụ chung, không nêu hãng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật: nhân vật là bạn nhỏ hoạt hình chung chung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính. Phép thử an toàn: nhắm từng mắt. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; nội dung giáo dục, phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (góc nhìn từ mắt, hai mắt và tầm nhìn hình quạt, mặt nghiêng, bộ não, kính, mặt cắt mắt, ngón tay nhoè tách đôi, bóng mạch máu); không dùng ảnh từ bài báo; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mũi bạn luôn trong tầm mắt, nhưng bạn không thấy nó' được trả đủ: người xem tự thấy mũi bằng ba phép thử, rồi nghe ba lý do não giấu mũi; lời hứa đầu video ('đến cuối video, bạn sẽ khó quên được nó') được trả ở cuối bằng chính hiện tượng (chú ý là thấy mũi). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief (bản làm lại theo yêu cầu chủ dự án: chi tiết hơn, gây tò mò): đủ ba phép thử (nhắm từng mắt, hai bóng mũi, ngón tay sát mũi), 10–15%; lý do 1 nối với hai bóng vừa thấy; lý do 2 quá gần, nhoè; lý do 3 não đoán trước, gọng kính, điểm mù, mạch máu và bóng của chúng khi khám mắt, nếu không giấu; chú ý là thấy, trả lời hứa; câu hỏi bình luận; lời kêu gọi Theo dõi. Ước tính 117,2 s trong ±15% của 120 s (hiệu chỉnh theo giọng thật của chính video này, 4,47 âm tiết/giây); giọng thật đo 114,3 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'MŨI LUÔN TRONG TẦM MẮT?' + whoosh; câu đầu là bí ẩn chưa gọi tên ('Có một thứ chắn ngay giữa tầm mắt bạn suốt cả đời, mà bạn gần như chưa từng nhìn thấy'), câu hai đặt lời hứa giữ chân tới cuối ('đến cuối video, bạn sẽ khó quên được nó'), rồi mời làm ngay kèm 1,5 s lặng. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh: móc → ba phép thử → lý do 1 → lý do 2 → lý do 3 → kết. Câu nhử giữ người xem ở mỗi chỗ chuyển: 'To cỡ đó, sao bình thường lại biến mất?', 'Phép thử thứ hai', 'Vì sao lại thế? Có ba lý do, và lý do cuối cùng kỳ lạ nhất', 'Vậy còn lý do khác', 'Nhưng lý do thứ ba mới làm các nhà khoa học tò mò nhất', 'Như lúc này đây. Khỉ đã hứa rồi mà'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'không tương ứng hai mắt' nói là 'mỗi mắt thấy mũi ở một chỗ khác nhau'; 'xử lý dự đoán' nói là 'não đoán trước thế giới'; 'tầm lấy nét tối thiểu' nói là 'gần hơn cả khoảng cách gần nhất mà mắt nhìn rõ được'; 'tế bào cảm quang' nói là 'lớp tế bào bắt sáng'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Mạch tò mò có chủ đích: bí ẩn chưa gọi tên → tự khám phá (nhắm mắt) → bí ẩn sâu hơn (hai bóng mũi trong suốt) → hứa ba lý do, cái cuối lạ nhất → mỗi lý do kết bằng một câu mở sang lý do sau → chi tiết bất ngờ (bóng mạch máu khi khám mắt) → trả lời hứa bằng chính trải nghiệm của người xem. Ba lý do đánh số; ví dụ đời thường (gọng kính, ngón tay); câu hỏi bình luận mở. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; hai khoảng 1,5 s lặng cho hai phép thử; câu ngắn tạo nhịp ('Thấy chưa?', 'Đổi mắt đi.', 'Như lúc này đây.'); câu hỏi tạo ngừng ('Vì sao lại thế?'); câu nhử trước mỗi lý do; câu đùa trả lời hứa ở cuối. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('tầm mắt', 'nhoè', 'trong suốt', 'gọng kính', 'mạch máu'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('nhắm một mắt', 'khối mờ', 'trong như thủy tinh', 'gạt sang một bên', 'đường ngoằn ngoèo'). Câu dài nhất khoảng 25 âm tiết có dấu phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('mười tới mười lăm phần trăm'). Không có tên nước ngoài trong lời đọc nên không cần cách đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; một câu đùa nhẹ ở cuối đúng hiện tượng. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 góc nhìn có vòng dấu hỏi chỗ mũi mà trống (có thứ ở đó mà không thấy); S02-01/02 khối mũi ở góc dưới trái rồi phải (đổi mắt, đổi bên); S02-04→06 hai vòng khoanh hai góc dưới rồi hai bóng mũi mờ hiện ra; S03-02 hai bóng ghi 'mắt phải thấy'/'mắt trái thấy' (nối phép thử với lý do); S04-02 ngón tay sát mũi tách đôi; S05-02 quả bóng bất ngờ được khoanh sáng; S05-07 bóng mạch máu hiện ra như rễ cây tối; S05-08 vết mờ đặc chắn giữa khung (nếu não không giấu). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: góc nhìn căn phòng có khối mũi nhoè (dải chuyển màu), ngón tay nhoè tách đôi, sơ đồ hai mắt với tầm nhìn hình quạt, mặt nghiêng, bộ não, kính, mặt cắt mắt, bóng mạch máu; Khỉ và logo của kênh. Không người thật, không logo hãng. |
