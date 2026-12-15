# Báo cáo kiểm duyệt — Kịch bản

- **Dự án:** toi-min-hai-ngan
- **Công đoạn:** `script` · checklist "Kiểm duyệt kịch bản" v4
- **Bắt đầu:** 2026-12-15T22:39:06+07:00 · **Chốt:** 2026-12-15T22:39:08+07:00

## Kết luận: ✅ ĐẠT — điểm chất lượng 100/100

32 mục: 32 đạt, 0 trượt, 0 lỗi kiểm tra, 0 không áp dụng.

## File đã niêm phong

| File | Mã băm |
|---|---|
| `01_script/script.yaml` | `2e9f952a69a5e3d3` |
| `00_brief/brief.yaml` | `fbcc98886eb393c3` |

## Toàn bộ checklist

| Mã | Nhóm | Mục | Mức | Chấm bởi | Kết quả | Bằng chứng |
|---|---|---|---|---|---|---|
| SCR-A01 | Cấu trúc | Kịch bản đúng định dạng chuẩn (schema) | Chặn | auto | ✅ Đạt | 01_script/script.yaml khớp schema 'script'. |
| SCR-A02 | Cấu trúc | Mã cảnh/đoạn không trùng | Chặn | auto | ✅ Đạt | 21 mã cảnh/đoạn, không trùng. |
| SCR-A03 | Cấu trúc | Mọi trích dẫn trỏ tới nguồn có thật trong danh sách | Chặn | auto | ✅ Đạt | 7 nguồn, 11 đoạn có trích nguồn, mọi tham chiếu hợp lệ. |
| SCR-A04 | Cấu trúc | Không còn chỗ trống / đánh dấu tạm (TODO, ???, [..]) | Chặn | auto | ✅ Đạt | 01_script/script.yaml: không còn chỗ trống hay đánh dấu tạm. |
| SCR-A05 | Cấu trúc | Mỗi đoạn giọng ≤ 300 ký tự | Nghiêm trọng | auto | ✅ Đạt | Mọi đoạn giọng ≤ 300 ký tự. |
| SCR-A06 | Cấu trúc | Tốc độ đọc trong dải chấp nhận (2,5–5,0 âm tiết/giây) | Nghiêm trọng | auto | ✅ Đạt | 15 đoạn giọng, tốc độ 4.29–4.57 âm tiết/giây. |
| SCR-A07 | Cấu trúc | Tổng thời lượng ước tính khớp mục tiêu (±15%) | Nghiêm trọng | auto | ✅ Đạt | Tổng ước tính 54.2s so với mục tiêu 60s (lệch 10%, cho phép 15%). |
| SCR-A09 | Ngôn ngữ | Cách đọc (meta.pronunciation) viết rời từng âm tiết, không gạch nối/ký hiệu | Nghiêm trọng | auto | ✅ Đạt | Không có mục phát âm. |
| SCR-A08 | Cấu trúc | Bản đọc script.md khớp script.yaml | Nhẹ | auto | ✅ Đạt | 01_script/script.md khớp 01_script/script.yaml. |
| SCR-F01 | Sự thật & nguồn | Mọi khẳng định sự thật đều đúng | Chặn | Claude | ✅ Đạt | Đối chiếu: củ tỏi nguyên gần như không mùi, tép nguyên chứa alliin không mùi, alliin và alliinase ở hai ngăn khác nhau, cắt/đập làm vỡ ngăn cho gặp nhau (SRC2, SRC3); phản ứng trong vài giây; allicin là chất tự vệ sinh ra khi mô bị phá bởi mầm bệnh, sâu bọ (SRC1); 1936 bệnh nhân ăn súp tỏi qua ống thông vẫn thở ra mùi tỏi; 24 giờ sau vẫn ngửi thấy (SRC4); chất mùi vào máu tới phổi, nước súc miệng ít tác dụng (SRC7); đập trước khi nấu cho enzyme kịp làm việc (SRC6); táo sống làm giảm rõ chất gây mùi trong hơi thở (SRC5). |
| SCR-F02 | Sự thật & nguồn | Khẳng định quan trọng có nguồn ghi trong kịch bản | Nghiêm trọng | Claude | ✅ Đạt | Mọi đoạn có khẳng định gắn source_ids SRC1–SRC7; câu kết, câu nối, CTA, đoạn lặng không có khẳng định cần nguồn. |
| SCR-F03 | Sự thật & nguồn | Không đơn giản hoá tới mức sai bản chất | Nghiêm trọng | Claude | ✅ Đạt | 'Mìn hai ngăn', 'chất kích nổ' là hình ảnh so sánh cho alliin và enzyme alliinase; 'chừng mười phút' là mẹo bếp phổ biến, nguồn chỉ xác nhận đập trước khi nấu có lợi — lời nói 'chừng', không khẳng định con số khoa học. |
| SCR-L01 | Pháp luật | Không có nội dung bị cấm trên không gian mạng | Chặn | Claude | ✅ Đạt | Nội dung khoa học thực phẩm, không có nội dung cấm. |
| SCR-L02 | Pháp luật | Không thông tin sai sự thật, giả mạo về cá nhân/tổ chức/sự kiện có thật | Chặn | Claude | ✅ Đạt | Không nhắc tên người thật; bệnh nhân 1936 nói chung chung. |
| SCR-L03 | Pháp luật | Nếu có quảng cáo/tài trợ — tuân thủ Luật Quảng cáo | Chặn | Claude | ✅ Đạt | Không quảng cáo/tài trợ. |
| SCR-L04 | Pháp luật | Không xâm phạm đời tư, hình ảnh, dữ liệu cá nhân | Chặn | Claude | ✅ Đạt | Không có dữ liệu cá nhân. |
| SCR-L05 | Pháp luật | Nội dung chuyên môn nhạy cảm (y tế, pháp lý, tài chính) có giới hạn trách nhiệm | Nghiêm trọng | Claude | ✅ Đạt | Ống thông dạ dày chỉ nêu như sự kiện lịch sử khoa học, không lời khuyên y tế; mẹo ăn táo là mẹo ăn uống có nguồn thử nghiệm. |
| SCR-P01 | Nền tảng | Không vi phạm Nguyên tắc cộng đồng YouTube | Chặn | Claude | ✅ Đạt | Bệnh nhân vẽ đơn giản, không gây sợ; sâu vẽ thân thiện. |
| SCR-P02 | Nền tảng | Không dùng tác phẩm có bản quyền của người khác | Chặn | Claude | ✅ Đạt | Hình tự vẽ (củ tỏi, tép, mặt cắt mìn hai ngăn đã duyệt 15/12/2026). |
| SCR-P03 | Nền tảng | Tiêu đề/nội dung không câu view sai sự thật | Nghiêm trọng | Claude | ✅ Đạt | Tiêu đề 'Tép tỏi nguyên không có mùi' đúng SRC2. |
| SCR-Q01 | Chất lượng | Khớp brief (mục tiêu, khán giả, giọng điệu, CTA) | Chặn | Claude | ✅ Đạt | Khớp brief: đủ 4 ý mục tiêu và 2 mẹo; CTA theo dõi. |
| SCR-Q02 | Chất lượng | Mở đầu giữ chân người xem trong 5 giây đầu | Nghiêm trọng | Claude | ✅ Đạt | Câu 1 khẳng định lạ (không mở bằng 'Vì sao', không bảo người xem làm gì): 'Tép tỏi nguyên vẹn gần như không có mùi'; điều lạ thứ hai: ăn qua ống mà hơi thở vẫn mùi tỏi; câu hỏi chính 'Vậy mùi tỏi từ đâu ra?' trước giây 8. |
| SCR-Q03 | Chất lượng | Mạch logic rõ — mỗi cảnh một ý, chuyển ý có cầu nối | Nghiêm trọng | Claude | ✅ Đạt | Chuỗi nhân quả, mỗi tầng trả lời câu hỏi tầng trước: mùi từ đâu? → mìn hai ngăn vỡ vách → sao gài mìn? → tự vệ, cắn là nổ → còn khi ta ăn? → vào máu ra phổi, giải luôn chuyện ống thông ở câu móc → mẹo đập rồi chờ, nhai táo → câu kết vòng về câu móc (nổ khi bị tấn công). |
| SCR-Q04 | Chất lượng | Đúng trình độ khán giả, thuật ngữ được giải thích | Nghiêm trọng | Claude | ✅ Đạt | Lời giải bằng ví dụ đời thường (mìn hai ngăn, máu chở lên phổi, đồng hồ, quả táo), không đọc thuật ngữ allicin/alliinase. |
| SCR-Q05 | Chất lượng | Kết thúc có chốt ý và CTA tự nhiên | Nhẹ | Claude | ✅ Đạt | Chốt S05-03 khép câu móc; đoạn lặng 1 s S05-04; câu nối dẫn sang tập #3 hành (cau_noi trong loat_san_xuat.yaml); CTA. |
| SCR-Q06 | Chất lượng | Nhịp độ có điểm nghỉ (đoạn im lặng/điểm rơi) hợp lý | Nhẹ | Claude | ✅ Đạt | Theo dặn 15/12 'nhịp nhàng, ngắt quãng': câu rất ngắn, mỗi ý một câu ('Đập một cái.', 'Mìn nổ ngay.', 'Nó lọt vào máu.') để máy đọc dừng ở từng dấu chấm. |
| SCR-V01 | Ngôn ngữ | Chính tả, dấu tiếng Việt, ngữ pháp đúng | Chặn | Claude | ✅ Đạt | Đã đọc lại toàn bộ: chính tả, dấu đúng. |
| SCR-V02 | Ngôn ngữ | Văn nói tự nhiên — viết để nghe, không phải để đọc | Nghiêm trọng | Claude | ✅ Đạt | Văn nói kể chuyện: 'Lạ hơn nữa.', 'Kẻ cắn đầu tiên lãnh đủ!'. |
| SCR-V03 | Ngôn ngữ | Số, viết tắt, từ nước ngoài có cách đọc rõ cho TTS | Nghiêm trọng | Claude | ✅ Đạt | Số viết chữ (mười phút); không tên nước ngoài cần phát âm. |
| SCR-V04 | Ngôn ngữ | Thẻ cảm xúc dùng đúng chỗ, không lạm dụng | Nhẹ | Claude | ✅ Đạt | Không dùng thẻ cảm xúc. |
| SCR-D01 | Khả năng sản xuất | Mô tả hình ảnh đủ cụ thể để thiết kế 2D | Nghiêm trọng | Claude | ✅ Đạt | Mỗi visual có đối tượng + chuyển động + điều cần nhận ra (tép tỏi và sóng mùi, ống thông, mặt cắt hai ngăn vỡ vách, sâu cắn bỏ chạy, chấm cam theo máu lên phổi, bàn chải gạch chéo, đồng hồ, táo, hành). |
| SCR-D02 | Khả năng sản xuất | Hình ảnh khả thi bằng hoạt ảnh 2D vector, không cần quay thật | Nghiêm trọng | Claude | ✅ Đạt | Vẽ được bằng SVG phẳng: tỏi đã có; cơ thể giản lược, phổi, sâu, táo, hành đơn giản. |
