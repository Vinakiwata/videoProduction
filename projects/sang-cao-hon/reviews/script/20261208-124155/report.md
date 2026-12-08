# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** sang-cao-hon
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T12:41:55+07:00 · **Chốt:** 2026-12-08T12:41:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `ffcb3d5f41f0f97d` |
| `00_brief/brief.yaml` | `e572e2c612345a6a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 15 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 8 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 11 đoạn giọng, tốc độ 4.38–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 36.6s so với mục tiêu 40s (lệch 8%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: sáng cao hơn tối, trung bình 1,9 cm (SRC1); gần 2 cm (SRC2); đĩa đệm là thủ phạm (SRC2, SRC3); sức nặng ép nước ra (SRC4, SRC5); nằm thì đĩa hút nước lại (SRC5, SRC1); hơn nửa phần hụt trong giờ đầu (SRC1 54%, SRC6); nên đo cùng một giờ (SRC6). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn đều là bài bình duyệt hoặc hội nghị khoa học: Spine 1985, Scientific Reports 2020, RSNA 2003, nghiên cứu thực địa 2013 (PubMed), Comput Methods Biomech Biomed Engin 2010, Annals of Human Biology 2001. Mọi đoạn khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'có người thấp đi gần hai xăng ti mét' (không nói mọi người); 'hơn một nửa' cho 54%; 'cả xăng ti mét' cho mức trung bình; không hứa cách tăng chiều cao. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ; không sản phẩm tăng chiều cao. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; bạn nhỏ hoạt hình của kênh; cột sống vẽ sơ đồ đơn giản, không hình X-quang thật. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế: chỉ gợi ý đo chiều cao cùng giờ, không nói về đau lưng hay điều trị. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung (sáng cao hơn tối), video chứng minh bằng con số và cơ chế đĩa đệm. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: cơ chế đĩa đệm, hồi phục ban đêm, giờ đầu hụt nhiều nhất, đo cùng giờ, phép thử tự làm, hứa tập sau (thìa và đũa), Theo dõi. Giọng thật 36,1 s (4,57 âm tiết/giây, đã hiệu chỉnh) cho mục tiêu 40 s; timeline thêm nhịp thở về khoảng 40 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 8 âm tiết trùng tiêu đề, nói về chính cơ thể người xem; câu 2 leo thang bằng con số cụ thể ('gần hai xăng ti mét chỉ sau một ngày'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → thủ phạm (đĩa đệm, bị ép, cộng lại) → hồi phục và điều lạ (ngủ phồng lại, giờ đầu, đo cùng giờ) → kết. Chuyển ý bằng câu ngắn ('Thủ phạm là…', 'Lạ hơn', 'Vì vậy'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ duy nhất 'đĩa đệm' giải thích ngay trong câu ('miếng đệm mềm giữa các đốt sống'); không dùng 'thẩm thấu', 'tải nén'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: người xem tự kiểm được tối nay/sáng mai; biết đo chiều cao cho chuẩn; lời mời bình luận chỉ cần một con số (quan tâm người xem: phép thử thật, an toàn). |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 8–20 âm tiết, xen câu ngắn; không ảnh bìa im lặng; kết ba câu ngắn (thử và bình luận, hứa tập sau, theo dõi). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('đĩa đệm', 'đốt sống', 'xẹp', 'phồng'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; dài nhất S02-03 và S03-02 có phẩy ngắt hai cụm. Không ký hiệu trong lời đọc ('xăng ti mét' viết theo cách đọc). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết bằng chữ ('hai xăng ti mét', 'một nửa'); không từ nước ngoài nên meta.pronunciation trống. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-02 đỉnh đầu buổi tối dưới vạch buổi sáng; S02-02 mũi tên sức nặng, đĩa dẹt, giọt thoát ra; S03-01 bạn nhỏ ngủ, đĩa phồng lại; S03-02 đồng hồ tô vàng giờ đầu. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: phòng ngủ sáng/tối, thước đo trên tường, bạn nhỏ đứng và nằm ngủ, cột sống và đĩa đệm, giọt nước, đồng hồ, thìa và đũa; Khỉ và logo. |
