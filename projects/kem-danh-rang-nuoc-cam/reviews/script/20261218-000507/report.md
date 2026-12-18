# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** kem-danh-rang-nuoc-cam
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-18T00:05:07+07:00 · **Chốt:** 2026-12-18T00:05:09+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 31 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `c767f228585721cb` |
| `00_brief/brief.yaml` | `20b2424799f457a6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 26 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 9 nguồn, 16 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 20 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 66s so với mục tiêu 75s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: SLS là chất tẩy trong kem đánh răng; ngậm dung dịch SLS 60 giây làm đường kém ngọt và axit xitric đắng hơn (SRC1); SLS là chất hoạt động bề mặt, một dạng xà phòng, làm thụ thể ngọt kém nhạy, nước cam vốn có cả ngọt và đắng, kem không SLS (SRC2); phá lớp phospholipid vốn làm dịu vị đắng, bưởi cũng vậy (SRC3); tạm thời, giảm ngọt tăng đắng (SRC4); tiến hoá thích ngọt ghét đắng (SRC5); vị ngọt át vị đắng (SRC6); khoảng 10.000 nụ vị giác (SRC7); chờ một giờ sau đồ chua mới đánh răng (SRC8, SRC9). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều gắn source_ids SRC1–SRC9; không nguồn chỉ có S01-03 và S03-01 (câu hỏi), S05-05 (tập sau), S05-06 (CTA). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá đúng bản chất: 'lớp chất béo mỏng' cho phospholipid; 'một loại xà phòng' theo cách Colgate gọi chất hoạt động bề mặt; 'axit có trong cam' đúng với axit xitric trong thí nghiệm; 'chờ khoảng một giờ' theo ADA. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm và răng miệng, không chính trị, bạo lực hay nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên hãng kem đánh răng hay người thật. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | is_advertising false; nói 'kem đánh răng không có SLS' chung, không quảng cáo hãng nào. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật, không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Lời khuyên răng miệng phổ thông lấy đúng từ ADA và Đại học Columbia (chờ khoảng một giờ sau đồ chua), không chẩn đoán hay điều trị. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm; mẹo giúp bảo vệ men răng. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời viết mới; không trích đoạn văn; hình tuýp kem không nhãn hiệu. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Lời hứa 'nước cam không hỏng' và 'khoá ngọt, đắng gắt lên' được giải ở S02–S04; không phóng đại ('kém nhạy đi một lúc', 'tạm thời'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: SLS làm tế bào ngọt kém nhạy → rửa trôi lớp làm dịu đắng → tiến hoá thích ngọt ghét đắng, ngọt vốn che đắng → thí nghiệm → mẹo chờ một giờ hoặc kem không SLS; CTA ở S05-06. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–4 s đảo ngược 'nước cam không hề hỏng'; 4–6 s thủ phạm chất tạo bọt; 6–9 s câu hỏi; 9–12 s câu trả lời đầu 'lưỡi kém ngọt, đắng gắt lên', trước 20 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Đúng bốn tầng của loạt: S01 nghịch lý → S02 cơ chế trên lưỡi → S03 tiến hoá (ghét đắng, ngọt che đắng) → S04 con người (thí nghiệm, bưởi, tạm thời) → S05 mẹo khép vòng về cốc nước cam buổi sáng. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Nụ vị giác' có hình; 'SLS' giải thích ngay 'chất tạo bọt, một loại xà phòng'; 'lớp đệm' cho phospholipid; không dùng thuật ngữ thụ thể G-protein. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-01/02 mẹo kèm lý do (không đắng, không chải axit vào men răng mềm); S05-05 câu nối là câu hỏi về thứ lạnh mà không lạnh; S05-06 CTA ngắn. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu móc giữa video S03-01 'vì sao chỉ một chút đắng lại khó chịu' ở ~30 s; câu ngắn 'Nước cam không hề hỏng.' tạo điểm rơi; đoạn im lặng S05-04 1 giây trước câu nối. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 21 đoạn: không lỗi chính tả ('đắng ngắt', 'nụ vị giác', 'men răng'); câu đủ thành phần. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu dài nhất S03-02 ~25 âm tiết chia vế bằng dấu phẩy; S02-02 và S04-03 tách hai câu; còn lại ≤ 20 âm tiết. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Viết tắt SLS khai pronunciation 'ét lờ ét'; số 'mười nghìn', 'một giờ' viết bằng chữ. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính + chuyển động + điều cần nhận ra, vẽ được bằng 2D phẳng: cốc nước cam, bàn chải có bọt, bề mặt lưỡi với nụ vị giác, tế bào ngọt/đắng, cân hai đĩa, bộ não, cốc thí nghiệm, quả bưởi, đồng hồ, chiếc răng, tuýp kem không nhãn. Không người thật, không logo. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là vật thể đơn giản vẽ được bằng SVG phẳng và hoạt ảnh lớp (bọt bob, núm vặn, cân nghiêng, đồng hồ); không cần quay thật hay 3D. |
