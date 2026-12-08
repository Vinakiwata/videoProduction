# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** dap-xe-che-do-hoc
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-04T15:57:10+07:00 · **Chốt:** 2026-12-04T15:57:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `2db70f5d247c67e5` |
| `00_brief/brief.yaml` | `9027007687afcab9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 18 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 10 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 13 đoạn giọng, tốc độ 4.44–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 50.1s so với mục tiêu 55s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: 20 phút đi bộ nhanh → trẻ chú ý và đọc hiểu tốt hơn (Hillman 2009, SRC1); từ vựng nhanh hơn 20% sau chạy nước rút (Winter 2007, SRC2); đạp xe 4 tiếng sau khi học giúp nhớ lâu hơn đạp ngay (van Dongen 2016, SRC3); đạp xe tăng BDNF (Kuhne 2021, SRC4); BDNF như phân bón, vận động đưa máu và ô xy lên não, tạo kết nối (SRC5, SRC6); BDNF không tăng khi đạp quá nhẹ (Ferris 2007, SRC7) → khuyên vừa sức. Không khẳng định nào thiếu nguồn; câu 'mỗi người một khác' là thận trọng. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 7 nguồn: 5 bài khoa học bình duyệt (Neuroscience 2009, Neurobiology of Learning and Memory 2007, Current Biology 2016, Frontiers in Aging Neuroscience 2021, Medicine & Science in Sports & Exercise 2007), 1 tổng quan (Frontiers in Molecular Neuroscience 2023), 1 giải thích của nhà khoa học thần kinh trường đại học. Mọi đoạn khẳng định có source_ids. Tiêu đề nguồn ngắn 'Tạp chí - Tên bài', tóm tắt ở note. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: câu móc nói 'có thể giúp'; thí nghiệm 20 phút nói đúng 'đi bộ nhanh' (không gán cho đạp xe); 20% gắn đúng 'chạy nước rút' và 'học từ mới'; thí nghiệm 4 tiếng không nêu phần trăm; thêm câu 'hiệu quả mỗi người một khác'. Không nói BDNF tạo tế bào não mới. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: thí nghiệm nêu không tên tác giả; không nêu hãng. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); xe đạp chung chung, không hãng, không ứng dụng hay phòng tập. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay người nổi tiếng; nhân vật là bạn nhỏ hoạt hình tự vẽ có chi tiết lệch một bên. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế điều trị; lời khuyên vận động phổ thông, có giới hạn cường độ an toàn ('vừa sức', 'vẫn nói được'), không khuyên tập quá sức. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; giọng văn tích cực về ngoại hình: 'ảnh lạ không phải vì bạn xấu đi', phù hợp mọi lứa tuổi, không gây tự ti. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình sẽ tự vẽ (bạn nhỏ đạp xe, bộ não, tim và mạch máu, tế bào thần kinh, đồng hồ, thanh so sánh, dòng thời gian, bạn nhỏ học bài); không dùng ảnh từ bài báo; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Đạp xe 20 phút, não bạn bật chế độ học' là ví von của chủ dự án; video trả lời đủ: cơ chế (máu, BDNF), ba thí nghiệm, công thức áp dụng; nói rõ 'có thể' và loại vận động thật của từng thí nghiệm — không hứa quá. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — máu lên não, BDNF như phân bón; ba thí nghiệm (20 phút đi bộ nhanh, 20% từ vựng, 4 tiếng); công thức đạp vừa sức 20 phút rồi học; lời kêu gọi bình luận '20 phút' và Theo dõi. Ước tính 50,1 s (4,55 âm tiết/giây, hiệu chỉnh từ giọng thật của chính video này) cho mục tiêu 55 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s (script_hook: câu đầu 12 âm tiết) — câu đầu là lời hứa cụ thể có con số 'Hai mươi phút đạp xe có thể giúp bạn học nhanh hơn.'; câu hai tăng độ tin 'các nhà khoa học đã đo được điều này'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc → chuyện gì xảy ra trong não → ba thí nghiệm (bất ngờ nhất để cuối) → công thức → kết. Chuyển ý bằng câu nhử ngắn ('Một thí nghiệm khác', 'Bất ngờ nhất', 'Vậy công thức là'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: BDNF giải thích ngay là 'phân bón cho tế bào não'; 'củng cố trí nhớ' nói là 'não cất bài kỹ hơn'; cường độ nói bằng cảm giác 'thở nhanh nhưng vẫn nói được'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị dùng ngay: công thức 20 phút cụ thể, mẹo 'sáng học, chiều đạp'; một con số cầm nắm được (20%); một bất ngờ (đạp sau 4 tiếng tốt hơn đạp ngay); lời kêu gọi bình luận chỉ cần gõ '20 phút' — dễ tương tác. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn tạo nhịp; con số đặt cuối câu để nhấn; không ảnh bìa im lặng; lời kêu gọi hai câu ngắn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('chạy nước rút', 'ô xy', 'khoẻ', 'truyền miệng'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày. Câu dài nhất S04-01 (khoảng 23 âm tiết) có dấu hai chấm và phẩy ngắt thành bốn cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai mươi phút', 'hai mươi phần trăm', 'bốn tiếng'). BDNF có cách đọc trong meta.pronunciation: 'bê đê en ép' (viết rời từng âm tiết). 'ô xy' viết theo cách đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, có năng lượng ở câu móc và lời kêu gọi. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 bánh xe quay, não sáng (vận động bật não); S02-01 chấm máu chạy từ tim lên não; S03-02 hai thanh tiến độ, thanh sau về đích sớm (nhanh hơn 20%); S03-03 dòng thời gian 4 tiếng. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bạn nhỏ đạp xe (bánh xe quay), công viên, bộ não, công tắc, tim và mạch, tế bào thần kinh, đồng hồ, cột/thanh so sánh, dòng thời gian, bàn học; Khỉ (có biểu cảm đọc sách) và logo của kênh. Không người thật, không logo hãng. |
