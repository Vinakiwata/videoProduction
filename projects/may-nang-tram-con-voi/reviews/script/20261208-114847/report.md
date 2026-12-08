# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** may-nang-tram-con-voi
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T11:48:47+07:00 · **Chốt:** 2026-12-08T11:48:48+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `c27e7fc9b3087ad5` |
| `00_brief/brief.yaml` | `ca7311ab2cc657c0` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 15 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 8 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 11 đoạn giọng, tốc độ 4.50–4.71 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 35.8s so với mục tiêu 40s (lệch 11%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: 1 km chứa khoảng 500 tấn nước (SRC1, SRC2); 100 con voi, voi khoảng 5 tấn (SRC3); giọt nhỏ hơn sợi tóc (SRC5, SRC7); rơi khoảng 1 cm/giây (SRC4, SRC7); khí ấm đi lên giữ giọt (SRC4, SRC6); khoảng một triệu giọt thành một hạt mưa (SRC6). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 7 nguồn uy tín: USGS, Thư viện Quốc hội Mỹ, Smithsonian NASM, Britannica, giáo trình khí quyển ĐH Hawaii, ĐH Wisconsin (Khoa Khí quyển), Live Science (phỏng vấn nhà khoa học). Mọi đoạn khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'khoảng năm trăm tấn', 'chừng năm tấn', 'khoảng một xăng ti mét', 'khoảng một triệu giọt'; 100 con voi là phép so sánh quy mô như nguồn dùng. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; bạn nhỏ hoạt hình của kênh, voi hoạt hình. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên nguy hiểm; chỉ quan sát bầu trời. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung (500 tấn ≈ 100 voi), video chứng minh bằng phép tính ở cảnh 2. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: phép tính 500 tấn = 100 voi, 4 lý do không rơi, lời mời bình luận, hứa tập sau (sáng cao hơn 2 cm), Theo dõi. Giọng thật 34,8 s (4,71 âm tiết/giây, đã hiệu chỉnh) cho mục tiêu 40 s; timeline thêm nhịp thở về khoảng 40 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 9 âm tiết trùng tiêu đề, con số khổng lồ gắn hình nhẹ tênh; câu 2 leo thang đưa nghịch lý tới người xem ('ngay trên đầu bạn, không hề rơi'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → phép tính → vì sao không rơi (giọt nhỏ, rơi chậm, khí đẩy lên, thành mưa mới rơi) → kết. Chuyển ý bằng câu ngắn ('Bí mật nằm ở…', 'Trong khi…', 'Chỉ khi…'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ: 'giọt mây', 'luồng khí ấm', 'không khí cản lại' thay cho mây tích, dòng thăng, vận tốc giới hạn; so sánh sợi tóc, con voi. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: một phép tính tự làm được, giải thích được điều ngày nào cũng thấy, nối sang vì sao trời mưa; lời mời bình luận chỉ cần đoán một con số. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 10–23 âm tiết, xen câu ngắn; không ảnh bìa im lặng; kết ba câu ngắn (hỏi, hứa tập sau, theo dõi). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('lơ lửng', 'trút', 'nhập lại'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; dài nhất S03-03 có phẩy ngắt hai cụm. Không ký hiệu trong lời đọc (ki lô mét, xăng ti mét viết theo cách đọc). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết bằng chữ ('một trăm', 'năm trăm tấn', 'một triệu'); đơn vị viết theo cách đọc nên meta.pronunciation trống. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện, chậm ở phần phép tính. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-02 bóng đàn voi mờ trong mây trên đầu bạn nhỏ; S02-02 phép chia 500:5 và 100 voi; S03-02 giọt rơi chậm cạnh thước 1 cm; S03-03 mũi tên khí ấm đẩy giọt; S03-04 giọt nhỏ chụm thành hạt mưa. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: sân nhà, bạn nhỏ, mây, khối lập phương, voi, kính lúp, sợi tóc, giọt nước, thước, mũi tên khí, hạt mưa, thước đo chiều cao; Khỉ và logo. |
