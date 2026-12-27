# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** huou-cao-co-7-dot-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-27T22:21:01+07:00 · **Chốt:** 2026-12-27T22:21:02+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `974fc5ee7461badc` |
| `00_brief/brief.yaml` | `fe80a9ae0eab5310` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 20 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 8 nguồn, 12 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 14 đoạn giọng, tốc độ 4.07–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 55.9s so với mục tiêu 60s (lệch 7%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 27/12/2026: S01-01/S02-02/S02-03 cổ hươu bảy đốt như cổ người, mỗi đốt có thể dài khoảng 25 cm (SRC1 Giraffe Conservation Foundation); cổ hươu tới 2,4 m nên 'gần hai mét' thận trọng; đốt cổ người cao khoảng nửa inch, tức hơn một phân (SRC2 trích Cleveland Zoological Society); S03-01 mọi loài thú trừ con lười và lợn biển có đúng bảy đốt cổ (SRC3 Galis 2006, SRC4 Galis 1999); S03-02 gen quyết định số đốt gắn với nhiều chức năng khác trong phôi (SRC4); S03-03 lệch số đốt cổ ở người bị chọn lọc rất mạnh, đi kèm dị tật và bệnh nặng (SRC3, SRC5); S04-01/S04-02 đốt ngực đầu tiên của hươu cử động như đốt cổ, tầm với rộng thêm khoảng 50 cm, giúp ăn lá ngọn và uống nước (SRC6 Đại học Tokyo, Gunji & Endo 2016); S04-03 cổ quá ngắn để chạm đất nếu không dạng rộng chân trước (SRC7); S05-01 đốt cổ thứ bảy có mỏm gai dài sờ được ở chân cổ (SRC8 Radiopaedia). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 8 nguồn có tiêu đề, URL, ngày tra: tổ chức bảo tồn hươu cao cổ, bài kiểm chứng trích vườn thú Cleveland, ba bài báo bình duyệt của nhóm Galis, chương sách Springer, thông cáo Đại học Tokyo kèm bài Royal Society Open Science, Radiopaedia. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'hơn một phân' cho khoảng 1,3 cm; 'tới hai mươi lăm phân' theo 'có thể dài khoảng 25 cm'; 'gần như loài thú nào' kèm ngoại lệ con lười, lợn biển; 'kéo theo nhiều bệnh nặng khác' cho mối liên hệ dị tật đã công bố, không nêu tỉ lệ tử vong; 'cử động như một đốt cổ thứ tám' đúng chữ của nguồn, không nói hươu có tám đốt cổ. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; giáo dục sinh học; phần dị tật nói khái quát, không hình gây sợ. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người trong lời đọc; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false; không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không tư vấn y tế; S05-01 chỉ hướng dẫn tự sờ mốc xương bình thường, S03-03 nói khái quát. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không hình y khoa gây sốc. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; động vật và bộ xương vẽ chung, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cổ hươu cao cổ dài hai mét mà chỉ có 7 đốt, bằng cổ bạn' đúng câu mở S01-01 và được giải thích ở S02 ('không thêm đốt nào, chỉ là mỗi đốt dài ra'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: so sánh cổ bạn ↔ cổ hươu (S02), vì sao luôn bảy (S03), đốt lưng làm đốt cổ thứ tám và dạng chân uống nước (S04), tự sờ đốt cổ thứ bảy + tập sau + CTA (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | S01-01 là điều lạ nối thẳng vào người xem ('bằng cổ bạn'), khoảng 3,5 s; S01-02 nêu hai câu hỏi của video trước giây 7. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch: bảy đốt như cổ bạn → dài nhờ đâu → đốt người hơn một phân, đốt hươu như thước kẻ → không thêm đốt → mọi loài thú bảy đốt → vì gen lo nhiều việc → lệch thì bệnh nặng nên số bảy bị khoá → điều lạ đốt cổ thứ tám → với xa hơn → vẫn phải dạng chân → tự sờ đốt thứ bảy của bạn. Không ý rẽ ngang. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không dùng 'đốt sống ngực', 'gen Hox', 'xương sườn cổ'; 'đốt lưng đầu tiên' và 'đốt cổ thứ tám' có hình bộ xương đi kèm. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S02-03 trả lời câu hỏi đầu bằng một câu; S03-03 trả lời câu hỏi thứ hai; S05-01 cho người xem một việc làm được ngay và khép lại phép so sánh ('đốt cổ thứ bảy của bạn'); tập sau mèo theo danh sách loạt; CTA theo tên kênh. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; các đoạn dài S02-02, S03-01, S04-02 (khoảng 5 s) có hình chuyển động riêng ở storyboard. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 15 đoạn lời: chính tả và dấu đúng; số viết chữ ('hai mét', 'bảy đốt', 'hai mươi lăm phân', 'năm mươi phân', 'thứ tám', 'thứ bảy'); không ký hiệu trong lời. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('Vậy cổ dài nhờ đâu?', 'Lạ hơn nữa:', 'Thử cúi đầu…'); mỗi câu một ý. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có từ nước ngoài, viết tắt hay tên riêng khó đọc trong lời: 'hươu cao cổ', 'cá voi', 'con lười', 'lợn biển' là từ tiếng Việt; số viết thành chữ nên VieNeu đọc đúng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: hươu trên đồng cỏ có bảy đốt sáng, người đứng ngang chân hươu, cổ người nhìn nghiêng với bảy đốt nhỏ, đốt cổ hươu cạnh thước kẻ, hai hàng đốt so sánh, hàng thú với số 7, chuỗi gen nối tới phôi, ổ khoá số 7, bộ xương cổ có đốt lưng sáng, hươu vươn lá rồi cúi uống nước, hươu dạng chân, người cúi đầu chỉ vào gáy, con mèo. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, không logo. |
