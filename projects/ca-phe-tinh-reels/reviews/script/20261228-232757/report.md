# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ca-phe-tinh-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-28T23:27:57+07:00 · **Chốt:** 2026-12-28T23:27:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 31 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `45f93feacc718a16` |
| `00_brief/brief.yaml` | `9937c514168f8759` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 25 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 14 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 19 đoạn giọng, tốc độ 4.07–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 63.3s so với mục tiêu 60s (lệch 5%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 28/12/2026: S01-01 cà phê đen khoảng 2 calo một ly (SRC1 USDA FDC 171890: khoảng 1 kcal/100 g, ly 240 ml khoảng 2 kcal); S01-02 chuối vừa 105 kcal (SRC2 USDA FDC 173944), lời 'hơn một trăm calo' đúng; S02-01, S02-02, S02-04 adenosine dồn lên khi thức và làm tăng buồn ngủ (SRC3 Reichert 2022, SRC4 Sleep Foundation); S02-03, S03-02 caffeine là chất đối kháng thụ thể adenosine, gắn vào thụ thể mà không kích hoạt (SRC3); S03-01 caffeine giống họ purin của adenosine (SRC5 NBK223808); S04-01 cà phê + ngủ dưới 15 phút giảm lỗi lái còn 9% so với 34% khi chỉ uống caffeine (SRC6 Reyner & Horne 1997); S04-02 nêu 'có thể vì' cho giả thích cơ chế, có căn cứ: đỉnh caffeine 15–120 phút (SRC5), ngủ giúp giảm adenosine (SRC4); S04-03 adenosine vẫn tích tụ (SRC4); S05-01 bán thải trung bình khoảng 5 giờ (SRC5); S05-02 6 giờ trước giờ ngủ vẫn giảm hơn 1 giờ ngủ (SRC7 Drake 2013). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 7 nguồn có tiêu đề, URL, ngày tra 28/12/2026: hai bản ghi USDA FoodData Central, bài tổng quan bình duyệt J Sleep Res 2022, Sleep Foundation, sách NCBI của Institute of Medicine, hai bài nghiên cứu bình duyệt (Psychophysiology 1997, J Clin Sleep Med 2013). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'gần như không có năng lượng: chỉ khoảng hai calo' đúng với ly cà phê đen (giả định brief chỉ nói cà phê đen); 'chìa khoá – ổ khoá' là hình ảnh cho chất gắn thụ thể; 'chen vào cắm trước, không xoay được ổ' đúng nghĩa chất đối kháng; S04-01 nói 'người ta' theo nghiên cứu 12 người, không hứa cho mọi người; S04-02 dùng 'có thể vì'; S05-01 'khoảng năm tiếng' là trung bình, nguồn ghi 1,5–9,5 giờ tuỳ người. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; giáo dục sinh học về giấc ngủ. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người trong lời đọc; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false; không nêu hãng cà phê. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Có lời khuyên sức khoẻ chung ở S05-02: viết dạng gợi ý 'nếu hay khó ngủ, thử uống ly cuối trước giờ ngủ ít nhất sáu tiếng', không hứa kết quả, không nêu liều; kèm câu 'Mất ngủ kéo dài thì nên hỏi bác sĩ.' Mốc 6 tiếng theo nghiên cứu và khuyến nghị vệ sinh giấc ngủ (SRC7). |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không cổ xuý dùng chất kích thích, không thử thách nguy hiểm. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; ly cà phê, chuối, chìa khoá vẽ chung, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cà phê gần như 0 calo mà vẫn làm bạn tỉnh hẳn' khớp S01-01 (2 calo) và S01-03 (tỉnh hẳn), được giải thích ở S03; không hứa điều video không có. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: nghịch lý 2 calo mà tỉnh (S01), adenosine là lời nhắn mệt (S02), caffeine là chìa giả chặn lời nhắn, không thêm năng lượng (S03), cơn buồn ngủ chỉ bị hoãn (S04-03), ly cuối trước 6 tiếng (S05-02), tập sau + CTA (S05-04, S05-05); giọng thân thiện, không chê người uống cà phê. |
| SCR-Q02 | Chất lượng | Mở bằng một vấn đề gây tò mò, giữ kín đáp án tới sau giây 15 | Nghiêm trọng | Claude | ✅ Đạt | Câu vấn đề S01-01 'Ly cà phê đen này gần như không có năng lượng: chỉ khoảng hai calo', dính tới chính người xem (ly cà phê họ uống), tiếp ngay S01-02 chuối hơn 100 calo và S01-03 'uống cà phê xong bạn tỉnh hẳn, ăn chuối thì không thấy vậy' làm nghịch lý căng thêm, chốt bằng S01-04 'Không có năng lượng, cà phê lấy gì làm bạn tỉnh?' ở khoảng 8,4 s. Ba câu đầu không nói cơ chế. Vòng hỏi nối tiếp: S02-01 'buồn ngủ là một lời nhắn' (mở: nhắn gì?) ở 10,9 s, S02-02 đến S02-04 adenosine, đáp án về cà phê (S03-01 'chìa giả') bắt đầu ở khoảng 22,9 s theo ước tính, sau giây 15; S04-01 'Lạ hơn nữa' ở khoảng 34,6 s; S03-04 'Tóm lại' trả trọn vấn đề ban đầu. Không có câu 'Câu trả lời nằm ở…'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch: 2 calo mà tỉnh → chuối 105 calo mà không tỉnh → lấy gì làm tỉnh? → buồn ngủ là lời nhắn → adenosine dồn lên cả ngày → chìa cắm ổ báo mệt → caffeine là chìa giả cắm trước mà không xoay → lời nhắn bị chặn → tóm lại không thêm năng lượng → lạ hơn: cà phê + ngủ ngắn → lời nhắn chỉ bị hoãn → caffeine ở lâu → ly cuối trước 6 tiếng. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'adenosine' và 'caffeine' được giải thích ngay bằng hình chìa khoá vàng/nâu; không dùng 'thụ thể', 'chất đối kháng', 'thời gian bán thải' ('sau khoảng năm tiếng vẫn còn một nửa'). |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S03-04 'Tóm lại: cà phê không cho thêm năng lượng, nó chỉ chặn lời nhắn mệt' trả lời câu hỏi đầu; S05-02 cho một việc làm được; tập sau trân châu theo danh sách loạt, không lộ đáp án; CTA theo tên kênh. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; các đoạn dài S04-01 (5,1 s), S04-03 (4,2 s), S05-02 có hình chuyển động riêng (đồng hồ đếm, hàng chìa chờ, mũi tên 6 tiếng). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 19 đoạn lời: chính tả, dấu đúng; số viết chữ ('hai calo', 'một trăm calo', 'mười lăm phút', 'năm tiếng', 'sáu tiếng'); không ký hiệu trong lời. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('Ăn chuối thì không thấy vậy.', 'Nó là một lời nhắn.', 'Lạ hơn nữa:', 'Tóm lại:'); mỗi câu một ý; S04-01 dài nhất 24 âm tiết. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Từ nước ngoài có cách đọc trong meta.pronunciation: adenosine → 'a đê nô xin', caffeine → 'ca phê in' (viết rời, SCR-A09 đạt); 'calo' là từ đã Việt hoá; số viết thành chữ. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: cận cảnh ly cà phê đang rót, khói xoắn từ khung 0; chuối và cán cân; hai người ở bàn học (tỉnh/ngáp); dấu hỏi và Khỉ; pin đầy và phong bì 'mệt rồi'; đồng hồ trong não với chìa vàng tăng dần; tế bào não với ổ khoá; chìa nâu cắm không xoay; hàng chìa chờ; đồng hồ 15 phút; lịch 4 giờ chiều – 10 giờ tối; trà sữa và củ có dấu hỏi. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, không logo, không người thật. |
