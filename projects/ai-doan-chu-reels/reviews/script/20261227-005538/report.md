# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ai-doan-chu-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-27T00:55:38+07:00 · **Chốt:** 2026-12-27T00:55:39+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `40c5179c5984ad68` |
| `00_brief/brief.yaml` | `e8dad6b87e39dad1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 20 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 12 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 14 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 54.4s so với mục tiêu 60s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 26–27/12/2026: S01-01/S02-01 bàn phím dùng mô hình ngôn ngữ gợi ý chữ tiếp theo dễ xảy ra nhất dựa trên chữ vừa gõ (SRC1 Hard và cộng sự 2018, hình ví dụ gợi ý sau 'I love you'); S01-02/S02-03 mô hình liên tục hỏi chữ tiếp theo là gì và thêm từng mảnh một, không có bản nháp cả câu (SRC2 Wolfram 2023); S02-02 GPT-3 học từ trang web (Common Crawl), sách, Wikipedia (SRC3 Brown 2020); S02-04 mảnh chữ có thể ngắn như một ký tự hoặc dài như cả chữ (SRC4 OpenAI Help); S02-05 câu trả lời được tạo thành chuỗi mảnh chữ, lặp lại từng bước (SRC2, SRC4); S03-01 mỗi bước có danh sách xác suất cho các mảnh, bộ từ vựng GPT-2 là 50.257 mảnh nên 'hàng chục nghìn' đúng (SRC2, SRC5); S03-02 đôi khi chọn ngẫu nhiên mảnh xếp hạng thấp hơn (nhiệt độ) nên cùng yêu cầu ra bài khác (SRC2); S03-03/S04-02 mô hình tự tin đưa ra câu sai nghe hợp lý, vẫn xảy ra ở mô hình mới (SRC6 OpenAI 05/09/2025). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 6 nguồn có tiêu đề, URL, ngày tra: bài báo nghiên cứu của Google (Gboard), bài giải thích của Wolfram, hai bài báo gốc GPT-2/GPT-3, trang trợ giúp và bài nghiên cứu của OpenAI. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'mảnh chữ' cho token, có giải thích ngay ở S02-04; 'chấm điểm' cho xác suất; 'chút may rủi' cho lấy mẫu theo nhiệt độ; 'lớn hơn rất nhiều' không đưa con số so sánh; không khẳng định AI hiểu hay không hiểu (còn tranh luận); 'hàng chục nghìn' dựa trên bộ từ vựng đã công bố. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; giáo dục công nghệ. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người trong lời đọc; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false; không nêu tên hãng, sản phẩm hay mô hình AI trong lời đọc. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không tư vấn y tế, pháp lý, tài chính; S04-02 chỉ nhắc kiểm lại thông tin sức khoẻ ở nguồn đáng tin. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không phán xét người dùng AI. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; bàn phím, chatbot vẽ chung, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'AI viết câu trả lời thế nào? Nó đoán từng chữ một' được hỏi ở S01-02 và trả lời thẳng ở S04-01 ('AI viết bằng cách đoán từng mảnh chữ'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: phép so sánh bàn phím ↔ chatbot (S01–S02), đoán từng mảnh (S02), câu trả lời khác nhau và sai mà chắc chắn (S03), tóm lại + kiểm lại điều quan trọng (S04), tập sau và CTA (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | S01-01 là trải nghiệm chung có 'bạn' (gõ chúc mừng, bàn phím gợi ý sinh nhật), khoảng 2,9 s; S01-02 nêu câu hỏi và hứa đáp án ('cũng chơi đúng trò đoán chữ ấy') trước giây 7. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch: bàn phím đoán chữ → chatbot cùng trò → học từ đâu → đoán từng mảnh, nối vào → mảnh chữ là gì → hàng trăm lần → chấm điểm chọn một → may rủi nên khác nhau → sai mà chắc chắn → tóm lại → kiểm lại → tập sau. Không ý rẽ ngang. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'mảnh chữ' được giải thích ngay câu sau bằng lời và hình (chữ dài cắt hai mảnh); không dùng 'token', 'mô hình ngôn ngữ', 'xác suất', 'nhiệt độ'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S04-01 trả lời câu móc bằng một câu và khép lại phép so sánh với bàn phím; S04-02 cho người xem một việc làm được; tập sau cà phê theo danh sách loạt; CTA bản Reels theo tên trang Khỉ Khám Phá. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; các đoạn dài S02-03, S03-02 (khoảng 5 s) chia khung theo ý ở storyboard. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 15 đoạn lời: chính tả và dấu đúng; số viết chữ ('hàng chục nghìn', 'hàng trăm', 'hai lần'); không ký hiệu trong lời. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('…thì sao?', 'Tóm lại:', 'Nên với…'); mỗi câu một ý. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Từ nước ngoài khai phát âm: AI → 'ây ai', chatbot → 'chát bót' (viết rời âm tiết, SCR-A09 đạt). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: bàn tay gõ điện thoại có thanh gợi ý, màn chatbot hiện dần chữ, ba mũi tên tới ba gợi ý, thư viện chảy vào bộ não máy, đoàn tàu mảnh chữ, chữ cắt hai mảnh, bảng xếp hạng có thanh điểm, hai điện thoại và xúc xắc, câu có chữ sai đỏ, bàn phím nhỏ cạnh chatbot lớn, sách và kính lúp, cốc cà phê và pin trống. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, không logo hãng hay sản phẩm. |
