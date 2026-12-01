# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** nguon-goc-black-friday
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-11-29T18:08:41+07:00 · **Chốt:** 2026-11-29T18:08:42+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `0fcf554b4f916a19` |
| `00_brief/brief.yaml` | `aaeb20855a6c245c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 31 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 10 nguồn, 20 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 22 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 97.4s so với mục tiêu 100s (lệch 3%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 4 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với nguồn trong research.md: tên gọi bắt nguồn từ cảnh sát Philadelphia (Britannica, HISTORY, Inquirer, Snopes); chuyện sổ sách đỏ/đen là cách giải thích sau này, ghi lại sớm nhất khoảng 1981 (Snopes); thứ Sáu 24/9/1869 sập giá vàng, chính phủ bán 4 triệu đô la vàng, giá 163,5 xuống 133 (Britannica); Lễ Tạ ơn thứ Năm thứ tư tháng 11 (Britannica); 'Big Friday' thất bại (Britannica); lan toàn quốc cuối thập niên 1980 (Britannica); lời đồn nô lệ sai, tên xuất hiện gần một thế kỷ sau khi bỏ chế độ nô lệ (Snopes, HISTORY). Đã sửa trước khi chấm: 'Black Friday đầu tiên' → 'đầu tiên của nước Mỹ' (Anh có một Black Friday năm 1866; Fed New York gọi vụ 1869 là 'America's First Black Friday'); 'chỉ xuất hiện năm 1981' → 'được ghi lại sớm nhất vào khoảng 1981'; trận Lục quân – Hải quân 'nhiều năm' (Britannica: 'in some years'). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 10 nguồn trong sources (Britannica ×4, HISTORY, Snopes, Library of Congress, Philadelphia Inquirer, NPR, Fed New York), 20/22 đoạn giọng có source_ids; 2 đoạn không có là câu hỏi móc S01-02 và CTA S07-02 (không chứa khẳng định). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: thời điểm ở Philadelphia nói 'khoảng giữa thế kỷ hai mươi' và nhãn 'thập niên 1950–1960' (các nguồn lệch nhau giữa 1950 và đầu 1960); 1981 là mốc 'ghi lại sớm nhất', không phải ngày sinh; vụ 1869 nói 'của nước Mỹ'. Không nói Black Friday là ngày bán nhiều nhất năm (Britannica cho biết điều đó từng không đúng). Lược tên hai nhà đầu cơ không làm sai ý. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. Chủ đề lịch sử – ngôn ngữ của một tên gọi. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về cá nhân, tổ chức hay sự kiện có thật: các sự kiện (1869, cảnh sát Philadelphia, 'Big Friday') đều có nguồn. Hai nhà đầu cơ chỉ nêu vai trò đúng như nguồn. Lời đồn nô lệ được nêu để bác bỏ, có nguồn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không có quảng cáo hay tài trợ (brief.is_advertising false). Không nêu tên cửa hàng, thương hiệu, sàn hay chương trình giảm giá; video không kêu gọi mua sắm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không nêu tên hay hình ảnh cá nhân thường dân. Người thật duy nhất (hai nhà đầu cơ thế kỷ 19) không nêu tên, không vẽ chân dung. Dáng người trong cảnh đông đúc vẽ giản lược. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Có nhắc thị trường vàng năm 1869 như một sự kiện lịch sử, không phải lời khuyên đầu tư hay tài chính; không cần giới hạn trách nhiệm. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét. Đề cập chế độ nô lệ chỉ để bác bỏ một lời đồn, lời lẽ trung tính, không hình ảnh nhạy cảm. Hợp nguyên tắc cộng đồng và phù hợp khán giả học sinh. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Không dùng tác phẩm của người khác: lời tự viết, diễn đạt lại thông tin từ nguồn; hình sẽ tự vẽ (cửa hàng không tên, lịch, sổ sách, biểu đồ giá vàng, bản đồ giản lược); không dùng ảnh lưu trữ. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao Black Friday lại là “Thứ Sáu Đen”?' là câu hỏi mà video trả lời trọn (4 mốc + 2 lời đồn). Hấp dẫn nhờ nghịch lý 'ngày vui mang tên xui', không hứa điều video không có. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các mốc trong mục tiêu (1869, cảnh sát Philadelphia, 'Big Friday', sổ sách khoảng 1981, hai lời đồn sai); khán giả học sinh và người lớn — giải thích 'Lễ Tạ ơn', 'lỗ/lãi mực đỏ/đen', 'đầu cơ' bằng lời thường; giọng thân thiện, nghiêm túc vừa phải, gọi 'bạn' ở CTA; CTA 'Đăng ký kênh để Khỉ khám phá cùng bạn thêm nhiều chuyện thú vị quanh ta' đúng brief. Ước tính 97,4 s lời, trong ±15% của 100 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'Vì sao gọi là Thứ Sáu ĐEN?' + whoosh; câu đầu gợi điều ai cũng thấy (giảm giá cuối tháng 11) và dịch ngay 'Thứ Sáu Đen'; tới 10 s là nghịch lý 'màu đen gắn với xui xẻo — sao ngày mua sắm vui lại mang tên đáng sợ?'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 7 cảnh, mỗi cảnh một ý: câu hỏi → lời giải thích quen thuộc và vì sao đáng ngờ → nghĩa gốc 'tai hoạ' (1869) → nguồn gốc thật ở Philadelphia → đổi tên thất bại nên có chuyện sổ sách, lan ra thế giới → lời đồn thứ hai → tóm lại. Cầu nối: 'Nghe rất hợp lý. Nhưng…', 'Thật ra…', 'Còn Black Friday mua sắm thì…', 'Thế là câu chuyện sổ sách… được kể ra' (khép vòng với cảnh 2), 'Gần đây còn có lời đồn…'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Học sinh trung học và người lớn: không thuật ngữ khó. 'Lễ Tạ ơn' giải thích bằng ngày (thứ Năm thứ tư tháng 11); 'lỗ, lãi' gắn với mực đỏ/đen; 'đầu cơ' giải thích bằng việc làm (gom vàng đẩy giá); tên tiếng Anh 'Big Friday' dịch ngay 'Thứ Sáu Lớn'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Câu tóm S07-01 trả lời đúng câu hỏi móc: chữ đen của ngày mua sắm đến từ kẹt xe, chen lấn và cảnh sát mệt nhoài, không từ tiền lãi. CTA nối tiếp tự nhiên. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; đoạn lặng S04-06 0,6 s ngay sau điểm lộ đáp án 'một ngày tồi tệ' để người xem ngấm. Câu hỏi 'Sao… như vậy?' và 'Nghe rất hợp lý.' tự tạo nhịp ngừng; timeline sẽ thêm nhịp thở sau ý lớn. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('tai hoạ', 'chật ních', 'mệt nhoài', 'xui xẻo'); ngữ pháp câu ngắn, chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý (dài nhất 'Nghe rất hợp lý. Nhưng chuyện này được ghi lại sớm nhất…' tách 2 câu, câu sau 27 âm tiết với nhịp ngắt ở dấu phẩy). Từ nói hằng ngày ('bán đắt', 'kẹt cứng', 'chẳng ai gọi theo'). Không dùng ký hiệu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('một nghìn chín trăm tám mươi mốt', 'hai mươi bốn tháng chín năm một nghìn tám trăm sáu mươi chín', 'bốn triệu đô la', 'gần một trăm năm'). Từ nước ngoài khai trong meta.pronunciation, viết rời âm tiết đúng vần Việt: Black → 'bờ lách', Friday → 'phờ rai đây', Big → 'bích', Philadelphia → 'phi la đen phi a'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc: chủ đề kể chuyện, văn phong nghiêm túc vừa phải theo lựa chọn của chủ dự án. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S02-03 thanh tiến độ cả năm màu đỏ dài dần, tới cuối tháng 11 đổi đen; S03-04 túi vàng đổ ra, đường giá từ 163 rơi xuống 133; S04-02 lịch tháng 11 khoanh thứ Năm thứ tư, ô thứ Sáu tô đen, dòng xe từ ngoại ô vào phố; S06-02 dòng thời gian 1865 và thập niên 1960 với khoảng gần 100 năm tô sáng. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: phố cửa hàng không tên, lịch, sổ sách, thanh tiến độ, thỏi vàng, biểu đồ giá, bản đồ Mỹ giản lược, ngã tư kẹt xe, mũ cảnh sát và còi, biển 'Big Friday', quả địa cầu, dòng thời gian. Người vẽ giản lược, không cần quay thật, không ảnh lưu trữ. |
