# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** cay-thong-giang-sinh
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-22T20:39:03+07:00 · **Chốt:** 2026-12-22T20:39:04+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `c597754945d4855b` |
| `00_brief/brief.yaml` | `74aebe8c559abd91` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 22 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 8 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 14 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 57.5s so với mục tiêu 60s (lệch 4%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 11 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: S01-01 và S04-02 truyền thuyết Luther ít cơ sở lịch sử (SRC3 Christianity Today 'little historical basis'; SRC4 Scroll.in/The Conversation 'Martin Luther's tree is a myth'); S01-02 và S03-03 Freiburg cấm chặt thông năm 1554 (SRC1 NatGeo), 1554 − 1539 = 15 năm đúng với 'Mười lăm năm sau'; S03-02 ghi chép Strasbourg 1539 (SRC1); S02-01 kịch thời trung đại có cây thông treo táo, nói là 'nhiều sử gia cho rằng' (SRC3 'most plausible theory', SRC6 Britannica); S02-02 cây xanh quanh năm là biểu tượng sự sống (SRC2); S03-01 hội nghề thời Phục Hưng ở Bắc Đức (SRC2); S05-01 năm 1848 Illustrated London News đăng hình gia đình Victoria quanh cây ở Windsor (SRC5 Royal Collection Trust, SRC8 V&A, tra 22/12/2026); S05-02 phong tục lan sang Anh, Mỹ, Canada (SRC5, SRC7). Bản trước ghi sai tên báo 'London Illustrated News'; bản này gọi 'một tờ báo ở Luân Đôn'. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định lịch sử (S01-01, S01-02, S01-03, S02-01, S02-02, S03-01..03, S04-01, S04-02, S05-01, S05-02, S06-01) có source_ids; 8 nguồn ghi tiêu đề, URL, ngày tra. S06-03 là lời kêu gọi, không cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không đơn giản hoá thành sai: nguồn gốc từ vở kịch nói là 'nhiều sử gia cho rằng' (S02-01); truyền thuyết Luther nói 'rất ít cơ sở lịch sử', không nói 'chắc chắn sai' (S04-02); câu móc S01-01 'Hoá ra đó chỉ là truyền thuyết' khớp SRC4; ghi chép 1539 là 'một ghi chép cho biết', không nói là cây đầu tiên. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Chủ đề lịch sử phong tục tôn giáo, trình bày trung lập; không kích động, không xúc phạm (đọc đủ 14 đoạn). |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Martin Luther, Nữ hoàng Victoria nêu đúng theo nguồn; truyền thuyết được gọi đúng là truyền thuyết; không vẽ người thật (S01-01, S04-01 chỉ vẽ cây thông có nến). |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | brief.is_advertising false; không nhắc sản phẩm hay thương hiệu nào. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân hay hình người thật; hình là cảnh, đồ vật, linh vật Khỉ. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; chủ đề lễ hội, lịch sử. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình là thiết kế gốc; không dùng bản khắc 1848 hay ảnh có bản quyền (trang báo vẽ lại dạng giản lược); lời diễn đạt lại. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao cây thông là cây của Giáng Sinh?' được trả lời ở S06-01; câu móc 'Luther phát minh? chỉ là truyền thuyết' có trong video ở S04. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: biểu tượng sự sống (S02-02), kịch và hội nghề (S02-01, S03-01), Strasbourg 1539 (S03-02), phân biệt truyền thuyết Luther (S01-01, S04), Victoria 1848 (S05-01); CTA theo dõi kênh S06-03. Freiburg 1554 vẫn có. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân mới (claude/phan-tich-giu-chan-mo-dau.md): S01-01 phá một điều nhiều người tin trong 3,3 s; S01-02 điều lạ thứ hai (thành phố cấm chặt thông); S01-03 câu hỏi và lời hứa có chỗ ('trên một sân khấu kịch') trước giây 11. Không mở bằng câu hỏi chung. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → sân khấu kịch (trả lời lời hứa ngay ở S02-01) → vì sao là thông → hội nghề → 1539 → 1554 → móc lại giữa video 'Còn chuyện Luther?' (S04-01) → 'ai đưa cây thông đi khắp thế giới?' (S05-01) → chốt. Cầu nối là các câu hỏi ngắn. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ dễ: 'hội nghề' đổi thành 'hội thợ thủ công'; bỏ 'Livonia'; 'thời trung đại', 'Phục Hưng' đủ quen với học sinh trung học. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt ý S06-01 'không do ai phát minh… nhờ nhiều thế kỷ phong tục' nối lại câu móc Luther; CTA S06-03 tự nhiên, có lời chúc Giáng Sinh; không gợi ý tập sau. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Hai khoảng lặng 0,6 s: sau 'rất ít cơ sở lịch sử' (S04-03) và sau câu chốt (S06-02). Đoạn dài nhất S05-01 6,8 s có hai câu, sẽ chia hai khung. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 14 đoạn: chính tả và dấu đúng; tên riêng Strasbourg, Freiburg, Windsor, Victoria, Luther, Martin đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mở bằng câu hỏi ngắn kiểu nói ('Vì sao là thông?', 'Còn chuyện Luther?'); không câu nào quá 25 âm tiết trừ S05-01 đã tách hai câu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Tên nước ngoài có cách đọc trong meta.pronunciation: Martin 'mác tin', Luther 'lu tho', Strasbourg, Freiburg, Windsor, Victoria, Noel 'nô en', Canada 'ca na đa'; năm 1539 và 1848 viết cách đọc thành chữ để máy đọc đúng và đếm đúng âm tiết. Bỏ tên báo tiếng Anh và Estonia, Latvia để giọng không đọc ngọng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: S01-01 rừng đêm, cây nến, con dấu 'CHUYỆN BỊA'; S05-01 Windsor rồi trang báo; S05-02 bản đồ với mũi tên. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là 2D vector phẳng; dùng lại cảnh đã vẽ và thêm một con dấu; không người thật. |
