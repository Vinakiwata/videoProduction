# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** anh-dem-gop
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-23T12:52:55+07:00 · **Chốt:** 2026-12-23T12:53:17+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `f6cf955cfd0bf958` |
| `00_brief/brief.yaml` | `466ea4ce092e0951` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 52.5s so với mục tiêu 60s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu bài gốc đã tra 23/12/2026: S01-01, S01-02 chụp một loạt khung rồi gộp, ví dụ cầm tay 333 ms × 15 khung (SRC1 Google Research Night Sight 2018); S01-03, S02-02 run tay gây nhoè khi phơi sáng lâu, máy chụp nhiều ảnh tối nhưng nét thay vì một ảnh sáng mà nhoè (SRC2); S02-03 khung ngắn tối và nhiễu (SRC3, SRC4); S03-02 xếp khớp bằng phần mềm, bỏ mảnh không khớp được (SRC1); S03-03 từng khung nhiễu, ảnh gộp trung bình sạch hơn (SRC3); S04-01, S04-02 đo run tay và chuyển động trước khi bấm, máy càng vững càng hứng sáng lâu (SRC2, SRC1 'motion metering'); S04-03 chế độ chụp sao tối đa 15 khung, mỗi khung tới 16 giây, tổng tới 4 phút (SRC3). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định kỹ thuật có source_ids; 4 nguồn có tiêu đề, URL, ngày tra 23/12/2026; hai bài nghiên cứu gốc của nhóm phát triển, một bài báo khoa học (ACM TOG 2019, arXiv 1910.11336). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: S01-02 nói 'có khi tới mười lăm tấm' vì nguồn là ví dụ tối đa; S04-03 nói 'tới bốn phút' là mức tối đa của chế độ chụp sao; 'cộng ánh sáng' là cách nói của gộp trung bình nhiều khung; không khẳng định mọi điện thoại làm giống hệt. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; chủ đề công nghệ đời thường. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; không nêu tên hãng điện thoại hay tên chế độ chụp trong lời và hình; is_advertising false. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân, không người thật. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không hướng dẫn việc nguy hiểm. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; không dùng giao diện hay logo điện thoại thật. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ảnh đêm bạn vừa chụp không phải là một tấm ảnh' được trả lời ngay ở S01-02 (nhiều tấm gộp lại) và giải thích ở S02–S04, chốt ở S05-01. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: vì sao không chụp một tấm dài (S02), chụp nhiều tấm, xếp khớp, gộp, nhiễu mờ đi (S03), máy đo run tay và chụp sao bốn phút (S04), CTA và tập sau (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân: S01-01 nói với 'bạn' một điều nghe như sai; S01-02 cụ thể hoá bằng con số (tới mười lăm tấm) ở giây 2,5; S01-03 đặt câu hỏi nghịch lý và hứa chỗ có đáp án ('bàn tay đang run của bạn') trước giây 12. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → phơi lâu thì nhoè, chụp nhanh thì tối nhiễu → chụp nhiều tấm, xếp khớp, cộng sáng, nhiễu mờ đi → 'Lạ hơn nữa' máy đo run tay, chụp sao bốn phút (móc lại giữa video) → chốt → tập sau. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ có hình: 'cảm biến' gắn với ô hứng sáng đầy dần; 'hạt nhiễu' là chấm lấm tấm thấy được trên ảnh; không dùng 'phơi sáng', 'motion metering' hay 'ISO'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 trả lời câu móc ('không phải một khoảnh khắc, mà là vài giây được gộp lại'); tập sau Wi-Fi theo danh sách loạt; CTA như các tập khác. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài nhất S04-03 khoảng 5,5 s, S01-02 và S03-03 khoảng 4,9 s, sẽ chia khung theo ý. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 15 đoạn lời: chính tả và dấu đúng; số viết bằng chữ ('mười lăm', 'mười sáu giây', 'bốn phút'). |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('Sao không chụp một tấm cho sáng?', 'Lạ hơn nữa:'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | meta.pronunciation: Wi-Fi 'oai phai'; không ký hiệu trong lời đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: chồng ảnh tối gộp thành ảnh sáng, bàn tay run, mặt cắt camera và ô cảm biến, ảnh nhoè và ảnh nhiễu, các tấm trượt về chồng khít, điện thoại trên tảng đá dưới trời sao. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng; điện thoại vẽ chung chung, không logo. |
