# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** giong-ghi-am
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-02T12:53:35+07:00 · **Chốt:** 2026-12-02T12:53:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `c088ae5933e44b8a` |
| `00_brief/brief.yaml` | `b78fd9fb905ac059` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 30 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 13 nguồn, 19 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.38–4.50 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 100s so với mục tiêu 110s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: hai con đường, đầu tăng phần rung trầm, đường xương mất khi nghe bản ghi (Scientific American — T. E. Hullar SRC1); đường không khí rung màng nhĩ, 'đúng vậy, bạn nghe như thế' (Popular Science/The Conversation SRC2); dây thanh làm xương sọ rung, giọng trầm hơn không ai khác nghe (Hornsby, Vanderbilt SRC3); xương truyền âm trầm tốt hơn, bản ghi nghe cao hơn (Wikipedia Bone conduction SRC4); người dẫn phát thanh Terry Gross thấy muốn bệnh, khác biệt là phần âm trầm (WHYY SRC5); bịt tai thấy như nói trong thùng (ÉTS Montréal SRC6), tới 20 dB (BBC Science Focus SRC7); cơ nhỏ nhất cơ thể (SRC8), co trước khi nói, giảm khoảng 20 dB (SRC9); nghiên cứu 2013, 80 người, chấm giọng mình hay hơn (Hughes & Harrison, Perception SRC10; Albright College SRC11); khó chịu vì bất ngờ (Discover SRC12); 1966 lộ sự lo âu (Holzman & Rousey qua SRC13). Không khẳng định nào thiếu nguồn. Đã bỏ chuyện Beethoven vì chỉ là lời đồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 13 nguồn: bài gốc bình duyệt (Hughes & Harrison, Perception 2013), thông cáo đại học (Albright College qua ScienceDaily), chuyên gia y khoa và thính học trong Scientific American, Popular Science (Washington University, Vanderbilt, bác sĩ phẫu thuật giọng), WHYY, ÉTS Montréal, BBC Science Focus, Discover; Wikipedia cho định nghĩa giải phẫu và tóm tắt nghiên cứu 1966. Mỗi đoạn chứa khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'tới hai mươi đề xi ben' (mức tối đa), 'khoảng hai mươi đề xi ben', 'phần lớn là vì bất ngờ' (nguồn nói 'có lẽ'), 'nhiều người ghét' (không nói 'ai cũng'); chuyện người dẫn phát thanh nói đúng lời kể của bà; nghiên cứu 2013 nói đúng thiết kế (không báo có giọng mình). Không nêu tên riêng tiếng Anh trong lời đọc. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: người dẫn phát thanh chỉ nói chung ('nổi tiếng nước Mỹ'), đúng lời kể trên WHYY; không nêu tên trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); điện thoại, micro, tai nghe vẽ chung chung, không hãng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình ảnh người thật; nhân vật là bạn nhỏ hoạt hình; người dẫn phát thanh chỉ minh hoạ bằng micro và đèn ON AIR, không vẽ chân dung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không nội dung y tế, pháp lý, tài chính; thí nghiệm bịt tai bằng ngón tay an toàn. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; nội dung tích cực (bớt tự ti về giọng mình), phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (bạn nhỏ, điện thoại, mặt cắt đầu, biểu đồ, micro, núm vặn, tai giữa); không dùng ảnh hay chân dung thật; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao giọng bạn nghe qua ghi âm lại lạ thế?' được trả đủ: lý do vật lý (hai con đường, xương thêm âm trầm, micro thì không), tự kiểm chứng (bịt tai), lý do sinh lý thêm (cơ nhỏ nhất), lý do tâm lý (bất ngờ, chưa quen; nghiên cứu 2013 và 1966). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — hai đường nghe, xương truyền âm trầm tốt hơn, micro chỉ thu không khí; bịt tai tới 20 dB; cơ nhỏ nhất cơ thể khoảng 20 dB; nghiên cứu 2013; câu hỏi bình luận và CTA đúng brief.cta. Ước tính 100,0 s (24 đoạn giọng ở 4,5 âm tiết/giây + 1 s ảnh bìa) trong ±15% của 110 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'GIỌNG GHI ÂM SAO LẠ THẾ?' + whoosh; câu đầu đặt người xem vào khoảnh khắc ai cũng từng trải ('Bạn bấm nghe lại đoạn ghi âm của chính mình, và giật mình: đây là giọng mình sao?'), câu hai tả đúng cảm giác ('cao hơn, mỏng hơn, lạ hoắc'), rồi một người nổi tiếng cũng sốc và cú lật 'điện thoại không ghi sai'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc → hai con đường → thử ngay → tâm lý → kết. Cầu nối: 'Ngay cả', 'Nhưng', 'Bí mật là', 'Con đường thứ nhất/thứ hai', 'Nên', 'Còn', 'Giống như', 'Và', 'Muốn nghe… Thử ngay', 'Vì', 'Chưa hết', 'Vậy sao', 'Khi không nhận ra', 'Từ năm…', 'Nghĩa là', 'Lần sau'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: không dùng 'dẫn truyền xương', 'phản xạ cơ bàn đạp', 'hiệu ứng bịt tai', 'tần số' — nói 'con đường qua xương sọ', 'âm trầm', 'cơ nhỏ nhất cơ thể tự co lại'; 'đề xi ben' đi kèm hình thanh đo và cảm giác 'to lên', 'nhỏ đi'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt bằng câu an ủi có cơ sở 'đó chính là giọng bạn bè vẫn nghe mỗi ngày'; có thí nghiệm người xem làm ngay tại chỗ, điều bất ngờ (cơ nhỏ nhất cơ thể, tự chấm giọng mình hay hơn), câu hỏi bình luận dễ trả lời. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s. Câu ngắn tạo nhịp: 'Nghe cao hơn, mỏng hơn, lạ hoắc.', 'Phần lớn là vì bất ngờ.', 'Ta chỉ chưa quen với nó.'; câu hỏi tạo ngừng ('đây là giọng mình sao?', 'Muốn nghe con đường bên trong?'); lời mời hành động 'Thử ngay'. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('lạ hoắc', 'màng nhĩ', 'xương sọ', 'ồm ồm', 'thùng phuy', 'đề xi ben', 'mi li mét', 'hồi hộp'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('bấm nghe lại', 'giật mình', 'vặn nhỏ nút âm trầm', 'bịt hai tai', 'muốn bệnh'). Câu dài nhất khoảng 30 âm tiết (S04-02, S04-04) có dấu phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai mươi đề xi ben', 'năm hai nghìn không trăm mười ba', 'tám mươi người', 'năm một nghìn chín trăm sáu mươi sáu'). Không tên nước ngoài trong lời đọc (pronunciation rỗng); 'micro' là từ Việt hoá quen dùng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; nhấn bằng câu hỏi, lời mời thử, cú lật. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 bạn nhỏ nghe điện thoại, mặt ngạc nhiên (ai cũng giật mình); S02-02/03 mặt cắt đầu, sóng đi vòng ngoài và rung lan trong xương (hai con đường); S02-04 cột âm trầm được cộng thêm; S02-05 cột âm trầm bị mất ở micro; S02-06 núm vặn âm trầm quay xuống; S03-01 bạn nhỏ bịt tai, vòng rung trầm quanh đầu; S03-04 cơ tí hon co lại; S04-03 hai cột tự chấm cao hơn. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bạn nhỏ hoạt hình trong phòng, nhóm bạn, micro phát thanh và đèn ON AIR, mặt cắt đầu nhìn nghiêng giản lược, biểu đồ cột, micro, núm vặn, tai giữa phóng to, bong bóng; Khỉ và logo dùng PNG của kênh. Không người thật, không logo hãng. |
