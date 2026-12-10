# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ca-map-truoc-cay
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T14:21:46+07:00 · **Chốt:** 2026-12-10T14:21:47+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `764fba3cf7b619e8` |
| `00_brief/brief.yaml` | `d6f2608b27378e3b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 33 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 24 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 27 đoạn giọng, tốc độ 4.29–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 95.9s so với mục tiêu 105s (lệch 9%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: vảy giống cá mập ~450 triệu năm (SRC1, SRC2); trên cạn chỉ cây nhỏ (SRC3, SRC4); vảy như răng, da nhám (SRC2); 65 triệu năm sau có cây (SRC4); rừng đầu tiên 385 triệu năm, thân gỗ lá rễ, hoá thạch ở Mỹ (SRC2); cá thân thoi đuôi chẻ (SRC1); năm lần đại tuyệt chủng, 96% sinh vật biển (SRC1, SRC3); sụn, răng 20–40 nghìn (SRC1); tranh luận, cá mập hiện đại 195 triệu năm, dòng họ 400 triệu năm (SRC1, SRC2). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 4 nguồn: Bảo tàng Lịch sử Tự nhiên London (dòng thời gian tiến hoá cá mập), Live Science (phỏng vấn nhà cổ sinh AMNH và UC Berkeley), EarthDate của Cục Địa chất Kinh tế Đại học Texas, Space Daily (dẫn NHM). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'những chiếc vảy giống vảy cá mập', 'trông rất giống cá mập'; nói thẳng phần còn tranh luận và chuyện cá mập hiện đại trẻ hơn cây; kết luận 'tuỳ cách gọi', không khẳng định một chiều. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng ảnh thật; cá mập, cây cổ, hoá thạch, nhà khoa học vẽ hoạt hình; cảnh đại tuyệt chủng chỉ là sinh vật mờ dần, không cảnh ghê. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế hay pháp lý. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề đúng với dòng họ cá mập theo NHM và Live Science; video nói rõ cá mập hiện đại trẻ hơn cây và câu trả lời tuỳ định nghĩa — không câu view sai sự thật. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: 450 triệu năm vảy cá mập, chưa có cây, 385 triệu năm rừng đầu tiên, năm lần đại tuyệt chủng, tranh luận, cá mập hiện đại 195 triệu năm, tuỳ định nghĩa, bình luận, tập sau, Theo dõi. Ước tính 95,9 s ở 4,58 âm tiết/giây cho mục tiêu 105 s (−9%); thêm nhịp thở ở timeline khoảng 104–108 s, trong khung 90–120 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc: lời vào từ 0 s, câu đầu khẳng định lạ trùng tiêu đề; câu 2 leo thang 'trên cạn chưa hề có một cái cây nào!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh, 3 câu hỏi móc cách 25 s: 'cây đầu tiên trông như thế nào?' ở ~24,5 s → trả lời 26,5 s; 'những con cá ấy có phải cá mập thật không?' ở ~49,9 s → trả lời 52,8 s; 'rốt cuộc ai già hơn?' ở ~73,8 s → trả lời 75,2 s; rồi kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Hoá thạch' quen thuộc, có hình; 'sụn' giải thích bằng 'rất khó trở thành hoá thạch'; 'đại tuyệt chủng' đi kèm 96% sinh vật biển bị xoá sổ; 'dòng họ cá mập' đối lập với 'các nhóm cá mập đang sống ngày nay'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: một câu nói nổi tiếng trên mạng được kiểm chứng đến nơi đến chốn — đúng một nửa, có bất ngờ (cá mập hiện đại trẻ hơn cây), dạy cách hiểu hoá thạch và định nghĩa trong khoa học; lời mời bình luận gây tranh luận vui. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 7–26 âm tiết, xen câu ngắn ('Vậy rốt cuộc ai già hơn?', 'Tức là cá mập hiện đại còn trẻ hơn cây cối!'); kết ba câu với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('đại tuyệt chủng', 'hoá thạch', 'thân thoi'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; câu dài nhất (S04-03, S04-04) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số đọc bằng chữ ('bốn trăm năm mươi triệu', 'sáu mươi lăm triệu', 'ba trăm tám mươi lăm triệu', 'chín mươi sáu phần trăm', 'hai mươi đến bốn mươi nghìn', 'một trăm chín mươi lăm triệu'); không đọc tên Latin. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 cá mập lớn và đất liền trơ trụi; S02-03 kính lúp soi vảy trong đá; S04-03 hàm nhiều hàng răng; S04-06 thước thời gian hai mốc. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: cá mập cổ và hiện đại, vảy, rừng cổ, cây gỗ, hoá thạch, thước thời gian, hàm răng, cán cân, vỏ ốc; Khỉ và logo. |
