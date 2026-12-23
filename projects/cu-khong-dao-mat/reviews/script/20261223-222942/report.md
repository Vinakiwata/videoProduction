# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** cu-khong-dao-mat
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-23T22:29:42+07:00 · **Chốt:** 2026-12-23T22:29:43+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 31 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `62b351e0b7afea88` |
| `00_brief/brief.yaml` | `64660a3d818669ac` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 24 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 16 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 18 đoạn giọng, tốc độ 4.44–4.80 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 65.9s so với mục tiêu 70s (lệch 6%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: S01-01, S01-02 mắt cú hình ống, không chuyển động trong hốc mắt, vòng xương giữ chặt (SRC6 McGill, SRC7, SRC4 Raptor Center ĐH Minnesota); S01-03 quay đầu tới 270 độ (SRC1 Johns Hopkins/ScienceDaily); S01-04 người quay như vậy sẽ rách động mạch (SRC2 NPR, lời nhà nghiên cứu de Kok-Mercado); S02-01 mắt có thể tới 5% khối lượng cơ thể (SRC5 American Bird Conservancy); S02-02 giác mạc và con ngươi to so với võng mạc nên gom nhiều ánh sáng (SRC4); S02-03 mắt hướng trước cho nhìn hai mắt, ước lượng khoảng cách (SRC4, SRC5); S03-01 cú 14 đốt cổ (SRC1), người 7 là kiến thức giải phẫu phổ thông; S03-03 năm 2013, 12 con cú (SRC2, SRC3); S04-01 lỗ xương rộng khoảng 10 lần đường kính động mạch (SRC1); S04-02 động mạch vào ở đốt 12 thay vì 14 như chim khác (SRC1); S04-03 túi chứa máu dưới xương hàm (SRC1); S04-04 mạch nối giữa động mạch cảnh và đốt sống (SRC1). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 7 nguồn ghi tiêu đề, URL, ngày tra 22/12/2026; nguồn chính là thông cáo Johns Hopkins về nghiên cứu công bố trên Science. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Không nói quá: 'có thể nặng tới 5%' (nguồn: as much as); 'khoảng mười lần'; S04-02 nói 'cao hơn các loài chim khác', đúng ý đốt 12 so với 14; S05-02 lời nhắc an toàn dựa trên nhận định người thiếu các đặc điểm này (SRC1, SRC2), không đưa lời khuyên y khoa cụ thể. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; chủ đề sinh học động vật. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Nhắc đúng Đại học Johns Hopkins và nghiên cứu 2013 theo nguồn; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân, không người thật; hình người ở S01-04, S05-02 là sơ đồ cổ giản lược. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | S05-02 chạm tới an toàn cơ thể: chỉ nhắc chung 'đừng vặn cổ thật mạnh', đúng với nguồn (người dễ tổn thương mạch máu cổ khi xoay đầu đột ngột), không chẩn đoán hay hướng dẫn điều trị. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình là thiết kế gốc; không dùng poster hay ảnh chụp mạch máu của nhóm Johns Hopkins (vẽ lại giản lược). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mắt cú là hai cái ống, nên cú phải quay cả đầu' được nói ở S01-01 đến S01-03 và giải thích ở S02, S04. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: mắt ống và vòng xương (S01), đổi lại mắt to, gom sáng, nhìn hai mắt (S02), 14 đốt cổ và bốn đặc điểm mạch máu (S03, S04), CTA và tập sau khỉ đít đỏ (S05-04, S05-05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân: S01-01 là điều nghe như sai và ít người biết ('không phải hai quả cầu, mà là hai cái ống'); S01-02, S01-03 hai hệ quả nối tiếp; S01-04 nghịch lý chạm tới người xem (người sẽ rách mạch máu) và lời hứa có chỗ ('nằm trong xương cổ') trước giây 15. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → vì sao mắt ống đáng giá → cổ 14 đốt → mạch máu mới là cái khó → nghiên cứu 2013 → bốn mẹo đánh số → chốt đổi chác → nhắc an toàn → tập sau. Đánh số Một…Bốn giúp người xem biết còn bao nhiêu. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không dùng thuật ngữ khó: 'vòng xương' thay sclerotic ring, 'túi chứa máu', 'mạch nối tắt'; 'động mạch' là từ học sinh đã biết. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 khép lại câu móc (mắt ống bù bằng cổ); S05-02 kéo về cơ thể người xem; tập sau theo yêu cầu chủ dự án; CTA như loạt. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước phần tập sau (S05-03); đoạn dài nhất S03-03 có hai vế, sẽ chia hai khung. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 17 đoạn lời: chính tả và dấu đúng; số viết bằng chữ ('hai trăm bảy mươi', 'mười bốn', 'mười hai', 'năm phần trăm'). |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói; bốn mẹo mở bằng 'Một:', 'Hai:'… dễ theo khi nghe. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | meta.pronunciation: Johns Hopkins 'giôn hốp kin', 2013 'hai nghìn không trăm mười ba'; không còn số hay tên nước ngoài nào khác. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: hộp sọ mở với hai ống mắt, cung 270 độ, cân 5%, hai cột 7 và 14 đốt, đốt sống có lỗ to, túi máu dưới hàm, mạch có cầu nối. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là 2D vector phẳng: cảnh rừng đêm, cú, sơ đồ xương và mạch; không cần ảnh thật. |
