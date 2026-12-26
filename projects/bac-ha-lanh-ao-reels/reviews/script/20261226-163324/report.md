# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** bac-ha-lanh-ao-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-26T16:33:24+07:00 · **Chốt:** 2026-12-26T16:33:25+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 31 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `d5dc04858000a174` |
| `00_brief/brief.yaml` | `a9a0f1658027823e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 10 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.07–4.58 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 60.4s so với mục tiêu 60s (lệch 1%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 26/12/2026: S01-01/02 súc miệng menthol giảm cảm giác nóng dù nhiệt độ da và thân nhiệt không đổi (SRC8 Eur J Appl Physiol 2017); S01-03/S02-04 TRPM8 là thụ thể lạnh họ hàng của TRPV1 (thụ thể capsaicin của ớt), cùng nằm trong công trình giải Nobel Y học 2021 (SRC1 nobelprize.org); S02-01 TRPM8 mở trong vùng lạnh dưới 30 độ C (SRC4 NCBI, SRC2 JCI); S02-02/03 menthol gắn vào TRPM8, mở kênh, gửi tín hiệu não hiểu là lạnh (SRC3, SRC2); S03-02 menthol nằm trong lông tuyến chứa tinh dầu trên lá, các chất này tiến hoá để bảo vệ cây (SRC7), tinh dầu bạc hà xua đuổi, chống ăn, diệt côn trùng (SRC6); S03-03 da nguội chừng 1 độ đã thấy mát, gần 15 độ C mới buốt đau (SRC4); S04-01 menthol dời ngưỡng thần kinh lạnh sang ấm hơn (SRC5), uống nước khi có menthol thì thêm thụ thể bị kích hoạt (SRC3); S04-02 gel menthol khi nóng làm giảm mồ hôi và tăng thân nhiệt lõi (SRC9, SRC10); S05-01 làm mát thật là mát vật lý, menthol có thể tăng nguy cơ kiệt sức vì nóng (SRC10). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 10 nguồn có tiêu đề, URL, ngày tra 26/12/2026; gồm nobelprize.org, 6 bài tạp chí bình duyệt hoặc tổng quan (JCI, Eur J Appl Physiol ×2, IJMS, các bài tổng quan PMC), sách NCBI và The Conversation do nhà khoa học viết. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'cổng' và 'chuông báo lạnh' thay cho kênh ion TRPM8; 'góp phần mang về một giải Nô-ben' đúng vì TRPM8 nằm trong phần thưởng chung về thụ thể nhiệt; S04-02 dùng 'có thể tăng' vì kết quả phụ thuộc nồng độ và hoàn cảnh (SRC10 là phân tích gộp); S03-03 không nêu số phần trăm menthol trong kẹo. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; mẹo sức khoẻ là lời khuyên an toàn chung (uống nước, vào chỗ râm), không thay chỉ định y tế. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; không tên hãng kẹo, kem đánh răng hay gel. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Có một mẹo liên quan sức khoẻ (nắng nóng): chỉ khuyên làm mát thật bằng nước và bóng râm, dựa trên phân tích gộp (SRC10); không chẩn đoán, không liều dùng. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; thông tin sức khoẻ có nguồn, theo hướng an toàn. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; kẹo và gel không nhãn hiệu. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Kẹo bạc hà không lạnh, nó lừa não bạn' được trả lời ở S01-02 (thân nhiệt không đổi) và S02 (menthol mở cổng báo lạnh, não tin là lạnh). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief và bốn tầng của loạt: nghịch lý (S01), cơ chế (S02), tiến hoá (S03), con người và điều lạ (S03-03, S04), mẹo (S05-01), câu nối tập #10 vị chát (S05-03). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân: S01-01 khẳng định nghe như sai (1,6 s); S01-02 có 'bạn' và điều lạ (thân nhiệt không đổi mà mát rượi); S01-03 hứa chỗ có đáp án ('cái chuông báo lạnh… một giải Nô-ben') kết thúc khoảng giây 9. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch nhân quả theo loạt: móc → cổng báo lạnh → menthol mở cổng → não tin là lạnh → họ hàng cổng nóng của ớt (nối tập #1) → vì sao cây làm menthol → liều kẹo chỉ đủ mát → 'Lạ hơn nữa' nước buốt hơn, thân nhiệt tăng → mẹo khép vòng về 'không lạnh' → tập sau. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ có hình: 'cổng' trên đầu dây thần kinh có hình mở/đóng; 'menthol' là phân tử xanh gắn vào cổng; không dùng 'TRPM8', 'kênh ion', 'co mạch'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Mẹo S05-01 trả lời câu móc ('không lạnh chút nào' → đừng tin cảm giác mát); câu nối 'Ớt lừa cổng nóng, bạc hà lừa cổng lạnh' đúng cau_noi tập #9 trong danh sách; CTA bản Reels dùng tên Khỉ Khám Phá theo yêu cầu chủ dự án 26/12/2026. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài S02-04, S04-02 (5,9 s), S03-02 (5,3 s), S05-01 (5,1 s) sẽ chia khung theo ý. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 15 đoạn lời: chính tả và dấu đúng; năm viết chữ theo cách nói ('hai không hai mốt'); không ký hiệu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('mát rượi', 'chất lừa đảo này', 'Lạ hơn nữa:'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Từ nước ngoài khai phát âm: menthol → 'men tôn', Nô-ben → 'nô ben' (viết rời âm tiết, SCR-A09 đạt). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: viên kẹo trắng sọc xanh, nhiệt kế, đầu dây thần kinh có cổng, phân tử menthol, não khoác khăn, hai cổng nóng/lạnh với ớt và lá bạc hà, vườn bạc hà có sâu, lá phóng to có túi dầu, thang nhiệt độ, cốc nước có bông tuyết, người chạy dưới nắng, người uống nước dưới bóng cây, quả hồng và chén trà. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng; kẹo, gel không nhãn hiệu; người là hình phẳng không nhận dạng. |
