# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T20:18:43+07:00 · **Chốt:** 2026-12-10T20:18:45+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `95d4cee163a84e81` |
| `00_brief/brief.yaml` | `3742816006a09885` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 22 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 15 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 17 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 61.9s so với mục tiêu 60s (lệch 3%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: huyền thoại mồ hôi máu (SRC2, SRC3); da trần dễ cháy nắng (SRC3); hà mã đực đánh nhau dữ, vết thương thường không nhiễm trùng (SRC4); lau bằng gạc (SRC1, SRC5); trong suốt → đỏ → nâu (SRC1, SRC4); hai chất màu (SRC1); chặn tia cực tím (SRC2, SRC5); sắc tố đỏ ngăn vi khuẩn (SRC2, SRC4); 'có thể là lý do' (SRC5); teaser 392 năm (SRC6). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn: bài gốc Nature 2004 (Đại học Dược Kyoto), Nature News, Scientific American (Đại học Syracuse), Science News (nhà sinh học hà mã Đại học Cambridge), Science News Explores, bài gốc Science 2016 về cá mập Greenland. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'thường không bị nhiễm trùng' (quan sát của nhà sinh học), 'có thể là lý do' (theo SN Explores, không khẳng định nhân quả), 'như thuốc kháng sinh' là so sánh; teaser 'có thể sống gần bốn trăm năm'. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng ảnh thật; hà mã, da, đĩa vi khuẩn vẽ hoạt hình; không cảnh máu me (chất đỏ vẽ như giọt loáng trên da, nói rõ không phải máu). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; 'kem chống nắng', 'kháng sinh' chỉ là so sánh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'mồ hôi màu đỏ như máu' là hình ảnh người xưa thấy; video nói rõ không phải máu, không hẳn mồ hôi — không câu view sai sự thật. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief, viết lại theo góp ý chủ dự án 10/12 20:17: hai bí ẩn → lần theo chất đỏ → hai chất màu giải cả hai → câu chốt 'thứ tưởng là máu hoá ra là lớp áo bảo vệ'. Ước tính 61,9 s ở 4,58 âm tiết/giây cho mục tiêu 60 s (+3%); timeline khoảng 66–68 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc: lời vào từ 0 s, câu đầu khẳng định lạ trùng tiêu đề; câu 2 leo thang bằng một lời hứa lật ngược: 'nhưng chính màu đỏ ấy đang cứu nó!' — người xem ở lại để biết vì sao. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh, một mạch nhân quả liền: hai câu đố (S02) → manh mối (S03) → lời giải gắn đúng từng câu đố (S04: chống nắng ↔ bí ẩn 1, kháng khuẩn ↔ bí ẩn 2) → câu chốt. Móc: 'Vì sao?' ~18,7 s → manh mối 20,6 s; 'giải luôn cả hai bí ẩn' ~33,4 s → lời giải 36,0 s; lời mời bình luận ~52,7 s. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Tia cực tím' đi kèm 'của mặt trời' và 'kem chống nắng'; 'kháng sinh' quen thuộc; 'nhiễm trùng' quen thuộc; 'chất màu' có hình hai lọ. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: hai câu đố có thật, một manh mối khoa học và một lời giải gói gọn (màu đỏ chính là lớp bảo vệ) — khoảnh khắc 'ồ, thì ra là thế'; gỡ một huyền thoại cổ. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 6–26 âm tiết; 'Thứ nhất… Thứ hai…' giúp người nghe theo kịp; câu chốt nhắc lại móc ('thứ người xưa tưởng là máu') để đóng vòng. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('kháng sinh', 'chống nắng', 'sệt'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; câu dài nhất (S02-02, S02-03, 26 âm tiết) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có số khó đọc; 'Nhật Bản', 'châu Phi' tiếng Việt; không đọc tên Latin. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S02-03 hai hà mã đực đối đầu, vết xước; S03-02 ba giọt đổi màu; S04-01 tia nắng bị lớp đỏ chặn; S04-02 đĩa vi khuẩn sạch quanh giọt đỏ. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: hà mã (đứng, đối đầu, ngâm nước), mặt trời, vết xước, gạc, giọt chất lỏng, lọ màu, tia nắng, đĩa thí nghiệm, cá mập Greenland; Khỉ và logo. |
