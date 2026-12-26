# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-26T23:53:55+07:00 · **Chốt:** 2026-12-26T23:53:56+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `54de4045b8d020e4` |
| `00_brief/brief.yaml` | `8dab83af28c04e4b` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 59s so với mục tiêu 60s (lệch 2%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn: S02-01 thí nghiệm lịch thưởng trên chim bồ câu công bố đầy đủ 1957 (SRC1), 'khoảng bảy mươi năm trước' đúng; S02-02 thưởng cố định số lần thì có quãng nghỉ sau mỗi lần được thưởng (SRC1) — 'mười lần' là ví dụ minh hoạ; S02-03 thưởng sau số lần không đoán trước cho tốc độ cao, đều, ít nghỉ (SRC1, SRC2); S02-04 lịch số lần thay đổi khó dập tắt nhất khi thôi thưởng, lịch cố định tắt sớm hơn (SRC3); S03-01/02 thưởng không đoán trước là lịch mạnh nhất, người tiếp tục vì không biết lần thưởng sau (SRC2); S03-03 tế bào dopamine tăng khi phần thưởng hơn dự đoán, sai lệch dự đoán là tín hiệu dạy học (SRC4 Schultz 2016); S03-04 cuộn vô tận tự tải nội dung, không tới cuối (SRC6 NPR 2026), mạng xã hội bỏ tín hiệu dừng (SRC7 Rutgers); S04-02/03 tra 26/12/2026 arXiv 2001.04180 (Lyngs và cộng sự, CHI 2020): lời nhắc mục tiêu giúp cuộn ít hơn, ít lần vào và ngắn hơn; Rutgers: thiếu niên tự đặt điểm dừng bằng lời nhắc, đồng hồ. Đã bỏ mẹo 'hẹn giờ' vì bài arXiv 2407.18803 không ủng hộ hẹn giờ. |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 7 nguồn có tiêu đề, URL, ngày tra (25–26/12/2026): chương sách Routledge về Ferster & Skinner, giáo trình Lumen/UCF, Simply Psychology, Schultz 2016 (tạp chí bình duyệt), Lyngs 2020 (hội nghị CHI), NPR 2026, Rutgers. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'hạt rơi lúc có lúc không, chẳng biết lần nào' là lịch thưởng số lần thay đổi; 'chim A sớm bỏ cuộc, chim B vẫn mổ rất lâu' đúng nghĩa so sánh độ bền khi thôi thưởng; S04-03 nói rõ 'trong một thử nghiệm', 'lời nhắc mục tiêu', không hứa chắc với mọi người; video không nói lướt là nghiện hay bệnh. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; bản mới bỏ máy đánh bạc. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false; không nêu tên nền tảng hay ứng dụng (chỉ 'mạng xã hội', 'ứng dụng'). |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính; mẹo là thói quen dùng điện thoại, không chẩn đoán hay điều trị. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; giáo dục tâm lý, không phán xét người xem. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; chim, hộp, não, bảng tin, cuốn sách vẽ chung, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Vì sao lướt video ngắn mãi không dừng được?' được hỏi đúng chữ ở S01-02 và trả lời thẳng ở S04-01 ('vì không biết video sau có hay không, bạn cứ vuốt thêm một lần nữa'). |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief mới: hai con chim (S02), bạn là chim B + dopamine + không có trang cuối (S03), câu trả lời và mẹo có bằng chứng (S04), tập sau và CTA (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | S01-01 là trải nghiệm chung có 'bạn' ('Bạn định xem một video thôi, ngẩng lên đã hết một tiếng'), khoảng 2,6 s; S01-02 nêu câu hỏi và hứa chỗ có đáp án ('hai con chim bồ câu') trước giây 7. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Một mạch: câu hỏi → chim A / chim B (cùng một phép so sánh, đặt cạnh nhau) → bạn là chim B (vuốt = mổ, video hay = hạt) → hai lý do phụ ngắn → tóm lại một câu → mẹo → tập sau. Không còn ý rẽ ngang (máy đánh bạc, chụp não). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Không dùng 'lịch thưởng', 'thưởng may rủi', 'dập tắt'; 'dopamine' đi kèm lời giải thích ngay trong câu và hình não loé sáng; 'chim A/chim B' có nhãn trên hình. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | S04-01 trả lời câu móc bằng một câu; S04-02/03 cho người xem một việc làm được ngay; tập sau AI đoán chữ theo danh sách loạt; CTA bản Reels theo tên trang Khỉ Khám Phá. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; các đoạn 4,5–5,4 s (S02-03, S03-02, S03-03, S03-04, S04-03) chia khung theo ý ở storyboard. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 16 đoạn lời: chính tả và dấu đúng; số viết chữ ('bảy mươi', 'mười', 'một tiếng'); không ký hiệu trong lời. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('…thôi', 'Tóm lại:', 'Vậy hãy…'); mỗi câu một ý. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Từ nước ngoài khai phát âm: dopamine → 'đô pa min', AI → 'ây ai' (viết rời âm tiết, SCR-A09 đạt); 'video' là từ Việt hoá. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: phòng ngủ có đồng hồ treo tường quay nhanh, hai hộp gỗ chim A/B với nút và máng hạt, chấm đếm mười lần, máng lúc có lúc trống, bàn tay cầm máy cạnh chim B, màn hình video chán/hay, não loé sáng, cuốn sách cạnh bảng tin không đáy, ghi chú 'xem 15 phút', thanh thời gian ngắn lại. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, không logo nền tảng hay thương hiệu. |
