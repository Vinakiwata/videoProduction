# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** bo-namib
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-17T00:32:29+07:00 · **Chốt:** 2026-12-17T00:32:30+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `a3059b6578de2436` |
| `00_brief/brief.yaml` | `1196becc8bb6a47d` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 31 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 5 nguồn, 18 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 22 đoạn giọng, tốc độ 4.21–4.58 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 78.1s so với mục tiêu 85s (lệch 8%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: Namib mưa dưới 50 mm/năm, nửa tây 0–12 mm ('có chỗ chưa tới một lóng tay'), bọ chổng người nghiêng khoảng 23 độ, sương đọng trên lưng chảy xuống miệng (SRC1); sương khoảng một lần mỗi tháng, bọ chui lên vài giờ trước nửa đêm, lóng ngóng vì lạnh bò lên đỉnh cồn nơi sương đọng nhiều nhất, gió đổi hướng ngay trước khi sương tới, một lần sương tăng 30% khối lượng tương đương người uống 20 lít (SRC2); dòng biển lạnh làm Namib khô, thí nghiệm bốn loài trong buồng sương, chỉ loài này chổng người và chỉ khi có sương, tư thế quan trọng hơn cấu tạo lưng (nhóm Lund, Thuỵ Điển), loài không hứng sương giảm dưới 1% khi hạn (SRC3); sương sinh ngoài khơi khi dòng lạnh gặp không khí ấm (SRC4); 600 m² lưới thu trung bình 6.300 lít/ngày, phụ nữ trước đó mất hơn 3 giờ/ngày lấy nước (SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC5; câu hỏi, câu kết, teaser, CTA, đoạn lặng không có khẳng định mới cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Trồng cây chuối' là cách nói đời thường cho tư thế chổng người; lưới Morocco nói 'đúng nguyên lý ấy' (cùng cách hứng sương), không nói con người học từ con bọ; 'trên mạng hay nói' lưng có u là quan niệm phổ biến bắt nguồn từ nghiên cứu loài khác mà SRC3 bàn tới. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng (không nêu tên CloudFisher hay tổ chức); nhóm nghiên cứu nêu là 'các nhà khoa học Thuỵ Điển' kèm điều họ làm và kết luận; nội dung trung tính. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ; 'sữa' nói chung, không nhãn hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Mẹo uống sữa khi ăn quá cay là mẹo ăn uống thông thường có nguồn thử nghiệm (SRC5), không phải lời khuyên y tế; không nói về bệnh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có hình ảnh gây sợ; chuột và chim vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ có khối, không dùng ảnh thật. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Con bọ trồng cây chuối để uống nước' đúng hành vi tắm sương (SRC1, SRC3). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief và dàn ý 8 phần chủ dự án duyệt: nước từ sương biển, biết trước sương, tư thế hứng sương, 30% cân nặng, thí nghiệm, bằng chứng hạn hán, lưới hứng sương; CTA theo dõi. Ước tính 77,9 s / mục tiêu 85 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu 4 bước và bài học giữ chân: khung 0 đang chuyển động; câu đầu chắc chắn, đảo ngược ('trồng cây chuối để uống nước'); bằng chứng khô hạn cảm được ('chưa tới một lóng tay') 2,6 s; câu hỏi có mâu thuẫn (không mưa thì nước từ đâu, sao chổng ngược) ~7 s; lời hứa chạm người (cả làng có nước) ~9 s; không lộ đáp án; câu trả lời đầu tiên 11,8 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một cơ chế (lưng thành lưới hứng sương), mỗi phần trả lời câu hỏi phần trước: nước từ đâu? sương từ biển lạnh → nhưng hiếm, một lần mỗi tháng → vậy làm sao không lỡ? biết trước nhờ gió, lên đỉnh cồn (câu móc giữa video 21 s) → lên rồi làm gì? chổng người, sương thành giọt lăn vào miệng → uống được bao nhiêu? 30% cân nặng, như người 20 lít → bí quyết là lưng hay dáng? thí nghiệm: dáng đứng → dáng ấy có quan trọng? năm hạn loài khác biến mất → lời hứa: lưới Morocco cùng nguyên lý → câu kết khép vòng con bọ và tấm lưới. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Mỗi phần có ví dụ đời thường (lóng tay, lịch tháng, 20 chai lít, lưới) + cơ chế (sương nhập giọt, rãnh lưng, gió đổi hướng) + chứng cứ (đo khối lượng, buồng sương, số liệu hạn hán, 6.300 lít) + hệ quả. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S08-03 khép câu mở (con bọ và tấm lưới uống nước từ không khí); lặng 1 s; teaser tập #14 cá ngựa; CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 10–25 âm tiết, không cắt vụn; nhịp ở chỗ đổi ý ('Nước đến từ biển', 'Lạ là', 'Lên tới nơi', 'Trên mạng hay nói', 'Ở vùng núi khô'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói: 'Lỡ một đêm là khát cả tháng', 'Dấu hiệu là gió', 'như thể bạn uống hai mươi lít nước một lúc'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (ba mươi phần trăm, hai mươi lít, sáu trăm mét vuông, sáu nghìn ba trăm lít, ba giờ); Namib 'Na míp', Morocco 'Ma rốc'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (bọ chổng người trong sương, cồn cát và lóng tay, dấu hỏi, lưới trên núi, biển lạnh sinh sương, lịch một ô nước, bọ chui khỏi cát đêm, gió đổi hướng, đàn bọ lên đỉnh, góc 23 độ, kính lúp sương nhập giọt, giọt lăn vào miệng, giọt nước to bằng 1/3 thân, 20 chai nước, buồng sương bốn loài, hai đồi đông/thưa, lưới Morocco, máng nước, bọ và lưới chung làn sương, cá ngựa). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG có khối: module bọ mới (thân đen bóng, chân dài, tư thế đứng/chổng), cồn cát, sương, biển, kính lúp, lưới, chai nước, buồng kính; chỉ màu cảnh đã duyệt. |
