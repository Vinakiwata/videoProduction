# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** pin-sac-80
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-22T22:49:59+07:00 · **Chốt:** 2026-12-22T22:50:00+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `12d9d53991d0883c` |
| `00_brief/brief.yaml` | `91026f214fedd1ed` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 6 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.58 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 57.8s so với mục tiêu 60s (lệch 4%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: S01-01, S01-02 sạc nhanh tới 80% rồi chuyển sang sạc chậm (SRC3 trang pin của hãng; SRC1 Battery University BU-409 chặng bão hoà kéo dài); S02-01 khi sạc ion lithium chạy về cực âm (SRC5 Argonne), cực âm là than chì xốp (SRC6 BU-204); S03-01 chặng dòng không đổi tới khoảng 70% (SRC2) đến 80% (SRC3); S03-02 chặng giữ điện áp không đổi, dòng giảm dần (SRC1, SRC2); S03-03 đầy khi dòng còn khoảng 3–5% (SRC1); S04-01 bão hoà ở điện áp cao gây áp lực cho pin (SRC1); S04-02, S04-03 máy học thói quen sạc, hoãn sạc quá 80% để giảm thời gian pin đầy và giảm hao mòn (SRC4). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định kỹ thuật có source_ids; 6 nguồn có tiêu đề, URL, ngày tra 22/12/2026; nguồn chính là Battery University và Phòng thí nghiệm quốc gia Argonne. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'chỗ trống' và xe buýt là hình so sánh cho việc ion chèn vào than chì; nói 'khoảng bảy mươi, tám mươi phần trăm' vì nguồn ghi 70% và 80%; S04-02 nói 'nhiều điện thoại' và 'giữ… gần sáng mới sạc nốt' đúng với 'hoãn sạc quá 80% trong một số tình huống'; không khẳng định mọi máy đều làm vậy. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; chủ đề công nghệ đời thường. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người hay hãng; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; không nêu tên hãng điện thoại trong lời và hình; is_advertising false. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân, không người thật. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; không hướng dẫn tháo pin hay việc nguy hiểm. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; không dùng giao diện hay logo điện thoại thật. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao sạc tới 80% thì pin chậm lại?' được trả lời ở S02–S04 và chốt ở S05-01. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: hai chặng sạc (S03), sạc ép gần đầy hại pin (S04-01), giữ 80% qua đêm (S04-02, S04-03), CTA và tập sau (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân và câu mở của chủ dự án: S01-01 nói thẳng với 'bạn' một điều nghe như sai (pin cố tình chậm); S01-02 cụ thể hoá bằng con số; S01-03 gỡ hiểu lầm 'sạc hỏng' và hứa có chỗ ('chỗ trống bên trong viên pin') trước giây 12. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → bên trong pin (ion, than chì) → gần đầy như xe buýt chật → hai chặng sạc → vì sao không ép → 'Lạ hơn nữa' giữ 80% qua đêm (móc lại giữa video) → chốt → tập sau. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ có hình so sánh: than chì như kệ nhiều lớp, gần đầy như xe buýt giờ cao điểm, chặng hai như rót nước chậm khi ly sắp đầy; không dùng 'CC-CV' hay 'anode'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 trả lời câu móc ('không phải lỗi'); tập sau theo danh sách loạt; CTA như các loạt khác. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài nhất S04-02 khoảng 7 s có hai vế, sẽ chia hai khung. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 14 đoạn lời: chính tả và dấu đúng; số viết bằng chữ ('tám mươi phần trăm', 'hai mươi phần trăm', 'bảy mươi'). |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('Không phải sạc hỏng đâu.', 'Lạ hơn nữa:'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | meta.pronunciation: lithium 'li thi um'; không ký hiệu % trong lời đọc. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: vạch pin chạy nhanh rồi bò chậm, mặt cắt pin với các lớp than chì như kệ, xe buýt chật, biểu đồ hai chặng, ly nước, phòng ngủ đêm. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng; điện thoại vẽ chung chung, không logo. |
