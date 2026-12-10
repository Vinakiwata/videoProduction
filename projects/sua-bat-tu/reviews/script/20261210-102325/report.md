# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** sua-bat-tu
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T10:23:25+07:00 · **Chốt:** 2026-12-10T10:23:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `7b41f5327f8d0434` |
| `00_brief/brief.yaml` | `908028a49805a2ff` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 36 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 8 nguồn, 24 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 30 đoạn giọng, tốc độ 4.29–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 95.9s so với mục tiêu 105s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 3 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: 4,5 mm, dạ dày đỏ, 90 xúc tu (SRC1, SRC2); ăn phù du, trứng cá (SRC7); vòng đời thường, đẻ xong chết (SRC3); co thành cục tròn, 24–36 giờ thành polyp, chuyển biệt hoá cực hiếm (SRC1); lặp lại về lý thuyết (SRC8); phát hiện thập niên 1980 ở Ý (SRC3); 2022 giải mã gen, gấp đôi gen sửa chữa (SRC4, SRC5); hy vọng hiểu lão hoá, vẫn bị ăn (SRC6); đi nhờ tàu, giống hệt gen khắp nơi (SRC2). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 8 nguồn: bài gốc PNAS 2022 (Đại học Oviedo), Bảo tàng Lịch sử Tự nhiên London, Bảo tàng Lịch sử Tự nhiên Hoa Kỳ, bài của chính người phát hiện (Boero) trên tạp chí Hội Sinh học Hoàng gia Anh và hộp dữ kiện của Hội, Phys.org, Smithsonian Magazine ×2. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'không chết vì già' (không nói 'không bao giờ chết'); 'về lý thuyết' lặp lại mãi; 'hy vọng giúp hiểu thêm về lão hoá' (không hứa người bất tử); có hẳn đoạn 'bất tử không có nghĩa là không chết'. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người hay cơ quan trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay ảnh thật; sứa, polyp, tàu, cá vẽ hoạt hình; cá đớp nhưng sứa né, không cảnh ghê. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; câu về lão hoá ở người nói rõ chỉ là hy vọng của nhà khoa học. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng: 'không chết vì già' — đúng với nguồn; video nói rõ vẫn có thể chết vì bị ăn hay bệnh. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: kích thước, hình dáng, vòng đời thường, quay ngược thành polyp, tế bào đổi loại, phát hiện tình cờ, gen 2022, giới hạn của 'bất tử', lan theo tàu, bình luận, tập sau, Theo dõi. Ước tính 95,9 s ở 4,58 âm tiết/giây cho mục tiêu 105 s (−9%); thêm nhịp thở ở timeline khoảng 103–108 s, trong khung 90–120 s chủ dự án chọn. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 10 âm tiết khẳng định lạ trùng tiêu đề; câu 2 nâng lên 'Già yếu, nó quay ngược về thời bé rồi sống lại từ đầu!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh, 3 câu hỏi móc cách đều theo luật video dài: 'sứa bất tử làm được điều chưa loài nào làm được' ở khoảng 22,7 s → trả lời 25–40 s; 'ai đã phát hiện?' ở khoảng 47 s → trả lời 49–58 s; 'nó có thật sự sống mãi?' ở khoảng 71,7 s → trả lời 73–82 s; rồi kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'polyp' giải thích ngay là 'giai đoạn bé, bám đáy'; 'chuyển biệt hoá' giải thích trước bằng 'tế bào tự đổi nghề'; 'ADN' quen thuộc với học sinh, có khai cách đọc; 'nước dằn' đi kèm hình khoang tàu. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: một điều kỳ diệu có thật, giải thích đủ sâu (cơ chế tế bào, gen); câu chuyện phát hiện tình cờ dễ nhớ; giữ đúng giới hạn khoa học; lời mời bình luận vui và cá nhân. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 6–23 âm tiết, xen câu ngắn ('Đẻ trứng xong là sứa chết.', 'Vậy nó có thật sự sống mãi?'); kết ba câu với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('chuyển biệt hoá', 'nước dằn', 'lão hoá'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; dài nhất (23 âm tiết) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm và số đọc bằng chữ ('bốn phẩy năm', 'chín mươi', 'những năm tám mươi', 'hai nghìn không trăm hai mươi hai'); 'milimét', 'polyp', 'ADN' khai cách đọc; không đọc tên Latin. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 cận sứa trong suốt; S03-01 sứa chìm và co lại; S03-02 cục tròn mọc thành polyp; S04-02 lọ không còn sứa, đáy đầy polyp; S04-04 cột gen cao gấp đôi. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: sứa trong suốt, ngón tay, polyp, vòng đời, tế bào, lọ, phòng thí nghiệm, chuỗi gen, cột so sánh, cá, tàu hàng, biển và đảo (không bản đồ), gấu túi; Khỉ và logo. |
