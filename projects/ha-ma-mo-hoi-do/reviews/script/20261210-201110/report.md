# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** ha-ma-mo-hoi-do
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-10T20:11:10+07:00 · **Chốt:** 2026-12-10T20:11:12+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `a03b17da0f5e4033` |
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
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 51.4s so với mục tiêu 60s (lệch 14%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: huyền thoại mồ hôi máu (SRC2, SRC3); hơn 2 tấn (SRC4); ngâm nước 16 tiếng, da dễ khô và cháy nắng (SRC3, SRC4); trong suốt sệt → đỏ → nâu trong vài phút, tuyến dưới da, lau bằng gạc, hai chất màu đỏ và cam (SRC1, SRC5); chống nắng, kháng khuẩn, làm mát (SRC1, SRC2); teaser 392 năm (SRC6). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 6 nguồn: bài gốc Nature 2004 của nhóm Đại học Dược Kyoto, tin Nature News, Scientific American (giáo sư sinh học Đại học Syracuse), HowStuffWorks, Viện Lịch sử Khoa học (Distillations), bài gốc Science 2016 về cá mập Greenland. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc: 'không hẳn là mồ hôi', 'chặn bớt tia nắng', 'như một loại kháng sinh'; teaser nói 'có thể sống gần bốn trăm năm' (ước 392 ± 120). |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân; không nêu tên người trong lời đọc. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ, không thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng ảnh thật; hà mã, da, đĩa vi khuẩn vẽ hoạt hình; không cảnh máu me (chất đỏ vẽ như giọt loáng trên da, nói rõ không phải máu). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế; 'kem chống nắng', 'kháng sinh' chỉ là so sánh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình tự vẽ; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'mồ hôi màu đỏ như máu' là hình ảnh người xưa thấy; video nói rõ không phải máu, không hẳn mồ hôi — không câu view sai sự thật. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: chất đỏ không phải máu, tuyến dưới da, trong suốt → đỏ → nâu, hai chất màu, chống nắng, kháng khuẩn, bình luận, tập sau, Theo dõi. Ước tính 51,4 s ở 4,58 âm tiết/giây cho mục tiêu 60 s (−14%, trong ±15%); thêm nhịp thở ở timeline khoảng 56–58 s — Short ngắn chủ dự án cho thử 10/12 20:09. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc: lời vào từ 0 s, câu đầu khẳng định lạ trùng tiêu đề; câu 2 leo thang 'Người xưa còn tưởng nó đang chảy máu mỗi khi ra nắng!' cùng hình bằng chứng ở giây 2. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh, một câu hỏi được đào sâu; 3 câu hỏi móc cách ~15 s: 'chất lỏng đỏ là gì?' ~12,2 s → trả lời 14,0 s; 'dùng để làm gì?' ~30,5 s → 32,4 s; lời mời bình luận ~42,2 s. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | 'Tuyến' giải thích bằng 'nằm sâu dưới da' và hình mặt cắt; 'kháng sinh' quen thuộc; 'chất màu' đi kèm hai lọ màu. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Giá trị: gỡ một huyền thoại có thật, kể cách khoa học tìm ra (lau bằng gạc, đổi màu trong vài phút), ba công dụng cụ thể; ngắn mà đủ sâu cho một câu hỏi. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 8–24 âm tiết, xen câu ngắn ('Vậy chất lỏng đỏ trên da nó là gì?'); kết ba câu với lời kêu gọi gắn tập sau. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại script.md: chính tả, dấu đúng ('kháng sinh', 'chống nắng', 'sệt'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Mỗi câu một ý; câu dài nhất (S03-03, 24 âm tiết) có phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số đọc bằng chữ ('hơn hai tấn', 'mười sáu tiếng', 'gần bốn trăm năm'); 'Nhật Bản', 'châu Phi' tiếng Việt; không đọc tên Latin. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không thẻ cảm xúc; giọng thân thiện. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra, vd. S01-01 hà mã đỏ loáng bước lên bờ; S03-02 ba giọt đổi màu; S03-03 mặt cắt da có tuyến sâu; S04-03 đĩa vi khuẩn sạch quanh giọt đỏ. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: hà mã, sông châu Phi, giọt chất lỏng, mặt cắt da, gạc, lọ màu, tia nắng, đĩa thí nghiệm, cá mập Greenland; Khỉ và logo. |
