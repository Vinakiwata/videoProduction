# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ot-cay-ao-giac
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-15T21:26:38+07:00 · **Chốt:** 2026-12-15T21:26:40+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `157ed4e9eea00c50` |
| `00_brief/brief.yaml` | `22af51d5610efcce` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 24 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 14 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 18 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 67.4s so với mục tiêu 65s (lệch 4%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: capsaicin của ớt kích hoạt TRPV1 — cảm biến ở đầu dây thần kinh bật khi gặp nhiệt độ gây bỏng; David Julius nhận Nobel Sinh lý/Y học 2021 (SRC1). Chuột (packrat, chuột xương rồng) tránh ớt cay nhưng ăn giống ớt không cay; chim ăn cả hai; chim thải hạt còn nảy mầm, loài có vú nhai nát hạt; chim không bị capsaicin tác động (SRC2, SRC3). Hơn 2 tỷ người lớn thích cái bỏng của ớt; thích vì cơ thể tưởng nguy mà thật ra an toàn (SRC4). Sữa giảm bỏng nhiều nhất trong 72 người thử (SRC5); đạm sữa góp phần, capsaicin ưa dầu (SRC6). Đã bỏ 'não tiết chất giảm đau' và 'mỗi ngày' vì không đủ nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC6; câu kết, teaser, CTA, đoạn lặng không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Công tắc', 'chìa khoá giả', 'tàu lượn', 'bám như dầu' là hình ảnh so sánh, không khẳng định gì vượt nguồn. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Nhắc tên nhà tâm lý học Paul Rozin đúng như công trình đã công bố (SRC4), trung tính, không vẽ chân dung; nhà khoa học Nobel nói chung chung, không tên. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ; 'sữa' nói chung, không nhãn hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Mẹo uống sữa khi ăn quá cay là mẹo ăn uống thông thường có nguồn thử nghiệm (SRC5), không phải lời khuyên y tế; không nói về bệnh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có hình ảnh gây sợ; chuột và chim vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (quả ớt đã duyệt 15/12/2026); không dùng ảnh huy chương Nobel thật — vẽ huy chương tròn chung chung có số 2021. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ớt không hề nóng' đúng: capsaicin gây cảm giác bỏng mà không tăng nhiệt độ (SRC1). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 4 ý của mục tiêu (cơ chế, tiến hoá, con người, mẹo sữa); CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 là khẳng định lạ nhắc 'bạn' ('Quả ớt không hề nóng. Vậy mà miệng bạn…'), không mở bằng 'Vì sao'; câu 2 điều lạ thứ hai (có loài ăn ớt mà không thấy cay); câu hỏi chính 'cái gì đang đánh lừa não bạn?' ở ~6,2 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Chuỗi nhân quả, mỗi tầng trả lời câu hỏi tầng trước: lừa não? → công tắc báo nóng bị chìa khoá giả bấm → sao cây làm ra chất ấy? → thí nghiệm chuột/chim, vị cay là vũ khí chọn người ăn → đã là vũ khí sao người mê? → tưởng nguy mà an toàn như tàu lượn → lỡ quá cay thì sao? → sữa, không phải nước → câu kết vòng về câu móc (lửa ảo). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Lời giải bằng ví dụ đời thường (công tắc, chìa khoá giả, tàu lượn, dầu và nước), không thuật ngữ (không đọc capsaicin, TRPV1). |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-03 khép câu móc; đoạn lặng 1 s S05-04; teaser nối loạt là câu hỏi dẫn sang tập #2 tỏi (cau_noi trong loat_san_xuat.yaml); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn, có '!' '?', từ khoá tách nhịp ('Chuột nhai nát hạt.', 'Hãy uống sữa.'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói kể chuyện: 'Lạ hơn nữa', 'Đã là vũ khí, sao con người lại mê?'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (hai nghìn hai mươi mốt, hơn hai tỷ); Nobel đọc 'Nô ben', Rozin đọc 'Rô din'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (ớt và lửa ảo, chim ngậm ớt, não có dấu hỏi, công tắc trên lưỡi bật sáng, chìa khoá giả, huy chương, chuột và chim trước hai đĩa, hạt nảy mầm, khiên ớt, bản đồ, tàu lượn, giọt dầu và nước, cốc sữa, lửa tắt, tỏi). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: quả ớt đã có; chim, chuột, lưỡi, công tắc, cốc, tàu lượn, tỏi đơn giản. |
