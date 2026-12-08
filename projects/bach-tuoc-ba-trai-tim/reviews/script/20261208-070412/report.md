# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** bach-tuoc-ba-trai-tim
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T07:04:12+07:00 · **Chốt:** 2026-12-08T07:04:13+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `a8dc5574c4fab8c2` |
| `00_brief/brief.yaml` | `c0fe847b84e940ee` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 18 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 11 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 13 đoạn giọng, tốc độ 4.55–4.71 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 42.9s so với mục tiêu 48s (lệch 11%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: ba tim, hai tim mang bơm qua mang lấy ô xy (SRC1, SRC2, SRC7); máu sau mang áp lực thấp, tim lớn ở giữa bơm khắp cơ thể (SRC1); tim người bốn ngăn giải cùng bài toán (SRC1, SRC7); phun nước làm áp lực tăng, máu khó về (Wells 1987, SRC3); tim lớn ngừng một lúc khi bơi, thích bò (SRC1, SRC2); đồng thay sắt, sắt trong hồng cầu (SRC4, SRC5); xanh khi có ô xy, không màu khi thiếu (SRC4, SRC5); hợp nước lạnh ít ô xy (SRC1, SRC6). Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 7 nguồn: 2 bài khoa học bình duyệt (J Exp Biol 1987, Frontiers in Zoology 2015), 1 bách khoa (Britannica), 1 tài liệu giáo dục của Hội Hoá học Hoàng gia Anh, 3 báo khoa học dẫn lời nhà sinh học (Live Science – Kirt Onthank, Smithsonian, Indiana Public Media). Mọi đoạn khẳng định có source_ids. Tiêu đề nguồn ngắn 'Tổ chức - Tên bài', tóm tắt ở note. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'ngừng đập một lúc' (nguồn: vài khoảnh khắc), không nói ngừng hẳn; 'gần như không màu' (nguồn: không màu / vàng nhạt); 'chở ô xy tốt trong nước lạnh, ít ô xy' định tính. Bỏ con số 1/4 không có nguồn gốc và chuyện tim ngừng lâu khi nghỉ (chỉ là gợi ý năm 1962). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); không thuỷ cung, nhà hàng hay sản phẩm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay người nổi tiếng; bạch tuộc hoạt hình tự vẽ. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; nội dung động vật học. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; không cảnh làm hại động vật (không cảnh cắt, chảy máu): máu xanh minh hoạ bằng giọt và ống nghiệm; phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình sẽ tự vẽ (bạch tuộc, biển, tim, mang, nhịp tim, hồng cầu, ống nghiệm, nhiệt kế); không dùng ảnh từ bài báo; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Bạch tuộc có 3 trái tim, máu màu xanh' là câu khẳng định của chủ dự án; video chứng minh đủ cả hai vế: vai trò ba tim (kèm chuyện tim ngừng khi bơi) và lý do máu xanh — không hứa quá. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — hai tim mang, tim lớn; tim ngừng khi bơi, thích bò; đồng thay sắt, xanh/không màu; hợp biển lạnh; lời kêu gọi bình luận một con số và Theo dõi. Ước tính 42,9 s ở tốc độ đo thật 4,72 âm tiết/giây cho mục tiêu 48 s (−11%, trong ±15%); timeline thêm nhịp thở. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s (script_hook: câu đầu 10 âm tiết) — câu đầu trùng tiêu đề, chứa hai sự thật lạ 'Bạch tuộc có ba trái tim, và máu màu xanh.'; câu hai mở vòng tò mò 'một trái tim ngừng đập mỗi khi nó bơi', được trả ở giây 16–24. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc → ba tim chia việc → tim ngừng khi bơi (trả vòng tò mò) → máu xanh (bất ngờ phụ: không màu khi thiếu ô xy) → kết. Chuyển ý bằng câu ngắn ('Lạ hơn nữa', 'Khi bơi', 'Còn máu xanh là nhờ đồng'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: không đọc hemocyanin/branchial/systemic; nói 'tim mang', 'tim lớn', 'chất chứa đồng'; so với hồng cầu chứa sắt quen thuộc; 'áp lực tăng' minh hoạ bằng tia nước. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: hai sự thật kể lại được ngay (ba tim, máu xanh) kèm lý do; một bất ngờ (tim ngừng khi bơi) và một bất ngờ phụ (máu không màu khi thiếu ô xy); lời kêu gọi bình luận chỉ cần gõ một con số — dễ tương tác. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn tạo nhịp; câu 'Còn máu xanh là nhờ đồng.' 6 âm tiết làm điểm nhấn chuyển ý; không ảnh bìa im lặng; lời kêu gọi hai câu ngắn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('bạch tuộc', 'lá mang', 'hồng cầu', 'hoá xanh', 'ô xy'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày. Câu dài nhất S04-03 (22 âm tiết) có phẩy ngắt thành ba cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('ba trái tim', 'bốn ngăn', 'hai lá mang'). Không từ nước ngoài nên meta.pronunciation để trống; 'ô xy' viết theo cách đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, có năng lượng ở câu móc và lời kêu gọi. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 bạch tuộc uốn tay, ba tim nhấp nháy (ba tim); S02-01 chấm máu qua mang đổi sang xanh (lấy ô xy); S03-02 đường nhịp tim phẳng rồi đập lại (ngừng một lúc); S04-03 hai ống nghiệm xanh / gần trong suốt. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bạch tuộc, biển, đáy cát, tim, mang, chấm máu, nhịp tim, hồng cầu, ống nghiệm, nhiệt kế; Khỉ và logo của kênh. Không người thật, không logo hãng. |
