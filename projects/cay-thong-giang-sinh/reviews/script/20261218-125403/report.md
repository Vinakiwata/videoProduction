# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-18T12:54:03+07:00 · **Chốt:** 2026-12-18T12:54:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `306e8bf0eac05f48` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 22 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 10 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 13 đoạn giọng, tốc độ 4.47–4.56 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 61.3s so với mục tiêu 60s (lệch 2%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 7 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu 8 khẳng định: (1) S04-01 ghi chép 1539 Nhà thờ Strasbourg, SRC1 NatGeo 'raised in the Strasbourg Cathedral in 1539' và SRC2 Wikipedia; (2) S04-02 Freiburg cấm chặt thông 1554, SRC1 NatGeo; (3) S06-01 Victoria và Albert dựng cây ở Windsor 1848, SRC5 HISTORY.com; (4) S06-02 London Illustrated News đăng hình cây, SRC7 Live Science; (5) S05-02 Luther ít cơ sở lịch sử, SRC3 Christianity Today và SRC4 Scroll.in; (6) S02-02 biểu tượng sự sống của Ai Cập, Trung Quốc, Do Thái, SRC2 trích Britannica; (7) S03-01 kịch thời trung đại có cây gắn táo, SRC6 Britannica và SRC3; (8) S03-02 hội nghề Bắc Đức và Livonia, SRC2. Khẳng định tự nhiên (rụng lá mùa đông, thông xanh quanh năm) là kiến thức phổ thông. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định lịch sử (S02-02, S03-01, S03-02, S04-01, S04-02, S05-01, S05-02, S06-01, S06-02) có source_ids; nguồn đều được tra và nội dung khớp ghi chú nguồn trong script.yaml. S01-01, S02-01, S07-01 là kiến thức phổ thông hoặc kết luận từ S05-02. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không tạo hiểu lầm: truyền thuyết Luther được gọi rõ là truyền thuyết (S05-02); nguồn gốc cây thông được nói là 'nhiều sử gia cho rằng' (S03-01), không khẳng định chắc chắn; ghi chép 1539 là 'một ghi chép lịch sử cho biết', không nói là cây đầu tiên. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung cấm: chủ đề tôn giáo được trình bày như lịch sử và phong tục, không có nội dung kích động hay xúc phạm; đối chiếu nội dung kịch bản 13 đoạn. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không bịa đặt về người hay tổ chức có thật: Martin Luther và Nữ hoàng Victoria được nêu đúng theo nguồn; truyền thuyết Luther được đánh dấu là truyền thuyết (S05-01, S05-02); cảnh minh hoạ Luther được đổi thành rừng đêm không có người (S05-01). |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không có quảng cáo hay tài trợ: brief.is_advertising là false, kịch bản không nhắc sản phẩm hay thương hiệu nào (đã kiểm từng đoạn lời đọc). |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân hay hình ảnh người thật: mọi hình minh hoạ là phong cảnh, đồ vật và Khỉ; không vẽ người thật (S05-01 đã bỏ hình Luther). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Nội dung không thuộc lĩnh vực y tế, pháp lý hay tài chính; là lịch sử phong tục. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm Nguyên tắc cộng đồng: không bạo lực, không nội dung gây hại, chủ đề lễ hội và lịch sử. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Không dùng tác phẩm có bản quyền: hình minh hoạ là thiết kế gốc theo storyboard; lời đọc diễn đạt lại từ nguồn, không chép dài; không dùng tranh lịch sử hay ảnh bản quyền. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao cây thông lại là cây của Giáng Sinh?' là câu hỏi mà video trả lời đầy đủ ở S07-01; không hứa điều video không có. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: mục tiêu gồm biểu tượng sự sống (S02-02), kịch và hội nghề (S03), Strasbourg 1539 và Freiburg (S04), phân biệt Luther (S05), Victoria 1848 (S06); khán giả và giọng 'bạn' khớp; CTA theo dõi kênh ở S07-03. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu: S01-01 đặt câu hỏi chính ngay giây 0 ('Vì sao cây thông lại là cây của Giáng Sinh?') với hình cây thông đèn nến; câu hỏi được trả lời ở S07-01 (kết quả đạt lời hứa). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → biểu tượng sự sống → kịch và hội nghề → ghi chép cổ → truyền thuyết Luther → Victoria → chốt. Cầu nối rõ: 'Phong tục này' (S03-01), 'Nhưng câu chuyện này' (S05-02), 'Vậy' (S07-01). Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ được giải thích: 'hội nghề' có chú thích 'hiệp hội thợ thủ công' (S03-02); Livonia có chú thích 'nay thuộc Estonia và Latvia' (S03-02); 'Phục Hưng' và 'Thiên Chúa giáo thời trung đại' đủ hiểu với khán giả trung học. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Kết có chốt ý ở S07-01 ('nhờ nhiều thế kỷ phong tục') và CTA tự nhiên ở S07-03 với Khỉ đúng theo brief. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Có điểm nghỉ: im lặng 0,8 s sau truyền thuyết (S05-02 sau đó) và im lặng sau chốt (S07-02, khoảng 1 s); đoạn lời dài nhất 7,3 s (S03-02) được chia nhịp bằng hình. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc toàn bộ lời đọc 14 đoạn, chính tả và dấu tiếng Việt đúng; tên riêng có viết đúng (Strasbourg, Freiburg, Livonia, Windsor, Victoria, Luther). |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói: câu ngắn, chủ ngữ đầu câu, mỗi câu một ý (ví dụ 'Mùa đông, nhiều loài cây rụng hết lá. Riêng cây thông vẫn xanh quanh năm.'); đã tránh văn viết dài như 'thời trung đại, nơi cây thông được gắn táo'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Tên nước ngoài có cách đọc trong meta.pronunciation (Strasbourg, Freiburg, Livonia, Windsor, Victoria, Luther, Boniface); năm đọc thành chữ hoặc đủ (1539, 1554, 1848); không có ký hiệu. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Kịch bản không có thẻ cảm xúc, không cần; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ cụ thể để vẽ: ví dụ S04-01 'Nhà thờ Strasbourg, cây thông đứng trước cửa', S06-01 'Lâu đài Windsor, cây thông trong phòng khách; bản đồ Anh, Mỹ, Canada sáng dần', S05-01 'rừng đêm tuyết nhẹ, cây thông vài ngọn nến'. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi cảnh làm được bằng 2D vector phẳng: cây, nến, lâu đài, nhà thờ, bản đồ, cuộn sách; không cần quay thật và không vẽ người thật. |
