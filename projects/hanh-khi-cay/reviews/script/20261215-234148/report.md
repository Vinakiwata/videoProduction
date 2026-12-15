# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** hanh-khi-cay
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-15T23:41:48+07:00 · **Chốt:** 2026-12-15T23:41:49+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `6bdd5ed53157182b` |
| `00_brief/brief.yaml` | `e7750165805757c7` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 12 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 52.2s so với mục tiêu 60s (lệch 13%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: chất cay mắt do một enzyme riêng (thứ ba trong chuỗi) tạo ra khi tế bào vỡ, phát hiện 2002 (SRC1); lưỡi dao nén lớp hành, vỏ lớp rách thì sương phụt 5–40 m/s, dao chỉ 1 m/s; bay xa tới 2/3 mét (SRC2); dao cùn hoặc nhanh tăng số giọt (SRC3); dây thần kinh giác mạc báo não, tuyến lệ tiết nước mắt (SRC4); khí xua đuổi con vật cắn phá, nước mắt rửa trôi (SRC5); hành lạnh và dao sắc bớt cay mắt (SRC6); hành không cay mắt, giải Ig Nobel Hoá học 2013 (SRC7). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC7; câu kết, câu nối, CTA, đoạn lặng không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Mìn hai ngăn', 'chất thứ ba', 'túi bị nén', 'lựu đạn khí cay', 'dây thần kinh canh gác', 'vòi nước mắt' là hình ảnh so sánh; 'giải thưởng vui nhộn' là Ig Nobel, nói đúng bản chất không phóng đại. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc tên người thật. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ; không nêu giống hành thương mại. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; mẹo cắt hành là mẹo bếp có nguồn. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không hình gây sợ; chuột chũi vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (củ hành, nửa củ hành, màn sương — gửi chủ dự án cùng bộ giọng). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Củ hành bắn sương làm bạn khóc' đúng SRC2. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 4 ý mục tiêu và 2 mẹo; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 khẳng định lạ nhắc 'bạn' ('Cắt hành, bạn khóc. Dù chẳng buồn gì cả!'), không mở bằng 'Vì sao', không bảo người xem làm gì; câu 2 điều lạ thứ hai (hành bắn sương vào mắt) kèm câu hỏi chính 'Màn sương ấy là gì?' ở ~4 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Chuỗi nhân quả, mỗi tầng trả lời câu hỏi tầng trước: sương gì? → họ hàng của tỏi, thêm chất thứ ba tạo khí cay mắt, lớp hành như túi nén phụt sương → sao hành làm vậy? → lựu đạn khí cay đuổi kẻ đào bới → còn nước mắt? → mắt canh gác, tự vệ rửa trôi; hành không cay mắt → mẹo dao sắc cắt chậm, hành lạnh → câu kết vòng về câu móc (không phải vì buồn). Nối tập #2 (tỏi, mìn hai ngăn) và dẫn sang tập #4 (dứa). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Lời giải bằng ví dụ đời thường (túi bị nén, lựu đạn khí cay, vòi nước mắt), không đọc thuật ngữ. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-03 khép câu móc; đoạn lặng 1 s S05-04; câu nối dẫn sang tập #4 dứa (cau_noi); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu rất ngắn, mỗi ý một câu ('Lưỡi dao ấn xuống. Vỏ lớp rách.', 'Cắt chậm thôi.') để máy đọc ngắt ở từng dấu chấm. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói kể chuyện: 'Dù chẳng buồn gì cả!', 'Củ hành là một quả lựu đạn khí cay!'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không số, không tên nước ngoài cần phát âm. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (củ hành và giọt nước mắt, sương phụt, ba chấm gặp nhau, dao nén lớp, chuột chũi lùi lại, con mắt và tuyến lệ, dòng nước mắt, cúp, dao sắc, tủ lạnh, dứa). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: hành đã có; mắt, chuột chũi, dao, tủ lạnh, dứa đơn giản. |
