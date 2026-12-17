# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** rau-mui-xa-phong
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T23:00:48+07:00 · **Chốt:** 2026-12-17T23:00:50+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `cb7ff1a801e97660` |
| `00_brief/brief.yaml` | `d87f2eeed7cdb383` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 25 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 9 nguồn, 15 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 19 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 67.8s so với mục tiêu 75s (lệch 10%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: anđehit tạo mùi rau mùi, cụm gen thụ thể mùi có OR6A2 bắt nhạy anđehit, biến thể gen liên quan vị xà phòng, độ di truyền thấp ~0,087, ghét chủ yếu do mùi (SRC1); 3–21 phần trăm, Đông Á 21 phần trăm (SRC2) gồm cả người Việt, khảo sát ở Canada (SRC3); vị do lưỡi và mũi, anđehit có trong xà phòng, Monell: ai cũng ngửi được mùi xà phòng, người ghét thiếu mùi thơm (SRC4); côn trùng tiết anđehit, xà phòng tạo mùi bằng anđehit (SRC5); anđehit lá rau mùi diệt Salmonella (SRC6); dodecenal mạnh gấp đôi gentamicin trong phòng thí nghiệm (SRC7); tên coriander 'được cho là' từ chữ chỉ con rệp, giã dập bớt mùi xà phòng (SRC8, SRC9). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều gắn source_ids SRC1–SRC9; không nguồn chỉ có S01-03 (câu hỏi), S03-01 (câu móc), S05-04 (tập sau), S05-05 (CTA). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá đúng bản chất: 'ổ khoá' cho thụ thể mùi; 'biến thể gen nằm sát ổ khoá' đúng với SNP nằm trong cụm gen thụ thể (không khẳng định chính OR6A2 là nguyên nhân); 'gen chỉ giải thích một phần nhỏ' theo độ di truyền thấp; 'mạnh gấp đôi một loại kháng sinh' giữ điều kiện 'trong phòng thí nghiệm'; tên rệp giữ 'được cho là'. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không chính trị, bạo lực hay nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc cá nhân hay công ty có thật trong lời đọc; số liệu khảo sát nêu nhóm gốc gác trung tính, không định kiến. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | is_advertising false, không có sản phẩm hay thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật, không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế; câu kháng sinh chỉ nêu kết quả thí nghiệm, không khuyên dùng rau mùi chữa bệnh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm; mẹo giã, băm rau là việc bếp an toàn. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời viết mới; không trích đoạn văn, nhân vật. Hình ổ khoá trong mũi tự vẽ. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Lời hứa 'không phải kén ăn' và 'mũi mỗi người khác nhau' được giải ở S02; không phóng đại (dùng 'dễ thấy hơn', 'một phần nhỏ', 'được cho là'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ anđehit giống xà phòng → thụ thể và biến thể gen → thiếu mùi thơm che → vũ khí diệt vi khuẩn → mẹo giã/băm; gọi cả rau mùi và ngò rí; CTA theo dõi kênh ở S05-05. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–4 s đảo ngược 'không hề kén ăn'; 4–8 s bằng chứng chất thơm xà phòng; 8–10 s câu hỏi; ~10–13 s câu trả lời đầu 'mũi mỗi người được lắp cảm biến khác nhau', trước 20 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Đúng bốn tầng của loạt: S01 nghịch lý → S02 cơ chế (thụ thể) → S03 tiến hoá (vũ khí diệt khuẩn của lá) → S04 con người (khảo sát, gen một phần) → S05 mẹo khép vòng về câu móc vị xà phòng. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Thụ thể' giải thích ngay bằng 'ổ khoá nhỏ'; 'anđehit' đi kèm 'nhóm chất thơm' và hình chìa khoá; tên OR6A2 chỉ là nhãn trên hình, không đọc. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-01/02 mẹo khép bằng lý do (men phân giải anđehit); S05-04 câu nối tập sau là câu hỏi về kem đánh răng và nước cam; S05-05 CTA ngắn rồi hết. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu móc giữa video S03-01 'vì sao một cái lá lại mang mùi xà phòng' ở ~33 s; câu ngắn 'Vì đó là vũ khí.' tạo điểm rơi; đoạn im lặng S05-03 1 giây trước câu nối. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 19 đoạn: không lỗi chính tả ('anđehit', 'ngò rí', 'phân giải', 'kháng sinh'); câu đủ thành phần. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu dài nhất S04-01 ~27 âm tiết chia ba vế bằng dấu phẩy; S02-05 tách hai câu; còn lại ≤ 20 âm tiết, chủ ngữ đầu câu, từ nói hằng ngày (ổ khoá, giã, băm). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Từ khó khai trong pronunciation: anđehit → 'an đê hít', Salmonella → 'xan mô nê la' (viết rời âm tiết, vần đúng); số 'một phần năm', 'gấp đôi' viết bằng chữ. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có vật chính + chuyển động + điều cần nhận ra, vẽ được bằng 2D phẳng: bó rau mùi có bọt xà phòng, mặt cắt mũi với hàng ổ khoá, chìa khoá phân tử, sợi ADN, đĩa thí nghiệm vi khuẩn, cân hai lọ thuốc, con rệp, hình người, cối chày. Không người thật, không logo. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình là vật thể đơn giản vẽ được bằng SVG phẳng và hoạt ảnh lớp (bob, pulse, along): lá, bọt, ổ khoá, phân tử, thanh mùi; không cần quay thật hay 3D. |
