# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** guong-va-anh
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T23:27:09+07:00 · **Chốt:** 2026-12-03T23:27:10+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `6ef77a96877c616c` |
| `00_brief/brief.yaml` | `606db56dca7a7e1a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 31 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 16 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.38–4.50 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 110s so với mục tiêu 110s (lệch 0%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: gương lật trái phải, mặt không đối xứng hoàn toàn (Amestoy và cộng sự 2010, SRC2); thí nghiệm 1977 — người tham gia ưa ảnh lật của mình, bạn thân/người yêu ưa ảnh thật (Mita, Dermer, Knight, SRC1, được SRC2 và nhiều giáo trình tâm lý dẫn lại); ảnh tự chụp ở khoảng 30 cm (12 inch) làm chân mũi rộng hơn khoảng 30% so với 1,5 m (5 feet) (Ward và cộng sự 2018, JAMA Facial Plastic Surgery, SRC3; thông cáo Rutgers SRC4); camera trước cho xem trước kiểu gương nhưng ảnh lưu bị lật lại (SRC5); người ta nhận ra mặt mình ở bản được làm hấp dẫn hơn thật (Epley và Whitchurch 2008, SRC6). Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn: bốn bài khoa học bình duyệt (JPSP 1977, Frontiers in Psychology 2010, JAMA Facial Plastic Surgery 2018, PSPB 2008), thông cáo của trường đại học tác giả (Rutgers) và một trang hướng dẫn công nghệ cho chi tiết camera trước. Mọi đoạn chứa khẳng định có source_ids; câu nhử, câu hỏi, lời mời không cần nguồn. Tiêu đề nguồn viết ngắn 'Tổ chức - Tên bài', tóm tắt ở note (bài học video trước). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'khoảng ba mươi phần trăm' (nguồn: 30% nam, 29% nữ); 'đa số chọn tấm lật'; 'phần đông chọn bản đã được làm đẹp hơn' — không nêu phần trăm vì bài tóm tắt dẫn số khác nhau; 'có những điện thoại' thay vì mọi điện thoại; phép thử cuối nói 'rất có thể bạn sẽ thấy nó quen hơn'. Không nói gương 'lật trước sau' để khỏi rối. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: thí nghiệm nêu bằng năm, không đọc tên tác giả; không nêu hãng điện thoại; không nêu tên người nổi tiếng. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); điện thoại vẽ chung chung, không hãng, không ứng dụng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay người nổi tiếng; nhân vật là bạn nhỏ hoạt hình tự vẽ có chi tiết lệch một bên. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính; không nhắc phẫu thuật thẩm mỹ; mẹo duy nhất là để điện thoại xa ra rồi phóng to (đúng nguồn SRC3). |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; giọng văn tích cực về ngoại hình: 'ảnh lạ không phải vì bạn xấu đi', phù hợp mọi lứa tuổi, không gây tự ti. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (bạn nhỏ, gương, tấm ảnh, sơ đồ tia tới ống kính, khuôn mặt mũi rộng/bình thường, dãy khuôn mặt); không dùng ảnh từ các bài báo hay sách; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao mặt bạn trong gương và trong ảnh lại khác nhau' được trả đủ bằng ba lý do có nguồn (gương lật + mặt không đối xứng + thói quen; điện thoại chụp gần và camera trước lật; não tô đẹp mặt mình) và một câu trả lời cho 'đâu là mặt thật'. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — gương lật trái phải, mặt không đối xứng; thí nghiệm 1977 (tự mình chọn ảnh lật, bạn bè chọn ảnh thật); 30 cm làm chân mũi rộng hơn khoảng 30% so với 1,5 m; camera trước xem như gương, ảnh lưu có thể lật; não nhớ mặt mình đẹp hơn thật; phép thử lật ảnh; câu hỏi bình luận; lời kêu gọi Theo dõi. Ước tính 110,0 s ở 4,5 âm tiết/giây (hiệu chỉnh từ giọng thật của chính video này) cho mục tiêu 110 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'GƯƠNG HAY ẢNH: ĐÂU LÀ MẶT THẬT?' + whoosh; câu đầu gọi đúng trải nghiệm ai cũng có ('Soi gương, bạn thấy mình khá ổn. Nhưng nhìn tấm ảnh bạn bè chụp, bạn lại thấy mặt mình hơi lạ'); câu hai đặt câu hỏi và lời hứa ('lý do thứ ba khá bất ngờ'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh: móc → gương lật trái phải → vì sao ta thích bản trong gương → chiếc điện thoại → lý do bất ngờ nhất → kết. Câu nhử ở mỗi chỗ chuyển: 'lý do thứ ba khá bất ngờ', 'Nhưng chỉ là lật thôi, sao lại thấy lạ đến vậy?', 'Lý do thứ hai nằm ngay trong tay bạn', 'Còn một bẫy nữa', 'Và lý do thứ ba, bất ngờ nhất'. Lời hứa đầu được trả ở S05. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'hiệu ứng tiếp xúc đơn thuần' nói là 'não thích những gì nó đã quen'; 'méo phối cảnh' nói là 'phần nào gần ống kính hơn sẽ trông to ra'; 'morph' nói là 'chỉnh đẹp hơn, có bản kém hơn'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Ba phép thử người xem tự làm (giơ tay phải trước gương, để điện thoại xa rồi phóng to, lật ngang ảnh tự chụp); hai thí nghiệm có thật với kết quả bất ngờ; một con số cầm nắm được (30 cm → mũi rộng hơn khoảng 30%); chốt an ủi đáng nhớ 'Bạn chỉ đang nhìn mình theo chiều mà người khác vẫn thấy mỗi ngày'. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; câu ngắn tạo nhịp ('Lý do thứ nhất: gương lật trái phải.', 'Đa số chọn tấm lật.', 'Còn một bẫy nữa.'); câu nhử trước mỗi phần; kết quả thí nghiệm đặt cuối câu để nhấn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('ngôi tóc', 'nốt ruồi', 'lông mày', 'xăng ti mét', 'lẻ tám', 'phóng to'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('khá ổn', 'hơi lạ, hơi lệch', 'tự chụp', 'phóng to'). Câu dài nhất S05-02 (khoảng 36 âm tiết) có dấu phẩy ngắt thành bốn cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('ba mươi xăng ti mét', 'ba mươi phần trăm', 'một mét rưỡi', 'một nghìn chín trăm bảy mươi bảy', 'hai nghìn không trăm mười tám', 'hai nghìn không trăm lẻ tám'). Không có từ nước ngoài nên meta.pronunciation rỗng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải, ấm áp ở đoạn kết. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S02-04 lần lượt khoanh ngôi tóc, nốt ruồi, lông mày, khoé miệng rồi mặt lật ngang và các vòng nhảy sang bên kia (mọi chi tiết đổi bên); S04-02 tia từ mũi và tai về ống kính, mũi phình (gần thì to); S05-02 dãy khuôn mặt, con trỏ dò (chọn bản nào). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bạn nhỏ hoạt hình, gương có khung, tấm ảnh, điện thoại chung chung, sơ đồ nhìn ngang có tia, khuôn mặt có vạch đo, dãy khuôn mặt, bộ não, lịch; Khỉ và logo của kênh. Không người thật, không logo hãng. |
