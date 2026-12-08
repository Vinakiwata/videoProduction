# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** lo-cua-so-may-bay
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T21:38:54+07:00 · **Chốt:** 2026-12-03T21:38:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `26b1b0fd03f7a119` |
| `00_brief/brief.yaml` | `d9ee2f401179c597` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 30 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 8 nguồn, 20 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.39–4.46 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 111.3s so với mục tiêu 110s (lệch 1%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: ba tấm acrylic, tấm ngoài chịu lực chính, tấm giữa dự phòng (sổ tay 737: 1,5 lần áp suất làm việc), tấm trong chống xước không chịu lực, khe không khí, lỗ cân bằng áp suất khoang–khe để lực chỉ lên tấm ngoài, chống mờ (Gizmodo dẫn sổ tay Boeing 737 và Moncur, GKN Aerospace — SRC1; Business Insider hỏi FAA — SRC8; IFLScience — SRC3); lỗ quyết định tấm ngoài hỏng trước, xả hơi ẩm (Fortune dẫn Vanhoenacker — SRC2); độ cao khoang ≤ 2 438 m (EASA/FAA — SRC5); chênh áp 8–9 psi (AOPA — SRC6) → tự tính 351 kg lực trên tờ A4, nói 'hơn ba trăm'; Comet 1954 nứt từ góc cửa (FAA — SRC7); quy định chịu một hỏng hóc đơn lẻ (14 CFR 25.775 — SRC4). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 8 nguồn: ba văn bản/trang của cơ quan nhà nước (FAA 14 CFR 25.775, EASA CS 25.841, FAA Lessons Learned), hiệp hội phi công AOPA, và bốn bài báo dẫn tài liệu gốc (sổ tay bảo dưỡng Boeing 737, kỹ sư GKN Aerospace, phi công Vanhoenacker, FAA). Mọi đoạn chứa khẳng định có source_ids; câu nhử và lời mời không có khẳng định. Lần duyệt lại 03/12: chỉ rút gọn tiêu đề nguồn thành 'Tổ chức - Tên bài' và chuyển phần tóm tắt sang trường note (để chữ đăng TikTok/Reels có tên nguồn ngắn); lời đọc, cảnh, thời lượng và meta không đổi (so sánh scenes/meta trước–sau: giống hệt). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'hơn ba trăm ki lô gam' dùng cận dưới chênh áp; 'khoảng hai nghìn bốn trăm mét' là giới hạn trên của quy định; 'kính đỡ đọng sương' (nguồn ghi kính đôi khi vẫn mờ); không nêu kích thước lỗ; Comet nói 'vết nứt lan ra từ góc những ô cửa vuông' đúng kết luận FAA, không nói đó là nguyên nhân duy nhất. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: Comet nêu đúng sự kiện lịch sử theo FAA; không nêu hãng hàng không; không nêu tên người trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); máy bay chung chung, không hãng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; không hình tai nạn; nhân vật là bạn nhỏ hoạt hình chung chung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính; không khuyến khích động vào cửa sổ máy bay — chỉ mời 'nhìn' và 'tìm nó'. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; tai nạn Comet nhắc ngắn, không chi tiết thương vong; nội dung trấn an (lỗ là thiết kế an toàn), phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (cửa sổ, mặt cắt ba lớp, sơ đồ áp suất, ô cửa vuông có vết nứt); không dùng hình sổ tay bảo dưỡng hay ảnh chụp từ bài báo; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cửa sổ máy bay có một lỗ thủng, và nó giúp bạn an toàn' được trả đủ: lỗ có thật, nằm ở lớp giữa, và giải thích cụ thể vì sao nó làm máy bay an toàn hơn (dồn lực lên lớp ngoài, giữ lớp giữa làm dự phòng). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — lực hơn 300 kg mỗi tờ A4, lặp lại mỗi chuyến; Comet 1954 → bo tròn, dự phòng; ba lớp; lỗ cân bằng áp suất, lực dồn lên lớp ngoài, lớp giữa dự phòng gánh thay; hơi ẩm; lần tới bay tìm lỗ; câu hỏi bình luận; lời kêu gọi Theo dõi. Ước tính 111,3 s trong ±15% của 110 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'CỬA SỔ MÁY BAY BỊ THỦNG?' + whoosh; câu đầu đặt người xem vào ghế cửa sổ và chỉ đúng chỗ nhìn ('nhìn sát mép dưới tấm kính... một lỗ thủng nhỏ xíu'); câu hai tạo căng thẳng rồi lời hứa ('nghe thật đáng sợ. Nhưng chính nó đang giữ bạn an toàn, theo một cách khéo hơn bạn nghĩ'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc → cửa sổ phải chịu gì → ba lớp kính → lỗ thủng làm gì → kết. Câu nhử giữ người xem ở mỗi chỗ chuyển: 'Trước hết, hãy xem cửa sổ phải chịu gì', 'Đó chính là chìa khóa của lỗ thủng', 'Vậy sao lại khoan thủng một lớp quan trọng như thế?', 'Lỗ còn một việc nữa', 'Lần tới bay, nhớ tìm nó nhé' (trả lời câu mở đầu 'Lần tới ngồi cạnh cửa sổ'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'chênh áp' nói là 'không khí trong khoang đẩy ra mạnh hơn hẳn bên ngoài đẩy vào'; 'psi' đổi thành sức nặng trên một tờ A4; 'độ cao áp suất khoang' nói là 'như đang đứng trên một ngọn núi'; 'fail-safe' nói là 'nếu một phần hỏng, vẫn còn dự phòng'; 'acrylic' nói là 'nhựa trong'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Ví dụ cầm nắm được (tờ A4 và hơn 300 kg; ngọn núi 2 400 m); một bài học lịch sử có thật (Comet) dẫn tới nguyên tắc dự phòng; bí ẩn được giải theo lớp (ba lớp → câu hỏi → lỗ làm gì); chốt bằng ý đáng nhớ 'lỗ thủng quyết định trước lớp nào hỏng'; lời mời làm ngay ở chuyến bay sau; câu hỏi bình luận dễ trả lời. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; câu ngắn tạo nhịp ('Nó không chịu lực.', 'Vậy sao lại khoan thủng một lớp quan trọng như thế?'); câu nhử trước mỗi phần; con số lớn đặt cuối câu để nhấn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('lỗ thủng', 'cất cánh', 'nứt', 'khiên', 'đọng sương'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('nhìn sát', 'nhỏ xíu', 'được nghỉ', 'gánh thay'). Câu dài nhất khoảng 27 âm tiết (S02-05) có dấu phẩy ngắt. Không ký hiệu trong lời đọc ('A bốn' viết theo cách đọc). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('mười cây số', 'hai nghìn bốn trăm mét', 'ba trăm ki lô gam', 'một nghìn chín trăm năm mươi tư'); 'A bốn' và tên Comet có cách đọc trong meta.pronunciation ('a bốn', 'cô mét'). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; phần tai nạn kể ngắn, trung tính. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 cửa sổ có vòng sáng khoanh lỗ nhỏ (chỗ cần tìm); S02-03 mặt cắt thân máy bay mũi tên ra lớn hơn mũi tên vào, tờ A4 bị khối nặng đẩy (lực lớn); S02-05 ô cửa vuông có vết nứt lan từ góc; S03-02→04 từng lớp sáng lên theo lời; S04-02 chấm không khí qua lỗ vào khe, mũi tên hai bên lớp giữa bằng nhau; S04-05 lớp ngoài nứt, mũi tên chuyển sang lớp giữa; S04-07 sương tan dần, mây hiện ra. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: cửa sổ máy bay nhìn từ trong, máy bay giữa trời, ngọn núi, mặt cắt thân, tờ A4 và khối nặng, ô cửa vuông/bo tròn, mặt cắt ba lớp kính, bạn nhỏ cạnh cửa sổ; Khỉ và logo của kênh. Không người thật, không logo hãng. |
