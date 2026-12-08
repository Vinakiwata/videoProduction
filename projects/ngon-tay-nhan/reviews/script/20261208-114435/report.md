# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ngon-tay-nhan
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T11:44:35+07:00 · **Chốt:** 2026-12-08T11:44:36+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `23a0e93ad3698934` |
| `00_brief/brief.yaml` | `ac802a6bdd202382` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 15 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 8 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 11 đoạn giọng, tốc độ 4.55–4.69 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 33.9s so với mục tiêu 38s (lệch 11%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: không phải ngấm nước, mà co mạch (SRC2, SRC4); đứt dây thần kinh không nhăn (SRC1, SRC6); thịt xẹp da nhăn (SRC4); phép thử của bác sĩ (SRC5, SRC6, SRC3); nhặt bi ướt nhanh hơn (SRC2); nghiên cứu khác không thấy (SRC3). Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn: 4 bài bình duyệt hoặc tạp chí y khoa (PubMed 1977, Microvascular Research 2003, Clinical Autonomic Research 2004, PLoS ONE 2014), tin khoa học của Nature tóm tắt nghiên cứu Biology Letters 2013, Popular Science cho lịch sử 1936. Mọi đoạn khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'Một thí nghiệm cho thấy' + 'có nghiên cứu khác chưa thấy khác biệt' cho giả thuyết bám đồ ướt; 'bác sĩ từng dùng'; không nêu số phút bắt đầu nhăn; 'ngâm cả tiếng' là cách nói đời thường cho 'ngâm bao lâu cũng vậy' của nguồn. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ; không hãng sữa tắm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; bạn nhỏ hoạt hình của kênh; cảnh tắm vẽ kín đáo (chỉ thấy đầu, vai, tay trên bọt). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế: nhắc phép thử của bác sĩ là sự thật lịch sử, không hướng dẫn tự chẩn đoán. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; 'đứt dây thần kinh' nói nhẹ nhàng, không hình vết thương. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung chính (co mạch, không phải ngấm nước) — video chứng minh ngay ở câu 2 và cảnh cơ chế. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: cơ chế, hai bằng chứng, giả thuyết còn tranh luận, lời mời bình luận số phút, hứa tập sau (đám mây), Theo dõi. Ước tính 33,9 s ở 4,69 âm tiết/giây (đo trên giọng thật, giọng thật 33,6 s) cho mục tiêu 38 s; timeline thêm nhịp thở về khoảng 38 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s (script_hook: câu đầu 10 âm tiết) — câu đầu trùng tiêu đề, phá một hiểu lầm ai cũng có; câu 2 leo thang bằng bằng chứng bất ngờ (đứt dây thần kinh, ngâm cả tiếng vẫn phẳng). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → cơ chế 3 bước (sai lầm, lệnh thần kinh, thịt xẹp) → bằng chứng và câu hỏi còn mở → kết. Chuyển ý bằng câu ngắn ('Thật ra', 'Vì vậy', 'Dù vậy'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ: 'dây thần kinh', 'mạch máu co lại', 'phần thịt xẹp' thay cho giao cảm, co mạch, thể tích mô; so sánh gai lốp xe quen thuộc. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: sửa một hiểu lầm phổ biến; người xem tự kiểm được lần tắm sau; biết khoa học còn chỗ chưa chắc (quan tâm người xem: không thổi phồng). Lời mời bình luận chỉ cần gõ một con số. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 10–22 âm tiết, xen câu ngắn; không ảnh bìa im lặng; kết ba câu ngắn (hỏi, hứa tập sau, theo dõi). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('nhăn', 'ngấm', 'phẳng lì', 'xẹp', 'ngã ngũ' không dùng); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý. Dài nhất S03-02 (22 âm tiết) có phẩy ngắt hai cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết bằng chữ ('một trăm con voi'); không từ nước ngoài nên meta.pronunciation trống. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện, chậm rãi ở phần cơ chế. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-02 hai bàn tay nhăn/phẳng; S02-02 tia lệnh chạy dọc dây thần kinh, mạch máu thu nhỏ; S02-03 thịt xẹp, da gợn nếp; S03-02 lốp xe có gai rẽ nước. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: phòng tắm, bồn, bọt, bàn tay, mặt cắt đầu ngón, dây thần kinh, mạch máu, chậu nước, kính lúp, viên bi, lốp xe, đám mây, voi; Khỉ và logo. |
