# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** diem-mu
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T07:48:41+07:00 · **Chốt:** 2026-12-03T07:48:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `edd13926d45af110` |
| `00_brief/brief.yaml` | `3cc80b977295c98e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 32 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 9 nguồn, 22 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.33–4.47 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 104.4s so với mục tiêu 110s (lệch 5%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: đĩa thị không có tế bào que, nón (Britannica Blind spot SRC1); hơn một triệu tế bào hạch, đĩa thị 1,5 mm (Britannica Optic nerve SRC2); dây thần kinh nằm trước cảm biến, chui qua một lỗ trên võng mạc, ví như máy ảnh đi dây trước ống kính, bạch tuộc nối dây từ phía sau không có điểm mù (National Geographic, Ed Yong SRC3); lệch 12–15° phía thái dương, não nội suy từ xung quanh và mắt kia, Mariotte trình bày ở triều đình Louis XIV (Wikipedia Blind spot SRC4); não tô màu nền, nối liền đường thẳng, gần chín Mặt Trăng tròn (Scientific American SRC5); Mariotte những năm 1660, vùng mù tuyệt đối nhưng hai mắt không khuyết (The Ophthalmologist SRC6); thí nghiệm hai mẩu giấy trên tường (Linda Hall Library SRC7); 1–1,2 triệu sợi (Wikipedia Optic disc SRC8); võng mạc bạch tuộc lộn ra (Hanke & Kelber, Frontiers in Physiology 2020 SRC9). Không khẳng định nào thiếu nguồn. Đã bỏ chuyện đồng xu và con số 17 Mặt Trăng. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 9 nguồn: bài bình duyệt (Hanke & Kelber 2020, Frontiers in Physiology), Britannica (2 mục), Scientific American, National Geographic, The Ophthalmologist (tạp chí chuyên ngành mắt), Linda Hall Library (thư viện khoa học), Wikipedia cho số liệu giải phẫu và lịch sử. Mỗi đoạn chứa khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'khoảng một triệu sợi' (nguồn 1–1,2 triệu), 'chừng một phẩy năm mi li mét', 'gần chín Mặt Trăng tròn', 'những năm một nghìn sáu trăm sáu mươi' (không chốt một năm vì nguồn ghi 1660 và 1668); 'trình diễn trước triều đình' không thêm chi tiết đồng xu chưa có nguồn. Tiêu đề 'lỗ thủng' được giải thích đúng: chỗ dây thần kinh chui xuyên võng mạc. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: Mariotte chỉ nói đúng điều nguồn ghi (phát hiện những năm 1660, thí nghiệm hai mẩu giấy, trình diễn ở triều đình). |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); máy ảnh, điện thoại vẽ chung chung, không hãng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật: Mariotte không vẽ chân dung, chỉ vẽ căn phòng xưa và bức tường có hai mẩu giấy; nhân vật là bạn nhỏ hoạt hình. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế: điểm mù sinh lý là bình thường ở mọi người, video không nói về bệnh mắt; phép thử chỉ là nhìn màn hình, an toàn. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; 'lỗ thủng' được giải thích ngay là cấu tạo bình thường, không gây hoảng; phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (bạn nhỏ, mặt cắt mắt, võng mạc phóng to, máy ảnh, bầu trời Mặt Trăng, màn thử, căn phòng xưa, bạch tuộc); không ảnh hay chân dung thật; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mắt bạn có một lỗ thủng, và não đang giấu nó đi' được trả đủ: lỗ là gì và vì sao có (dây thần kinh chui ra qua đĩa thị không có tế bào bắt sáng), to cỡ nào (gần chín Mặt Trăng), não giấu bằng cách nào (hai mắt che nhau, tô màu, nối đường), và người xem tự tìm thấy nó trên màn hình. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — dây thần kinh phía trước, khoảng một triệu sợi, đĩa thị 1,5 mm không tế bào bắt sáng; gần chín Mặt Trăng; hai mắt che nhau, não tô vào; phép thử trên màn hình; Mariotte những năm 1660; bạch tuộc không có điểm mù; câu hỏi bình luận và CTA đúng brief.cta. Ước tính 104,4 s (24 đoạn giọng ở 4,47 âm tiết/giây + 1 s ảnh bìa + 3 s lặng cho phép thử) trong ±15% của 110 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'MẮT BẠN CÓ MỘT LỖ THỦNG?' + whoosh; câu đầu nói ngay điều gây sốc về chính người xem ('Ngay lúc này, trong mỗi mắt bạn có một chỗ hoàn toàn không nhìn thấy gì'), câu hai tạo nghịch lý (không nhỏ mà chưa từng thấy), câu ba hứa 'bạn sẽ tự tìm thấy nó ngay trên màn hình này' giữ người xem tới phép thử. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh: móc → vì sao có lỗ → to cỡ nào, sao không thấy → thử ngay → Mariotte và bạch tuộc → kết. Cầu nối: 'Vì', 'Lạ là', 'rồi', 'Đó là', 'Giống như', 'Vậy sao ta không thấy? Thứ nhất… Thứ hai', 'Giờ thử nhé', 'Rồi', 'Thấy chưa?', 'Và', 'Điểm mù giấu kỹ đến mức', 'Ông còn', 'Còn bạch tuộc thì sao?', 'Vậy'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: võng mạc giải thích ngay ('lớp màng… phủ dày tế bào bắt sáng'); không dùng 'đĩa thị', 'tế bào hạch', 'que, nón', 'lấp đầy tri giác' — nói 'chỗ chui ra', 'tế bào bắt sáng', 'não tô vào'. Ví von máy ảnh đi dây trước cảm biến. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Có thí nghiệm người xem làm ngay trên chính màn hình đang xem (điểm nhớ nhất), con số bất ngờ (gần chín Mặt Trăng), chuyện lịch sử ngắn, so sánh bạch tuộc; chốt bằng ý đáng nhớ 'thứ bạn thấy là bức tranh não vẽ lại'; câu hỏi bình luận dễ trả lời (có/không). |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; 3 s lặng giữa lời dặn và 'Thấy chưa?' để người xem làm phép thử. Câu ngắn tạo nhịp: 'Đó là điểm mù.', 'Giờ thử nhé.', 'Nhắm mắt trái lại.', 'Thấy chưa?'; câu hỏi tạo ngừng ('Vậy sao ta không thấy?', 'Còn bạch tuộc thì sao?'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('võng mạc', 'chằm chằm', 'mi li mét', 'triều đình', 'bạch tuộc', 'lặng lẽ'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('chui ra', 'khoét một lỗ', 'luồn dây', 'nhìn chằm chằm', 'tô kín'). Câu dài nhất khoảng 28 âm tiết (S05-01, S02-03) có dấu phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('một triệu', 'một phẩy năm mi li mét', 'chín Mặt Trăng', 'những năm một nghìn sáu trăm sáu mươi'). Tên nước ngoài duy nhất 'Mariotte' có cách đọc 'ma ri ốt' trong meta.pronunciation (viết rời âm tiết, đúng vần). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; nhấn bằng câu hỏi, lời mời thử, cú lật 'không thành lỗ đen, mà thành đúng màu nền'. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S02-02 tia sáng đi qua lớp dây thần kinh rồi mới tới tế bào (dây nằm phía trước); S02-03 sợi dây gom về một điểm chui ra sau (thành dây thần kinh thị giác); S03-01 vùng mù che gần chín Mặt Trăng (to bất ngờ); S03-03 hai điểm mù ở hai bên, vùng mắt kia phủ lên (hai mắt che nhau); S04-04 chấm tròn biến mất (tự thấy điểm mù); S05-04 mắt bạch tuộc dây đi phía sau (không có lỗ). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bạn nhỏ hoạt hình trong phòng, mặt cắt mắt giản lược, võng mạc phóng to, máy ảnh, bầu trời đêm, màn thử (dấu cộng, chấm tròn), căn phòng xưa và cung điện không người, bạch tuộc dưới biển; Khỉ và logo dùng PNG của kênh. Không người thật, không logo hãng. |
