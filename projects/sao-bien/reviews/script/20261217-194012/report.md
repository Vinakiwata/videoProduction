# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** sao-bien
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T19:40:12+07:00 · **Chốt:** 2026-12-17T19:40:14+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 29 đạt, 0 trượt, 0 lỗi kiểm tra, 3 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `2a1950fc36725d99` |
| `00_brief/brief.yaml` | `889d1d968e77b4a8` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 25 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 9 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 19 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 64.9s so với mục tiêu 70s (lệch 7%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: lộn dạ dày qua miệng và tiêu hoá ngoài cơ thể (SRC1 NOAA, SRC2 Smithsonian); chân ống như giác hút kéo vỏ, kéo co tới khi cơ vẹm mỏi, khe hé (SRC3, SRC4); thịt hoá lỏng rồi hút, thu dạ dày về (SRC1, SRC3); dạ dày thứ hai + tuyến trong cánh (SRC2, SRC7); tới 10 nhuyễn thể/24 giờ (SRC6); không não (SRC5, SRC9); nước biển thay máu (SRC8); thở qua da, chân ống, nhấc lâu khỏi nước gây hại (SRC9, SRC8). S01-02 đã đổi 'nhỏ như hạt đậu' (không có nguồn, tuỳ loài) thành 'nhỏ hơn con mồi nhiều'. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều gắn source_ids SRC1–SRC9; chỉ S05-05 (giới thiệu tập sau) và S05-06 (CTA) không có nguồn, đúng vì không khẳng định gì ở tập này. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá đúng bản chất: nói 'dạ dày lộn ra' (đúng: chỉ phần dạ dày tim), có câu S04-03 làm rõ còn dạ dày thứ hai; 'nước sệt như cháo' là so sánh, không nói sai cơ chế enzym; 'không có não' kèm hình mạng thần kinh, không ngụ ý không có hệ thần kinh. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung sinh học biển, không chính trị, bạo lực, kích động hay nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc cá nhân hay tổ chức có thật ngoài nguồn khoa học; không sự kiện. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | is_advertising false, không có sản phẩm hay thương hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật, không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không có lời khuyên y tế, pháp lý, tài chính; mẹo S05-03 chỉ là cách đối xử với động vật. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có nội dung nguy hiểm hay sai lệch; mẹo khuyến khích không làm hại động vật. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời viết mới; không trích lời bài hát, đoạn văn, nhân vật. Ý 'góc máy trong vỏ vẹm' chỉ là cách dẫn hình, tự vẽ. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Lời hứa 'ăn bằng dạ dày lộn ra ngoài' và 'trận kéo co' đều được giải trọn ở S02–S04; không phóng đại. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 4 bước của goal theo thứ tự (S02 kéo co → S03 lộn dạ dày → S04 hoá lỏng, hút, thu về); khán giả phổ thông; giọng thân thiện gọi 'bạn'; CTA theo dõi kênh ở S05-06. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–3 s đảo ngược 'ăn bằng dạ dày lộn ra ngoài'; 3–6 s bằng chứng không răng, không hàm; 6–9 s câu hỏi mâu thuẫn vỏ khép chặt; 9–13 s lời hứa kéo co. Câu trả lời đầu (kéo co) trước 20 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | S01 câu hỏi → S02 mở khe bằng kéo co → S03 luồn dạ dày qua khe (cầu nối 'chừng đó là đủ') → S04 ăn xong và thu về → S05 chi tiết không não/không máu dẫn sang mẹo. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ 'chân ống' giải thích ngay bằng 'như giác hút' + hình; 'cơ khép vỏ' tự rõ nghĩa và có hình sợi cơ; không dùng 'dạ dày tim/môn vị'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-03 mẹo khép lại bằng lý do; S05-05 câu nối tập sau là câu hỏi; S05-06 CTA ngắn rồi hết. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu móc giữa video S03-03 ngắn có điểm rơi bubble; đoạn im lặng S05-04 1 giây trước câu nối tập sau; câu S02-03 kết bằng câu ngắn 'Chừng đó là đủ' tạo nhịp. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại 19 đoạn: không lỗi chính tả hay dấu ('lách', 'gồng', 'sệt', 'tuyến'); câu đủ thành phần. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu dài nhất S05-03 ~24 âm tiết chia hai vế bằng dấu hai chấm; còn lại ≤ 20 âm tiết, chủ ngữ đầu câu, từ nói hằng ngày (lộn tất, nước sệt như cháo). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có từ nước ngoài hay viết tắt; số 'mười' viết bằng chữ trong lời; pronunciation rỗng là đúng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual nêu đối tượng, chuyển động và điều cần thấy (vd. S02-02 chân ống co giãn từng nhóm, cơ vẹm đỏ căng nhấp nháy → cơ phải gồng). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Toàn bộ vẽ được bằng SVG phẳng: sao biển, vẹm, mặt cắt, chiếc tất, dòng chấm; không người thật, bàn tay ở S05-03 là hình hoạt hình đơn giản. |
