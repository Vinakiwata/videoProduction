# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ban-do-vi-giac
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-09T19:33:43+07:00 · **Chốt:** 2026-12-09T19:33:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `1b33cc5ed24ccd7d` |
| `00_brief/brief.yaml` | `b61098446bcb99b8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 17 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 9 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 13 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 40.3s so với mục tiêu 40s (lệch 1%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: bản đồ sai (SRC1, SRC3); đường ở cuống lưỡi vẫn ngọt (SRC3: thụ thể đáp ứng mọi vị bất kể vị trí); mô tả bản đồ (SRC4); mọi vùng có nụ vị giác đủ năm vị (SRC1, SRC3); tế bào riêng cho năm vị kể cả umami (SRC2); 1901 đo quanh mép lưỡi (SRC4, SRC1); chênh lệch rất nhỏ (SRC1, SRC3); 1942 vẽ lại gây hiểu lầm (SRC4, SRC3); 1974 xác nhận (SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 5 nguồn: bài tổng quan bình duyệt Nature 2006 (nhóm Zuker, NIH), bài tổng quan Spence 2022 (Oxford, Current Research in Food Science), giáo trình Sensation & Perception (Oxford University Press), Smithsonian Magazine, McGill Office for Science and Society. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'mọi vùng có nụ vị giác' (giữa lưng lưỡi ít nụ nên không nói 'mọi chỗ'); 'chênh lệch rất nhỏ' (không nói 'không có chênh lệch'); 'người ta hiểu thành' (không đổ lỗi cho một người). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời; nói 'biểu đồ bị vẽ lại', không quy lỗi cá nhân. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ; đường ăn thường không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; bạn nhỏ, nhà khoa học xưa và người tình nguyện là hoạt hình; không có hình ghê sợ (lưỡi vẽ đơn giản, không chi tiết miệng). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; phép thử chỉ là chấm chút đường ăn. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; chính video gỡ một hiểu lầm phổ biến bằng nguồn. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung, người xem kiểm được ngay bằng phép thử chấm đường lên cuống lưỡi. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: bản đồ sai, năm vị khắp lưỡi, tế bào năm vị, nguồn gốc 1901 → 1942, xác nhận 1974, phép thử, tập sau, Theo dõi. Ước tính 38,5 s ở 4,73 âm tiết/giây cho mục tiêu 40 s (−4%); thêm nhịp thở ở timeline khoảng 41 s, trong khung 35–42 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 9 âm tiết khẳng định lạ (không phủ định) trùng tiêu đề, về điều người xem đã học; câu 2 nâng lên bằng phép thử làm ngay ('chấm chút đường lên cuống lưỡi, vẫn thấy ngọt'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → năm vị khắp lưỡi → móc giữa bài 'Vậy bản đồ sai ấy từ đâu ra?' ở khoảng 13,4 s (ước tính, cộng nhịp thở thành khoảng 15 s) → nguồn gốc 1901/1942/1974, trả lời ở khoảng 25 s → kết. Chuyển ý bằng câu hỏi và mốc năm. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'nụ vị giác' minh hoạ ngay bằng chấm sáng và hình cận; 'umami' có nhãn 'vị ngọt thịt' trên hình; không dùng 'thụ thể', 'ngưỡng'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: phép thử làm được ngay; gỡ một điều sai trong sách; hiểu một sai lầm khoa học lan truyền thế nào; lời mời bình luận đơn giản (ngọt hay không). |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 7–25 âm tiết, xen câu ngắn ('Chênh lệch giữa các vùng có, nhưng rất nhỏ.'); không ảnh bìa im lặng; kết ba câu ngắn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('vị giác', 'cuống lưỡi', 'nụ', 'umami'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; dài nhất S03-03 và S03-04 (25 âm tiết, ở giới hạn) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm đọc bằng chữ ('một nghìn chín trăm linh một', '… bốn mươi hai', '… bảy mươi tư'); 'umami' khai cách đọc 'u ma mi' trong meta.pronunciation. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-02 thìa đường chạm cuống lưỡi, mắt sáng lên; S02-02 bản đồ vùng bị xoá, chấm sáng đủ năm màu; S03-02 bốn đường gần phẳng; S03-03 biểu đồ biến thành bốn vùng. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: lưỡi, thìa đường, bảng lớp học, nụ vị giác, phòng thí nghiệm xưa, biểu đồ, sách, tăm bông, cáp đáy biển; Khỉ và logo. |
