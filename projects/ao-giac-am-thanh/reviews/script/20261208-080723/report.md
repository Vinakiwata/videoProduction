# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ao-giac-am-thanh
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T08:07:23+07:00 · **Chốt:** 2026-12-08T08:07:24+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `e971bb8159e80b4b` |
| `00_brief/brief.yaml` | `152ee762582b93ce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 20 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 5 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 12 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 35.9s so với mục tiêu 40s (lệch 10%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: não nghe ra chữ không có (SRC6 Deutsch); đọc chữ trước làm giọng nhiễu nghe rõ hơn (SRC1, SRC3 Sohoglu/Davis, Cambridge); ảnh hưởng theo tương ứng âm nên câu gần âm có thể bị nghe ra (SRC2); cách làm giọng nhiễu giữ nhịp và độ to, xoá chi tiết (SRC4 Shannon 1995, SRC5); não đoán và lấp chữ (SRC1, SRC3). 'Âm thanh vẫn y nguyên' đúng theo thiết kế (một tệp phát ba lần). Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn: 3 bài bình duyệt (J Neurosci 2012, JEP:HPP 2014, Science 1995), 2 trang của viện MRC CBU Cambridge (nhóm tác giả), trang của GS Diana Deutsch (UC San Diego). Mọi đoạn khẳng định có source_ids. Tiêu đề nguồn ngắn 'Tổ chức - Tên bài', tóm tắt ở note. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: cú lừa nói ở dạng điều kiện 'Nếu bạn vừa nghe ra chữ tôi mệt' vì chưa đo trên chính đoạn âm của video (nghiên cứu cho thấy chữ khớp làm rõ hơn; chữ gần âm có thể bị nghe ra); không nêu tỉ lệ người nghe; 'gần hết chi tiết' thay vì 'hết'. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín (không nói chuyện 'giọng ma' hay EVP dù trang Deutsch có nhắc). |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); không hãng tai nghe hay ứng dụng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay người nổi tiếng; bạn nhỏ hoạt hình của kênh. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; không nói về ảo thanh bệnh lý. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; trò nghe vô hại, phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; đoạn âm tự tạo bằng code từ giọng đọc của chính video, không dùng bản ghi 'phantom words', 'Yanny/Laurel' hay của phòng thí nghiệm; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Não bạn sẽ nghe thấy một câu không hề có thật' là lời hứa video thực hiện ngay bằng thí nghiệm tự làm (lượt 3, câu 'tôi mệt' không có trong âm) và nói thận trọng ở lời; không hứa quá. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — ba lượt nghe (mù / đọc câu thật / đọc câu sai), lộ câu thật, vì sao (xoá chi tiết, não đoán và lấp chỗ trống), lời mời bình luận và Theo dõi. Ước tính 35,9 s (12 đoạn giọng ở 4,58 âm tiết/giây đo trên giọng thật + 3 đoạn im 1,6 s) cho mục tiêu 40 s (−10%); timeline thêm nhịp thở. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s (script_hook: câu đầu 11 âm tiết) — câu đầu trùng tiêu đề, khẳng định bất ngờ về chính não người xem; câu 2 leo thang thành thử thách 'Bật tiếng lên rồi nghe đoạn này: bạn nghe ra chữ gì?' và đoạn âm phát ngay ở giây 5. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh: móc + nghe mù → đọc rồi nghe (rõ hẳn) → cú lừa và lộ câu thật → vì sao → hỏi lại. Chuyển ý bằng lời dẫn ngắn ('Giờ đọc dòng chữ này', 'Còn bây giờ', 'Vì câu thật chỉ là'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ: không đọc 'noise vocoder', 'top-down'; nói 'bị xoá gần hết chi tiết, chỉ còn nhịp và độ to', 'não đoán'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: người xem tự trải nghiệm ảo giác ngay trong video (tương tác), hiểu một cơ chế áp dụng được (vì sao phụ đề làm lời nghe rõ hơn, vì sao nghe nhầm); lời mời bình luận chỉ cần chọn 'trời đẹp' hay 'tôi mệt' — dễ tương tác, và câu hỏi khiến người xem kéo lại nghe lần nữa. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Nhịp nhanh: câu ngắn 5–18 âm tiết; ba đoạn im 1,6 s là lúc người xem tự nghe; không ảnh bìa im lặng; lời kêu gọi hai câu ngắn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('ảo giác', 'y nguyên', 'tôi mệt', 'trời đẹp', 'lấp vào chỗ trống'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày. Câu dài nhất S04-02 (18 âm tiết) có phẩy ngắt hai cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có số; không từ nước ngoài nên meta.pronunciation trống. Dấu hai chấm sau 'đoạn này' và 'chỉ là' tạo ngừng trước câu hỏi và câu thật. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, năng lượng ở câu móc, thử thách và lời mời. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 sóng âm bay từ điện thoại lên tai (đang nghe); S01-03 cột sóng nhảy theo đoạn âm (lượt nghe); S02-03 hai dải sóng giống hệt (âm không đổi); S04-01 sóng rõ qua bộ lọc thành dải nhiễu (xoá chi tiết); S04-02 chữ bay vào ô trống trong não (lấp chỗ trống). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: phòng ngủ, bạn nhỏ đeo tai nghe, điện thoại, sóng âm, cột sóng, thẻ chữ, bộ não, ô trống; Khỉ và logo của kênh. Không người thật, không logo hãng. |
