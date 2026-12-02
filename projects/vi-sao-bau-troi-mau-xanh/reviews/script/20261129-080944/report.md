# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** vi-sao-bau-troi-mau-xanh
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-11-29T08:09:44+07:00 · **Chốt:** 2026-11-29T08:10:16+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 31 đạt, 0 trượt, 0 lỗi kiểm tra, 1 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `50cbbbc4408e90a9` |
| `00_brief/brief.yaml` | `0d568f4ae4cb3e2e` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 19 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 4 nguồn, 11 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 12 đoạn giọng, tốc độ 4.29–4.40 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 47.6s so với mục tiêu 55s (lệch 13%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu từng khẳng định với nguồn (01_script/research.md): ánh nắng gồm nhiều màu (SciJinks SRC1, RMG SRC3); đỏ sóng dài, xanh/tím sóng ngắn (SRC1, SRC3); phân tử khí nhỏ hơn bước sóng ~1000 lần (Corfidi, NOAA SPC SRC4); tán xạ tăng khi bước sóng giảm, xanh tán xạ nhiều hơn đỏ (RMG SRC3, NWS SRC2); trời không tím vì nắng có nhiều xanh hơn tím và mắt nhạy xanh hơn (RMG SRC3); hoàng hôn ánh nắng đi qua nhiều khí quyển hơn, xanh bị tán xạ hết còn đỏ (NWS SRC2, RMG SRC3, SRC4). Không còn khẳng định nào chưa kiểm. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định đều có source_ids: S01-01 [SRC1], S02-01/02 [SRC1,SRC3], S03-01 [SRC2,SRC4], S03-02 [SRC2,SRC3], S03-03 [SRC1-3], S03-04 [SRC1,SRC3], S04-01 [SRC3], S04-02/03 [SRC2,SRC3,SRC4], S05-01 [SRC1,SRC3]; 4 nguồn đều là cơ quan khoa học/nhà nước (NOAA, NWS, Royal Museums Greenwich). |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá đúng bản chất: 'sóng càng ngắn càng bị tán xạ mạnh' (thay cho λ⁻⁴), 'ánh đỏ gần như đi thẳng' (đỏ vẫn tán xạ nhưng ít hơn nhiều — 'gần như' giữ đúng), câu không tím nêu đủ hai lý do của RMG (ít tím hơn xanh trong nắng + mắt nhạy xanh), không nói sai rằng trời xanh do phản chiếu biển (RMG nêu đây là hiểu lầm phổ biến). Bỏ công thức và vai trò bụi để giữ trọng tâm — ghi trong research.md. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học phổ thông về ánh sáng và khí quyển; không có nội dung chống phá, bạo lực, kích động, mê tín hay nội dung cấm theo Luật An ninh mạng 2018 và Nghị định 147/2024/NĐ-CP. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên cá nhân, tổ chức hay sự kiện có thật nào (chỉ hiện tượng tự nhiên); không có thông tin giả mạo. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ➖ Không áp dụng | brief.is_advertising = false; không nhắc sản phẩm, thương hiệu hay nhà tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có người thật, hình ảnh hay dữ liệu cá nhân; nhân vật duy nhất là linh vật Khỉ của kênh. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Không có nội dung y tế, pháp lý hay tài chính; không cần giới hạn trách nhiệm. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Nội dung giáo dục, phù hợp mọi lứa tuổi; không có cảnh nguy hiểm, lừa đảo, thông tin sai lệch theo Nguyên tắc cộng đồng YouTube. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Toàn bộ lời là văn viết mới, không trích tác phẩm có bản quyền; hình sẽ vẽ mới bằng SVG; nguồn chỉ dùng để kiểm sự thật (diễn đạt lại, không chép). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao bầu trời màu xanh?' được trả lời trọn ở S03-04 ('Vì thế, bầu trời màu xanh!') và chốt ở S05-01; không hứa điều video không có. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: goal 3 ý (trời xanh do tán xạ ánh xanh S03; không tím S04-01; hoàng hôn đỏ cam S04-02/03) + CTA đúng câu kênh S05-02; khán giả trung học (dùng 'sóng dài/ngắn', 'tán xạ' có giải thích); giọng điệu gọi 'ta/bạn', thân thiện, không tiếng lóng; ước 47,7 giây lời trong mục tiêu 55 giây ±15%. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | 0–5 giây: ảnh bìa 1 giây có câu hỏi + tiếng whoosh móc (không im lặng — bài học video trước), rồi S01-01 nêu nghịch lý 'ánh nắng trông gần như trắng, vậy mà bầu trời lại xanh' + câu hỏi 'Màu xanh ấy từ đâu ra?' ngay trong ~4 giây đầu; không chào hỏi, không giới thiệu kênh. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | 5 cảnh, mỗi cảnh một ý (purpose ghi rõ): Móc → ánh nắng nhiều màu (S02) → không khí tán xạ ánh xanh (S03) → không tím và hoàng hôn đỏ (S04, cùng cơ chế) → chốt + CTA. Cầu nối: 'Thật ra…', 'Chúng hắt…', 'Nên…', 'Vì thế…', 'Lúc hoàng hôn…', 'Tóm lại…'. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ giải thích ngay lần đầu: 'sóng dài/ngắn' gắn với hình hai sợi sóng (S02-02); 'tán xạ' định nghĩa bằng lời 'hắt ánh nắng đi khắp mọi hướng' + hình mũi tên toả (S03-02); 'phân tử khí' có hình chấm tròn so với bước sóng. Không dùng công thức — vừa trình độ trung học. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S05-01 tóm một câu cơ chế chung cho cả hai hiện tượng ('không khí tán xạ ánh xanh mạnh nhất, nên trời xanh, còn hoàng hôn đỏ cam'), rồi S05-02 CTA của kênh trên màn kết; kết thúc gọn, không kéo dài. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Điểm nghỉ: ảnh bìa 1 giây đầu, S03-05 im lặng 0,8 giây sau câu trả lời chính để hình 'bầu trời xanh' kịp đọng; timeline sẽ thêm nhịp thở giữa câu (0,6 giây) và giữa cảnh (0,9 giây) + đuôi 1 giây. SFX đặt ở điểm rơi: pop (câu hỏi, 'Bầu trời xanh!'), pop nhẹ (tán xạ), whoosh nhẹ (lăng kính, đường đi hoàng hôn), click (nút đăng ký). |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc lại toàn bộ 12 đoạn giọng: chính tả, dấu thanh đúng ('tán xạ', 'hoàng hôn', 'nghìn'); câu trọn ngữ pháp; dấu câu đúng chỗ ngắt hơi. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn ≤ 25 âm tiết mỗi câu (dài nhất S03-03 vế 'Nên ánh xanh lan khắp bầu trời, còn ánh đỏ gần như đi thẳng' ~17 âm tiết), chủ ngữ – động từ đầu câu, từ nói hằng ngày ('hắt', 'lan khắp', 'đi xiên'); đọc thầm thành tiếng không vấp. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Không có số viết bằng chữ số, ký hiệu hay từ nước ngoài trong lời đọc ('nghìn' viết chữ; 'nitơ, ôxy' chỉ nằm trong mô tả hình, không đọc). pronunciation để trống là đúng. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc nào — văn phong nghiêm túc vừa phải theo kênh; không cần. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều phải nhận ra, ví dụ S03-03 'hai tia cùng đi qua đám phân tử — tia xanh bị bẻ tung toé, tia đỏ đi thẳng; để thấy xanh tán xạ nhiều hơn đỏ'; S04-02 'tia nắng trưa thẳng và ngắn, tia hoàng hôn xiên và dài qua lớp khí quyển'. on_screen_text ≤ 7 từ ở mọi đoạn. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Tất cả vẽ được bằng SVG phẳng: lăng kính và dải màu, sóng sin, chấm tròn phân tử, mũi tên toả, cột so sánh, Trái Đất cong với lớp khí quyển, cảnh trời xanh/hoàng hôn trên biển (kind scene), Khỉ PNG; không cần người thật hay quay phim. |
