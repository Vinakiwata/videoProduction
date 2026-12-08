# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ret-ha-noi-buot-hon-chau-au
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T17:28:38+07:00 · **Chốt:** 2026-12-08T17:29:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 29 đạt, 0 trượt, 0 lỗi kiểm tra, 3 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `b66d601e90a8e4e1` |
| `00_brief/brief.yaml` | `da9425add207d555` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 57 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 42 đoạn giọng, tốc độ 4.67–4.82 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 266.4s so với mục tiêu 290s (lệch 8%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: S02-01 độ ẩm >85% (SRC7 Báo Lào Cai); S02-05 khí lạnh chứa ít hơi nước (SRC4 UAF: ở -40°C 1 m³ chỉ chứa 0,1 g); S02-06/07 hơi nước ít nên dẫn nhiệt gần như không đổi (SRC3 Globe and Mail: chênh dẫn nhiệt 'trivial'; ở 12°C hơi nước bão hoà ~10 g/m³ ≈ 1% khối lượng khí, khớp 'chưa tới vài phần trăm'); S02-08 'dưới 0 độ mọi cái lạnh là lạnh khô' (SRC3); S03-03/04 nước đọng trên sợi vải giảm cách nhiệt, nêu rõ chưa đo hết (SRC2); S04-01 áp cao Xi-bia (SRC6); S04-03 gió → nhiệt độ cảm nhận (SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 7 nguồn SRC1–SRC7 trong sources, gắn source_ids ở 16 đoạn chứa khẳng định (S01-03, S01-04, S02-01, S02-03, S02-05..08, S03-01, S03-03, S03-04, S04-01..03, S06-01, S06-04, S07-01). Phần nhà sưởi châu Âu (S05) nói ở mức khái quát 'phần lớn', 'rất nhiều nhà', không có số liệu. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | S01-04 nói độ ẩm 'chỉ đúng một phần rất nhỏ' chứ không bảo sai hoàn toàn; S02-09 'hơi nước vẫn có tội… theo cách khác' giữ đúng vai trò ẩm qua áo; S03-04 ghi rõ 'giả thuyết… dù khoa học chưa đo được hết từng yếu tố' — khớp SRC2 'less well understood'. Nhiệt kế 20°C/14°C (S05) là nhãn hình minh hoạ, không đọc như số đo. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thời tiết, mẹo giữ ấm; không có nội dung chống Nhà nước, kích động, bạo lực, đồi truỵ theo Điều 8 Luật An ninh mạng 2018. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu cá nhân/tổ chức cụ thể; 'nhiều người Việt đi du học kể' (S01-02) là trải nghiệm phổ biến, không gán cho ai; 'Các nhà khí tượng có câu nói vui' khớp SRC3. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | brief is_advertising: false; kịch bản không nhắc sản phẩm, nhãn hiệu, nhà tài trợ nào (áo gió, khẩu trang chỉ là loại đồ dùng chung). |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật được nêu tên hay hình ảnh; nhân vật là Khỉ và người minh hoạ vẽ 2D. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Mẹo giữ ấm (S07-03..05: mặc 3 lớp, thay tất ẩm, che gió) là lời khuyên sinh hoạt phổ thông, không phải chẩn đoán/điều trị y tế, pháp lý hay tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm, thông tin y tế sai, thù ghét; thí nghiệm S03-06 (găng ẩm trước quạt vài chục giây) an toàn, không thuộc nhóm thử thách nguy hiểm. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời do chủ dự án duyệt và viết mới; nguồn chỉ được diễn đạt lại; không dùng nhạc, hình, đoạn phim của người khác (hình tự vẽ SVG theo brand.style). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Rét Hà Nội 12°C buốt hơn châu Âu 5°C' được trả lời trực tiếp ở S05-06 ('12 độ suốt 24 giờ so với 5 độ trong 30 phút') và S07-01; con số 12/5 độ được trình bày như trải nghiệm ví dụ, không khẳng định là số đo một ngày cụ thể. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Goal 4 thủ phạm có đủ: S03 áo ẩm, S04 gió, S05 nhà không sưởi, S06 cơ thể + cách mặc; mặc 3 lớp S07-03; CTA bình luận + đăng ký S08-03 đúng câu cta của kênh. Giọng 'bạn', thân thiện, Khỉ dẫn. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | S01-01 mở ngay bằng hình ảnh cụ thể và con số: 'Hà Nội. Mười hai độ. Khỉ… vẫn run như cầy sấy.' (4,4 s), S01-02 leo thang bằng nghịch lý 5 độ mà dễ chịu; không chào hỏi. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 8 cảnh, mỗi cảnh một purpose; cầu nối: S02-09 'Hãy nhìn vào chiếc áo bạn đang mặc' → S03; S04-03 'Nhưng điều quan trọng hơn là gió'; S05-01 'Đây mới là điểm khác biệt lớn nhất'; S06-01 'Thủ phạm cuối cùng'; khung thám tử xuyên suốt. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ được giải thích ngay: 'cách nhiệt' qua túi khí và chim sẻ xù lông (S03-01/02), 'nhiệt độ cảm nhận' bằng lớp khí ấm bị gió thổi (S04-03), 'bão hoà' kèm hình hộp hơi nước; từ vựng phổ thông cho học sinh trung học. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S07-01/02 tóm 4 thủ phạm; S07-03..05 chuyển thành mẹo; S08-01/02 móc tập sau về nồm; S08-03 câu hỏi bình luận + CTA một lần. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | 7 đoạn silent 0,8–1,2 s ở cuối mỗi chương (S01-05, S02-10, S03-07, S04-06, S05-07, S06-05, S07-06); sau thí nghiệm S03-06 có 1 s lặng để hình vạch lạnh diễn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc toàn bộ 01_script/script.md: dấu đúng ('hóa ra', 'bão hòa', 'Xi bia', 'cầy sấy'), câu đủ chủ vị; không lỗi chính tả phát hiện. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, khẩu ngữ: 'Vô lý!', 'Nhưng khoan', 'Thử ngay nhé', 'Đi điều tra cùng Khỉ nhé!'; câu dài nhất được tách theo hơi (import ≤ 200 ký tự, max 199). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số trong lời đọc viết chữ: 'Mười hai độ', 'tám mươi lăm phần trăm', 'chín mươi phần trăm', 'bốn mươi cây số một giờ', 'hai mươi tư giờ', 'ba mươi phút'; không ký hiệu %, °C, km/h trong text (chỉ ở on_screen_text); tên 'Xi bia' viết rời âm. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc nào ([cười], [thở dài]) trong 42 đoạn giọng. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi đoạn có đối tượng + chuyển động + điều cần nhận ra, vd. S02-06 'Hộp 1 m³ ghi 90% vẫn gần như trống, chỉ vài viên bi hơi nước'; S03-03 'Mưa phùn bám vào sợi vải, túi khí bị nước chiếm chỗ, sợi vải xẹp xuống'; S05-06 chữ so sánh 12°C×24 giờ vs 5°C×30 phút. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả là hình phẳng vẽ được: bản đồ, hộp hơi nước, sợi len phóng to, nhà chia đôi, Khỉ PNG linh vật; thí nghiệm găng tay (S03-06) dựng bằng hoạt hình, không cần quay thật. |
