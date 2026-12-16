# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ca-heo-ngu
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-16T07:35:18+07:00 · **Chốt:** 2026-12-16T07:35:19+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `2c9d14b7d10403d9` |
| `00_brief/brief.yaml` | `44d1b0a9b7d279a0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 20 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 10 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 14 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 50.5s so với mục tiêu 55s (lệch 8%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: cá heo chủ động điều khiển từng hơi thở kể cả khi ngủ, nếu không sẽ hít nước chết đuối; cá heo mũi chai cần khoảng tám giờ ngủ mỗi ngày (SRC1); định vị tiếng vang chính xác liên tục ít nhất 15 ngày, không mệt (SRC2); sóng ngủ chỉ ở một nửa não, nửa kia như thức, mỗi nửa khoảng 4 giờ/ngày; ngủ một mắt nhắm một mắt mở (SRC3); mắt mở nối với nửa não thức, canh kẻ săn mồi và bơi cùng bầy (SRC4); cá heo con ngủ khi mẹ bơi, được dòng nước kéo theo (SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC5; ví dụ lái xe, câu kết, câu nối, CTA, đoạn lặng không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Canh gác' là cách nói cho định vị tiếng vang liên tục trong thí nghiệm SRC2; 'hai người thay nhau cầm lái' là hình ảnh so sánh; 'cá heo sống cả đời dưới nước' là sự thật phổ thông (SRC5 nêu cá voi, cá heo sống cả đời ở biển). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học động vật, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc tên người thật. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Bóng cá mập xa, không gây sợ; không cảnh con vật bị hại. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (cá heo chủ dự án duyệt 16/12/2026). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cá heo ngủ mà vẫn bơi' đúng SRC3, SRC5. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 3 ý mục tiêu; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 khẳng định lạ nhắc 'bạn' ('Cá heo phải tự nhớ để thở. Nếu ngủ say như bạn, nó sẽ chết đuối!'), không mở bằng 'Vì sao', không bảo người xem làm gì; câu 2 điều lạ thứ hai (15 ngày liền) kèm câu hỏi chính 'Vậy nó ngủ lúc nào?' trước giây 8; không có đoạn lý lịch con vật. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: hai sự thật lạ → câu hỏi → loại hai giả thuyết sai (không ngủ; lên bờ) → manh mối một mắt mở → cơ chế nửa não ngủ, mắt nối nửa thức, đổi ca (bắt đầu ~38%, phần chính sau 50%) → lời giải ví dụ lái xe đổi ca, nửa thức lo thở, cá heo con → câu kết vòng về câu móc (không ngủ say như bạn). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Lời giải bằng ví dụ đời thường (hai người thay nhau cầm lái), không thuật ngữ. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-04 khép câu móc; đoạn lặng 1 s; câu nối dẫn sang tập #12 hồng hạc (cau_noi); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn mỗi ý một câu ('Sai.', 'Cũng sai.', 'Nửa kia vẫn thức.') để máy đọc ngắt ở từng dấu chấm. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói kể chuyện: 'Không ngủ chút nào ư? Sai.'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (mười lăm, tám, bốn). |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (cá heo và bong bóng, sóng âm và lịch, đồng hồ, bãi cát gạch chéo, một mắt mở, não chia đôi, đổi ca, xe khách, lỗ thở phun nước, mẹ và con, trăng, hồng hạc). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: cá heo đã có; não, xe khách, hồng hạc đơn giản. |
