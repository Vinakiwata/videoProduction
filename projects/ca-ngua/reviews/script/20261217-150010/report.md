# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ca-ngua
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T15:00:10+07:00 · **Chốt:** 2026-12-17T15:00:11+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 29 đạt, 0 trượt, 0 lỗi kiểm tra, 3 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `aac46db76a830df8` |
| `00_brief/brief.yaml` | `296d2fc4da164088` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 26 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 19 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 62.3s so với mục tiêu 65s (lệch 4%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng câu với nguồn: bố đẻ bằng co thắt (SRC4); tới 1.000 con (SRC1); mẹ đặt trứng vào túi, bố thụ tinh trong túi (SRC3); mẹ dùng ống đẻ trứng bơm vào túi (SRC5, SRC4); thành túi tạo cấu trúc như nhau thai, nhiều mạch máu, cấp ô xi, lấy khí CO2 (SRC1); chất béo và can xi chuyển từ bố sang phôi (SRC3); túi giữ độ mặn phù hợp (SRC5); prolactin là hormone tiết sữa ở phụ nữ mang thai (SRC4); gene trong túi tương đồng gene mang thai của thú có vú, bò sát (SRC2); mẹ làm lứa mới khi bố mang bầu, bố mang bầu lại hôm sau (SRC5, SRC6); chỉ một phần rất nhỏ con non sống tới trưởng thành (SRC6). Không dùng 'giống hệt'; câu gene nói 'cũng là bộ gene' theo đúng ý tương đồng của SRC2. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 17/19 đoạn giọng có source_ids; chỉ giới thiệu tập sau và lời mời theo dõi không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói túi 'là' nhau thai người, mà 'giống nhau thai'; giải thích vì sao là bố bằng lý do các nguồn nêu, không khẳng định là lý do duy nhất. Câu 'đẻ nhiều vì ít sống sót' là liên hệ hậu quả, dựa SRC6. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học về sinh sản động vật ở mức phổ thông, không có hình ảnh nhạy cảm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên cá nhân hay tổ chức. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | Không quảng cáo hay tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật hay dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý hay tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Cảnh cá lớn đớp cá con ở mức minh hoạ, không bạo lực. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, hình tự vẽ; nguồn chỉ dùng số liệu và ý, không trích nguyên văn. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Cá ngựa bố đang đẻ con' đúng với nội dung, có nguồn. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: túi như nhau thai (ô xi, chất béo, can xi, độ mặn), prolactin, vì sao là bố, CTA theo dõi; thử độ dài ~65 s đúng assumptions. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 4 bước rút gọn cho bản ngắn: 0 s đảo ngược 'là bố, đang đẻ con' (chữ khung 0 đọc được khi tắt tiếng); 2,5 s bằng chứng co thắt và nghìn con; 5,6 s câu hỏi mâu thuẫn 'trứng do mẹ đẻ, sao bố mang bầu'; 8,7 s lời hứa 'không chỉ là cái túi'; trả lời từ 12,2 s, cơ chế ở 18 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch nhân quả: mẹ bơm trứng → túi khép → thành túi như nhau thai → ô xi, dinh dưỡng, độ mặn → hormone, gene giống thú mẹ → vì sao là bố → đẻ nhiều vì ít sống sót → chi tiết chia sẻ. Câu nối: 'Nhìn vào trong', 'Lạ hơn nữa', 'Vậy sao lại là bố'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ giải nghĩa ngay: nhau thai bằng mạch máu quanh trứng, prolactin là 'hormone giúp người mẹ tiết sữa'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Khép bằng chi tiết đáng chia sẻ có lý do ('kể cho họ nghe về cá ngựa'), ngắt 1 giây, giới thiệu tập sau sao biển, lời mời theo dõi. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ngắt 1 giây trước giới thiệu tập sau; câu móc giữa video ở 31,1 s; câu ngắn (S02-02, S05-03) xen câu dài. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 19 đoạn: đúng chính tả và dấu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu nói hằng ngày, 10–24 âm tiết, chủ ngữ và động từ đứng đầu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số 'một nghìn' viết bằng chữ; 'ô xi', 'can xi' viết theo cách đọc; prolactin khai phát âm 'prô lắc tin', chữ giữ đúng chính tả. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính, chuyển động, điều cần nhận ra; đổi cách dẫn hình so với các tập trước: mặt cắt túi phóng to thay cho kính lúp. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng SVG: cá ngựa bố/mẹ, cá con, túi, trứng, mạch máu, chấm ô xi, chuỗi gene, lịch, sao biển. |
