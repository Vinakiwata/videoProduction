# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** gau-tui-van-tay
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T14:56:11+07:00 · **Chốt:** 2026-12-10T14:56:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `a0f4c914dfd73c96` |
| `00_brief/brief.yaml` | `ba9305f38fcf1081` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 35 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 26 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 29 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 97.5s so với mục tiêu 105s (lệch 7%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: loài ngoài linh trưởng có vân tay, kính hiển vi khó phân biệt (SRC1, SRC2); sống trên bạch đàn đông và nam Úc (SRC6); thú có túi (SRC5); hai ngón cái (SRC4, SRC6); vân tay là gờ song song (SRC2); phát hiện giữa thập niên 1990 ở công viên gần Adelaide, kính hiển vi điện tử, phức tạp như người (SRC1, SRC3); 1975 cảnh sát Luân Đôn lấy vân tay tinh tinh (SRC1); lo thám tử nhầm nhưng chưa có vụ nào (SRC1, SRC3); chuột túi không có, tách hơn 100 triệu năm, tiến hoá hội tụ, cầm lá, kén lá (SRC1); 2009 giảm ma sát, rung động, chưa có lời giải (SRC1). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn: bài gốc của nhóm phát hiện (Henneberg và cộng sự 1997, kho Đại học Adelaide), PBS NOVA, PBS Nature, National Geographic, Chính phủ bang Queensland, Snopes (kiểm chứng tin đồn). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'khó phân biệt' (không nói 'không thể'); 'có thể giúp giữ chắc cành' (giả thuyết của người phát hiện); 'có thể còn làm giảm ma sát'; nói rõ chưa có lời giải cuối cùng; gỡ tin đồn cảnh sát nhầm bằng nguồn kiểm chứng. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; nhắc cảnh sát Luân Đôn 1975 đúng theo nguồn, không nêu tên người trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay ảnh thật; gấu túi, chuột túi, tinh tinh, nhà khoa học vẽ hoạt hình; không cảnh ghê. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế hay pháp lý. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'giống hệt người' là cách nói phổ thông, video nói chính xác 'soi kính hiển vi cũng khó phân biệt' theo nguồn. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: thú có túi, hai ngón cái, vân tay là gì, phát hiện 1990s, kính hiển vi, tin đồn cảnh sát, họ hàng không có, tiến hoá hội tụ, cầm lá, giả thuyết khác, bình luận, tập sau, Theo dõi. Ước tính 97,5 s ở 4,58 âm tiết/giây cho mục tiêu 105 s (−7%); thêm nhịp thở ở timeline khoảng 105–110 s, trong khung 90–120 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc: lời vào từ 0 s, câu đầu 9 âm tiết khẳng định lạ trùng tiêu đề; câu 2 leo thang 'Giống tới mức soi kính hiển vi cũng khó phân biệt!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh, 3 câu hỏi móc cách 25–30 s: 'vì sao thú có túi lại có vân tay giống người?' ở ~20,6 s → trả lời từ 23,7 s (phát hiện) và trọn ở cảnh tiến hoá; 'làm sao hai loài xa nhau lại chung vân tay?' ở ~54,7 s → trả lời 57,6 s (tiến hoá hội tụ); 'vân tay giúp ta bám chắc hơn?' ở ~72,8 s → trả lời 74,6 s; rồi kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Vân tay' giải thích ngay là đường gờ nhỏ song song; 'thú có túi' có hình túi; 'tiến hoá hội tụ' giải thích bằng câu 'cùng bài toán, cùng lời giải' và ví dụ hai bạn vẽ cùng bức tranh; 'ma sát' quen với học sinh. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: điều lạ có thật, câu chuyện phát hiện, gỡ một tin đồn phổ biến trên mạng, khái niệm tiến hoá hội tụ, và mở ra câu hỏi khoa học còn bỏ ngỏ; lời mời bình luận cá nhân. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 9–26 âm tiết, xen câu ngắn ('Vậy vân tay giúp ta bám chắc hơn?', 'Bất ngờ là chưa chắc.'); kết ba câu với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('tiến hoá hội tụ', 'kính hiển vi điện tử'); chủ ngữ đầu câu; 'Nhà khoa học ấy' tránh nhầm chủ ngữ sau câu về cảnh sát. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; câu dài nhất (S05-02, 26 âm tiết) gồm hai câu tách bằng dấu chấm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm đọc bằng chữ ('những năm chín mươi', 'một nghìn chín trăm bảy mươi lăm', 'hai nghìn không trăm linh chín', 'một trăm triệu'); 'London' viết thành 'Luân Đôn'; không đọc tên người hay tên Latin. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 cận đầu ngón gấu túi cạnh vân tay người; S02-03 hai ngón cái ôm thân cây; S03-07 chuột túi đầu ngón trơn; S04-02 hai mũi tên hội về một dấu vân tay. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: gấu túi, bàn tay, dấu vân tay, kính hiển vi, công viên, cảnh sát/thẻ vân tay, tinh tinh, chuột túi, cây tiến hoá, quả địa cầu, lá bạch đàn, ếch gỗ đông cứng; Khỉ và logo. |
