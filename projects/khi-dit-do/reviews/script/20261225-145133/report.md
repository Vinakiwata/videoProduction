# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** khi-dit-do
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-25T14:51:33+07:00 · **Chốt:** 2026-12-25T14:51:34+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `bdcc618a7d49d4d7` |
| `00_brief/brief.yaml` | `8ec35c97648eb94c` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 56.5s so với mục tiêu 60s (lệch 6%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 25/12/2026: S01-02 khỉ vàng đực đỏ da mặt và vùng hậu môn sinh dục nhiều hơn vào mùa giao phối, do hormone (SRC1 Waitt 2003); S02-01 khỉ vàng có ở Việt Nam, Cát Bà (SRC7), linh trưởng nhìn ba màu thường mặt trần, mông trần (SRC5); S02-02 mông sặc sỡ gắn với mạng mạch máu dưới da (SRC6), màu đỏ do dòng máu trong biểu bì (SRC2); S02-03 màu da mặt liên quan dòng máu và máu giàu oxy, không phải sắc tố carotenoid (SRC4), hormone sinh dục điều khiển (SRC2, SRC1); S03-01 thí nghiệm cho khỉ cái xem ảnh mặt đực đỏ và nhạt (SRC1); S03-02 khỉ cái nhìn lâu hơn vào mặt đỏ đậm (SRC2), ở Cayo Santiago con đực đỏ đậm được nhiều khỉ cái chủ động tìm đến hơn (SRC3); S03-03 mặt khỉ cái sẫm màu quanh rụng trứng (SRC3); S04-01, S04-02 khỉ đực tránh người mặc đỏ, dễ lấy đồ ăn của người mặc xanh (SRC4 dẫn Khan et al.); S04-03 giả thuyết thị giác màu linh trưởng để phân biệt thay đổi màu da do máu (SRC5), lời nói rõ 'có giả thuyết'. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 7 nguồn có tiêu đề, URL, ngày tra 25/12/2026; 5 bài báo khoa học có bình duyệt (Proc R Soc B, Behav Ecol, Behav Ecol Sociobiol, Biology Letters) và một tạp chí lâm nghiệp Việt Nam. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'mùa ghép đôi' thay cho mùa giao phối; S03-01 thí nghiệm dùng ảnh mặt nên lời nói 'mặt đỏ đậm', không nói ảnh mông; S03-03 'lúc sẵn sàng sinh con' là cách nói phổ thông của thời điểm rụng trứng; S04-03 nói 'có giả thuyết', không khẳng định. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; chuyện ghép đôi nói ở mức phổ thông, không mô tả hành vi tình dục. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân, không người thật. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không cảnh nhạy cảm, khỉ vẽ phong cách hoạt hình; không khuyến khích bắt khỉ. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; không dùng ảnh khỉ thật của ai. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Mông khỉ đỏ không phải vì ngồi nhiều' được trả lời ở S02 (màu của máu dưới da trần) và S03 (tín hiệu cho bầy), chốt ở S05-01. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: vì sao đỏ (S02), đỏ để làm gì (S03), khỉ né áo đỏ và giả thuyết mắt (S04), CTA và tập sau (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân: S01-01 gỡ một hiểu lầm phổ biến bằng câu khẳng định ngắn (2 s); S01-02 đưa hình ảnh 'tấm biển quảng cáo' và điều lạ (đỏ đậm theo mùa); S01-03 hỏi 'quảng cáo cho ai' và hứa chỗ có đáp án ('đôi mắt của những con khỉ khác') trước giây 10. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → da trần, mạch máu, màu máu, hormone → thí nghiệm khỉ cái nhìn ảnh, ngoài tự nhiên, khỉ cái đỏ mặt → 'Lạ hơn nữa' né áo đỏ, giả thuyết mắt (móc lại giữa video, chạm tới chính người xem) → chốt → tập sau. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ có hình: 'sắc tố' đối lập 'màu của máu' với mặt cắt da; 'hormone' chỉ nói là thứ làm máu dồn về; không dùng 'carotenoid', 'rụng trứng' hay 'chọn lọc giới tính'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 trả lời câu móc ('màu máu được khoe ra, để cả bầy cùng đọc'); tập sau hươu cao cổ theo danh sách loạt; CTA theo tên kênh mới. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài nhất S02-03 và S04-03 khoảng 5,1 s sẽ chia khung theo ý. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 15 đoạn lời: chính tả và dấu đúng; không có số hay ký hiệu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('…đâu.', 'Quảng cáo cho ai xem?', 'Lạ hơn nữa:'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không từ nước ngoài hay viết tắt; không cần khai pronunciation. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: khỉ ngồi trên cành nhìn từ sau, bầy khỉ trên vách đá, mặt cắt da với mạch máu, hai ảnh mặt khỉ trên tường, hai người áo đỏ và áo xanh cạnh khay trái cây, mắt người và mắt khỉ, hươu cao cổ. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, khỉ vẽ phong cách hoạt hình, không nhạy cảm. |
