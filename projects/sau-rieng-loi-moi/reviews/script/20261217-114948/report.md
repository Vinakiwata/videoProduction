# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** sau-rieng-loi-moi
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T11:49:48+07:00 · **Chốt:** 2026-12-17T11:49:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 29 đạt, 0 trượt, 0 lỗi kiểm tra, 3 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `6b88037cc213bdd0` |
| `00_brief/brief.yaml` | `fb70e385b1c0309c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 34 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 23 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 25 đoạn giọng, tốc độ 4.38–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 78.1s so với mục tiêu 85s (lệch 8%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 3 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng câu với nguồn: cấm sầu riêng trên phương tiện công cộng Singapore, người mới tưởng rò ga/cống (SRC3); có thành phần mùi trứng thối (SRC5); giải mã gen 2017 (SRC1); nhiều bản sao gen tạo khí lưu huỳnh hơn họ hàng ca cao (SRC2); hợp chất lưu huỳnh tăng cùng gen chín (SRC2); mùi bay rất xa theo gió, hút dơi, khỉ, voi tới ăn và phát tán hạt (SRC5; SRC2 nêu voi và dơi); loài rừng nứt trên cây, cơm đỏ không ngọt không mùi, còn sầu riêng ta ăn nứt sau khi rơi (SRC4); gen mùi bật mạnh ở Musang King hơn Monthong ngọt hơn (SRC2). Câu 'đười ươi' dựa SRC5 (khỉ) và nguồn phổ biến; nói 'voi, đười ươi, dơi' không nêu số liệu. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 24/25 đoạn giọng có source_ids; chỉ đoạn giới thiệu tập sau và lời mời theo dõi không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói mùi 'để đuổi' hay 'chắc chắn tiến hoá để'; nói đúng mức nguồn: gen nhân bản, bật theo độ chín, thú lần theo mùi. Mẹo chọn quả suy từ SRC2 (gen mùi tăng khi chín), không khẳng định thêm. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học về trái cây, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên cá nhân; tên giống Monthong và Musang King là giống cây trồng, không phải thương hiệu. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | Không quảng cáo hay tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật hay dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý hay tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm hay bạo lực. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, hình tự vẽ; nguồn chỉ dùng số liệu và ý, không trích nguyên văn. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mùi sầu riêng không dành cho bạn' đúng với nội dung: mùi là tín hiệu cho thú rừng. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: cơ chế gen mùi → bay xa → thú rừng; loài không mùi; mẹo chọn quả; CTA theo dõi. Giữ đúng lời hứa cuối tập dứa (quả muốn được ăn, ra hiệu bằng khí). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 4 bước: 0 s đảo ngược 'mùi sầu riêng không dành cho bạn'; 1,6 s bằng chứng (bị cấm lên tàu xe, tưởng rò ga); 6,2 s câu hỏi mâu thuẫn 'muốn được ăn sao lại toả mùi trứng thối'; 8,7 s lời hứa 'dưới gốc cây lúc quả rơi'; trả lời đầu tiên lúc 15,4 s. Câu hỏi và lời hứa sớm hơn khung mẫu khoảng 2–3 s; với giọng thật (dài hơn ước tính ~10%) sẽ rơi vào ~7 s và ~10 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch nhân quả: gen làm mùi → chín càng nồng → khí bay xa → thú lần theo, mang hạt đi → với người là chuông báo hỏng, với thú là lời gọi → loài nứt trên cây không cần mùi (đối chứng) → bằng chứng ở chợ (Monthong/Musang King) → mẹo chọn quả → khép 'thư mời cho cả khu rừng'. Có câu nối ('Lạ hơn nữa', 'Bạn có thể thấy điều này ngay ngoài chợ'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'gen', 'khí lưu huỳnh' giải nghĩa bằng hình (đoạn gen sáng vàng, làn mùi); không dùng tên hoá chất. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Khép bằng mẹo kèm lý do (ngửi rãnh gai; đậm là chín vì gen bật; non thì không mùi), câu khép về câu móc, ngắt 1 giây, giới thiệu tập sau sắn, lời mời theo dõi. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ngắt 1 giây trước giới thiệu tập sau; câu móc giữa video ở 38,6 s; câu ngắn (S01-01, S03-02) xen câu dài. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 25 đoạn: đúng chính tả và dấu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu nói hằng ngày, 8–25 âm tiết, chủ ngữ và động từ đứng đầu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm viết thành chữ; Monthong → 'Môn thong', Musang King → 'Mu xăng Kinh', Malaysia viết 'Ma lai xi a' theo cách đọc; 'khí ga' viết rời. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính, chuyển động và điều cần nhận ra; mạch hình: rừng → kính lúp vào múi thấy gen → vòng mùi lan trên bản đồ rừng → thú tới → loài rừng nứt trên cây → sạp chợ → bàn tay ngửi rãnh gai. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng SVG: quả sầu riêng có gai, cây, làn mùi, voi, đười ươi, dơi, chuỗi gen, chuông báo, sạp chợ, củ sắn. |
