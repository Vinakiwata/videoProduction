# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ech-nuot-bang-mat
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-18T00:05:05+07:00 · **Chốt:** 2026-12-18T00:05:06+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `288609432a74fad6` |
| `00_brief/brief.yaml` | `8f6a343f319079ff` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 27 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 21 đoạn giọng, tốc độ 4.38–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 64.8s so với mục tiêu 70s (lệch 7%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: ếch kéo mắt vào khi nuốt, X quang thấy mắt chạm mồi và ép về phía họng, thí nghiệm cắt dây thần kinh năm 2004 (SRC1, SRC3); không kéo mắt được thì gần gấp đôi số lần nuốt (SRC2); vòm miệng hở lớn, đáy hốc mắt là màng đàn hồi (SRC4); cơ kéo nhãn cầu, không có xương giữa mắt và thực quản, kéo một hoặc hai mắt (SRC5); chỉ có răng hàm trên, mắt giữ mồi cho lưỡi (SRC6); mô tả từ 1906, mắt giúp lưỡi với mồi lớn (SRC7). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều gắn source_ids SRC1–SRC7; không nguồn chỉ có S01-03 (câu hỏi tu từ), S04-01 (câu móc), S05-04 (tập sau), S05-05 (CTA). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá đúng bản chất: 'gần như không có xương ngăn' (vòm miệng có khoảng hở, không phải hoàn toàn trống); 'răng nhỏ ở hàm trên' đúng với ếch thường (có loài khác biệt, không khẳng định mọi loài); 'làm cho ếch không kéo mắt được' thay cho chi tiết cắt dây thần kinh, tránh hình ảnh gây khó chịu. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học, không chính trị, bạo lực hay nội dung cấm; thí nghiệm nói nhẹ nhàng, không mô tả phẫu thuật. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc cá nhân hay tổ chức có thật trong lời đọc ngoài 'các nhà khoa học'. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | is_advertising false, không có sản phẩm hay thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật, không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm; mẹo chỉ là quan sát ếch, không bắt hay làm hại. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời viết mới; không trích đoạn văn, nhân vật có bản quyền (không dùng ếch hoạt hình nổi tiếng). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Lời hứa 'nuốt bằng chính đôi mắt' được giải ở S03–S04 bằng cơ chế và thí nghiệm; không phóng đại (mắt là 'trợ thủ' của lưỡi, 'gần gấp đôi'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ không nhai → không xương ngăn, màng mềm → cơ kéo mắt → X quang → thí nghiệm gần gấp đôi; CTA theo dõi kênh ở S05-05. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–3 s đảo ngược 'nuốt bằng chính đôi mắt'; 3–6 s bằng chứng mắt tụt vào đầu; 6–8 s câu hỏi tu từ; 8–11 s câu trả lời đầu 'nhãn cầu ấn xuống đẩy mồi', trước 20 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | S01 nghịch lý → S02 vì sao cần (không nhai) → S03 cơ chế (xương, màng, cơ, X quang, giữ mồi) → S04 câu móc + thí nghiệm → S05 chi tiết nghĩa đen + mẹo quan sát. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Nhãn cầu', 'hốc mắt', 'vòm miệng' là từ phổ thông, có hình mặt cắt đi kèm; không dùng tên cơ khoa học. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-02 mẹo quan sát kèm lý do (mỗi lần mắt tụt là một lần đẩy mồi); S05-04 câu nối tập sau là câu hỏi về con vật không đảo mắt được; S05-05 CTA ngắn rồi hết. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu móc giữa video S04-01 'giúp thật hay chỉ tình cờ?' ở ~37 s; câu ngắn 'Không phải.' tạo điểm rơi; đoạn im lặng S05-03 1 giây trước câu nối. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 21 đoạn: không lỗi chính tả ('nhãn cầu', 'hốc mắt', 'nuốt chửng'); câu đủ thành phần. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu dài nhất S04-02 ~27 âm tiết chia hai vế bằng dấu phẩy; còn lại ≤ 22 âm tiết, chủ ngữ đầu câu, từ nói hằng ngày. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có từ nước ngoài hay viết tắt; năm 'một nghìn chín trăm lẻ sáu', 'hai nghìn không trăm lẻ bốn' viết bằng chữ; pronunciation rỗng là đúng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính + chuyển động + điều cần nhận ra, vẽ được bằng 2D phẳng: ếch xanh bên bờ ao, con dế, mặt cắt đầu ếch, sọ nhìn từ trên, phim X quang, vạch đếm, sách cũ, con cú. Không người thật, không nhân vật có bản quyền. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là vật thể đơn giản vẽ được bằng SVG phẳng và hoạt ảnh lớp (mắt tụt bằng bob, mũi tên nhấp nháy); không cần quay thật hay 3D. |
