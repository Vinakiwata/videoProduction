# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** gau-nuoc-vu-tru
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-09T20:24:19+07:00 · **Chốt:** 2026-12-09T20:24:21+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `2e1f17ebec6adda4` |
| `00_brief/brief.yaml` | `e9bc4e5a9195300f` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 17 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 9 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 13 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 35.7s so với mục tiêu 40s (lệch 11%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: sống sót ngoài không gian (SRC1, SRC2); bé hơn hạt cát, chưa tới 1 mm, sống trong rêu ẩm (SRC4); 2007 khoảng 3.000 con khô bay lên vũ trụ (SRC2); 10 ngày chân không (SRC3, SRC1); tỉnh lại và sinh sản (SRC1, SRC4); co thành viên, trao đổi chất tạm ngừng (SRC5); đông đá hơn 30 năm vẫn tỉnh (SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 5 nguồn: bài gốc Current Biology 2008 (Jönsson và cộng sự), Cơ quan Vũ trụ châu Âu ESA, Scientific American, thông cáo Cell Press, Viện Nghiên cứu Địa cực Quốc gia Nhật Bản. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'nhiều con tỉnh lại' (không nói 'tất cả'); 'có thể là nhà của chúng'; 'gần như ngừng sống' (không nói 'chết rồi sống lại'); 'có con' bị đông đá 30 năm. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người hay cơ quan trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay ảnh kính hiển vi thật; gấu nước vẽ hoạt hình dễ thương, không ghê sợ. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; không khuyến khích bắt hay làm hại động vật. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề khẳng định đúng với nội dung, có thí nghiệm năm 2007 trên tạp chí bình duyệt chứng minh. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: gấu nước là gì, sống trong rêu, thí nghiệm vũ trụ 2007, 10 ngày chân không, tỉnh lại, bí mật khô thành viên, đông đá 30 năm, bình luận, tập sau, Theo dõi. Ước tính 35,7 s ở 4,58 âm tiết/giây (≤ 37 s); thêm nhịp thở ở timeline khoảng 39 s, trong khung 35–42 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: lời vào từ 0 s, câu đầu 9 âm tiết khẳng định lạ (không phủ định) trùng tiêu đề; câu 2 nâng lên: 'Nó bé hơn hạt cát, chẳng cần đồ phi hành gia!'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 4 cảnh: móc → gấu nước là gì, có thể ngay ngoài sân → móc giữa bài 'Vậy làm sao chúng sống được ngoài vũ trụ?' ở khoảng 10,1 s (cộng nhịp thở khoảng 11,5 s, sát mốc 12 s; giọng thật sẽ đo lại) → thí nghiệm 2007 và bí mật co thành viên, trả lời ở khoảng 13–28 s → kết. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'chân không' và 'tia vũ trụ' đi kèm hình khay mẫu và tia chiếu; 'co thành viên, gần như ngừng sống' thay cho thuật ngữ 'tiềm sinh'; 'milimét' khai cách đọc. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: con vật có thể sống ngay ngoài sân; thí nghiệm thật đầy kinh ngạc; lời mời bình luận vui (chọn siêu năng lực); mở loạt mới có tên và số tập. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 9–19 âm tiết, xen câu cảm thán ngắn; kết ba câu ngắn với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('gấu nước', 'phi hành gia', 'chân không'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; dài nhất S03-01 (19 âm tiết) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Năm đọc bằng chữ ('hai nghìn không trăm linh bảy'); số 'ba nghìn', 'mười ngày', 'ba mươi năm' bằng chữ; 'milimét' khai cách đọc 'mi li mét'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 gấu nước lơ lửng giữa vũ trụ; S02-01 kính lúp soi rêu thấy gấu nước bò; S03-03 nhỏ nước, gấu nước duỗi chân tỉnh dậy; S03-04 co tròn thành viên. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: vũ trụ, Trái Đất, gấu nước hoạt hình, hạt cát, rêu, kính lúp, tàu vũ trụ, khay mẫu, giọt nước, khối băng, tôm tít; Khỉ và logo. |
