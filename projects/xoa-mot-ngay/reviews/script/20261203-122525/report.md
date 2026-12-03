# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** xoa-mot-ngay
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-03T12:25:25+07:00 · **Chốt:** 2026-12-03T12:25:26+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `499a347e1a99714b` |
| `00_brief/brief.yaml` | `6238fa1774baa9c1` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 31 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 14 nguồn, 22 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 24 đoạn giọng, tốc độ 4.36–4.47 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 115.8s so với mục tiêu 120s (lệch 4%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 4 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với research.md: bỏ thứ Sáu 30/12/2011, UTC−11 → UTC+13 (Wikipedia Time in Samoa SRC1); lệch 23/21 giờ, đường đổi ngày không do hiệp ước (EarthSky SRC2); mất hai ngày làm việc (HuffPost SRC3); vẫn trả lương (Al Jazeera SRC4); 1884 Greenwich, 24 múi rộng 15 độ (NIST SRC5); 4/7/1892 hai lần (Britannica SRC6, Đại học Utrecht SRC7); thuỷ thủ năm 1522 tưởng thứ Tư hoá ra thứ Năm (Đại học Utrecht SRC8), chuyến vòng quanh thế giới đầu tiên (SRC14); Việt Nam UTC+7 (SRC9); Trung Quốc một múi, múi từ −12 đến +14 (Wikipedia Time zone SRC10); Ấn Độ +5:30, Nepal +5:45, đông cộng tây trừ (timeanddate SRC11); đường đổi ngày giữa Thái Bình Dương gần 180° (NOAA SRC12); sang tây cộng một ngày, uốn khúc tránh chia đôi quốc gia (timeanddate SRC13). Không khẳng định nào thiếu nguồn. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | 14 nguồn: cơ quan nhà nước Mỹ (NIST, NOAA), Britannica, tài liệu Đại học Utrecht (R. H. van Gent), Al Jazeera, HuffPost, EarthSky, timeanddate.com, Wikipedia cho múi giờ, giờ Việt Nam, Samoa và hành trình Magellan. Mỗi đoạn chứa khẳng định có source_ids. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Giữ đúng độ chắc của nguồn: 'mỗi múi lệch nhau một giờ' (mô hình chuẩn, ngay sau đó nói múi giờ là quy ước và nêu ngoại lệ), 'gần năm múi giờ' (Trung Quốc hơn 60 độ), 'gần kinh tuyến 180 độ', 'sớm hơn gần trọn một ngày' (21–23 giờ); ví dụ Việt Nam theo giờ quốc tế (UTC) chứ không theo giờ London có đổi mùa; 'đoàn thuỷ thủ đầu tiên đi vòng quanh thế giới' không nêu tên người. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không có nội dung chống Nhà nước, kích động bạo lực, đồi truỵ, mê tín. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không thông tin sai về tổ chức hay cá nhân: Thủ tướng Samoa chỉ là lời trích có nguồn (gói trong ý 'mất hai ngày làm việc'); Trung Quốc, Ấn Độ, Nepal chỉ nêu múi giờ đúng nguồn, không bình luận chính trị. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo hay tài trợ (is_advertising false); không nêu hãng, sản phẩm. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dùng hình người thật: Magellan, Pigafetta, Thủ tướng không vẽ chân dung; nhân vật là người hoạt hình chung chung. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không lời khuyên y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không bạo lực, không thù ghét, không tin giả; nội dung giáo dục, tôn trọng các nước, phù hợp mọi lứa tuổi. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Lời tự viết, diễn đạt lại thông tin; hình sẽ tự vẽ (quả địa cầu, dải múi giờ, đồng hồ, đài thiên văn không người, tàu buồm, bản đồ giản lược, tờ lịch); không ảnh, cờ hay chân dung thật; linh vật và logo của kênh. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Có nước từng xóa mất 1 ngày khỏi lịch' được trả đủ: nước nào, ngày nào, vì sao — và lời giải dựa trên phần thân giải thích múi giờ, đúng mục đích chủ dự án đặt (tiêu đề để thu hút, nội dung chính là múi giờ quốc tế). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ các ý của mục tiêu — 360 : 24 = 15 độ, 24 múi; Greenwich 1884; đông cộng tây trừ; Việt Nam +7 với ví dụ giờ; Trung Quốc một giờ; Ấn Độ +5:30, Nepal +5:45; +12/−12 gặp nhau lệch một ngày; chuyện 1522; đường đổi ngày gần 180° uốn khúc; giải chuyện Samoa; câu hỏi bình luận và CTA đúng brief.cta. Ước tính 115,8 s (24 đoạn giọng ở 4,47 âm tiết/giây + 1 s ảnh bìa) trong ±15% của 120 s. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 s: ảnh bìa 'CÓ NƯỚC XÓA MẤT 1 NGÀY?' + whoosh; câu đầu kể ngay điều lạ ('cả nước Samoa đi ngủ tối thứ Năm, rồi thức dậy đã là thứ Bảy'), câu hai treo lời giải ('Muốn hiểu vì sao, ta phải hiểu múi giờ') — người xem phải xem tiếp mới có đáp án. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 6 cảnh: móc → vì sao có múi giờ → mốc 0 và cộng trừ → đường đổi ngày → giải chuyện Samoa → kết. Cầu nối: 'Muốn hiểu vì sao', 'Nên', 'Vì thế', 'Nhưng múi giờ là quy ước', 'Còn', 'Đi mãi về phía đông… phía tây', 'Hai bên gặp nhau', 'Để không ai lạc ngày', 'Giờ quay lại Samoa', 'Nhưng', 'Còn năm…', 'Vậy'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không thuật ngữ khó: 'múi giờ' giải thích từ vòng quay Trái Đất; 'kinh tuyến' đi kèm hình vạch trên bản đồ; 'đường đổi ngày quốc tế' giải thích bằng phép +12/−12; không dùng 'UTC', 'GMT' trong lời đọc ('giờ quốc tế'). |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Mạch câu hỏi → kiến thức → tự giải được câu hỏi ban đầu; phép tính dễ nhớ (360 : 24 = 15), ví dụ Việt Nam người xem kiểm được, chi tiết lạ (Nepal 45 phút, thuỷ thủ mất một ngày, 4/7 hai lần); chốt 'múi giờ là quy ước'; câu hỏi bình luận mời chia sẻ múi giờ lạ. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Ảnh bìa im lặng 1 s. Câu ngắn tạo nhịp: 'Ngày thứ Sáu bị xóa khỏi lịch.', 'Nhưng múi giờ là quy ước.', 'Giờ quay lại Samoa.'; câu hỏi tạo ngừng ('Bạn còn biết nơi nào…?'); cú lật 'tưởng hôm đó là thứ Tư, hóa ra đã là thứ Năm'. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ script.md: chính tả, dấu đúng ('múi giờ', 'kinh tuyến', 'thuỷ thủ', 'quy ước', 'uốn khúc'); chủ ngữ đầu câu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, mỗi câu một ý; từ nói hằng ngày ('đi ngủ', 'thức dậy', 'cộng giờ', 'trừ giờ', 'lạc ngày'). Câu dài nhất khoảng 33 âm tiết (S04-03) có dấu phẩy ngắt. Không ký hiệu trong lời đọc. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Mọi số viết bằng chữ ('hai mươi bốn giờ', 'ba trăm sáu mươi độ', 'mười lăm độ', 'một nghìn tám trăm tám mươi tư', 'năm tiếng bốn mươi lăm phút', 'một nghìn năm trăm hai mươi hai', 'trừ mười một', 'cộng mười ba'). Tên nước ngoài có cách đọc trong meta.pronunciation, viết rời âm tiết: Samoa 'xa mô a', New Zealand 'niu di lân', Greenwich 'grin uých', Nepal 'nê pan'. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc; giọng thân thiện, nghiêm túc vừa phải; nhấn bằng câu hỏi, phép tính, cú lật. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng chính + chuyển động + điều cần nhận ra, vd. S02-01 địa cầu quay, nửa sáng nửa tối (ngày đêm do quay); S02-03 vòng tròn 24 lát, một lát 15 độ sáng lên (phép chia); S03-03 hai đồng hồ 5 giờ và 12 giờ (cộng 7); S03-04 năm dải múi giờ gộp một màu trên Trung Quốc (quy ước); S04-02 hai mũi tên +12 và −12 gặp nhau phía sau địa cầu (lệch một ngày); S05-03 đường đổi ngày uốn sang phía đông Samoa (−11 → +13). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng 2D vector phẳng: địa cầu giản lược, vòng tròn chia lát, bản đồ thế giới giản lược với dải múi giờ (không ranh giới chính trị chi tiết), đồng hồ, đài thiên văn không người, tàu buồm, tờ lịch, bạn nhỏ và người hoạt hình; Khỉ và logo dùng PNG của kênh. Không người thật, không cờ, không logo hãng. |
