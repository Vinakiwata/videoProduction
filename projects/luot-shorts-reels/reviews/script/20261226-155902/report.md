# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** luot-shorts-reels
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-26T15:59:02+07:00 · **Chốt:** 2026-12-26T15:59:03+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 30 đạt, 0 trượt, 0 lỗi kiểm tra, 2 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `6d9b377fbda6c02b` |
| `00_brief/brief.yaml` | `ee4fbe45f1d02691` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 13 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.40–4.55 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 56s so với mục tiêu 60s (lệch 7%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | 2 mục phát âm đúng định dạng (âm tiết viết rời). |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu nguồn tra 25/12/2026: S01-01/S01-02 máy đánh bạc là ví dụ của lịch thưởng không đoán trước, người chơi tiếp vì không biết lần thưởng sau (SRC2 Lumen/UCF); S02-01 thí nghiệm lịch thưởng trên chim bồ câu, công bố đầy đủ năm 1957 (SRC1), 'khoảng bảy mươi năm trước' đúng; S02-02 thưởng cố định số lần có quãng nghỉ sau mỗi lần thưởng (SRC1); S02-03 thưởng số lần thay đổi cho tốc độ cao, đều, ít nghỉ (SRC1); S02-04 lịch thay đổi số lần khó dập tắt nhất khi thôi thưởng, giải thích sức hút cờ bạc (SRC3, SRC2); S03-01/02 dopamine giữ mức nền với phần thưởng đã đoán, tăng khi phần thưởng nhiều hơn dự đoán (SRC4 Schultz 2016); S04-01 video gợi ý riêng làm vùng mái trung tâm bụng (trung tâm dopamine) hoạt động mạnh hơn video không cá nhân hoá (SRC5 NeuroImage 2021); S04-02 cuộn vô tận tự tải nội dung, không tới cuối, mất điểm dừng (SRC6 NPR 2026, SRC7). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi khẳng định có source_ids; 7 nguồn có tiêu đề, URL, ngày tra 25/12/2026; gồm hai bài tạp chí bình duyệt (NeuroImage, Dialogues in Clinical Neuroscience), giáo trình tâm lý học đại học (Lumen/UCF), chương sách Routledge về Ferster & Skinner, NPR. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | Đơn giản hoá không sai: 'vùng phần thưởng trong não' thay cho vùng mái trung tâm bụng; 'video chung cho mọi người' là video không cá nhân hoá trong nghiên cứu; S02-04 nói 'giữ chim mổ lâu nhất' khi thôi thưởng đúng nghĩa khó dập tắt; video không khẳng định lướt video là nghiện hay bệnh, chỉ so sánh cơ chế. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Không nội dung cấm; máy đánh bạc chỉ là phép so sánh cơ chế, không hướng dẫn hay cổ vũ cờ bạc, không thương hiệu cờ bạc. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nêu tên người; không bịa phát ngôn. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo; is_advertising false; không nêu tên nền tảng. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ➖ Không áp dụng | Không thuộc y tế, pháp lý, tài chính; không chẩn đoán nghiện. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Không vi phạm nguyên tắc cộng đồng; chủ đề giáo dục về tâm lý, không cổ vũ cờ bạc, không phán xét người xem. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ; máy đánh bạc và giao diện bảng tin vẽ chung, không logo. |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Ngón tay bạn đang kéo một chiếc máy đánh bạc' được trả lời ở S01-02 (mỗi lần vuốt là một lần kéo cần) và S02 (cùng kiểu thưởng may rủi), chốt ở S05-01. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp mục tiêu brief: thưởng may rủi (S02), dopamine (S03), video chọn riêng và bảng tin không đáy (S04), CTA và tập sau (S05). |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Mở đầu theo luật giữ chân: S01-01 khẳng định nghe như sai, có 'bạn', khoảng 2,2 s; S01-02 hình kéo cần với hai kết quả; S01-03 hứa chỗ có đáp án ('một chiếc hộp nuôi chim bồ câu') trước giây 10. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Mạch: móc → thí nghiệm chim bồ câu (thưởng đều có nghỉ, thưởng may rủi mổ mãi, bền nhất, máy đánh bạc) → dopamine và video hay bất ngờ → 'Lạ hơn nữa' video chọn riêng, bảng tin không trang cuối → chốt → tập sau. Mỗi cảnh một ý. |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Thuật ngữ có hình: 'dopamine' gắn với vùng phần thưởng loé sáng trên hình não; không dùng 'lịch thưởng', 'dập tắt', 'vùng mái trung tâm bụng'. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-01 trả lời câu móc ('bạn biết mình đang kéo cần rồi đấy'); tập sau AI đoán chữ theo danh sách loạt; CTA bản Reels dùng tên Khỉ Khám Phá theo yêu cầu chủ dự án 26/12/2026. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Khoảng lặng 0,6 s trước tập sau; đoạn dài S02-04 và S04-01 (5,3 s) sẽ chia khung theo ý. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đọc 15 đoạn lời: chính tả và dấu đúng; số viết chữ ('bảy mươi'); không ký hiệu. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Câu ngắn, kiểu nói ('…rồi đấy', 'Lạ hơn nữa:', 'cực hay'). |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Từ nước ngoài khai phát âm: dopamine → 'đô pa min', AI → 'ây ai' (viết rời âm tiết, SCR-A09 đạt); 'video' là từ Việt hoá. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ➖ Không áp dụng | Không dùng thẻ cảm xúc; được phép na. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mô tả hình đủ để vẽ: phòng ngủ tối với bàn tay cầm điện thoại có ba ô quay, hộp gỗ chim bồ câu với nút và máng hạt, bộ đếm, máy đánh bạc chung, não nhìn nghiêng với vùng phần thưởng, hộp quà, chuỗi video, hai ảnh chụp não, cuốn sách cạnh bảng tin. |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Mọi hình 2D vector phẳng, không logo nền tảng hay thương hiệu. |
