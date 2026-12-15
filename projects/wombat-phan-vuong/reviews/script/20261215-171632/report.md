# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** wombat-phan-vuong
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-15T17:16:32+07:00 · **Chốt:** 2026-12-15T17:16:33+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `9a38f5b80c9da8fe` |
| `00_brief/brief.yaml` | `f37d6c79fe5481ca` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 19 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 11 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 13 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 47.8s so với mục tiêu 48s (lệch 0%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: loài duy nhất được biết thải phân khối vuông, cỡ ~1 × 1 × 1,5 inch → 'chừng hai, ba xăng ti mét' (SRC3); 4–8 viên mỗi lần, tới 100 viên mỗi ngày (SRC2); giả thuyết cũ xương chậu, cơ vòng vuông (SRC1); khảo sát ruột hai con wombat bị xe tông (SRC4); khối vuông hình thành ở 17% đoạn cuối, đoạn đầu phân thường (SRC1, SRC3); bơm bóng vào ruột, thành ruột đàn hồi khác nhau (SRC2, SRC4); dày gấp đôi, cứng gấp bốn (SRC1); phần cứng và mềm co bóp tốc độ khác nhau tạo cạnh (SRC2). Vì sao vuông: 'các nhà khoa học cho rằng' đánh dấu (SRC3 nói chưa thống nhất). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC4; teaser, CTA, đoạn lặng không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Ví dụ túi đất nặn có que kem là hình ảnh so sánh, không khẳng định cơ chế chi tiết ngoài 'cứng mềm co bóp khác nhịp tạo mặt và cạnh' của SRC1/SRC2. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc người thật. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không có nội dung y tế/pháp lý/tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Chủ đề phân nói bằng ngôn ngữ khoa học, nhẹ nhàng; wombat bị xe tông chỉ nhắc bằng lời, không vẽ. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (wombat và khối vuông đã duyệt 15/12). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Con vật này thải ra phân hình khối vuông' đúng với SRC3. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: mục tiêu ruột cứng mềm nặn khối vuông; khán giả phổ thông; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 nhắc người xem ('Phân của bạn hình gì?') + khẳng định lạ; câu 2 điều lạ thứ hai (cả trăm viên mỗi ngày); câu hỏi chính 'Làm sao lại ra được góc vuông?' ở ~8 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → trăm viên → câu hỏi → loại 2 giả thuyết (lỗ vuông, xương ép) → 2 manh mối (đoạn ruột cuối, bơm bóng thấy cứng mềm) → ví dụ túi đất nặn có que kem → áp vào ruột wombat → vì sao có ích → ngắt 1 s → teaser → CTA. Không đoạn lý lịch. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Giải thích bằng ví dụ đời thường (túi đất nặn, que kem), không thuật ngữ. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 khép câu hỏi 'để làm gì'; đoạn lặng 1 s S05-02; teaser cá heo (#15 theo thứ tự đã duyệt); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn, có '!' '?' và từ khoá tách nhịp ('Không!', 'Cũng không!', 'chỗ cứng, chỗ mềm!'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói kiểu kể chuyện: 'Sai!', 'Cũng không.', 'Vậy đấy!'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (hai, ba xăng ti mét, cả trăm viên, gấp đôi, gấp bốn); 'wombat' có cách đọc 'om bát'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (khối vuông to, khối bật ra, ống tròn vs khối, lỗ tròn gạch chéo, xương ép gạch chéo, ống ruột phân tròn thành vuông, bóng phồng dải cứng mềm, tay bóp túi có que, túi thành vuông, mặt cắt ruột co lệch nhịp, khối nằm yên trên đá). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: wombat, khối vuông đã có; ống ruột, túi, que kem đơn giản. |
