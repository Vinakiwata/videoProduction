# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** meo-keu-meo-voi-nguoi-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-29T15:56:45+07:00 · **Chốt:** 2026-12-29T15:56:46+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `a2dc6bb9964b6b0c` |
| `00_brief/brief.yaml` | `634b17f578e5ede7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 25 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 15 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 19 đoạn giọng, tốc độ 4.38–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 67.2s so với mục tiêu 60s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 29/12/2026: S01-01 mèo lớn hiếm khi kêu meo với nhau (SRC1 Live Science, SRC2 The Conversation 2024); S01-02 mèo hoang gần như không kêu meo (SRC3 Stanford Dish on Science; SRC1 dẫn nghiên cứu Behavioural Processes: mèo hoang hay gầm gừ, phì); S02-01 mèo con dưới 4 tuần kêu cao gọi mẹ (SRC3); S02-02 mèo con kêu khi đau, lạnh, bị mẹ nằm đè (SRC1); S02-03 mèo với nhau dùng mắt, mùi, chạm (SRC3); S03-02 nói 'các nhà khoa học cho rằng' cho ý mèo xem người như mèo mẹ (SRC2); S03-03 kêu meo với người một phần là học được (SRC1); S04-01 đến S04-03 tiếng gừ đòi ăn có thành phần cao như tiếng khóc, 50 người nghe thấy gấp hơn kể cả người không nuôi mèo, lọc bỏ thành phần ấy thì bớt gấp (SRC4 McComb 2009 và tin của ĐH Sussex, Scientific American); S05-01 người nghe chỉ đoán đúng hơn may rủi một chút, người sống với mèo đoán giỏi hơn (SRC5); S05-02, S05-03 chớp chậm (SRC6); S05-05 voi đứng im, nhón chân nghe rung động mặt đất (SRC7). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 7 nguồn có tiêu đề, URL, ngày tra 29/12/2026: ba bài khoa học bình duyệt (Current Biology 2009, J Comp Psychol 2003, Scientific Reports 2020), bài của nhà khoa học trên The Conversation, Stanford Dish on Science, tin Stanford Medicine, Live Science. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'gần như không bao giờ', 'gần như im lặng' theo nguồn 'rarely', 'almost never'; S03-02 dùng 'các nhà khoa học cho rằng' vì là giả thuyết; S04-01 'nhiều con mèo', không nói mọi con; S04-02 'người ta cho năm mươi người nghe' đúng thí nghiệm 50 người; S05-01 không nói chủ hiểu hết mèo, chỉ 'đoán giỏi hơn'. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; giáo dục hành vi động vật. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người trong lời đọc; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false; không nêu hãng thức ăn mèo. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên sức khoẻ, tài chính hay pháp lý; chớp mắt chậm với mèo không phải lời khuyên sức khoẻ. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không ngược đãi động vật (mèo mẹ lỡ nằm đè con chỉ là chuyện tự nhiên, vẽ nhẹ nhàng). |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; mèo, người, voi vẽ chung, không nhân vật có bản quyền. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mèo lớn gần như không kêu meo với nhau, chỉ kêu với bạn' khớp S01-01 và S01-03, được giải thích ở S02–S03; không hứa điều video không có. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: nghịch lý (S01), tiếng meo là tiếng mèo con gọi mẹ (S02), mèo nhà giữ lại để gọi người, học rằng kêu thì được đáp (S03), tiếng khóc trong tiếng gừ (S04), chớp mắt chậm (S05-02, S05-03), tập sau + CTA; giọng thân thiện. |
| SCR-Q02 | Chất lượng | Mở bằng một vấn đề gây tò mò, giữ kín đáp án tới sau giây 15 | Nghiêm trọng | Claude | ✅ Đạt | Câu vấn đề S01-01 'Hai con mèo lớn gặp nhau gần như không bao giờ kêu meo với nhau', thêm S01-02 mèo hoang gần như im lặng, đối lập S01-03 'con mèo nhà bạn kêu meo với bạn cả ngày' (dính tới chính người xem), chốt S01-04 'Mèo không dùng tiếng meo với nhau, vậy nó học kêu meo từ đâu?' ở khoảng 8 s. Ba câu đầu không nói cơ chế. Vòng hỏi nối tiếp: S02 manh mối mèo con gọi mẹ ở 11,1 s (mở: vậy sao lớn rồi vẫn kêu với bạn?), S02-03 mèo lớn thôi kêu với nhau; đáp án S03-01, S03-02 'giữ lại tiếng kêu của mèo con, vì với nó bạn giống như mèo mẹ' bắt đầu khoảng 22,2–23,8 s, sau giây 15; S04-01 'Lạ hơn nữa' ở 37,5 s; S03-04 'Tóm lại' trả trọn vấn đề. Không có câu 'Câu trả lời nằm ở…'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch: mèo lớn không meo với nhau → mèo hoang im lặng → mèo nhà meo với bạn cả ngày → học từ đâu? → mèo con kêu suốt → gọi mẹ, mẹ quay lại → lớn lên thôi kêu, dùng mùi, dáng, chạm → trừ khi sống với người → bạn là mèo mẹ → kêu là được đáp → tóm lại → lạ hơn: tiếng khóc trong tiếng gừ → thí nghiệm 50 người → lọc bỏ thì bớt gấp → mỗi nhà một kiểu meo → chớp mắt chậm. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó; 'tiếng gừ gừ' là từ thường dùng; thí nghiệm kể bằng việc làm cụ thể (cho người nghe, lọc tiếng khóc ra). |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S03-04 'Tóm lại: tiếng meo là tiếng gọi mẹ của mèo con, mà mèo lớn chỉ giữ lại để gọi bạn' trả lời câu hỏi đầu; S05-02 cho một việc làm được; tập sau voi là một vấn đề chưa lộ đáp án; CTA theo tên kênh. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài S02-03 (4,9 s), S03-02 (5,1 s), S04-02 (5,1 s) có hình chuyển động riêng (đường mùi, bóng mèo mẹ, đồng hồ đo vọt lên). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 19 đoạn lời: chính tả, dấu đúng; số viết chữ ('năm mươi người', 'vài tuần'); không ký hiệu trong lời. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('Trừ khi con mèo sống với người.', 'Muốn đáp lời mèo?', 'Lạ hơn nữa:', 'Tóm lại:'); S03-02 dài nhất 23 âm tiết. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có từ nước ngoài, viết tắt hay tên riêng khó đọc ('Khỉ Khám Phá' đọc tốt ở các tập trước); 'meo', 'gừ gừ' là từ tượng thanh tiếng Việt; số viết chữ. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: hai mèo lớn ngồi đối mặt đuôi vẫy, mèo hoang trên mái đêm, mèo nhà quấn chân người với bong bóng meo, ổ mèo con, mèo mẹ quay lại, hai mèo chạm mũi với đường mùi, cửa nhà, bóng mèo mẹ chồng bóng người, tủ và bát ăn, sóng âm gừ có vệt cao, hàng người đeo tai nghe với đồng hồ đo, kéo cắt sóng, hai ngôi nhà với bong bóng khác màu, mắt người nheo, mèo dụi tay, đàn voi nhón chân. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, không logo, không người thật. |
