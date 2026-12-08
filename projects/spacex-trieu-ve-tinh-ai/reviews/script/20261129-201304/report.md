# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** spacex-trieu-ve-tinh-ai
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-11-29T20:13:04+07:00 · **Chốt:** 2026-11-29T20:13:05+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `fbe4d1eb19a56215` |
| `00_brief/brief.yaml` | `d4d745f744853dbc` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 26 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 8 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 18 đoạn giọng, tốc độ 4.44–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 93.6s so với mục tiêu 100s (lệch 6%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 6 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với nguồn trong research.md: ngày 25/11/2026 FCC cho phép có điều kiện tới 1 triệu vệ tinh Starmind làm trung tâm dữ liệu (TechCrunch, Via Satellite, Al Jazeera, DCD); độ cao 500–1.002 km; khoảng 17.000 vệ tinh hiện có (CBC, 11/2026) → gần 60 lần (tính); 175 kW mỗi vệ tinh, liên lạc laser (Via Satellite, TechCrunch); quỹ đạo dọc ranh giới ngày đêm nắng gần liên tục (Scientific American); toả nhiệt chỉ bằng bức xạ, 1 MW ~1.600 m² (WEF) ≈ 4 sân bóng rổ (tính 1.600/420); số lần bay sát tăng ~10.000 lần (McDowell, Scientific American); ba bên phản đối, kế hoạch rác trên 600 km chưa duyệt (TechCrunch); mốc 2033/2040 (Via Satellite). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 8 nguồn trong sources (TechCrunch, Via Satellite, Al Jazeera, CBC, DCD, Scientific American ×2, Diễn đàn Kinh tế Thế giới), 17/18 đoạn giọng có source_ids; đoạn không có là CTA S06-02 (không chứa khẳng định). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'cho phép' được nói rõ là 'giấy phép có điều kiện, chưa có nghĩa là làm được' (S05-02) và nêu kế hoạch rác chưa duyệt; 'tới một triệu' là trần, không phải số sẽ phóng; '10.000 lần' gắn với 'một nhà thiên văn ước tính' và 'có thể'; '1.600 m²' gắn 'ước tính'. Không nói trung tâm dữ liệu trên trời rẻ hơn hay sạch hơn (chưa được chứng minh). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. Tin khoa học – công nghệ. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay sự kiện có thật: mọi chi tiết về FCC, SpaceX, Amazon, Viasat, Hội Thiên văn học Mỹ đều theo bản tin ngày 25/11/2026 có nguồn; nói đúng mức 'có điều kiện'. Không nêu tên cá nhân. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không có quảng cáo hay tài trợ (brief.is_advertising false). Tên công ty là chủ thể của tin, không khen chê sản phẩm, không kêu gọi mua dịch vụ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không nêu tên hay hình ảnh cá nhân; nhà thiên văn được nhắc là 'một nhà thiên văn' (nguồn ghi tên trong research.md). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không có nội dung y tế, pháp lý hay tài chính cá nhân; giấy phép FCC được kể như tin, không phải lời khuyên pháp lý hay đầu tư. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; tin có nguồn, trình bày cả lợi ích được nêu và các phản đối. Phù hợp nguyên tắc cộng đồng. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (Trái Đất, vệ tinh, tên lửa chung chung, nhà kho máy chủ, tản nhiệt, sân bóng rổ); không dùng ảnh hay video của SpaceX, NASA hay báo chí. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'SpaceX được phép phóng 1 TRIỆU vệ tinh làm trung tâm dữ liệu AI' đúng tin (FCC cấp phép tới 1 triệu). Video nói rõ đây là giấy phép có điều kiện, chưa phóng, nên tiêu đề hấp dẫn mà không sai sự thật. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 5 ý trong mục tiêu (tin, quy mô, vì sao lên trời, thách thức, mốc hạn); khán giả học sinh và người lớn — giải thích 'trung tâm dữ liệu' bằng 'nhà kho đầy máy tính', 'toả nhiệt bằng bức xạ' bằng so sánh quạt/nước; giọng thân thiện, gọi 'bạn'; có câu mời bình luận rồi CTA 'Theo dõi kênh…' đúng brief. Ước tính 93,5 s lời, trong ±15% của 100 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa '1 TRIỆU VỆ TINH AI?!' (Trái Đất nhìn từ quỹ đạo, dòng sông vệ tinh) + whoosh; câu đầu là tin gây sốc (ngày, 'một triệu vệ tinh'); câu thứ hai lật kỳ vọng 'không phải để phát internet' rồi 'Nghe như phim viễn tưởng, đúng không?'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh, mỗi cảnh một ý: tin nóng → một triệu nhiều cỡ nào → vì sao đưa máy tính lên trời → cái bẫy của vũ trụ → bao giờ → kết. Cầu nối: câu hỏi 'Một triệu nhiều cỡ nào?', 'Còn trên quỹ đạo…', 'Nhưng có một cái bẫy.', 'Rồi còn chuyện va chạm.', 'Giấy phép cũng có hạn.', 'Đây mới là giấy phép có điều kiện…'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó không giải thích: 'trung tâm dữ liệu' = nhà kho đầy máy tính; 'quỹ đạo dọc ranh giới ngày và đêm' kèm 'không mây, không ban đêm'; 'bức xạ' giải thích bằng việc không có không khí hay nước mang nhiệt; 'mê ga oát', 'ki lô oát' kèm so sánh diện tích sân bóng rổ. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt bằng hình ảnh dễ nhớ 'một triệu máy tính bay quanh Trái Đất, chạy bằng nắng', mời bình luận (tạo tương tác), rồi CTA theo dõi tự nhiên. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; đoạn lặng S02-03 0,6 s ngay sau 'gấp gần sáu mươi lần' để người xem cảm quy mô. Các câu hỏi ('đúng không?', 'nhiều cỡ nào?', 'thành công không?') và câu ngắn 'Nhưng có một cái bẫy.' tự tạo nhịp ngừng; timeline thêm nhịp thở sau ý lớn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('trí tuệ nhân tạo', 'bức xạ', 'bỏ ngỏ', 'Hội Thiên văn học Mỹ'); câu ngắn, chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('ngốn rất nhiều điện', 'cái bẫy', 'bỏ ngỏ'). Câu dài nhất (S05-01 câu 2, 30 âm tiết) có nhịp ngắt ở dấu phẩy. Không ký hiệu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai mươi lăm tháng mười một', 'mười bảy nghìn', 'năm trăm đến khoảng một nghìn ki lô mét', 'một trăm bảy mươi lăm ki lô oát', 'một nghìn sáu trăm mét vuông', 'năm hai nghìn không trăm ba mươi ba'). Từ nước ngoài khai trong meta.pronunciation, viết rời âm tiết đúng vần Việt: SpaceX 'sờ pây ếch', Starmind 'sờ ta mai', Amazon 'a ma dôn', Viasat 'vi a xát', internet 'in tơ nét', chip 'chíp'; 'la de', 'mê ga oát' viết sẵn theo cách đọc; 'trí tuệ nhân tạo' thay cho 'AI'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng kể tin nghiêm túc vừa phải, thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S02-02 khối nhỏ 17.000 cạnh lưới 60 khối hiện dần; S03-03 Trái Đất nửa sáng nửa tối, vệ tinh chạy dọc đường ranh giới, pin luôn sáng; S04-02 bên trái quạt và nước mang nhiệt đi, bên phải chỉ có sóng bức xạ đỏ từ tấm tản nhiệt; S04-03 tủ máy 1 MW cạnh tấm tản nhiệt khổng lồ và bốn sân bóng rổ; S05-01 dòng thời gian dọc 2026 → 2040. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: Trái Đất, vệ tinh, tên lửa chung chung, tờ giấy phép và con dấu, khối so sánh, nhà kho máy chủ, cột điện, giọt nước, nhiệt kế, tấm tản nhiệt, sân bóng rổ nhìn từ trên, quỹ đạo giao nhau, dòng thời gian. Không cần quay thật hay ảnh tư liệu. |
