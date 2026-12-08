# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** mat-trong-guong
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-04T15:21:57+07:00 · **Chốt:** 2026-12-04T15:21:58+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `18fc33c76c921552` |
| `00_brief/brief.yaml` | `339f9b9bf6c263f9` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 17 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 3 nguồn, 10 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 12 đoạn giọng, tốc độ 4.40–4.49 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 49.1s so với mục tiêu 55s (lệch 11%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: hình trong gương là bản lật, người khác thấy chiều không lật, mặt không đối xứng (Amestoy và cộng sự 2010, SRC2; giả định của SRC1); thí nghiệm 1977 — người tham gia ưa ảnh lật của mình, bạn bè ưa ảnh thật (Mita, Dermer, Knight, SRC1); người ta nhận ra mặt mình ở bản được làm hấp dẫn hơn thật (Epley và Whitchurch 2008, SRC3). Câu móc 'người khác chưa từng thấy' đúng nghĩa: người khác không thấy bạn ở chiều lật. Phép giơ tay là quan sát người xem tự kiểm. Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 3 nguồn bình duyệt (JPSP 1977, Frontiers in Psychology 2010, PSPB 2008) — đã kiểm cho guong-va-anh, tra lại 4/12. Mọi đoạn chứa khẳng định có source_ids; câu hỏi, lời mời không cần nguồn. Tiêu đề nguồn ngắn 'Tổ chức - Tên bài', tóm tắt ở note. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'đa số chọn ảnh lật'; 'người ta nhận một bản ảnh đã được chỉnh đẹp hơn' — không nêu phần trăm; phép thử cuối chỉ hỏi 'bạn thích bản nào hơn?', không hứa kết quả. Không nói gương 'lật trước sau' để khỏi rối. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: thí nghiệm nêu bằng năm, không đọc tên tác giả; không nêu hãng; không tên người nổi tiếng. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); không sản phẩm, hãng hay ứng dụng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật hay người nổi tiếng; nhân vật là bạn nhỏ hoạt hình tự vẽ có chi tiết lệch một bên. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính; không nhắc phẫu thuật thẩm mỹ. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; giọng văn tích cực về ngoại hình: 'ảnh lạ không phải vì bạn xấu đi', phù hợp mọi lứa tuổi, không gây tự ti. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết; hình dùng lại bộ hình tự vẽ của guong-va-anh (bạn nhỏ, gương, tấm ảnh, lịch, hai tấm ảnh, bộ não, dãy mặt); không dùng ảnh từ bài báo hay sách; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Gương mặt bạn thấy mỗi ngày, người khác chưa từng thấy' được trả ngay câu thứ hai (đó là bản lật) và giải thích đủ: mặt không đối xứng nên bản lật khác bản thật; vì quen nên ta thích bản lật; não còn tô đẹp — nên ảnh trông lạ. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — gương lật, mặt không đối xứng; thí nghiệm 1977 (tự mình chọn ảnh lật, bạn bè chọn ảnh thật); thí nghiệm 2008 (não tô đẹp); phép thử lật ảnh; câu hỏi bình luận; lời kêu gọi Theo dõi. Ước tính 49,2 s cho mục tiêu 55 s (trong ±15%; timeline thêm nhịp thở sẽ về gần 55 s). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Móc 2 giây: không có khung im lặng — lời vào từ 0 s (script_hook: lời vào sau 0 s, câu đầu 11 âm tiết); câu đầu là điều bất ngờ 'Gương mặt bạn thấy mỗi ngày, người khác chưa từng thấy.'; câu thứ hai trả lời ngay và hứa giải thích 'vì sao ảnh chụp của bạn trông lạ đến vậy'. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh ngắn: móc → gương lật → não thích bản quen → não tô đẹp → kết. Chuyển ý bằng câu nhử ngắn ('Thử giơ tay phải…', 'Chưa hết.'); kết quả thí nghiệm đặt cuối câu; tổng 12 đoạn giọng. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'hiệu ứng tiếp xúc đơn thuần' nói là 'não đã quen, và thích'; 'morph' nói là 'bản ảnh đã được chỉnh đẹp hơn'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Hai phép thử người xem tự làm (giơ tay phải trước gương, lật ngang ảnh tự chụp); hai thí nghiệm có thật với kết quả bất ngờ; câu chốt an ủi 'Đó chỉ là gương mặt mà người khác vẫn thấy mỗi ngày' nối lại với câu móc. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Câu ngắn tạo nhịp ('Chưa hết.', 'Đa số chọn ảnh lật.'); không ảnh bìa im lặng; lời kêu gọi gộp một câu ngắn ở cuối. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('ngôi tóc', 'nốt ruồi', 'lẻ tám', 'lén tô đẹp'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày. Câu dài nhất S03-02 và S04-02 (khoảng 23 âm tiết) có dấu phẩy ngắt cụm. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('một nghìn chín trăm bảy mươi bảy', 'hai nghìn không trăm lẻ tám'). 'Khỉ Khám Phá' là tiếng Việt; meta.pronunciation rỗng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải, ấm áp ở đoạn kết. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S01-01 khung 0 là cận mặt đang nhún với chữ móc hiện sẵn, vòng khoanh bật lên (chi tiết lệch); S01-02 cắt thẳng sang mặt chiều thật (chi tiết nhảy bên); S04-02 dãy mặt, vòng chọn dừng ở bản đẹp hơn. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng và đã có sẵn từ guong-va-anh: bạn nhỏ, gương, tấm ảnh, người giơ tay, lịch, hai tấm ảnh, bộ não, dãy mặt, điện thoại lật ảnh; Khỉ và logo của kênh. |
