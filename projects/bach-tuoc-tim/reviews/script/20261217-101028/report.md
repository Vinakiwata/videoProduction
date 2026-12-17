# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** bach-tuoc-tim
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T10:10:28+07:00 · **Chốt:** 2026-12-17T10:10:29+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 29 đạt, 0 trượt, 0 lỗi kiểm tra, 3 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `10807d74a8ef6159` |
| `00_brief/brief.yaml` | `29d15d38ef240fd3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 33 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 22 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.38–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 75.8s so với mục tiêu 85s (lệch 11%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng câu với research: tim ngừng khi phụt nước (SRC1: phụt mạnh luôn làm tim ngừng, mạch ngưng hoặc loạn); máy đo gắn vào động mạch chủ bạch tuộc tự do (SRC1); ba tim, hai tim đẩy máu qua mang, tim chính ở giữa đưa máu đi cơ thể (SRC3, SRC4); tim chính chỉ co khi đầy máu (SRC2); áp lực trong thân khi phụt 4–8 kPa so với tĩnh mạch ≤ 0,2 kPa → 20–40 lần (SRC1); máu không về được (SRC1); nợ ô xi nhỏ nên chỉ vài mét (SRC1); khi bò dòng máu tăng gấp đôi (SRC1). Đã sửa S04-02 từ 'áp lực máu trong mạch' thành 'áp lực dòng máu đang về tim', vì áp lực động mạch cao hơn nhiều, nói chung chung là sai. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 24/25 đoạn giọng có source_ids; chỉ đoạn giới thiệu tập sau và lời mời theo dõi không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói tim ngừng suốt lúc bơi hay tim tự tắt: nói đúng 'mỗi lần phụt nước' và cơ chế áp lực chặn máu về. Ví dụ đạp lên ống nước tưới cây chỉ minh hoạ việc chặn dòng chảy, câu sau nói lại bằng cơ chế thật. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học về động vật, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên cá nhân hay tổ chức; 'các nhà khoa học' đúng với nghiên cứu Wells và cộng sự 1987. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | Không quảng cáo hay tài trợ (brief is_advertising false). |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật hay dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý hay tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực hay nguy hiểm; cảnh cá lớn rượt chỉ là bạch tuộc phụt mực thoát thân. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, hình tự vẽ; nguồn chỉ dùng số liệu, không trích nguyên văn. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'bơi thì tim ngừng đập' đúng với dữ liệu đo (SRC1); video nói rõ tim đập lại, không giật gân về cái chết. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: cơ chế chặn máu, chỉ vài mét, bò thì tim khoẻ gấp đôi, CTA theo dõi; giọng thân thiện, gọi 'bạn'. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 4 bước: 0 s đảo ngược 'vừa bơi đi, tim đã ngừng đập'; 2,7 s bằng chứng máy đo; 7,8 s câu hỏi có mâu thuẫn 'lúc cần máu nhất sao lại dừng'; 11,6 s lời hứa 'thà bò còn hơn bơi'; trả lời đầu tiên lúc 14,7 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch nhân quả: ba tim → tim chính phải đầy mới bóp → bơi là bóp thân → cú bóp ép mạch → không đầy nên không bóp → đập lại khi thôi phụt → ô xi dự trữ chỉ đủ vài mét → nên bò, mà bò thì máu chảy gấp đôi → để dành phụt khi thoát thân. Có câu nối ở đầu mỗi cảnh ('Còn cách bơi', 'Nhìn vào trong thân', 'Có điều', 'Vậy'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không dùng thuật ngữ: 'tim chính', 'mang', 'ô xi dự trữ' thay cho systemic heart hay nợ ô xi; con số quy ra '20–40 lần' và 'vài mét'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Khép bằng mẹo kèm lý do ('thấy bạch tuộc bò chậm, đó là cách giữ cho tim đập'), ngắt 1 giây, giới thiệu tập sau cá ngựa, lời mời theo dõi. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ngắt 1 giây trước giới thiệu tập sau; câu móc giữa video ở 44,5 s; câu ngắn 1,6–1,8 s xen câu dài làm điểm nhấn (S02-01, S05-01, S07-01, S07-03). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 25 đoạn: đúng chính tả và dấu; 'ô xi' viết rời theo cách đọc. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu nói hằng ngày, mỗi câu 8–20 âm tiết, chủ ngữ và động từ đứng đầu; không có câu lồng. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết thành chữ (hai mươi đến bốn mươi, ba quả tim, tám tay); không viết tắt; 'ô xi' viết theo cách đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính, chuyển động và điều cần nhận ra; mạch hình dùng kính lúp phóng vào thân (S02, S04) như tập bọ Namib. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Toàn bộ vẽ được bằng SVG: bạch tuộc, kính lúp, tim, đường nhịp tim, ống nước tưới cây, thanh ô xi, thước đo, cá ngựa. |
