# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** dua-an-luoi
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-16T23:06:19+07:00 · **Chốt:** 2026-12-16T23:06:20+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `db9e393de80b4694` |
| `00_brief/brief.yaml` | `19086ca26c2fa2f6` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 25 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 18 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 71.3s so với mục tiêu 75s (lệch 5%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 1 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định: bromelain là protease cắt đạm; ăn nhiều miếng dứa, nó cắt đạm mucin của lớp nhầy bảo vệ trong miệng (SRC1); dứa hộp được đun nóng làm enzyme biến tính (SRC2); dứa hộp không gây rát, nướng hoặc luộc vì bromelain không chịu nhiệt cao (SRC3); bromelain trong dứa tươi làm mềm thịt dai bằng cách cắt sợi collagen, dứa hộp không làm mềm thịt (SRC4); ướp enzyme lâu làm mặt thịt nhão (SRC5); tổn thương tự hồi phục khi tế bào tái tạo (SRC10); enzyme là đạm, nhiệt cao làm biến tính (SRC11). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC5, SRC10, SRC11; câu hỏi, câu kết, teaser, CTA, đoạn lặng không có khẳng định mới cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Tấm áo mưa', 'chiếc kéo', 'sợi đạm đan thành lưới', 'duỗi ra, mất hình' là hình ảnh so sánh cho mucin, bromelain, sợi collagen của thịt và biến tính — đúng bản chất (đạm là chuỗi dài, biến tính là mất cấu trúc cuộn); 'đỡ rát' không hứa hết hẳn; 'rát chỉ một lúc' theo SRC10. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng; nội dung trung tính, lưỡi rát rồi tự lành, không khuyên dùng thực phẩm chức năng. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ; 'sữa' nói chung, không nhãn hiệu. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Mẹo uống sữa khi ăn quá cay là mẹo ăn uống thông thường có nguồn thử nghiệm (SRC5), không phải lời khuyên y tế; không nói về bệnh. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không có hình ảnh gây sợ; chuột và chim vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ phẳng, không dùng ảnh thật. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ăn dứa thì dứa cũng ăn bạn' là hình ảnh có cơ sở: bromelain cắt đạm lớp nhầy miệng (SRC1). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ lớp nhầy, enzim cắt đạm, thịt bò ướp dứa, nhiệt, mẹo, lưỡi tự lành; CTA theo dõi. Ước tính 71,3 s / mục tiêu 75 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu 4 bước và bài học giữ chân: khung 0 đang chuyển động; câu đầu chắc chắn, đảo ngược ('nó cũng đang ăn lại lưỡi bạn'); bằng chứng ai cũng từng gặp (tươi rát, hộp ăn cả lon không sao) 2,9 s; câu hỏi có mâu thuẫn 8,4 s; lời hứa mẹo ăn không rát 11,6 s; không lộ đáp án; câu trả lời đầu tiên 13,3 s. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một cơ chế, chuỗi nhân quả liền: lưỡi phủ áo mưa → áo dệt từ sợi đạm → dứa tươi có kéo cắt sợi đạm → áo thủng nên rát → thấy tận mắt: thịt bò cũng dệt từ sợi đạm, ướp dứa tươi thì thịt mềm (ví dụ quen với người Việt: bò xào dứa; chủ dự án góp ý 16/12 thay thí nghiệm thạch rau câu vốn không quen với người Việt) → vì sao dứa hộp khác: đã nấu nóng → kéo cũng là sợi đạm cuộn, gặp nóng duỗi ra hỏng → nên hộp không rát và không làm mềm thịt → lời hứa: nướng/luộc để kéo hỏng trước khi tới lưỡi → lỡ rát thì áo tự dệt lại → câu kết khép vòng. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Mỗi bước có hình ảnh đời thường (áo mưa, kéo cắt chỉ, lưới, sợi duỗi) + cơ chế thật (mucin, bromelain, sợi collagen, biến tính) + chứng cứ (dứa hộp, thịt bò ướp dứa) + hệ quả (rát, thịt bò ướp dứa lỏng, mẹo nướng); chỉ một thuật ngữ bromelain, đọc phiên âm, giải thích ngay. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S06-03 khép câu mở ('dứa tươi ăn lưỡi bạn thật'), kèm điều kiện đã học (kéo còn nguyên vẹn); lặng 1 s; teaser tập #5 chuối theo cau_noi; CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu 10–20 âm tiết, không cắt vụn; nhịp ở chỗ đổi ý ('Bắt đầu từ chính lưỡi bạn', 'Muốn tận mắt thấy', 'Còn dứa hộp?', 'Vậy muốn ăn'). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói: 'Bắt đầu từ chính lưỡi bạn', 'Muốn tận mắt thấy chiếc kéo ấy?', 'Lỡ rát rồi cũng đừng lo'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có số đọc; bromelain 'brô mê lanh'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (lưỡi và miếng dứa, so sánh tươi/hộp, dấu hỏi, đĩa dứa, kính lúp lớp nhầy, lưới sợi đạm, kéo enzim, lưới thủng tế bào đỏ, thịt bò qua kính lúp, thịt ướp dứa bị cắt sợi, nồi đun, kéo duỗi, lon dứa và lưỡi hồng, chảo nướng, lưới dệt lại, chuối). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG có khối: lưỡi, miếng dứa, lon, miếng thịt bò, nồi, chảo, kính lúp, lưới sợi, kéo enzim; chỉ màu cảnh đã duyệt. |
