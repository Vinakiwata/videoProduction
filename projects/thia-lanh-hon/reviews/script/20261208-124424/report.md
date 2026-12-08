# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** thia-lanh-hon
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-08T12:44:24+07:00 · **Chốt:** 2026-12-08T12:44:25+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `480c2d3e574fafe0` |
| `00_brief/brief.yaml` | `02ad116e595ffbfa` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 15 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 8 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 11 đoạn giọng, tốc độ 4.67–4.80 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 35s so với mục tiêu 40s (lệch 12%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: cùng nhiệt độ mà kim loại thấy lạnh hơn (SRC1, SRC2); da chỉ cảm nhận chính nó (SRC3, SRC4); tay ấm hơn nên hơi ấm chảy sang (SRC2); sắt dẫn nhanh làm da nguội, gỗ dẫn kém (SRC1, SRC3, SRC4); đồ nóng thì kim loại thấy nóng hơn (SRC1, SRC2). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 4 nguồn: HyperPhysics (ĐH Georgia State), hai bài giải đáp của Khoa Vật lý ĐH Illinois, bài nghiên cứu WoodTouch (arXiv). Mọi đoạn khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: không nêu con số độ dẫn nhiệt cụ thể ('kém hơn rất nhiều'); 'nhiệt độ phòng' không gán số; phần nắng gắt nói đúng chiều mà không thổi phồng. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên nhà khoa học trong lời. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ; thìa, đũa không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật; bạn nhỏ và bàn tay hoạt hình theo kiểu chủ dự án đã duyệt. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | An toàn: phép thử chỉ ở nhiệt độ phòng; phần 'nắng gắt' chỉ kể, không mời chạm đồ kim loại nóng. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung (cùng nhiệt độ phòng), video giải thích ngay vì sao tay thấy khác. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: da không phải nhiệt kế, sắt nhanh gỗ chậm, đồ nóng ngược lại, phép thử tự làm, hứa tập sau (tự cù lét), Theo dõi. Giọng thật 35,8 s (4,82 âm tiết/giây, đã hiệu chỉnh) cho mục tiêu 40 s; timeline thêm nhịp thở về khoảng 40 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 8 âm tiết trùng tiêu đề, trái với cảm giác của chính người xem; câu 2 leo thang đẩy mâu thuẫn ('tay bạn cứ khẳng định thìa lạnh hơn hẳn'). |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → da không phải nhiệt kế (cùng nhiệt độ, da chỉ biết mất nhiệt, hơi ấm chảy sang) → sắt nhanh, gỗ chậm, nắng gắt ngược lại → kết. Chuyển ý bằng câu ngắn ('Bí mật là…', 'Ngược lại'). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ: 'dẫn nhiệt', 'hơi ấm', 'mất nhiệt nhanh hay chậm' thay cho độ dẫn nhiệt, dòng nhiệt, thụ thể. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: người xem tự thử ngay bữa ăn; hiểu vì sao tay cảm thấy sai; lời mời bình luận đơn giản (có/không bị lừa). |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 8–22 âm tiết, xen câu ngắn; không ảnh bìa im lặng; kết ba câu ngắn (thử và bình luận, hứa tập sau, theo dõi). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('thìa', 'đũa', 'dẫn nhiệt', 'ồ ạt'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; dài nhất S02-02 có phẩy ngắt hai cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không số, không từ nước ngoài nên meta.pronunciation trống. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-02 vạch lạnh quanh thìa; S02-01 hai nhiệt kế bằng nhau; S03-01 chấm hơi ấm chạy nhanh vào thìa; S03-02 chấm đi chậm vào đũa; S03-03 sóng nóng trên thìa ngoài nắng. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: bàn ăn, bạn nhỏ, bàn tay, thìa, đũa, nhiệt kế, chấm hơi ấm, nắng, lông vũ; Khỉ và logo. |
