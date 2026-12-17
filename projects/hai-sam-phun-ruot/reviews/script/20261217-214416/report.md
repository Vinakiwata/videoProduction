# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** hai-sam-phun-ruot
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T21:44:16+07:00 · **Chốt:** 2026-12-17T21:44:18+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `849ecb717f01165f` |
| `00_brief/brief.yaml` | `c44ba5208c85b20d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 30 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 9 nguồn, 20 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.38–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 70.9s so với mục tiêu 75s (lệch 5%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: phun ruột doạ cua, cá; quay đuôi về kẻ thù, bóp thân, thành ổ nhớp rách, mô mềm do collagen đổi trạng thái (SRC1); phun qua hậu môn tuỳ loài (SRC3); da cứng hơn 10 lần khi chạm, chậm, phun nội tạng để bò trốn (SRC5); hàng trăm ống Cuvier dài 20 lần, dính dưới 10 giây, độc holothurin, quấn cua, hải sâm bò đi (SRC4); mọc lại trong khoảng sáu tuần (SRC2); ruột mới mọc từ mép màng treo (SRC8); thở bằng hậu môn qua cây hô hấp (SRC6); tới bốn cốc nước mỗi giờ (SRC9); cá ngọc trai chui vào (SRC7); bóp mạnh có thể làm phun ruột (SRC1). Đã bỏ 'ăn cát và lọc mồi' ở S04-03 vì không đúng mọi loài. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều gắn source_ids SRC1–SRC9; không nguồn chỉ có S01-03 (câu hỏi), S03-01 (câu móc), S05-07 (tập sau), S05-08 (CTA); S05-06 là đoạn im lặng — không khẳng định gì. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá đúng bản chất: 'ruột' gồm ruột và cơ quan khác (S02-04 nói 'ruột và nhiều cơ quan'); 'vài loài' cho sợi dính (chỉ họ Holothuriidae); 'dải màng' là màng treo; 'giống thằn lằn bỏ đuôi' là so sánh cùng cơ chế tự cắt bỏ (autotomy). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học biển, không chính trị, bạo lực, kích động hay nội dung cấm; hình phun ruột vẽ phẳng, không ghê rợn. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc cá nhân hay tổ chức có thật ngoài nguồn khoa học; không sự kiện. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | is_advertising false, không có sản phẩm hay thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật, không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý, tài chính; mẹo S05-05 chỉ là cách đối xử với động vật khi lặn. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm; mẹo khuyến khích không bóp động vật, nêu lý do (phun ruột, sợi có độc). |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời viết mới; không trích lời bài hát, đoạn văn, nhân vật. Góc nhìn của con cua chỉ là cách dẫn hình, tự vẽ. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Lời hứa 'không phải tự sát, là cách thoát thân' và 'mọc lại trong sáu tuần' đều được giải ở S02–S04; không phóng đại (dùng 'khoảng', 'vài loài', 'có loài'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: bóp thân → mềm rồi rách → đẩy ruột hoặc sợi dính có độc → mọc lại sáu tuần, đúng thứ tự goal; giọng thân thiện gọi 'bạn'; CTA theo dõi kênh ở S05-08. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–3 s hình phun ruột trước cua; 3–6 s đảo ngược 'nghe như tự sát… là cách thoát thân'; 6–8 s câu hỏi 'mất ruột sống sao'; 8–12 s câu trả lời đầu: mọc lại trong sáu tuần, trước 20 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | S01 nghịch lý → S02 vì sao phải phun và cách phun (da cứng là lớp đầu, phun ruột là chiêu cuối) → S03 chiêu sợi dính (câu móc giữa) → S04 mọc lại → S05 chi tiết thở bằng hậu môn dẫn sang mẹo. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Cây hô hấp' giải thích ngay 'thay cho phổi' + hình cây phân nhánh; 'dải màng' có hình; không dùng 'ổ nhớp', 'ống Cuvier', 'màng treo'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-05 mẹo khép lại bằng lý do; S05-07 câu nối tập sau là câu hỏi về ếch; S05-08 CTA ngắn rồi hết. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu móc giữa video S03-01 'chưa phải chiêu lạ nhất' ở ~27 s; câu ngắn 'Nghe như tự sát.' tạo nhịp; đoạn im lặng S05-06 1 giây trước câu nối tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 24 đoạn: không lỗi chính tả hay dấu ('doạ', 'rách', 'giữ mạng', 'hô hấp'); câu đủ thành phần. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu dài nhất S05-05 ~21 âm tiết chia vế bằng dấu hai chấm; còn lại ≤ 19 âm tiết, chủ ngữ đầu câu, từ nói hằng ngày (bóp thân, thằn lằn bỏ đuôi, bốn cốc nước). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có từ nước ngoài hay viết tắt; số 'mười', 'hai mươi', 'sáu', 'bốn' viết bằng chữ trong lời; pronunciation rỗng là đúng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính + chuyển động + điều cần nhận ra, vẽ được bằng 2D phẳng: hải sâm nâu trên cát, cua đỏ, chùm ruột hồng, sợi trắng kéo dài, mặt cắt thân với dải màng và cây hô hấp, thằn lằn bỏ đuôi, cá ngọc trai mảnh. Không người thật, không logo. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là vật thể đơn giản vẽ được bằng SVG phẳng và hoạt ảnh lớp (bob, along, pop): thân hải sâm, cua, ruột cuộn, sợi kéo dài, dòng chấm nước, lịch lật; không cần cảnh quay thật hay hiệu ứng 3D. |
