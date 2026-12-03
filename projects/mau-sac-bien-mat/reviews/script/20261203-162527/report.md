# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** mau-sac-bien-mat
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T16:25:27+07:00 · **Chốt:** 2026-12-03T16:25:28+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `41870d76a335247d` |
| `00_brief/brief.yaml` | `f40e514f99ec6d8f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 34 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.00–4.50 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 96.1s so với mục tiêu 100s (lệch 4%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: nhìn cố định thì mảng màu không đổi ở xa điểm nhìn mờ dần (Wikipedia SRC1, Discover SRC4 — bài thử 20 giây); mạnh hơn khi mờ, tương phản thấp, càng xa điểm nhìn (SRC1) — cơ sở cho 'màn hình nhỏ yếu hơn, cầm gần hơn'; não lấp bằng màu xung quanh (Anstis và Greenlee, i-Perception 2014, SRC6); Troxler, bác sĩ Thụy Sĩ, 1804 (SRC1); mẩu giấy trên cánh tay — thích nghi (SRC1); mắt rung nhẹ khi nhìn cố định ngăn và đảo ngược sự mờ (Neuron 2006 SRC2, PNAS 2002 SRC3, Nat Rev Neurosci 2013 SRC7); hình giữ yên trên võng mạc mờ và biến mất (thí nghiệm thập niên 1950, SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 7 nguồn: ba bài bình duyệt của nhóm Martinez-Conde (Neuron, PNAS, Nature Reviews Neuroscience), một bài trên i-Perception (Anstis và Greenlee 2014, tác giả đã đối chiếu trên PMC), Discover Magazine, và hai trang Wikipedia có dẫn tài liệu gốc (Troxler 1804; Ditchburn, Riggs 1952–1953). Mọi đoạn chứa khẳng định có source_ids; đoạn đếm giờ, lời mời không có khẳng định. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'với nhiều người', 'có khi chỉ còn một màn xám' (mức độ khác nhau theo người); nói rõ 'nếu bạn chưa thấy, cũng bình thường'; 'gần như quên mất', 'gần như chẳng đổi gì'; thí nghiệm giữ hình yên nói 'mờ dần rồi biến mất' (còn tranh luận biến mất hoàn toàn); không nêu số giây chính xác. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: Troxler chỉ nêu nghề, quốc tịch, năm theo nguồn; không nêu tên nhà khoa học còn sống. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); không nêu hãng điện thoại hay sản phẩm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật: không vẽ chân dung Troxler (chỉ cuốn sách cổ ghi 1804); nhân vật là bạn nhỏ hoạt hình chung chung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính. Phép thử an toàn: nhìn một hình tĩnh 20 giây, không nhấp nháy, không ánh sáng mạnh; chỉ gợi ý 'cầm máy gần hơn' khi thử lại. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; nội dung giáo dục, phù hợp mọi lứa tuổi; hình thử không nhấp nháy. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (phong cảnh hoàng hôn làm mờ, con mắt, tế bào thần kinh, cánh tay với mẩu giấy, sách cổ, thấu kính); không dùng ảnh minh hoạ Troxler có sẵn trên mạng; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Nhìn chằm chằm 20 giây, màu sắc sẽ biến mất' được thực hiện ngay trong video (phép thử 20 giây có đếm giờ) và giải thích vì sao; nói trung thực rằng không phải ai cũng thấy màu mất hết. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — phép thử 20 giây; thích nghi thần kinh với ví dụ mẩu giấy; mắt rung nhẹ làm mới hình; ở rìa, hình mờ nhạt thì rung nhẹ không đổi gì; não lấp bằng màu xung quanh; chớp mắt, liếc đi thì màu quay lại; câu hỏi bình luận số giây; lời kêu gọi Theo dõi. Ước tính 96,1 s trong ±15% của 100 s (hiệu chỉnh theo giọng thật 4,51 âm tiết/giây). Khoảng lặng phép thử chỉnh theo giọng thật để lời đếm khớp đồng hồ: còn 15 giây ở giây thứ 5, còn 10 ở giây thứ 10, còn 5 ở giây thứ 15, kết thúc ở giây thứ 20. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'NHÌN 20 GIÂY, MÀU BIẾN MẤT?' + whoosh; câu đầu nêu ngay lời hứa lạ ('những mảng màu quanh nó sẽ nhạt dần rồi biến mất'); câu hai mời thử ngay — người xem có lý do ở lại. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc → phép thử 20 giây → lộ kết quả → vì sao → kết. Cầu nối: 'Mình thử ngay nhé', 'Bắt đầu', 'Giờ chớp mắt', 'Nhưng hình không hề đổi', 'Hiện tượng này mang tên', 'Lý do đầu tiên', 'Mắt chống lại điều đó', 'Nhưng ở rìa tầm nhìn', 'Vì thế'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'thích nghi' thay bằng 'thôi báo lên não' kèm ví dụ mẩu giấy; 'vi giật mắt' nói là 'mắt luôn rung nhẹ'; 'võng mạc' nói là 'trên mắt', 'trong mắt'; 'lấp đầy' nói 'não lấp chỗ đó bằng màu xung quanh'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Người xem tự trải nghiệm trước, rồi mới nghe giải thích — kiến thức gắn với điều vừa thấy; chi tiết nhớ được: mẩu giấy trên tay, mắt luôn rung nhẹ, hình đứng yên trên mắt thì biến mất; chốt 'mắt phải luôn chuyển động mới nhìn thấy'; câu hỏi bình luận dễ trả lời (số giây). |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s. Phép thử có nhịp riêng: lời đếm ngắn ('Còn mười lăm giây', 'Còn mười giây', 'Còn năm giây') xen khoảng lặng 3,2–4,4 s (chỉnh để lời đếm khớp đồng hồ), 4,3 s cuối không tiếng động; câu ngắn tạo cú lật ('Đừng vội tin.', 'Màu chỉ mất trong đầu bạn.'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('chằm chằm', 'xê dịch', 'Thụy Sĩ', 'tầm nhìn', 'liếc'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('nhìn chằm chằm', 'liếc đi', 'chớp mắt', 'mẩu giấy', 'quên mất'). Câu dài nhất là S03-03 (khoảng 30 âm tiết) có dấu hai chấm và dấu phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai mươi giây', 'mười lăm giây', 'mười giây', 'năm giây', 'một nghìn tám trăm linh bốn'). Tên Troxler có cách đọc trong meta.pronunciation ('trốc xơ lơ'). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; nhấn bằng lời mời thử, lời đếm và cú lật. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S02 hình thử đứng yên, kim đếm giây quay quanh chấm (người xem nhìn chấm, đếm giờ); S03-01 hình thử cạnh bản xám (điều có thể đã thấy); S04-03 cánh tay có mẩu giấy, dấu cảm giác nhạt dần (thích nghi); S04-05 đường đi của điểm nhìn ngoằn ngoèo (mắt rung nhẹ); S04-07 cạnh sắc xê dịch làm tế bào nháy, mảng mờ xê dịch thì im (vì sao hình mờ ở rìa biến mất); S04-09 thấu kính đi theo mắt, hình mờ dần. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: phong cảnh làm mờ bằng dải chuyển màu mềm, con mắt, tế bào thần kinh, cánh tay, sách cổ, thấu kính, bạn nhỏ; Khỉ và logo của kênh. Không người thật, không logo hãng. |
