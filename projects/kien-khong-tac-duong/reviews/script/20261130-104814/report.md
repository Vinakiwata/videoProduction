# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** kien-khong-tac-duong
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-11-30T10:48:14+07:00 · **Chốt:** 2026-11-30T10:48:15+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `b166510558c58a6e` |
| `00_brief/brief.yaml` | `eb1874904c97e23a` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 27 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 12 nguồn, 17 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 19 đoạn giọng, tốc độ 4.44–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 90.9s so với mục tiêu 90s (lệch 1%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: kiến quân đội tới 200.000 con trên một đường mòn (Princeton, Science News); kiến tránh tắc ở mật độ cao (eLife 2019, CNRS) — lời nói 'gần như không bao giờ' cho đúng; thí nghiệm 2008 của nhóm Nhật (ĐH Nagoya) 22 xe chạy vòng, yêu cầu đi đều 30 km/h, rồi có những lần đứng khựng (IOP/Phys.org); dao động nhỏ lan thành sóng chạy ngược, gọi là tắc đường ma (IOP, Smithsonian); Hà Nội mất khoảng 1,2 tỷ USD/năm (VnEconomy); 170 thí nghiệm, 400–25.600 kiến qua cầu (CNRS); chạy được khi chiếm hơn 80% diện tích, gấp đôi mức của người (Physics World); 'ants are not selfish', không vượt nhau (Science News, eLife digest); 3 làn, về tổ đi giữa (Princeton); điều tốc, tránh va chạm, chờ khi quá đông (CNRS); lấp ổ gà bằng thân, chọn lỗ vừa cỡ, thiếu vá mồi giảm tới 30% (Bristol, Science News Explores); một xe tự lái chạy đều trong 19–22 xe làm sóng giảm (Smithsonian, Illinois). Không câu sai. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 12 nguồn trong sources (eLife ×2, CNRS, Physics World, Princeton, Science News, IOP/Phys.org, ĐH Bristol, Science News Explores, Smithsonian, ĐH Illinois, VnEconomy); 17/19 đoạn giọng có source_ids, chỉ câu hỏi bình luận S06-01 và CTA S06-02 không chứa khẳng định. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'gần như không bao giờ tắc' (không tuyệt đối); 'một lúc sau' (nguồn không nói chính xác bao lâu); Hà Nội 'ước tính'; 'có lúc tới hai mươi lăm nghìn' đúng dải 400–25.600; 'có con còn đứng chờ' (không phải tất cả); mồi 'có thể giảm tới ba mươi phần trăm'; thí nghiệm Mỹ nói rõ là 'xe tự lái', và chỉ nói người lái 'cũng có thể lái đều như thế' như một gợi ý, không hứa hết tắc. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. Khoa học tự nhiên và giao thông; 'tắc đường ma' là tên gọi khoa học phổ thông, không mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay sự kiện: các nghiên cứu và con số đều có nguồn; con số thiệt hại của Hà Nội ghi 'ước tính' theo báo kinh tế; không chê trách người dân hay chính quyền. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không có quảng cáo hay tài trợ (brief.is_advertising false); không nhắc hãng xe, ứng dụng bản đồ hay sản phẩm; 'xe tự lái' là loại xe trong thí nghiệm, không nêu hãng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không nêu tên hay hình ảnh cá nhân; chỉ nói 'các nhà khoa học Nhật Bản', 'các nhà khoa học Pháp' (tên ghi trong research.md). |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Mẹo lái xe chỉ là giữ khoảng cách đều và tránh phanh gấp — đúng nguyên tắc an toàn giao thông thông thường, không khuyên làm gì nguy hiểm. Không nội dung y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; kiến quân đội 'đi săn' nói nhẹ, không cảnh săn mồi ghê. Phù hợp nguyên tắc cộng đồng. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (đường phố kẹt xe, đường kiến, đường đua 22 xe, sóng đèn phanh, cây cầu kiến, thanh mật độ, đường 3 làn, kiến lấp ổ gà, biểu đồ); không dùng video thí nghiệm hay ảnh báo chí. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao kiến không bao giờ tắc đường, nhưng chúng ta thì có?' là câu hỏi video trả lời đủ (vì sao ta tắc + 3 bí quyết của kiến); lời đọc nói rõ 'gần như không bao giờ'. Lời hứa 'bốn bí quyết, bí quyết cuối khó tin nhưng có thật' được trả ở S04 (bí quyết thứ tư: lấp ổ gà) — đã sửa chỗ lệch 'ba bí quyết' so với số ý thật. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 4 ý của mục tiêu (vì sao tắc dù không tai nạn — thí nghiệm 22 xe; kiến chạy ở mật độ gấp đôi; 3 bí quyết + bí mật lấp ổ gà; mẹo lái xe), khán giả học sinh và người lớn — ví dụ đời thường (kẹt xe giờ tan tầm, Hà Nội), giọng thân thiện gọi 'bạn'; câu hỏi bình luận rồi CTA 'Theo dõi kênh…' đúng brief. Ước tính 90,9 s, đúng 90 s mục tiêu. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'VÌ SAO KIẾN KHÔNG KẸT XE?!' + whoosh; câu đầu chạm trải nghiệm ai cũng có 'Bạn đã bao giờ kẹt xe mà chẳng thấy tai nạn, cũng chẳng có đèn đỏ nào chưa?', ngay sau là đối lập kiến chen chúc mà gần như không tắc, rồi mở vòng lặp 'Kiến có bốn bí quyết. Bí quyết cuối cùng nghe thì khó tin, nhưng hoàn toàn có thật' để giữ người xem tới S04. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh, mỗi cảnh một ý: móc → vì sao ta tắc → ba bí quyết của kiến → điều khó tin nhất → bài học cho người lái → kết. Cầu nối: 'Trong khi đó', 'Thủ phạm là', 'Kiến thì khác', 'Bí quyết thứ nhất/hai/ba', 'Còn đây là điều khó tin nhất', 'Vậy ta học được gì?'. Vòng lặp mở ở S01-03 (bốn bí quyết, cái cuối khó tin) đóng ở S04-01 ('Còn bí quyết thứ tư, khó tin nhất'); đếm 1–2–3–4 khớp lời. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó không giải thích: 'tắc đường ma' giải thích trước bằng chuỗi cú phanh và hình sóng; 'mật độ' nói thành 'chiếm tám mươi phần trăm mặt đường'; 'kiến quân đội' là tên loài, đi kèm hành động 'đi săn', 'tha mồi'; 'xe tự lái' quen thuộc. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt bằng câu hỏi chọn một trong ba bí quyết 'bạn chọn bí quyết nào?' — dễ trả lời bằng một số, kích bình luận; trước đó có mẹo dùng ngay 'Bạn cũng có thể lái đều như thế'. Rồi CTA theo dõi. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s; đoạn lặng S02-05 0,6 s ngay sau 'tắc đường ma' để hình sóng chạy ngược kịp diễn. Câu ngắn tạo nhịp: 'Kiến thì khác.', 'Thủ phạm là một cú phanh nhỏ.', 'Bí quyết thứ hai: tự chia làn.'; câu hỏi tự tạo ngừng. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('ngã tư', 'khựng', 'ích kỷ', 'chen lấn', 'ổ gà', 'miếng vá'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('kẹt xe', 'đứng khựng', 'chen lấn', 'ổ gà', 'lái đều'). Câu dài nhất 22 âm tiết. Không ký hiệu. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('năm hai nghìn không trăm lẻ tám', 'hai mươi hai chiếc', 'ba mươi ki lô mét một giờ', 'một tỷ hai trăm triệu đô la', 'hai mươi lăm nghìn', 'tám mươi phần trăm', 'ba mươi phần trăm', 'hai mươi chiếc'). Không có từ nước ngoài hay viết tắt nên meta.pronunciation để trống. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; câu 'Còn đây là điều khó tin nhất' tạo nhấn mà không cần thẻ. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 hàng xe đứng im mà phía trước trống trơn (tắc không lý do); S02-03 đèn phanh đỏ bật lần lượt ra sau, mỗi đèn to hơn (cú phanh khuếch đại); S02-04 sóng đỏ chạy ngược dọc hàng xe; S03-02 hai thanh mật độ 40% đỏ và 80% xanh; S03-04 đường ba làn, làn giữa mang mồi đi xuống; S04-01 kiến chui vào ổ gà nằm vừa khít, mặt đường phẳng lại; S05-02 một xe xanh lá chạy đều, sóng đỏ tan dần. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: đường phố và xe giản lược không logo, kiến giản lược (ba đốt thân, sáu chân), đường đua tròn nhìn từ trên, đèn phanh, bóng ma nhỏ dễ thương, cây cầu, thanh đo, thẻ bài, biểu đồ cột, bản đồ giản lược. Không cần quay thật. |
